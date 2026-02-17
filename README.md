# Long-Running Agent Harness

A Python harness to create and run long-running AI agents, following [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Uses a two-agent pattern: **Initializer** (first session) and **Coding Agent** (subsequent sessions), with progress persisted via `feature_list.json`, `claude-progress.txt`, and git.

## Python and venv (required)

- **Default Python**: Use the project’s venv at **`$ROOT_DIR/venv`** (or `%ROOT_DIR%\venv` on Windows).
  - Unix/macOS: `venv/bin/python`, `venv/bin/pip`
  - Windows: `venv\Scripts\python.exe`, `venv\Scripts\pip.exe`
- **Install dependencies** with that venv’s pip:
  ```bash
  # Unix/macOS
  venv/bin/pip install -r requirements.txt
  # Windows
  venv\Scripts\pip.exe install -r requirements.txt
  ```
- Create venv if needed: from repo root, `python3 -m venv venv` (or `py -m venv venv` on Windows).

## Prerequisites

- Python 3.10+
- Create/activate the project venv and install requirements (see above).
- **API key**: Set `ANTHROPIC_API_KEY` in the environment.

## Quick start

**Create a new agent project** (scaffold directory for the agent to work in):

```bash
# Unix/macOS (make scripts executable once: chmod +x bin/*.sh)
bin/create_project.sh [project_name]
# Windows
bin\create_project.bat [project_name]
```

**Run the agent** (build / make progress on the project):

```bash
# Unix/macOS
bin/build.sh [project_dir]
# Windows
bin\build.bat [project_dir]
```

**Or run the Python entry point directly** (using the project venv’s Python):

```bash
# Unix/macOS
venv/bin/python run_agent.py --project-dir ./my_project
# Windows
venv\Scripts\python.exe run_agent.py --project-dir ./my_project
```

Optional: `--max-iterations N` to limit sessions; omit to run until completion or Ctrl+C.

## Project layout

- `bin/` – Create-project and build scripts (`.sh` and `.bat`).
- `docs/Design.md` – Design requirements; `docs/tasks/` – Per-task design and implementation notes.
- `prompts/` – Initializer and coding prompts, plus `app_spec.txt` template.
- `run_agent.py` – Main entry; `agent.py`, `client.py`, `progress.py`, `prompts.py` – Core harness.
