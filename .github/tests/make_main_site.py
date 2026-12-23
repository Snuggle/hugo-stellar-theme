"""Builds the test site used for the browser checks and the screenshots.

Usage: make_main_site.py <work folder> <results folder>
"""
import json, os, sys
from make_site import POSTS, WORDS, add_photos, build, new_site, write_post

work, results = map(os.path.abspath, sys.argv[1:3])
os.makedirs(results, exist_ok=True)
site = work + '/site'
new_site(site)
order = ['photo', 'bare', 'jpeg', 'titled', 'short', 'text', 'video', 'album', 'png', 'titled_photo', 'short', 'huge',
         'wide', 'text', 'bare', 'empty', 'jpeg', 'titled', 'album', 'video', 'photo', 'short', 'text', 'bare', 'photo', 'png']
crosspost = {'mastodon': {'id': '1'}, 'bluesky': {'url': 'at://a/b/c'}, 'threads': {'url': 'https://www.threads.net/@example/post/1'}}
for number, kind in enumerate(order):
    title, body = POSTS[kind]
    if number == 7:  # opened by itself, where addresses without a slash at the start don't work
        body = body.replace('"uploads/', '"/uploads/')
    write_post(site + '/content/real', number, title, body, **(crosspost if number % 2 == 0 else {}))
for number, length in enumerate([1, 6, 1, 2, 12, 1, 1, 3]):
    write_post(site + '/content/replies', number, '', f'<p>{WORDS * length}</p>', type='reply', categories=[],
               reply_to_url='https://example.com/', reply_to_hostname='micro.blog', reply_to_username='example')
problems = []
try:
    log = build(site)
    problems = [line.strip() for line in log.splitlines() if line.strip().startswith(('WARN', 'ERROR'))]
    add_photos(site)
except Exception as error:
    problems = [f'Hugo could not build the site: {error}']
json.dump({'checked': 'the site builds without warnings', 'problems': problems}, open(results + '/build.json', 'w'))
print('Build problems:', problems)
