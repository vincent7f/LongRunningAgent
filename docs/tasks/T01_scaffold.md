# T01: Project scaffold

## Goal

Establish project layout, dependency list, and documentation convention so later tasks have a single place for Python/venv usage and task docs. Limited to 3 files: `requirements.txt`, `README.md`, `docs/tasks/README.md` (task doc is record only).

## Design

- **Python/venv**: Design.md requires default Python = `$ROOT_DIR/venv` (Unix: `venv/bin/python`, Windows: `venv\Scripts\python.exe`) and installing deps via that venv’s pip. README states this and gives exact commands.
- **requirements.txt**: Single place for pip deps; use current Anthropic SDK package (`claude-agent-sdk`).
- **docs/tasks/README.md**: Describes naming `docs/tasks/<task_id>_<short_name>.md` and the commit rule with `[AI]` prefix.

## Implementation

- `requirements.txt`: One line (or few) for `claude-agent-sdk>=0.1.0` and comment about venv pip install.
- `README.md`: Prerequisites (venv, pip install, API key), bin script usage (create_project, build), and direct `run_agent.py` invocation using venv Python.
- `docs/tasks/README.md`: Convention section and commit rule.

## Review

- Exactly 3 deliverable files changed/added; T01_scaffold.md is the task record.
- Testable: `venv/bin/pip install -r requirements.txt` (or Windows equivalent) should succeed once SDK is published/available.
