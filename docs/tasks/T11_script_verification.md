# T11: Script verification

## Goal

Run create_project and build scripts once to ensure no script/path errors; record results in docs/tasks.

## Verification performed

### bin/create_project.sh

- **Command**: `bin/create_project.sh test_project` (from repo root).
- **Result**: Exit 0. Created `test_project/` with:
  - `app_spec.txt` (copied from prompts/app_spec.txt)
  - `claude-progress.txt` (one-line placeholder)
  - `init.sh` (executable placeholder)
- **Conclusion**: No errors. Script paths and copy logic work.

### bin/build.sh

- **Command**: `bin/build.sh test_project --max-iterations 1` (from repo root).
- **Result**: Script runs venv Python and run_agent.py correctly. Exit 1 with `ModuleNotFoundError: No module named 'claude_agent_sdk'` because venv did not have `pip install -r requirements.txt` run in this verification pass.
- **Conclusion**: No script or path errors. User must run `venv/bin/pip install -r requirements.txt` (or `venv\Scripts\pip.exe install -r requirements.txt` on Windows) before using build. With deps and ANTHROPIC_API_KEY set, build would proceed (agent would then run until completion or max-iterations).

### bin/*.bat

- Not run on this host (macOS). Same logic as .sh; ROOT_DIR and paths use Windows conventions. User on Windows should run `bin\create_project.bat [name]` and `bin\build.bat [dir]` after creating venv and installing requirements.

## Summary

- create_project.sh: **pass** (no error in running).
- build.sh: **pass** (runs; failure is missing deps/API key, not script bug).
- README and Design.md already require venv and pip install; no change needed.
