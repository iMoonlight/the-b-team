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

## Repository admin setup

The **Publish main** workflow authenticates its push with a repository deploy key. The `main` branch ruleset gives that key the only bypass; `GITHUB_TOKEN` cannot bypass the ruleset in this personal repository.

To set it up or rotate the key:

1. Generate a dedicated SSH key pair for this repository. Leave the passphrase empty so GitHub Actions can use it unattended.
2. Add the public key under **Settings → Deploy keys** and enable **Allow write access**.
3. Add the private key under **Settings → Secrets and variables → Actions** as `PUBLISH_DEPLOY_KEY`. Never commit or share the private key.
4. Ensure `.github/workflows/publish.yml` checks out with that secret and publishes over SSH only on a push or manual run on `source`. Pull request runs must not receive the deploy key. Keep the workflow's `GITHUB_TOKEN` permission read-only.
5. Create an active ruleset targeting `main` with **Restrict updates** enabled. Add the deploy key as the only bypass actor, with bypass mode set to **Always**.
6. Verify a normal user push to `main` is rejected, then publish a source change that produces a real update to `main`. A no-change run does not verify the deploy-key bypass.

Do not substitute the GitHub Actions app or a general user/admin role as a bypass. If the deploy key is not available as a bypass actor, do not enable the ruleset until the configuration is resolved. The key is long-lived and grants repository write access; revoke the old deploy key and replace the secret when rotating it.
