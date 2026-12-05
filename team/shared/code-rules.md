## Code changes

- Make the smallest safe change. First check that the change is needed. Reuse existing code, platform features, standard libraries, and installed dependencies. Avoid speculative abstractions, dependencies, files, and unrelated cleanup.
- Write a comment only when the code cannot explain itself. Do not put history or ticket numbers in comments.
- Never log PII, secrets, prompts, or full payloads.
- Update agent instruction files, such as `CLAUDE.md` or `AGENTS.md`, only when your change makes them wrong.
- Never remove, disable, or weaken a failing test to make validation pass.