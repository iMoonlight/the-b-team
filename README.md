# The B Team

*When you don't have the money, but the work still needs to get done.*

This repository includes three workspace custom agents for the **Copilot** harness in VS Code:

- **Slicer** is the team lead. Discuss your vision, requirements, and architecture with it. Once you agree on a direction, it can delegate independent vertical slices to executors and integrate their results.
- **Executor** implements one bounded slice. Slicer can invoke it multiple times for parallel work; separate agent definitions are not needed for each worker.
- **Validator** independently checks completed work against its acceptance criteria and reports QA findings to Slicer.

All agents use simple, concise language. Slicer is your point of contact: it helps blocked agents and brings unresolved blockers to you. It reviews each executor's changes and coordinates fixes for review and QA findings.

Shared agent rules live in `.github/copilot-instructions.md`; each agent definition contains its role-specific responsibilities.

For substantial work, Slicer starts with a thorough discovery conversation. It asks follow-up questions until you agree on the goals, constraints, acceptance criteria, architecture, boundaries for autonomous decisions, and what counts as stuck. The conversation can take as long as needed. Slicer then works autonomously within that agreement and contacts you only when progress is stuck, a decision exceeds the agreed authority, or explicit approval is required.

When practical, Slicer starts with a thin end-to-end slice to get early feedback. For substantial or risky slices, Executor first inspects the code and proposes a plan; Slicer reviews it before implementation. Small, low-risk tasks can skip the separate plan review or be handled directly by Slicer. If an executor cannot be resumed, Slicer passes the approved plan to a fresh executor.

Executors test behavior, preferably writing a failing test first, and report failures; Slicer checks the integrated changes for unnecessary complexity. Validator independently checks substantial or risky work; Slicer may validate small, low-risk changes directly and reports when independent QA was not performed. When practical, QA tests UI journeys in a browser. Slicer limits retries, reports unresolved blockers, and gives you results and risks for your final decision to ship.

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

### Local agent knowledge

Agents keep short, current local notes in `.agent-notes/`: `slicer.md` for the lead, `<task-id>.md` per executor task, and `qa-<task-id>.md` per validation task. They also read `project.md` as a short map of the current project's purpose, architecture, behavior, constraints, and known limitations, with references to details elsewhere. Slicer maintains this file; executors and validators report discoveries or corrections to Slicer. Task notes have separate owners to avoid concurrent writes; Slicer coordinates shared files and dependencies before parallel work. Handoffs include only task-relevant context, and agents search and read narrowly before expanding as needed.

These files are Git-ignored and available only in this working copy, not automatically in another worktree or machine. They are working context, not a source of truth: verify relevant information against the conversation and repository. Do not store secrets or sensitive information in them. Copy relevant context explicitly when moving to another worktree or machine.

When token usage is available, compare representative tasks to evaluate whether workflow changes save tokens; do not omit necessary context or validation to reduce the count.
