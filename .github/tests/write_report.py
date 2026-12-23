"""Turns the results into report.md. Stops with an error if a check found a problem or did not finish.

Usage: write_report.py <results folder>
"""
import json, os, sys

folder = sys.argv[1]
CHECKS = [('build', 'Site builds'), ('pages', 'Pages in a browser'), ('mixes', 'Random mixes of posts')]
SHOTS = [('Home', 'home'), ('Projects', 'projects'), ('Replies', 'replies')]


def read(name):
    try:
        return json.load(open(f'{folder}/{name}.json'))
    except (OSError, ValueError):
        return None


def details(title, items):
    more = [f'- …and {len(items) - 20} more'] if len(items) > 20 else []
    lines = [f'- {i[:400]}'.replace('\n', ' ').replace('<', '&lt;') for i in items[:20]]
    return ['', f'<details><summary>{title}</summary>', '', *lines, *more, '', '</details>']


rows, extra, bad = [], [], 0
for name, label in CHECKS:
    result = read(name)
    if result is None:
        bad += 1
        rows.append(f'| {label} | ❌ The check did not finish |')
    elif result['problems']:
        bad += 1
        rows.append(f'| {label} | ❌ {len(result["problems"])} found |')
        extra += details(f'Problems: {label.lower()}', result['problems'])
    else:
        rows.append(f'| {label} | ✅ {result["checked"]} |')
live = read('live')
if live:
    mark = f'⚠️ {len(live["problems"])} missing, from {live["checked"]}' if live['problems'] else f'ℹ️ Checked {live["checked"]}'
    rows.append(f'| Live site, for information | {mark} |')
    if live['problems']:
        extra += details('Photos missing on the live site', live['problems'])

report = [f'### {"❌ Theme tests found problems" if bad else "✅ Theme tests passed"}', '', '| Check | Result |', '| --- | --- |', *rows, *extra]
if os.path.isdir(folder + '/shots'):
    report += ['', '<details><summary>Screenshots, using made-up posts</summary>', '']
    for label, page in SHOTS:
        pictures = [f'<img src="SCREENSHOTS/{page}-{size}.jpg" alt="{label} on {size}" width="{width}">'
                    for size, width in (('desktop', 420), ('ipad', 280), ('phone', 130)) if os.path.exists(f'{folder}/shots/{page}-{size}.jpg')]
        report += [f'**{label}**', '', ' '.join(pictures), '']
    if os.path.exists(folder + '/shots/home-desktop-dark.jpg'):
        report += ['**Dark mode**', '', '<img src="SCREENSHOTS/home-desktop-dark.jpg" alt="Home in dark mode" width="420">', '']
    report += ['</details>']
report += ['', 'These tests can’t run Micro.blog, so check your real posts, status box and crossposts on the staging blog.', '']
open(folder + '/report.md', 'w').write('\n'.join(report))
print('\n'.join(report))
sys.exit(1 if bad else 0)
