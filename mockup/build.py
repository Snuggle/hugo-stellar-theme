"""Writes index.html and post.html from shared pieces: python3 build.py"""
def page(title,desc,body):
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600&family=Quicksand:wght@500;600;700&display=swap">
<link rel="stylesheet" href="style.css"></head><body>
{body}
<script src="site.js"></script></body></html>
'''
NAV='''<nav class="in"><a class="logo" href="index.html"><img src="img/sprinkles.svg" alt="">snugg.ie</a>
<a class="lnk" href="index.html#lately">Posts</a><a class="lnk" href="index.html#projects">Projects</a><a class="lnk" href="index.html#photos">Photos</a><a class="lnk" href="index.html#cats">Cats</a><button id="theme">Lights</button></nav>'''
DRIP='<div class="clip"><svg class="drip" aria-hidden="true"></svg></div>'
FOOT='''<footer class="ice"><div class="topdrip"><svg class="drip" aria-hidden="true"></svg></div><div class="in"><div class="foot">
<div><h2>You've reached the bottom!</h2><p style="margin-top:14px">Here's where you can find me around on the internet:</p>
<ul><li><a rel="me" href="https://snuggle.link/mastodon">Mastodon<small>@snuggle@tech.lgbt</small></a></li><li><a rel="me" href="https://snuggle.link/bluesky">Bluesky<small>@snugg.ie</small></a></li>
<li><a rel="me" href="https://snuggle.link/threads">Threads<small>@snugg.ie</small></a></li><li><a rel="me" href="https://snuggle.link/github">GitHub<small>@snuggle</small></a></li></ul></div>
<div><h3>Subscribe to my newsletter!</h3><form><input id="email" type="email" aria-label="Your email address" placeholder="Your email address"><button class="btn">Subscribe</button></form></div></div>
<div class="end"><a href="https://snugg.ie/feed.xml">RSS</a><a href="https://snugg.ie/feed.json">JSON</a><a href="https://snugg.ie/archive/">Archive</a><a href="https://snugg.ie/replies/">Replies</a><span>Design mockup. Posts are real, from snugg.ie.</span></div></div></footer>'''
U='https://snugg.ie/uploads/2026/'
notes=[('Feb 20, 2026','Starting off the new year with some beginner’s Chinese calligraphy! This is: 福 (fú) meaning: good fortune'),
('Feb 2, 2026','Been playing around with setting up a Talos Linux-based kubernetes cluster recently, although I’ve found distributed storage very difficult to …'),
('Jan 8, 2026','Can’t believe it has been a whole week into the new year 2026 already. I need to catch up!'),
('Jan 1, 2026','New year, new ducks!')]
roll=[('22454-m.jpg','A brown cat is resting comfortably on a fluffy, white textured bed.','Dec 18, 2026','#ff9db4'),
('pxl-20261119-124243926.mp-m.jpg','A bowl of green broccoli-stilton soup and a slice of bread on a wooden table.','Batch made a lot of broccoli-stilton soup!','#a8dc8c'),
('https-snugg.ie-uploads-2026-9e4c495847-m.jpg','A brown cat is sitting inside a black cardboard box.','May 28, 2026','#ffd34e'),
('dsc08592-m.jpg','A canal with boats is partially shaded by a bridge, surrounded by greenery.','Went on a hike along some canals!','#9cc9ff'),
('img-2432-m.jpg','A soft, gray elephant plush toy is in the foreground, with a wooden dresser behind.','Selfies from stuffed friends','#e6c2f0')]
rows=[('Feb 2, 2026','Talos Linux kubernetes cluster','Three nodes, and a search for distributed storage that likes spinning disks.'),
('Mar 3, 2025','It works! It works!','3-node cluster is up'),
('Feb 17, 2025','Amateur radio','Time to start studying for an amateur radio license!'),
('Jan 7, 2025','Let’s Join the IndieWeb Together','I have joined the IndieWeb and you should too.'),
('Jan 1, 2025','Learning How to Blog','I find the actual technical side of creating a blog so much more fun than the actual writing side. It’s weird!')]
log=[('Dec 20, 2024','Oh dear, our cat has taken a bite of the Christmas cake!','Major'),
('Feb 16, 2025','Monty keeps breaking into coffee bags overnight and eating the beans!','Major'),
('Feb 17, 2025','Monty’s new favourite game is fetch!','Minor'),
('Jun 20, 2025','Monty is hot','Minor'),('Jan 9, 2025','He oozed out, melted','Minor'),('Feb 2, 2026','Blep!','Minor')]
log.sort(key=lambda r:(r[0][-4:],'JanFebMarAprMayJunJulAugSepOctNovDec'.index(r[0][:3]),int(r[0][4:-6])),reverse=True)
j=''.join
home=f'''<header class="ice">{NAV}<div class="in hero"><div><h1>Hey there! Welcome to my blog.</h1>
<p>My name is Evie, but online I go by @snuggle. I work in tech as a site reliability engineer (SRE), always herding computers around with code!</p>
<div class="status"><img src="img/avatar.webp" alt="Evie waving"><div><b>Available</b>from status.lol</div></div>
<div class="btns"><a class="btn" href="#projects">View my projects!</a><a class="btn alt" href="#lately">Read the latest</a></div></div>
<svg id="cake" class="cake" viewBox="0 -70 640 740" role="img" aria-label="A three-tier cake made of servers, iced and covered in sprinkles. A brown tabby cat in a Santa hat sits on top with icing on its chin, and there is a bite missing from the middle tier."></svg></div>{DRIP}</header>
<main><section class="in sec first" id="lately"><div class="head"><h2>Lately</h2><a href="https://snugg.ie/archive/">All posts</a></div>
<div class="lately"><article class="lead"><div class="pic"><img src="img/gruffalo.webp" alt="Amazon checkout for a £9.97 Gruffalo soft toy, with the Place Order buttons covered by a browser extension that says No money for this yet."></div>
<p>Today’s tech project: a browser extension that checks my budget and hides the ‘Buy Now’ button if I cannot afford it. The Gruffalo will have to wait!</p><time>Dec 22, 2026</time></article>
<ul class="notes">{j(f'<li><p>{t}</p><time>{d}</time></li>' for d,t in notes)}</ul></div>
<div class="roll" id="photos">{j(f'<figure><div class="ph" style="background:{c}"><span>{a}</span><img src="{U}{f}" alt="{a}"></div><figcaption>{t}</figcaption></figure>' for f,a,t,c in roll)}</div></section>
<section class="wine" id="projects"><div class="in sec"><div class="head"><h2>Things I’ve built</h2><a href="https://snugg.ie/projects/">All projects</a></div>
<div class="build"><figure class="big"><img src="img/server-cabinet-filled.webp" alt="The finished wooden cabinet with servers, a patch panel and a UPS inside"><figcaption>Filled with servers</figcaption></figure>
<figure class="paper"><img src="img/sketch-2.webp" alt="Pencil sketch of the cabinet with measurements"><figcaption>The sketch</figcaption></figure><figure><img src="img/frame-completed.webp" alt="Bare wooden frame on the grass"><figcaption>The frame</figcaption></figure>
<figure><img src="img/planked.webp" alt="Frame with planks on the sides"><figcaption>Planks on</figcaption></figure><figure><img src="img/added-door.webp" alt="Cabinet with its door fitted"><figcaption>And a door</figcaption></figure></div>
<div class="feat"><div><h3>The server cabinet</h3><p>It started as a wooden box built in the garden. A few house moves later, everything lives in a 24U metal enclosure.</p></div><a class="btn" href="post.html">Read the update</a></div>
<ul class="rows">{j(f'<li><time>{d}</time><h3>{t}</h3><p>{p}</p></li>' for d,t,p in rows)}</ul></div></section>
<section class="in sec cats" id="cats"><div><h2>Cat incident log</h2><p style="margin-top:16px">Every outage has a root cause. Here it is usually Monty.</p><svg id="mug" viewBox="160 -60 330 400" aria-hidden="true"></svg></div>
<ul class="log">{j(f'<li><time>{d}</time><b>{t}</b><span class="sev {"x" if s=="Major" else ""}">{s}</span></li>' for d,t,s in log)}</ul></section></main>{FOOT}'''
open('index.html','w').write(page('Snugg.ie redesign','Mockup of a redesigned personal blog homepage. Pink icing drips from the header, beside a cake made of servers with a tabby cat on top. Sections for recent posts, photos, projects and a cat incident log.',home))
led='<i class="led"></i>'
rack=f'''<div>Unifi Dream Machine Pro{led}</div><div>Cisco Meraki MS225-48FP{led}</div><div class="silver">Silver patch panel</div><div class="blank one"></div><div class="off">Cisco Meraki MX100 (unused){led}</div><div class="off">Homebrew Opnsense router (unused){led}</div><div class="blank">10 blanking plates</div>
<div class="srv"><span>cuddle server<small>4c/4t Intel Xeon E3-1225v2, 14 GiB DDR3</small></span>{led}</div><div class="srv"><span>hug server<small>16c/32t 2x Intel E5-2630v3, 64 GiB DDR4</small></span>{led}</div><div class="ups"><span>Eaton 5PX 1500 UPS</span>{led}</div>'''
post=f'''<header class="ice">{NAV}<div class="in post"><a href="index.html#projects" style="color:inherit">Projects</a><h1>Server Cabinet Update: How is it Going?</h1>
<div class="by"><img src="img/avatar.webp" alt=""><span><b>Evie Snuggle</b><br>Dec 23, 2024</span></div></div>{DRIP}</header>
<main class="in sec first art"><article class="prose"><p class="open">It has been a long time since I’ve given an update on how the server cabinet is going. Well, snugg.ie has had a bit of an upgrade!</p>
<p>As you might’ve noticed, we’re in a totally new cabinet now! The older wooden cabinet outlived its lifespan after a few house moves. It was also never originally designed to be disassembled, which was its biggest hindrance.</p>
<figure><img src="img/server-cabinet-filled.webp" alt="The old wooden cabinet with servers inside"><figcaption>The old wooden cabinet</figcaption></figure>
<p>The setup has now moved into a whole new 24U enclosure (Lehmann) made of metal. It’s disassemble-able and has sound-dampening foam, which gets everywhere!</p>
<h2>We’ve expanded!</h2><ul><li>totally new network setup! New VLANs, FTTx XGS-PON full-fibre wired directly into router using a WAS-110 ONT/ONU ‘on a stick’ SFP+ module</li><li>a lot more smart-home gear running through a Home Assistant ZBT-1, including Everything presence sensors, smart light bulbs (Philips Hue &amp; Twinkly), and more!</li><li>using Docker containers for pretty much all of my services with docker-compose</li><li>switched from Plex to Jellyfin</li></ul>
<h2>How much power does it all draw?</h2><div class="power"><div><b>340 W</b><span>on average</span></div><div><b>8.38 kWh</b><span>total a day</span></div><div><b>£2</b><span>a day, about</span></div></div>
<p>It’s an expensive hobby to keep, so bear in mind if you’re looking to getting into self-hosting things yourself!</p></article>
<aside class="side"><h2 style="font-size:34px">What’s inside?</h2><div class="rack">{rack}</div></aside></main>{FOOT}'''
open('post.html','w').write(page('Snugg.ie redesign post','Mockup of an article page for a redesigned personal blog, with the story on the left and a drawn server rack on the right under a pink icing header.',post))
