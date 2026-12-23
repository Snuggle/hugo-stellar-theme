# Theme tests and copying to the main repo

1. Open a pull request on staging. `theme-tests.yml` builds a site from made-up posts, checks it, and comments with the results and screenshots.
2. Merge it. `copy-to-main.yml` tests the merged version and opens a pull request on `Snuggle/hugo-stellar-theme` with the same title and description, plus the results. If one is already open, the change joins it, and its title and description are written again.
3. Merge that one yourself when you're happy. Nothing reaches the main repo's `master` without you.

## Setting up the copying

It needs a token, because the two repos have different owners.

1. Signed in as the owner of the main repo, make a [fine-grained token](https://github.com/settings/personal-access-tokens/new).
2. Under repository access, pick only `hugo-stellar-theme`.
3. Give it read and write access to **Contents**, **Pull requests** and **Workflows**.
4. On the staging repo, open Settings → Secrets and variables → Actions, and save it as `MAIN_REPO_TOKEN`.

Until that's done, the tests still run and the copying is skipped with a warning. When the token runs out, make a new one and save it under the same name. To copy again by hand, open the Actions tab, pick "Copy to main repo" and press "Run workflow".

## Running the tests on your computer

```bash
cd .github/tests && npm install --prefix /tmp/browser playwright-core@1.63.0
python3 make_main_site.py /tmp/work /tmp/results
NODE_PATH=/tmp/browser/node_modules node check_pages.js /tmp/work /tmp/results
python3 check_mixes.py /tmp/work /tmp/results
python3 write_report.py /tmp/results
```

You need Hugo and Chrome. Use new `/tmp` folders each time.
