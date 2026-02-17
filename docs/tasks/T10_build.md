# T10: Build scripts

## Goal

Scripts to run the agent using the project venv Python. Files: bin/build.sh, bin/build.bat (≤3).

## Design

- **ROOT_DIR**: Parent of bin/ (from script path). PYTHON = ROOT_DIR/venv/bin/python (Unix) or ROOT_DIR/venv/Scripts/python.exe (Windows). RUN_AGENT = ROOT_DIR/run_agent.py.
- **Args**: First argument = project directory (default agent_project). Remaining args passed to run_agent.py (e.g. --max-iterations 1).
- **Behavior**: cd to ROOT_DIR; run venv Python with run_agent.py --project-dir <dir> [extra args]. Exit 1 if venv or run_agent.py missing.

## Implementation

- build.sh: "${@:2}" for extra args; chmod +x.
- build.bat: shift then %* for extra args.

## Review

- Two files. Meets limit. Testable by running from repo root (with venv present) and verifying Python and script paths.
