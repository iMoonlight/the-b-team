# Using the Template

This repository is a GitHub template. Its `.gitignore` excludes local Copilot agent configuration from ordinary staging, so the template's initial commit must explicitly include those files.

## Creating or updating the template

When preparing the template's first commit, stage the repository and then force-add the agent files:

```shell
git add .
git add -f -- .github/agents .github/copilot-instructions.md
```

## Creating a project from the template

In the generated project's root, remove the copied agent configuration from Git's index before committing:

```shell
git rm -r --cached -- .github/agents .github/copilot-instructions.md
```

Commit those removals. The files remain in the local VS Code workspace, while `.gitignore` prevents them from being re-added. Keep those ignore rules in the generated project and replace the template README with project-specific documentation.

The agent files still exist in the generated project's initial commit and history. This does not hide secrets or remove files already pushed, so never put sensitive information in those files.

## Local working notes

`.agent-notes/` is Git-ignored working context. It is not automatically copied to another worktree or machine. Verify its contents against the current conversation and repository, and do not store secrets or sensitive information there.
