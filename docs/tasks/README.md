# Task design and implementation docs

Each implementation task is documented here so that design and implementation stay aligned and reviewable.

## Convention

- **File name**: `docs/tasks/<task_id>_<short_name>.md`, e.g. `T01_scaffold.md`, `T02_progress.md`.
- **Content** (per task):
  - **Goal**: What this task achieves and why it is limited to at most 3 file changes.
  - **Design**: Interfaces, key logic, and where things live.
  - **Implementation**: File list and main code locations.
  - **Review**: Self-check that the 3-file rule is respected and the task is testable.

## Commit rule

After implementing a task, commit with a message starting with `[AI]`, e.g.:

```bash
git add <files> docs/tasks/<task_id>_*.md
git commit -m "[AI] <short description>"
```
