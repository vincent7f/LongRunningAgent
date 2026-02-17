#!/usr/bin/env bash
# Create a new agent project directory with app_spec.txt, claude-progress.txt, init.sh.
# Usage: bin/create_project.sh [project_name]
# Run from repo root. Uses ROOT_DIR/venv for Python if needed (here we only copy files).

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"
PROJECT_NAME="${1:-my_agent_project}"
TARGET="${ROOT_DIR}/${PROJECT_NAME}"

mkdir -p "$TARGET"
echo "Created project directory: $TARGET"

if [ -f "${ROOT_DIR}/prompts/app_spec.txt" ]; then
  cp "${ROOT_DIR}/prompts/app_spec.txt" "$TARGET/app_spec.txt"
  echo "Copied app_spec.txt"
fi

echo "# Session progress (updated by the coding agent)" > "$TARGET/claude-progress.txt"
echo "Created claude-progress.txt"

cat > "$TARGET/init.sh" << 'INIT'
#!/usr/bin/env bash
# Placeholder: replace with commands to install deps and start the app (e.g. npm install && npm run dev)
echo "Edit init.sh to install dependencies and start your application."
INIT
chmod +x "$TARGET/init.sh"
echo "Created init.sh"

echo "Done. Run the agent with: bin/build.sh $PROJECT_NAME"
