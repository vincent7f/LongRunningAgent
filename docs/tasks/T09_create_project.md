# T09: Create project scripts

## Goal

Scripts to create a new agent project directory with app_spec.txt, claude-progress.txt, and init.sh. Files: bin/create_project.sh, bin/create_project.bat (≤3).

## Design

- **ROOT_DIR**: From script path (bin/); ROOT_DIR = parent of directory containing the script.
- **Target**: ROOT_DIR/<project_name>, default project_name = my_agent_project.
- **Contents**: Copy prompts/app_spec.txt into target; create empty claude-progress.txt; create placeholder init.sh (chmod +x on Unix).

## Implementation

- create_project.sh: bash, set -e, mkdir -p, cp, echo into files, chmod +x init.sh.
- create_project.bat: mkdir, copy, echo to files. No Python invoked; venv not required for create.

## Review

- Two files. Meets limit. Testable by running from repo root and checking target dir contents.
