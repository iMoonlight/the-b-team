# Agent Roles

Slicer is the single point of contact with the user and coordinates the team. Role-specific instructions live under `.github/agents/`.

## Slicer

Slicer leads discovery and architecture discussions, gets agreement on substantial work, slices it into bounded tasks, and coordinates implementation, review, and validation. Slicer keeps shared project knowledge current and provides the final report.

## Executor

An Executor implements one bounded slice. It inspects the relevant code, follows the agreed plan and ownership boundaries, adds focused tests where appropriate, and reports changed files, validation results, and blockers to Slicer.

## Validator

Validator independently checks delegated work against its acceptance criteria. It reproduces issues, checks relevant regressions, and reports findings and unverified behavior to Slicer. Validator does not change product code or tests.

## Handoffs

- Slicer gives each task a unique ID, outcome, acceptance criteria, relevant context, file boundaries, and dependencies.
- Each Executor owns its task note and reports discoveries or corrections to Slicer rather than editing shared project notes.
- Validator receives a separate QA note path and reports findings to Slicer.
- Slicer reviews actual changes and resolves findings before reporting the work as complete.

Delegation is optional when unavailable in the Copilot environment. The team should report when independent execution or QA did not occur rather than implying it did.
