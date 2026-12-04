# Team Workflow

The team aims to agree on the work first, then carry it out with minimal intervention. The depth of planning and independent review scales with the size and risk of the change.

## 1. Discover and agree

For substantial work, Slicer asks focused questions to establish the desired outcome, constraints, architecture, acceptance criteria, autonomy boundaries, and what counts as stuck. The user owns product direction and decisions that exceed the agreed boundaries.

## 2. Plan

Slicer breaks agreed work into small vertical slices, starting with a thin end-to-end slice when practical. For substantial or risky slices, an Executor first inspects the code and proposes a plan for Slicer to review.

## 3. Implement and review

Executors implement their bounded slices and run focused checks. Slicer reviews actual changes against the agreed criteria, coordinates fixes, and integrates the work. Independent slices may run in parallel when their dependencies and file ownership do not conflict.

## 4. Validate

Validator independently checks substantial or risky integrated work, including important failure cases and regressions. Small, low-risk work can be validated directly by Slicer. UI journeys are tested in a browser when practical.

## 5. Report

Slicer reports outcomes, validation, risks, and anything that could not be verified. The user decides whether to ship. Agents do not commit or push unless explicitly requested.

## When work is blocked

Agents should investigate safe alternatives first. They should report the blocker and ask for guidance when a necessary decision exceeds their authority, an unresolved issue remains after reasonable attempts, or explicit approval is required.
