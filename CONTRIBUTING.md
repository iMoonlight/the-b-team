# Contributing to The B Team

All work happens on this `source` branch. The **Publish main** workflow builds the `main` branch from it. Do not edit `main` directly: the next publish overwrites it.

## What is on this branch

| Path | Content |
|---|---|
| `team/<agent>.md` | The prompt of each agent and its settings for each tool |
| `team/shared/*.md` | Rules that several agents share. An agent includes one with `<!-- include: name -->`. |
| `team/build.py` | The generator. It uses only the Python standard library. |
| `template/` | Files copied to `main` as they are: README, LICENSE, `.gitignore`, `.vscode/settings.json` |
| `.github/workflows/publish.yml` | The workflow that checks PRs and publishes `main` |
| `docs/source-branch-design.md` | Why `main` is published from this branch |

## Change an agent or the README

1. Create a branch from `source`.
2. Edit `team/` for agent changes, or `template/` for the README and the other files on `main`.
3. Open a pull request against `source`, not `main`.
4. Open the **Publish main** check of the PR and read the job summary. It shows the diff that the PR makes to `main`.
5. After the merge, the workflow publishes `main`. The commit message names the `source` commit.

You do not need to install anything. To preview the result locally, run `python team/build.py` (Python 3.11 or later). It writes the content of `main` into `out/`, which Git ignores.

## Publish again without a change

Run this from a clone of the repository:

```shell
gh workflow run publish.yml --ref source
```

If `main` already matches `source`, the workflow makes no commit.
