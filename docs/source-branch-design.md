# Design: publish `main` from a `source` branch

## Main idea

People edit the team only on the `source` branch. A workflow builds the agent files for GitHub Copilot, Claude Code, and Codex from one source, and publishes the result to `main`. Nobody edits `main`. `main` stays a clean, ready-to-use template: "Use this template" still gives a working team in one click.

## Why

- **One source of truth.** Today each agent exists in 3 formats: `.github/agents/`, `.claude/agents/`, and `.codex/agents/` with `.agents/skills/`. That is 15 files to keep in sync by hand. A change to a shared rule must be copied to every file, and the copies drift.
- **A clean template.** A generator on `main` would be copied into every project made from the template ([#9](https://github.com/iMoonlight/the-b-team/pull/9) was closed for this reason). GitHub copies only the default branch, unless the user selects **Include all branches**. So sources on `source` never reach template users.
- **No setup for contributors.** GitHub runs the generator. Contributors do not install Python or run a script.
- **No drift on `main`.** Each publish replaces the full content of `main`, so hand edits and deleted agents cannot remain there.

## Branches

| Branch | Contains | Who writes to it |
|---|---|---|
| `source` | Sources, the workflow, and the contributor docs | People, through PRs |
| `main` (default) | The published template: agent files, README, LICENSE, `.gitignore`, `.vscode/settings.json` | Only the workflow |

`source` is an orphan branch. Its history is separate from `main`, so nobody tries to merge one into the other.

## Layout of `source`

```
team/                   agent prompts and per-tool settings, one file per agent
team/shared/            rules that several agents share
team/build.py           the generator (Python standard library only)
template/               files copied to main as they are
.github/workflows/publish.yml
CONTRIBUTING.md
docs/source-branch-design.md   this design doc
```

`team/build.py` writes the full content of `main` into `out/`: it copies `template/` and adds the generated agent files. `out/` is in `.gitignore`.

## Workflow

| Trigger | What it does |
|---|---|
| PR to `source` | Builds `out/` and fails on any error. Writes the diff against `main` to the job summary, so reviewers see the generated result. It pushes nothing, so fork PRs work too. |
| Push to `source` | Builds `out/`, replaces the full content of `main` with it, and commits `Publish source@<sha>`. Pushes only if something changed. |
| `gh workflow run publish.yml --ref source` | Same as a push. Use it to publish again without a change. A run on any other ref only writes the job summary and does not publish. |

The workflow uses `GITHUB_TOKEN` with `permissions: contents: write`, and a `concurrency` group so that runs do not overlap. Pushes made with `GITHUB_TOKEN` do not start new runs, so the bot cannot loop.

## How people use it

**Template users:** no change. Use the template, and the agents work. Do not select **Include all branches**.

**Contributors:**

1. Open a PR against `source`, not `main`.
2. Edit `team/` for agent changes, or `template/` for the README and the other files on `main`.
3. Check the diff in the PR job summary.
4. After the merge, the workflow publishes to `main`.

Optional local preview: `python team/build.py` (Python 3.11 or later) writes `out/`.

## Documentation changes in this PR

The README moves to `template/README.md` on `source`. The workflow publishes it to `main`, so template users also get it.

| File | Change |
|---|---|
| `template/README.md`, **Changing the agents** | Replace the current text. It is for template users only: edit the agent files for your tool directly in your project. Your project has no `source` branch and no generator. |
| `template/README.md`, **Contributing** (new, last section) | 2–3 sentences: `main` is generated from the `source` branch. To change The B Team, open a PR against `source`, not `main`, because the next publish overwrites `main`. Link to `CONTRIBUTING.md` on `source`. This is the only pointer to `source` that visitors see. GitHub shows a `CONTRIBUTING.md` only from the default branch. |
| `template/README.md`, **Using this repository as a template** | Add: GitHub copies only `main`, the default branch. Do not select **Include all branches**, because it also copies `source` and its workflow. |
| `CONTRIBUTING.md` on `source` (new) | The contributor steps from "How people use it". Also: what is in `team/` and `template/`, the optional local preview, the command for a publish with no change (`gh workflow run publish.yml --ref source`), and the rule that `main` is not edited directly. |
| Notice line in each generated file | Change it to: `Generated from team/<agent>.md on the source branch. Edit that file, not this one.` |
| This design doc | Keep it on `source` as `docs/source-branch-design.md`. It does not go to `main`. |

The other README sections do not change: the agents, getting started, the modes, how it works, the handoffs, and improving the workflow.

## Test evidence

A private sandbox repository under a user account had the same default token setting (`read`). The tests showed:

- A push to `source` runs the workflow from `source`, although `main` has no workflow file.
- `permissions: contents: write` lets `GITHUB_TOKEN` push to `main`. The commit author is `github-actions[bot]`.
- Repeat publishes update `main`. A file deleted from `template/` disappears from `main`.
- The bot's pushes to `main` start no runs.
- `gh workflow run publish.yml --ref source` works when the workflow is not on `main`. A run with no changes makes no commit.

## Migration

1. Create `source` as an orphan branch with one initial commit.
2. Open a PR against `source` with `team/`, `template/` (the current `main` files), the workflow, and `CONTRIBUTING.md`.
3. Before the merge, check the job summary: `main` gets one notice line in each generated file and the 3 README changes in "Documentation changes in this PR". Nothing else on `main` changes.
4. Merge. The first run publishes `main`.

## Limits and open points

- **A hand edit on `main` is overwritten at the next publish, without a warning.** The notice line in each generated file and the README line point to `source`. Locking `main` so that only the workflow can push needs a deploy key and admin setup. That is a separate issue.
- **The first real run confirms the token setting of this repository.** For a repository owned by a user account, nothing should block `contents: write`.
- **The `Run workflow` button.** The web UI may not show it, because the workflow is not on `main`. The CLI and the API work.
- **A user who selects Include all branches** also gets `source` and the workflow. The workflow runs in their repository only when they push to `source`.
