# The B Team

*When you don't have the money, but the work still needs to get done.*

This repository includes three workspace custom agents for the **Copilot** harness in VS Code:

- **Slicer** is the team lead. Discuss your vision, requirements, and architecture with it. Once you agree on a direction, it can delegate independent vertical slices to executors and integrate their results.
- **Executor** implements one bounded slice. Slicer can invoke it multiple times for parallel work; separate agent definitions are not needed for each worker.
- **Validator** independently checks completed work against its acceptance criteria and reports QA findings to Slicer.

All agents use simple, concise language. Slicer is your point of contact: it helps blocked agents and brings unresolved blockers to you. It reviews each executor's changes and coordinates fixes for review and QA findings.

Shared agent rules live in `.github/copilot-instructions.md`; each agent definition contains its role-specific responsibilities.

For substantial work, Slicer agrees on a concise, current spec with you before delegating. When practical, it starts with a thin end-to-end slice to get early feedback. Executors test behavior, preferably writing a failing test first, and report failures; Slicer checks the integrated changes for unnecessary complexity and delegates independent QA to Validator. When practical, QA tests UI journeys in a browser. Slicer reports results and risks for your final decision to ship.

Open the repository in VS Code, select the Copilot session target, and choose **Slicer** in the agent dropdown. For example:

> Let's discuss the product vision and architecture, then break the agreed work into vertical slices and delegate independent slices to Executor subagents.

Use **Chat: Open Customizations** to inspect the agents. Check the conversation's tool activity to confirm that subagents actually ran; availability and parallel execution depend on your Copilot environment. If delegation is unavailable, Slicer will report that rather than pretending it happened.

### Using this repository as a template

The template must track its agent files so GitHub can copy them. When creating the template's first commit, force-add the ignored files after staging the rest:

```shell
git add .
git add -f -- .github/agents .github/copilot-instructions.md
```

After creating a project from the GitHub template, run this from the project's root before committing your code:

```shell
git rm -r --cached -- .github/agents .github/copilot-instructions.md
```

Commit those removals. The files remain locally in their VS Code locations, and `.gitignore` prevents them from being re-added. Keep those ignore rules in the new project. Replace this README with your project's own documentation.

The agent files still exist in the new repository's initial commit and history. This does not hide secrets or remove files already pushed; never put sensitive information in them.

### Continuity notes

Agents keep short local notes in `.agent-notes/`: `slicer.md` for the lead, `<task-id>.md` per executor task, and `qa-<task-id>.md` per validation task. The directory is Git-ignored, so notes persist in this working copy but are not shared through Git or automatically available in another worktree or machine. Task notes have separate owners to avoid concurrent writes; Slicer coordinates shared files and dependencies before parallel work.

Notes are working context, not a source of truth: verify them against the conversation and repository. Do not store secrets or sensitive information in them. Copy relevant context explicitly when moving to another worktree or machine.
