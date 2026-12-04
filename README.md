# The B Team

*When you don't have the money, but the work still needs to get done.*

The B Team is a set of workspace custom agents for **Copilot in VS Code**. Its goal is to agree on the work with you first, then carry it out with minimal intervention.

- **Slicer** leads discovery, coordinates work, reviews changes, and communicates with you.
- **Executor** plans and implements a bounded slice. Slicer can invoke multiple executors for independent work.
- **Validator** independently checks work against its acceptance criteria and reports findings to Slicer.

Shared rules live in `.github/copilot-instructions.md`; role-specific instructions live in `.github/agents/`.

## Wiki

Browse the [project wiki](docs/wiki/Home.md) for setup instructions, the team workflow, agent roles, and template guidance.

## Getting started

Open the repository in VS Code, select the Copilot session target, and choose **Slicer** in the agent dropdown. For example:

> Help me define the product and architecture. Ask me questions until we agree on the requirements and autonomy boundaries, then implement the work.

Use **Chat: Open Customizations** to inspect the agents. Check the conversation's tool activity to confirm that subagents actually ran; availability and parallel execution depend on your Copilot environment. If delegation is unavailable, Slicer reports it and can work directly where appropriate.

## How it works

1. **Discover:** For substantial work, Slicer asks questions until you agree on goals, constraints, architecture, acceptance criteria, autonomy boundaries, and what counts as stuck. This can take as long as needed.
2. **Plan:** Slicer breaks the work into vertical slices, starting with a thin end-to-end slice when practical. For substantial or risky slices, Executor inspects the code and proposes a plan for Slicer to review before implementation.
3. **Implement and review:** Executors implement and test their slices, preferably writing a failing test first. Slicer reviews the actual changes, coordinates fixes, and integrates the results. If an executor cannot be resumed, Slicer passes the approved plan to a fresh executor.
4. **Validate:** Validator independently checks substantial or risky work. For small, low-risk changes, Slicer may skip a separate plan review or handle and validate the work directly; it reports when independent QA was not performed. UI journeys are tested in a browser when practical.
5. **Report:** Slicer provides results, risks, and unverified behavior. You decide whether to ship; agents do not commit or push unless explicitly requested.

After you agree on the direction, Slicer works autonomously within those boundaries. It limits retries and contacts you when progress is stuck, a decision exceeds its authority, or explicit approval is required. Automation depends on the available Copilot environment; check results and limitations in the final report.

## Using this repository as a template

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

## Local agent knowledge

Agents keep short, current local notes in `.agent-notes/`: `slicer.md` for the lead, `<task-id>.md` per executor task, and `qa-<task-id>.md` per validation task. They also read `project.md` as a short map of the current project's purpose, architecture, behavior, constraints, and known limitations, with references to details elsewhere. Slicer maintains this file; executors and validators report discoveries or corrections to Slicer. Task notes have separate owners to avoid concurrent writes; Slicer coordinates shared files and dependencies before parallel work. Handoffs include only task-relevant context, and agents search and read narrowly before expanding as needed.

These files are Git-ignored and available only in this working copy, not automatically in another worktree or machine. They are working context, not a source of truth: verify relevant information against the conversation and repository. Do not store secrets or sensitive information in them. Copy relevant context explicitly when moving to another worktree or machine.

When token usage is available, compare representative tasks to evaluate whether workflow changes save tokens; do not omit necessary context or validation to reduce the count.
