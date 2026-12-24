# Semi-automated maintenance

The [weekly maintenance workflow](../.github/workflows/weekly-maintenance.yml)
runs every Monday at 01:17 UTC (09:17 UTC+8), can be started manually from
the Actions tab, and runs when the maintenance implementation changes on main.

It refreshes existing star badges in the curated README and compiles
`maintenance/review.md` with archived, renamed, inactive, potentially broken
and externally unreachable links, plus a bounded search for new projects.
It never adds, removes or rewrites project descriptions automatically.
External checks exclude hosts outside the explicit allowlist and do not use
GitHub credentials; restricted or failed checks require manual verification.

The workflow creates a review PR only when files change. If a maintenance PR
is already open, it leaves it untouched rather than generating duplicates
or overwriting any maintainer edits. It never auto-merges. Review the metadata,
verify candidate projects against the [inclusion criteria](../README.md#contributing),
then edit the curated README as appropriate and manually merge or close the PR.
To suppress a candidate on subsequent searches, add its `owner/repository`
(case-insensitive) to `maintenance/ignore.txt`; blank lines and comments are allowed.

## Repository setup

- Enable Actions.
- In **Settings → Actions → General → Workflow permissions**, enable
  **Allow GitHub Actions to create and approve pull requests**.
  The workflow uses only the built-in token, and only its maintenance job has
  `contents: write` and `pull-requests: write`. It does not use the approval
  capability, a personal access token, or auto-merge.

GitHub may disable scheduled workflows in public repositories after 60 days
without repository activity. Re-enable the workflow from the Actions tab if needed.

## Local checks

```sh
python3 -m unittest discover -s scripts -v
# Requires a GitHub token with public repository metadata access.
GH_TOKEN=... python3 scripts/maintain_office.py
git diff -- README.md maintenance/review.md
```

Review the generated report before committing; no network response is executed.
