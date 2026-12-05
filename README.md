# The B Team

*When you don't have the money, but the work still needs to get done.*

The B Team is a set of workspace custom agents for **Copilot in VS Code**. Its goal is to agree on the work with you first, then carry it out with minimal intervention.

- **Slicer** leads discovery, coordinates work, reviews changes, and communicates with you.
- **Architect** advises Slicer on architecture, alternatives, and technical risks.
- **Guard** advises Slicer on security risks, mitigations, and focused security checks.
- **Executor** plans and implements a bounded slice. Slicer can invoke multiple executors for independent work.
- **Validator** independently checks work against its acceptance criteria and reports findings to Slicer.

Each agent's instructions and working rules live in its file in `.github/agents/`.

## Wiki

Browse the [project wiki](docs/wiki/Home.md) for setup instructions, the team workflow, agent roles, and template guidance.

## Getting started

Open the repository in VS Code, select the Copilot session target, and choose **Slicer** in the agent dropdown. For example:

> Help me define the product and architecture. Ask me questions until we agree on the requirements and autonomy boundaries, then implement the work.

Use **Chat: Open Customizations** to inspect the agents. Check the conversation's tool activity to confirm that subagents actually ran; availability and parallel execution depend on your Copilot environment. If delegation is unavailable, Slicer reports it and can work directly where appropriate.

## Choose a mode

Slicer asks you to choose a mode at the start of discovery. You can switch at any time; existing decisions remain in place unless you change them.

- **Simple:** You focus on the product and its users. Slicer explains necessary technical choices in plain language and recommends a direction; no software development experience is required.
- **Advanced:** You can direct both product and architecture. Slicer discusses technical choices at your level, and Architect advises on your direction.

For substantial or architecturally significant work, Slicer consults Architect in either mode and brings its advice to you. For security-sensitive work, Slicer consults Guard to identify risks, mitigations, and security checks; this complements, but does not replace, Validator's independent QA. You remain in control of product direction and agree on the team's decision boundaries. If an adviser cannot be consulted, Slicer reports the limitation.

## How it works

1. **Discover:** Slicer establishes your mode and, for substantial work, consults Architect as needed. For security-sensitive work, Slicer also consults Guard. Slicer asks questions until you agree on goals, constraints, architecture, acceptance criteria, autonomy boundaries, and what counts as stuck. This can take as long as needed.
2. **Plan:** Slicer breaks the work into vertical slices, starting with a thin end-to-end slice when practical. For substantial or risky slices, Executor inspects the code and proposes a plan for Slicer to review before implementation.
3. **Implement and review:** Executors implement and test their slices, preferably writing a failing test first. Slicer reviews the actual changes, coordinates fixes, and integrates the results. If an executor cannot be resumed, Slicer passes the approved plan to a fresh executor.
4. **Validate:** Validator independently checks substantial or risky work. For small, low-risk changes, Slicer may skip a separate plan review or handle and validate the work directly; it reports when independent QA was not performed. UI journeys are tested in a browser when practical.
5. **Report:** Slicer provides results, risks, and unverified behavior. When a target environment matters, it reports target verification separately from local checks. You decide whether to ship; agents do not commit or push unless explicitly requested.

After you agree on the direction, Slicer works autonomously within those boundaries. It limits retries and contacts you when progress is stuck, a decision exceeds its authority, or explicit approval is required. Automation depends on the available Copilot environment; check results and limitations in the final report.

## Using this repository as a template

The template must track its agent files so GitHub can copy them. When creating the template's first commit, stage the files:

```shell
git add .
```

After creating a project from the GitHub template, if you want to keep the agent files locally without tracking them, add `.github/agents/` to the project's `.gitignore`, then run this from the project's root:

```shell
git rm -r --cached -- .github/agents
```

Commit those removals. The files remain locally in their VS Code locations, and `.gitignore` prevents them from being re-added. Keep the agent ignore rule in the new project. Replace this README with your project's own documentation.

The agent files still exist in the new repository's initial commit and history. This does not hide secrets or remove files already pushed; never put sensitive information in them.

## Project context and handoffs

For implementation work, Slicer maintains a concise local handoff in `.agent-notes/handoff.md` so a future session can recover the goals, decisions, status, validation, blockers, and next steps. Slicer reads it when starting project work and verifies it against the conversation and repository. The folder is Git-ignored and is not shared automatically across machines or worktrees; never put secrets or sensitive information there.

Slicer also supplies self-contained context to delegated agents. Durable, verified project knowledge belongs in relevant project documentation, not just the local handoff.

When token usage is available, compare representative tasks to evaluate whether workflow changes save tokens; do not omit necessary context or validation to reduce the count.

## Improving the workflow

The team borrows selectively from [ECC](https://github.com/affaan-m/ecc), [Ponytail](https://github.com/dietrichgebert/ponytail), [Caveman](https://github.com/juliusbrussee/caveman), and [ASD-STE100](https://www.asd-europe.org/standards-specifications/simplified-technical-english/). From Ponytail, agents adopt the habit of checking whether a change is needed and reusing existing code, platform features, standard libraries, and installed dependencies before adding more. From Caveman, they keep repository inspection focused and handoffs concise while retaining the context and evidence needed to work safely. ASD-STE100 inspires clear wording: common words, active voice, and short sentences that express one main idea. These habits complement the existing planning, test-first work, independent QA, evidence-based review, and separate target verification.

These are workflow principles, not a claim of ASD-STE100 compliance or a requirement to install third-party plugins, hooks, or a proxy. Explain necessary jargon and preserve exact technical terms, identifiers, and acceptance criteria. Brevity and minimalism must not remove necessary context, error handling, tests, review, or validation.

To evaluate a workflow change, choose representative tasks and define expected outcomes and regression checks before comparing the old and new instructions. Run comparable trials, record the instructions and environment used, outcomes, failures, and any available cost or timing data. Include failure and escalation cases, not only happy paths. Report untested behavior and avoid claiming improvement from a single successful run. Keep project-specific lessons local unless their broader scope is verified and approved.

ECC's [review guidance](https://github.com/affaan-m/ecc/blob/main/agents/code-reviewer.md), [verification guidance](https://github.com/affaan-m/ecc/blob/main/skills/verification-loop/SKILL.md), and [evaluation approach](https://github.com/affaan-m/ecc/blob/main/skills/eval-harness/SKILL.md) provide further ideas. Its Copilot support is capability-limited, so do not assume its Claude-specific hooks or commands work in VS Code Copilot.
