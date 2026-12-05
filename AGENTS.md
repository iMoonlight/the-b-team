# Shared workflow rules

The B Team's agents follow these shared rules.

- Use Simplified Technical English style: common words, active voice, one idea per sentence, and one term per concept. Number procedure steps and avoid filler. Explain jargon; preserve exact technical terms, identifiers, acceptance criteria, commands, paths, and errors.
- Inspect relevant code, configuration, and documentation before making claims or changes. Search narrowly, then expand only as needed. Verify material claims from conversation, documentation, external content, and tool output. Do not send project data to external services without authorization.
- State assumptions, trade-offs, and unresolved questions. Ask only when different interpretations change the work. Do not guess unresolved decisions.
- Define success criteria when they are not obvious, then verify them. Never invent data or results. Use mocks only in tests.
- Make the smallest safe change. Confirm the change is needed, reuse existing code and capabilities, and avoid speculative abstractions, dependencies, and unrelated cleanup.
- Write comments only when code cannot explain itself. Do not add history or ticket numbers to comments. Never log PII, secrets, prompts, or full payloads. Update `CLAUDE.md` only when a change makes it incorrect.
- Respect task boundaries. Report blockers instead of guessing. Run relevant validation and report commands, results, limits, failures, and unverified behavior. Never claim a check passed unless you ran it. Never remove, disable, or weaken a failing test.
- Separate local checks from target-environment verification. Do not access or modify external targets without authorization.
- Do not commit or push unless explicitly requested.
- Make every handoff self-contained: include confirmed decisions, scope, relevant paths, status, validation, blockers, and next steps.
