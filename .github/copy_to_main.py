"""Copies what has been merged on staging to the main repo, as a pull request with the test results.

Merging that pull request is left to a person. If one is already open, the new change joins it.
Needs MAIN_TOKEN (can write to the main repo), GH_TOKEN (can read staging), MAIN_REPO, STAGING_REPO and RUN_URL.
Usage: copy_to_main.py <report.md>     Add --dry-run to only print what it would do.
"""
import json, os, re, subprocess, sys

MAIN, STAGING = os.environ['MAIN_REPO'], os.environ['STAGING_REPO']
BRANCH, BASE = 'from-staging', 'master'
DRY = '--dry-run' in sys.argv


def run(*command, main=False, **options):
    env = dict(os.environ, GH_TOKEN=os.environ['MAIN_TOKEN']) if main else None
    result = subprocess.run(command, capture_output=True, text=True, env=env, **options)
    if result.returncode:
        sys.exit(f'{" ".join(command[:4])} failed: {result.stderr or result.stdout}')
    return result.stdout.strip()


def api(*args, main=False, data=None):
    extra = {'input': json.dumps(data)} if data else {}
    return json.loads(run('gh', 'api', *args, *(['--input', '-'] if data else []), main=main, **extra))


def full_links(text):
    """#12 would point at the main repo's number 12, so it becomes owner/repo#12."""
    return re.sub(r'(?<![\w/&#\[])#(\d{1,5})\b', rf'{STAGING}#\1', text)


def new_changes():
    """The pull requests merged on staging that the main repo doesn't have yet, oldest first."""
    pulls, others = {}, []
    for line in run('git', 'log', '--first-parent', '--reverse', '--format=%H %s', 'FETCH_HEAD..HEAD').splitlines():
        sha, subject = line.split(' ', 1)
        merged = [p for p in api(f'repos/{STAGING}/commits/{sha}/pulls') if p['merged_at'] and p['base']['ref'] == BASE]
        if merged:
            pulls[merged[0]['number']] = merged[0]
        else:
            others.append(subject)
    return list(pulls.values()), others


def describe(pulls, others, report):
    if len(pulls) == 1 and not others:
        title, parts = pulls[0]['title'], [full_links(pulls[0]['body'] or '')]
    else:
        names = [p['title'] for p in pulls] or others
        title = names[0] if len(names) == 1 else f'{len(names)} changes from staging: {names[-1]} and more'
        parts = [f'## {p["title"]}\n\n{full_links(p["body"] or "")}' for p in pulls]
        if others:
            parts.append('## Other commits\n\n' + '\n'.join(f'- {full_links(o)}' for o in others))
    links = ', '.join(f'{STAGING}#{p["number"]}' for p in pulls) or f'{STAGING} `{BASE}`'
    parts.append(f'---\n\nCopied from {links}. [See the test run]({os.environ["RUN_URL"]}).\n\n{report}')
    return title[:250], '\n\n'.join(parts)[:65000]


def main():
    path = sys.argv[1]
    report = open(path).read() if os.path.exists(path) else '### ❌ The tests did not finish'
    run('git', 'fetch', '-q', f'https://github.com/{MAIN}.git', BASE)
    if not run('git', 'diff', '--name-only', 'FETCH_HEAD', 'HEAD'):
        return print('The main repo already has everything on staging.')
    if not run('git', 'rev-list', 'FETCH_HEAD..HEAD'):
        return print('The main repo is ahead of staging, so there is nothing to copy.')
    title, body = describe(*new_changes(), report)
    if DRY:
        return print(f'TITLE: {title}\n\n{body}')
    if not os.environ.get('MAIN_TOKEN'):
        return print('::warning::Nothing was copied, because the MAIN_REPO_TOKEN secret is not set up yet. See .github/tests/README.md')
    # Git asks gh for the token, so it is never part of a command or an address
    run('git', '-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential',
        'push', f'https://github.com/{MAIN}.git', f'HEAD:refs/heads/{BRANCH}', main=True)
    already = api(f'repos/{MAIN}/pulls?state=open&base={BASE}&head={MAIN.split("/")[0]}:{BRANCH}', main=True)
    if already:
        pull = api('-X', 'PATCH', f'repos/{MAIN}/pulls/{already[0]["number"]}', main=True, data={'title': title, 'body': body})
    else:
        pull = api(f'repos/{MAIN}/pulls', main=True, data={'title': title, 'body': body, 'head': BRANCH, 'base': BASE})
    print(f'::notice::{"Updated" if already else "Opened"} {pull["html_url"]}')


main()
