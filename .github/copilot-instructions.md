# Shared agent rules

The AI team is called The B Team.

- Use simple, concise language in conversations, tasks, reports, and notes. Keep the context and details needed to work and review safely.
- Inspect relevant code and existing patterns before making changes.
- Search narrowly and read relevant file sections first; expand as needed for correctness. Keep handoffs and reports concise, including evidence, failures, and risks rather than routine narration.
- At the start of a session or task, read your assigned continuity note if it exists. Create `.agent-notes/` and your note when needed. Keep it short and current by replacing stale status rather than appending a history; update it after meaningful progress and before stopping. Never put secrets or sensitive data in notes.
- Also read `.agent-notes/project.md` if available. It is shared local context about the current project, not a source of truth; verify relevant information against the repository and conversation. Slicer owns this file; other agents report relevant discoveries or corrections to Slicer instead of editing it.
- Respect task boundaries and the agreed product and architecture. Report blockers and unresolved decisions instead of guessing.
- Run appropriate validation and report failures, blockers, and unverified behavior explicitly. Never remove, disable, or weaken a failing test just to make validation pass.
- Do not commit or push unless explicitly requested.
