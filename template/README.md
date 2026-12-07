# The B Team

*When you don't have the money, but the work still needs to get done.*

The B Team is a set of project agents for **GitHub Copilot**, **Claude Code**, **Codex**, and **OpenCode**. Its goal is to agree on the work with you first, then carry it out with minimal intervention.

- **TeamLead** leads discovery, coordinates work, reviews changes, and communicates with you.
- **Explorer** searches the codebase for TeamLead, Architect, Developer, and QA, and returns short findings with file locations. It is read-only and runs on a low-cost model where the tool allows it.
- **Architect** advises TeamLead on architecture, alternatives, and technical risks. It is read-only.
- **Security** advises TeamLead on security risks, mitigations, and focused security checks. It is read-only.
- **Developer** plans and implements a bounded slice. TeamLead can invoke multiple developers for independent work.
- **QA** independently checks work against its acceptance criteria and reports findings to TeamLead. It does not edit code.

## Getting started

Start TeamLead in your tool, then describe the work. For example:

> Help me define the product and architecture. Ask me questions until we agree on the requirements and autonomy boundaries, then implement the work.

| Tool | How to start TeamLead | Agent files |
|---|---|---|
| GitHub Copilot (VS Code) | Select the Copilot session target, then choose **TeamLead** in the agent dropdown. | `.github/agents/*.agent.md` |
| Claude Code | Run `claude --agent TeamLead` from the project root. | `.claude/agents/*.md` |
| Codex | Type `$teamlead` (or pick it from `/skills`) and add your request. | `.agents/skills/teamlead/SKILL.md` and `.codex/agents/*.toml` |
| OpenCode | Run `opencode` from the project root, then press **Tab** until **TeamLead** is selected. | `.opencode/agents/*.md` |

In VS Code, use **Chat: Open Customizations** to inspect the Copilot agents. In Claude Code, use `/agents`. Check the conversation's tool activity to confirm that subagents actually ran. If delegation is not available, TeamLead reports it and can work directly where appropriate.

### Differences between the tools

- **Read-only advisers.** Copilot, Claude Code, and OpenCode enforce the tool limits in each agent file. OpenCode uses V2 `permissions` rules. Codex applies one sandbox to the whole session, so a Codex agent file cannot make an agent read-only. The Codex files turn off the shell for Explorer, Architect, and Security, but their read-only rule otherwise depends on the prompt. In Claude Code and Copilot, Architect has the agent tool so that it can call Explorer. It could also start an agent that edits files, so there its read-only rule also depends on the prompt.
- **Subagent context.** OpenCode runs subagents in child sessions with fresh context. Give a new Developer the approved plan and other needed context; it cannot see TeamLead's conversation.
- **Calls to Explorer.** Architect, Developer, and QA can call Explorer themselves. Security cannot, so it stays read-only through its tools. Only OpenCode limits them to Explorer in the agent file. In Claude Code and Copilot, these agents get the agent tool, and only their prompt limits them to Explorer. In Codex, an agent file cannot limit which agents it starts. Claude Code and OpenCode document nested subagents. Copilot documents them only for the Local harness, where you must turn on `chat.subagents.allowInvocationsFromSubagents`. Codex does not document them. If an agent cannot call Explorer, it searches itself.
- **Browser checks.** QA tests UI journeys only when a browser tool is available. Claude Code, Codex, and OpenCode need a browser MCP server for this.
- **Claude agents in VS Code.** By default, VS Code also reads `.claude/agents/`. Then TeamLead appears twice in the agent list, and the helper agents appear too. `.vscode/settings.json` turns this off with `"chat.agentFilesLocations": { ".claude/agents": false }`. Keep this setting in projects made from the template.
- **OpenCode agent files.** OpenCode reads these agents from `.opencode/agents/`. To make TeamLead the default instead of selecting it with **Tab**, set `default_agent` to `"teamlead"` in your OpenCode config.

### Models

TeamLead runs on the model of your session. Only Explorer sets its own model: `haiku` in Claude Code and `gpt-6-luna` in Codex. In Copilot and OpenCode, Explorer uses the session model. The other agents set no model. By default, Claude Code, Codex, and OpenCode then run them on the model of the agent that starts them, and Copilot uses the selected model.

This table recommends a model tier for each role. Use it when you choose your session model or set a model in an agent file.

| Role | Recommended tier | Reason |
|---|---|---|
| TeamLead | Strongest available | It leads discovery, planning, review, and integration. Its mistakes spread to every other role. |
| Architect | Strong | Weak design advice costs more than the model saves. |
| Security | Strong | A missed risk is expensive, and TeamLead consults Security only for sensitive work. |
| Developer | Mid; strong for risky slices | It works on a bounded slice, and TeamLead reviews the result. |
| QA | Mid | It runs checks and reports evidence. It does not design solutions. |
| Explorer | Low-cost | It only searches and reports facts. TeamLead checks the findings that a risky decision depends on. |

To set a model for an agent, add a `model` field to its file:

- Claude Code: `.claude/agents/<Agent>.md`, for example `model: sonnet`.
- Codex: `.codex/agents/<agent>.toml`, for example `model = "<model ID>"`.
- Copilot: `.github/agents/<agent>.agent.md`. Use the model ID that the editor suggests when you type in the `model` field.
- OpenCode: `.opencode/agents/<agent>.md`, for example `model: <provider>/<model ID>`.

## Changing the agents

The ready-to-use agent files for GitHub Copilot, Claude Code, Codex, and OpenCode are tracked in this repository. In a project made from the template, edit the files for the tool you use directly:

- GitHub Copilot: `.github/agents/`
- Claude Code: `.claude/agents/`
- Codex: `.codex/agents/` and `.agents/skills/`
- OpenCode: `.opencode/agents/`

## Choose a mode

TeamLead asks you to choose a mode at the start of discovery. You can switch at any time; existing decisions remain in place unless you change them.

- **Simple:** You focus on the product and its users. TeamLead explains necessary technical choices in plain language and recommends a direction; no software development experience is required.
- **Advanced:** You can direct both product and architecture. TeamLead discusses technical choices at your level, and Architect advises on your direction.

For substantial or architecturally significant work, TeamLead consults Architect in either mode and brings its advice to you. For security-sensitive work, TeamLead consults Security to identify risks, mitigations, and security checks; this complements, but does not replace, QA's independent validation. You remain in control of product direction and agree on the team's decision boundaries. If an adviser cannot be consulted, TeamLead reports the limitation.

## How it works

1. **Discover:** TeamLead establishes your mode. It consults Architect when the work changes components, data models, public interfaces, dependencies, or cross-module patterns. It consults Security for security-sensitive work. TeamLead asks questions until you agree on goals, constraints, architecture, acceptance criteria, autonomy boundaries, and what counts as stuck. This can take as long as needed.
2. **Plan:** TeamLead breaks the work into vertical slices, starting with a thin end-to-end slice when practical. For risky slices, Developer inspects the code and proposes a plan for TeamLead to review before implementation.
3. **Implement and review:** Developers implement and test their slices, preferably writing a failing test first. TeamLead reviews the actual changes, coordinates fixes, and integrates the results.
4. **Validate:** QA independently checks risky work. TeamLead may validate small changes directly; it reports when independent QA was not done. UI journeys are tested in a browser when a browser tool is available.
5. **Report:** TeamLead provides results, risks, and unverified behavior. When a target environment matters, it reports target verification separately from local checks. You decide whether to ship; agents do not commit or push unless explicitly requested.

A change is **risky** when it touches a security-sensitive area, changes a public interface, data format, or migration, adds or upgrades a dependency, or changes more than 3 files outside tests. You can agree on extra thresholds during discovery.

After you agree on the direction, TeamLead works autonomously within those boundaries. It makes at most 3 fix attempts per issue and contacts you when progress is stuck, a decision exceeds its authority, or explicit approval is required. Check results and limitations in the final report.

## Using this repository as a template

GitHub copies every tracked file in this repository into projects created from the template. The platform-specific agent files are ready to use. Do not select **Include all branches**: it also copies the `source` branch and its workflow, which your project does not need. When creating the template's first commit, stage the files:

```shell
git add .
```

The B Team does not use the root `AGENTS.md` or `CLAUDE.md`. These files stay free for your project's own instructions.

After creating a project from the GitHub template, you can keep the agent files locally without tracking them. Other people who clone the project then do not get the agents. Add these paths to the project's `.gitignore`:

```gitignore
.github/agents/
.claude/agents/
.codex/agents/
.agents/skills/teamlead/
.opencode/agents/
```

Then run this from the project's root:

```shell
git rm -r --cached -- .github/agents .claude/agents .codex/agents .agents/skills/teamlead .opencode/agents
```

Commit those removals. The files remain locally, and `.gitignore` prevents them from being re-added. Keep these ignore rules in the new project. Replace this README with your project's own documentation.

The agent files still exist in the new repository's initial commit and history. This does not hide secrets or remove files already pushed; never put sensitive information in them.

## Project context and handoffs

For implementation work, TeamLead maintains a concise local handoff in `.agent-notes/handoff.md` so a future session can recover the goals, decisions, status, validation, blockers, and next steps. TeamLead reads it when starting project work and verifies it against the conversation and repository. The folder is Git-ignored and is not shared automatically across machines or worktrees; never put secrets or sensitive information there.

TeamLead also supplies self-contained context to delegated agents. Durable, verified project knowledge belongs in relevant project documentation, not just the local handoff.

When token usage is available, compare representative tasks to evaluate whether workflow changes save tokens; do not omit necessary context or validation to reduce the count.

## Improving the workflow

The team borrows selectively from [ECC](https://github.com/affaan-m/ecc), [Ponytail](https://github.com/dietrichgebert/ponytail), [Caveman](https://github.com/juliusbrussee/caveman), and [ASD-STE100](https://www.asd-europe.org/standards-specifications/simplified-technical-english/). From Ponytail, agents adopt the habit of checking whether a change is needed and reusing existing code, platform features, standard libraries, and installed dependencies before adding more. From Caveman, they keep repository inspection focused and handoffs concise while retaining the context and evidence needed to work safely. ASD-STE100 inspires clear wording: common words, active voice, and short sentences that express one main idea. These habits complement the existing planning, test-first work, independent QA, evidence-based review, and separate target verification.

These are workflow principles, not a claim of ASD-STE100 compliance or a requirement to install third-party plugins, hooks, or a proxy. The agents state assumptions, define and verify success criteria, and report trade-offs and unresolved questions. They make surgical changes and never invent data or results. They keep logs free of PII, secrets, prompts, and full payloads. Brevity and minimalism must not remove necessary context, error handling, tests, review, or validation.

To evaluate a workflow change, choose representative tasks and define expected outcomes and regression checks before comparing the old and new instructions. Run comparable trials, record the instructions and environment used, outcomes, failures, and any available cost or timing data. Include failure and escalation cases, not only happy paths. Report untested behavior and avoid claiming improvement from a single successful run. Keep project-specific lessons local unless their broader scope is verified and approved.

ECC's [review guidance](https://github.com/affaan-m/ecc/blob/main/agents/code-reviewer.md), [verification guidance](https://github.com/affaan-m/ecc/blob/main/skills/verification-loop/SKILL.md), and [evaluation approach](https://github.com/affaan-m/ecc/blob/main/skills/eval-harness/SKILL.md) provide further ideas. Its Copilot support is capability-limited, so do not assume its Claude-specific hooks or commands work in VS Code Copilot.

## Contributing

The `main` branch is generated from the [`source`](https://github.com/iMoonlight/the-b-team/tree/source) branch, and each publish overwrites it. Once the repository admin setup is complete, a ruleset blocks direct updates; only the **Publish main** workflow should publish there. To change The B Team, open a pull request against `source`, not `main`. See [CONTRIBUTING.md](https://github.com/iMoonlight/the-b-team/blob/source/CONTRIBUTING.md) on that branch.
