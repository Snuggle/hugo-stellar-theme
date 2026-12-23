"""Saves the screenshots on the test-screenshots branch, and puts the report in a comment on the pull request.

GitHub has no other way to show pictures in a comment from a workflow. The branch only ever has one commit,
with the newest screenshots for recent pull requests, so it stays small.

Usage: publish_report.py <results folder>
Needs REPO, SHA and GH_TOKEN, and PR if there is a pull request to comment on.
"""
import json, os, re, shutil, subprocess, sys, tempfile

results = os.path.abspath(sys.argv[1])
REPO, SHA, PR = os.environ['REPO'], os.environ['SHA'], os.environ.get('PR', '')
BRANCH, KEEP, MARK = 'test-screenshots', 20, '<!-- theme-tests -->'
REMOTE = os.environ.get('REMOTE', f'https://github.com/{REPO}.git')


def run(*command, **options):
    return subprocess.run(command, check=True, capture_output=True, text=True, **options).stdout.strip()


def save_screenshots():
    name = f'pr-{PR}' if PR else 'master'
    with tempfile.TemporaryDirectory() as folder:
        git = lambda *a: run('git', '-C', folder, *a)
        run('git', 'init', '-q', folder)
        found = run('git', 'ls-remote', REMOTE, f'refs/heads/{BRANCH}').split()
        old = found[0] if found else ''
        if old:
            git('fetch', '-q', '--depth=1', REMOTE, BRANCH)
            git('checkout', '-q', 'FETCH_HEAD')
        for other in os.listdir(folder):
            number = re.fullmatch(r'pr-(\d+)', other)
            if other == name or (number and PR and int(number[1]) <= int(PR) - KEEP):
                shutil.rmtree(f'{folder}/{other}')
        # The commit is part of the address, so GitHub never shows an older saved copy
        shutil.copytree(results + '/shots', f'{folder}/{name}/{SHA[:9]}')
        git('checkout', '-q', '--orphan', 'new')
        git('add', '-A')
        git('-c', 'user.name=github-actions[bot]', '-c', 'user.email=41898282+github-actions[bot]@users.noreply.github.com',
            'commit', '-q', '-m', 'Screenshots from the theme tests')
        git('push', '-q', f'--force-with-lease=refs/heads/{BRANCH}:{old}', REMOTE, f'HEAD:refs/heads/{BRANCH}')
    return f'https://raw.githubusercontent.com/{REPO}/{BRANCH}/{name}/{SHA[:9]}'


def comment(text):
    comments = json.loads(run('gh', 'api', f'repos/{REPO}/issues/{PR}/comments?per_page=100'))
    mine = [c['id'] for c in comments if c['body'].startswith(MARK) and c['user']['login'] == 'github-actions[bot]']
    address = f'repos/{REPO}/issues/comments/{mine[0]}' if mine else f'repos/{REPO}/issues/{PR}/comments'
    run('gh', 'api', '-X', 'PATCH' if mine else 'POST', address, '--input', '-', input=json.dumps({'body': f'{MARK}\n{text}'}))


report = open(results + '/report.md').read()
if os.path.isdir(results + '/shots'):
    for attempt in (1, 2, 3):  # another run may save its screenshots at the same moment
        try:
            report = report.replace('SCREENSHOTS/', save_screenshots() + '/')
            break
        except subprocess.CalledProcessError as error:
            print(f'Could not save the screenshots, try {attempt}: {error.stderr}')
    else:
        report = re.sub(r'<details><summary>Screenshots.*?</details>', 'The screenshots could not be saved this time.', report, flags=re.S)
open(results + '/report.md', 'w').write(report)
if PR:
    comment(report)
