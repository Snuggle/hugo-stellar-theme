"""Looks for photos on snugg.ie that don't load. This checks the live site, not the change being tested,
so problems here are reported but never fail the tests.

Usage: check_live_photos.py <results folder>
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

SITE = 'https://snugg.ie/'
PAGES = 25


def curl(*options):
    return subprocess.run(['curl', '-sL', '--max-time', '20', *options], capture_output=True, text=True).stdout


def status(address):
    code = curl('-o', os.devnull, '-I', '-w', '%{http_code}', address)
    return address, code


results = os.path.abspath(sys.argv[1])
os.makedirs(results, exist_ok=True)
pages = [SITE, SITE + 'projects/'] + [f'{SITE}page/{n}/' for n in range(2, PAGES + 1)]
with ThreadPoolExecutor(8) as pool:
    found = {}
    for page, html in zip(pages, pool.map(curl, pages)):
        for tag in re.findall(r'<img[^>]*>', ' '.join(re.findall(r'<article.*?</article>', html, re.S))):
            for address in re.findall(r'(?:src="|srcset="|, )(https://(?:snugg\.ie/uploads|cdn\.uploads\.micro\.blog)/[^" ]+)', tag):
                found.setdefault(address, page)
    codes = list(pool.map(status, found))
# 000 means no answer, such as a redirect to an address that no longer exists
missing = [f'{address} on {found[address]}{" (no answer)" if code == "000" else ""}' for address, code in codes if code in ('404', '410', '000')]
unsure = sum(code not in ('200', '404', '410', '000') for _, code in codes)
checked = f'{len(codes) - unsure} photo files on snugg.ie as it is now' + (f' ({unsure} more could not be checked)' if unsure else '')
if not codes:
    checked = 'photos on snugg.ie (the site could not be read this time)'
json.dump({'checked': checked, 'problems': missing}, open(results + '/live.json', 'w'))
print(checked, *missing, sep='\n')
