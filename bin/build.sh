#!/usr/bin/env bash
# Run the long-running agent on a project directory. Uses ROOT_DIR/venv Python.
# Usage: bin/build.sh [project_dir]
# Example: bin/build.sh my_agent_project   or   bin/build.sh /path/to/project

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"
PROJECT_DIR="${1:-agent_project}"
PYTHON="${ROOT_DIR}/venv/bin/python"
RUN_AGENT="${ROOT_DIR}/run_agent.py"

if [ ! -x "$PYTHON" ]; then
  echo "Error: venv Python not found at $PYTHON. Create venv with: python3 -m venv venv"
  exit 1
fi
if [ ! -f "$RUN_AGENT" ]; then
  echo "Error: run_agent.py not found at $RUN_AGENT"
  exit 1
fi

cd "$ROOT_DIR"
"$PYTHON" "$RUN_AGENT" --project-dir "$PROJECT_DIR" "${@:2}"
