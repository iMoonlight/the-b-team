# Getting Started

## Requirements

- Visual Studio Code with GitHub Copilot.
- This repository opened as your workspace.
- A Copilot environment that supports custom agents. Subagent availability and parallel execution depend on that environment.

## Start with Slicer

1. Open the Copilot session target in VS Code.
2. Select **Slicer** from the agent dropdown.
3. Describe the outcome you want. For substantial work, you can start with:

   > Help me define the product and architecture. Ask me questions until we agree on the requirements and autonomy boundaries, then implement the work.

4. Agree on the goals and boundaries before substantial implementation begins.
5. Review the conversation and tool activity to see which agents and tools actually ran.

Slicer is the primary point of contact. If delegation is unavailable, Slicer should explain the limitation and work directly where appropriate.

## Inspect the customizations

Use **Chat: Open Customizations** in VS Code to inspect the shared instructions and the role-specific agent definitions:

- [Shared instructions](https://github.com/iMoonlight/the-b-team/blob/main/.github/copilot-instructions.md)
- [Slicer](https://github.com/iMoonlight/the-b-team/blob/main/.github/agents/slicer.agent.md)
- [Executor](https://github.com/iMoonlight/the-b-team/blob/main/.github/agents/executor.agent.md)
- [Validator](https://github.com/iMoonlight/the-b-team/blob/main/.github/agents/validator.agent.md)

## Local notes

Agents can keep short working notes in `.agent-notes/`. These notes are Git-ignored and stay in the local working copy; they are not automatically available on another machine or in another worktree. Treat notes as context, not as a source of truth, and never put secrets or sensitive information in them.
