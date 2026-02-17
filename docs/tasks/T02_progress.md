# T02: Progress and feature-list utilities

## Goal

Provide helpers to read `feature_list.json` and print session headers and progress so the agent loop can show status. Single file: `progress.py` (≤3 files).

## Design

- **count_passing_tests(project_dir)**: Return (passing, total) from `project_dir/feature_list.json`; each item has optional `"passes": true/false`. Safe on missing/invalid file.
- **print_session_header(session_num, is_initializer)**: Print SESSION N: INITIALIZER or CODING AGENT.
- **print_progress_summary(project_dir)**: Print "Progress: X/Y tests passing (Z%)" or that feature_list.json is not yet created.

## Implementation

- `progress.py`: Implement the three functions; use `Path` and `json.load`; catch `JSONDecodeError` and `OSError`.

## Review

- One file changed. Meets 3-file limit. Testable by creating a mock `feature_list.json` and calling the functions.
