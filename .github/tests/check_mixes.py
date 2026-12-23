"""Builds 120 sites with random mixes of posts, and checks that no post goes missing and every row fills up.

Usage: check_mixes.py <work folder> <results folder>
"""
import glob, json, os, random, re, shutil, sys
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from make_site import POSTS, build, new_site, write_post

HOW_MANY = 120
FURTHEST = 10  # a post can move this many places out of date order on Projects, to fill a row
NO_END = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}


class Feed(HTMLParser):
    """Finds the width of each card or stack in the post feed (not the four-post area at the top)."""
    def __init__(self):
        super().__init__()
        self.depth, self.widths = 0, []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get('class') or '').split()
        if self.depth == 1:
            width = re.search(r'--w:\s*(\d+)', attrs.get('style') or '')
            self.widths.append(int(width[1]) if width else 0)
        if self.depth and tag not in NO_END:
            self.depth += 1
        elif not self.depth and 'feed' in classes and 'lately' not in classes:
            self.depth = 1

    def handle_endtag(self, tag):
        if self.depth and tag not in NO_END:
            self.depth -= 1


def rows_problem(html):
    feed = Feed()
    feed.feed(html)
    row = 0
    for width in feed.widths:
        row += width
        if width not in (4, 8, 12) or row > 12:
            return f'a row does not fit, widths {feed.widths}'
        row %= 12
    return f'a row is not full, widths {feed.widths}' if row else ''


def posts_in(html):
    return [int(n) for n in re.findall(r'<article class="h-entry fc.*?href="[^"]*/p(\d+)/"', html, re.S)]


def check(seed, work):
    folder = f'{work}/mix{seed}'
    try:
        return check_mix(seed, folder)
    finally:
        shutil.rmtree(folder, ignore_errors=True)  # 120 of these would fill the disk


def check_mix(seed, folder):
    rng = random.Random(seed)
    new_site(folder, share_images=False)
    kinds = [rng.choice(list(POSTS)) for _ in range(rng.randint(1, 30))]
    for number, kind in enumerate(kinds):
        write_post(folder + '/content/real', number, *POSTS[kind])
    try:
        build(folder)
    except Exception as error:
        return [f'Mix {seed}: the site did not build. {error}']
    problems = []
    projects = open(folder + '/out/projects/index.html').read()
    order = posts_in(projects)
    if sorted(order) != list(range(len(kinds))):
        problems.append(f'Projects shows posts {order} but should show all {len(kinds)}')
    elif max(abs(place - post) for place, post in enumerate(order)) > FURTHEST:
        problems.append(f'Projects has a post more than {FURTHEST} places out of order: {order}')
    pages = [folder + '/out/index.html'] + glob.glob(folder + '/out/page/*/index.html')
    pages = {p: open(p).read() for p in pages if not p.endswith('/page/1/index.html')}
    home = sorted(post for html in pages.values() for post in posts_in(html))
    if home != list(range(len(kinds))):
        problems.append(f'the home pages show posts {home} but should show all {len(kinds)}')
    for where, html in {'Projects': projects, **{os.path.relpath(p, folder + '/out'): h for p, h in pages.items()}}.items():
        problem = rows_problem(html)
        if problem:
            problems.append(f'{where}: {problem}')
    return [f'Mix {seed} ({", ".join(kinds)}): {p}' for p in problems]


if __name__ == '__main__':
    work, results = map(os.path.abspath, sys.argv[1:3])
    with ThreadPoolExecutor(4) as pool:
        problems = [p for found in pool.map(lambda seed: check(seed, work), range(HOW_MANY)) for p in found]
    os.makedirs(results, exist_ok=True)
    json.dump({'checked': f'{HOW_MANY} random mixes of posts', 'problems': problems}, open(results + '/mixes.json', 'w'))
    print(f'{HOW_MANY} mixes, {len(problems)} problems', *problems[:10], sep='\n')
