# Working on this site

## Deploys cost money: batch changes, deploy once
Every production deploy on Netlify costs 15 credits. The team plan (shared by mizubikes.com, mizumakes.com and plugsolarlab.com) has 5,000 credits a month and ran out in December 2026. Any push to `main` that changes site files is a production deploy.

When making changes (Jared's standing instruction, Dec 2026):
- Do all the work for a session on a working branch, e.g. `batch/YYYY-MM-DD`. Push that branch as often as you like: branch pushes don't create production deploys.
- When every change is done and checked, put it on `main` in a single push (one squash-merge or fast-forward), so the site deploys once.
- Don't push to `main` mid-session unless Jared asks for something to go live right away.
- Commits that only touch non-site files (`.github/`, `scripts/`, `scripts/topics.txt`, `README.md`, `CLAUDE.md`) don't trigger a build: the `ignore` rule in `netlify.toml` skips them.
- The price/deal bot commits once a day, in one combined commit. Keep it that way.
- Auto-drafter pull requests: each merge into `main` is a deploy. Merge waiting drafts together when possible, and add Jared's own notes before merging.
