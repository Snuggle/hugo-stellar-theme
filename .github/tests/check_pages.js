// Opens the test site at phone, iPad and desktop sizes, looks for broken layouts and missing files, and takes screenshots.
// Usage: node check_pages.js <work folder> <results folder>
const { chromium } = require('playwright-core');
const fs = require('fs'), http = require('http'), path = require('path');

const [site, results] = [path.resolve(process.argv[2], 'site/out'), path.resolve(process.argv[3])];
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.json': 'application/json' };
const PAGES = [['home', '/'], ['home page 2', '/page/2/'], ['projects', '/projects/'], ['replies', '/replies/'], ['one post', '/real/p7/']];
// name, width, most cards allowed side by side in the feed
const SIZES = [['phone', 390, 1], ['ipad', 834, 2], ['desktop', 1194, 3]];
const KNOWN = ['unrecognized expression: /']; // an old error in main.js, harmless
// The same thing status.lol sends, with a made-up status
const STATUS = `var s = document.createElement('div'); s.className = 'statuslol_container';
s.innerHTML = '<div class="statuslol"><div class="statuslol_emoji_container">🟢</div> <div class="statuslol_content"><p>Available*</p> <div class="statuslol_time"><a href="#">2 hours ago</a></div></div></div>';
document.currentScript.parentNode.insertBefore(s, document.currentScript);`;
const problems = [];

const server = http.createServer((req, res) => {
	let file = path.join(site, decodeURIComponent(req.url.split('?')[0]));
	if (file.endsWith('/')) file += 'index.html';
	fs.readFile(file, (error, data) => {
		res.writeHead(error ? 404 : 200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
		res.end(data);
	});
});

async function check(browser, home, [page, address], [size, width, most], dark) {
	const where = `${page} on ${size}${dark ? ' in dark mode' : ''}`;
	const say = text => problems.push(`${where}: ${text}`);
	const tab = await browser.newPage({ viewport: { width, height: 834 } });
	try {
		// Only Google Fonts is loaded from outside. Portraits, the status and webmentions get a stand-in, and the rest is blocked.
		await tab.route(url => !url.href.startsWith(home), route => {
			const url = route.request().url();
			if (url.includes('webmention.io')) return route.fulfill({ json: { type: 'feed', children: [] }, headers: { 'access-control-allow-origin': '*' } });
			if (/gravatar\.com|avatar\.jpg/.test(url)) return route.fulfill({ path: path.resolve(__dirname, '../../static/avatar.jpg') });
			if (url.includes('status.lol')) return route.fulfill({ contentType: 'text/javascript', body: STATUS });
			return /fonts\.(googleapis|gstatic)\.com/.test(url) ? route.continue() : route.abort();
		});
		if (dark) await tab.addInitScript(() => { localStorage.theme = 'dark'; });
		tab.on('response', r => { if (r.status() >= 400 && r.url().startsWith(home)) say(`missing file ${r.url().replace(home, '')}`); });
		tab.on('pageerror', e => { if (!KNOWN.some(k => e.message.includes(k))) say(`script error: ${e.message}`); });
		const answer = await tab.goto(home + address, { waitUntil: 'domcontentloaded' });
		if (!answer.ok()) return;
		await tab.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
		await tab.waitForLoadState('load', { timeout: 15000 }).catch(() => say('took more than 15 seconds to load'));
		await tab.waitForTimeout(500);
		const found = await tab.evaluate(() => {
			const rows = {};
			document.querySelectorAll('.feed:not(.lately) > *').forEach(e => {
				const top = Math.round(e.getBoundingClientRect().top);
				rows[top] = (rows[top] || 0) + 1;
			});
			return {
				cards: document.querySelectorAll('.feed .fc').length,
				columns: Math.max(0, ...Object.values(rows)),
				across: document.documentElement.scrollWidth,
				cut: [...document.querySelectorAll('.feed .fc')].filter(e => e.scrollHeight > e.clientHeight + 3 || e.scrollWidth > e.clientWidth + 3).map(e => e.textContent.trim().replace(/\s+/g, ' ').slice(0, 40)),
				broken: [...document.querySelectorAll('#main img')].filter(i => !i.naturalWidth && i.getAttribute('src')).map(i => i.getAttribute('src')),
				status: [...document.querySelectorAll('.statuslol_content p')].map(e => e.textContent).join(' '),
				shimmer: document.querySelectorAll('.feed .is-loading').length,
			};
		});
		if (page !== 'one post' && !found.cards) say('no post cards');
		if (found.columns > most) say(`${found.columns} cards side by side, should be ${most} at most`);
		if (found.across > width) say(`scrolls sideways (${found.across}px wide on a ${width}px screen)`);
		if (found.cut.length) say(`cards with cut-off content: ${found.cut.join(' / ')}`);
		if (found.broken.length) say(`photos not showing: ${[...new Set(found.broken)].join(', ')}`);
		if (found.status.endsWith('*')) say('the status still ends with an asterisk');
		if (found.shimmer) say(`${found.shimmer} photos still shimmering after loading`);
		await tab.screenshot({ path: `${results}/shots/${page.replace(/ /g, '-')}-${size}${dark ? '-dark' : ''}.jpg`, type: 'jpeg', quality: 70, fullPage: true });
	} catch (error) {
		say(`could not be checked: ${error.message.split('\n')[0]}`);
	} finally {
		await tab.close();
	}
}

(async () => {
	fs.mkdirSync(results + '/shots', { recursive: true });
	await new Promise(ready => server.listen(0, '127.0.0.1', ready));
	const home = `http://127.0.0.1:${server.address().port}`;
	const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : { channel: 'chrome' });
	const jobs = PAGES.flatMap(page => SIZES.map(size => [page, size, false]));
	jobs.push([PAGES[0], SIZES[2], true], [PAGES[3], SIZES[2], true]);
	const total = jobs.length;
	await Promise.all([1, 2, 3, 4].map(async () => { while (jobs.length) await check(browser, home, ...jobs.shift()); }));
	await browser.close();
	server.close();
	const list = [...new Set(problems)];
	fs.writeFileSync(results + '/pages.json', JSON.stringify({ checked: `${total} page views at phone, iPad and desktop sizes`, problems: list }));
	console.log(`${total} page views, ${list.length} problems`, list);
})().catch(error => { console.error(error); process.exit(1); });
