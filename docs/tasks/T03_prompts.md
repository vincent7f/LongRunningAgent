# T03: Prompts and spec copy

## Goal

Provide loadable initializer and coding prompts and a helper to copy app_spec into the project. Files: `prompts.py`, `prompts/initializer_prompt.md`, `prompts/coding_prompt.md` (≤3).

## Design

- **prompts.py**: `PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"`. `load_prompt(name)` reads `prompts/<name>.md`. `get_initializer_prompt()`, `get_coding_prompt()`; `copy_spec_to_project(project_dir)` copies `app_spec.txt` if missing.
- **initializer_prompt.md**: First-session instructions (read app_spec, create feature_list.json, init.sh, git, project structure, end with claude-progress.txt).
- **coding_prompt.md**: Continuation-session instructions (get bearings, start servers, verification test, implement one feature, update feature_list.json only "passes", commit, update claude-progress.txt).

## Implementation

- prompts.py uses utf-8 for read_text. copy_spec_to_project only copies when dst does not exist and src exists.
- Prompt text aligned with Anthropic quickstart content.

## Review

- Three files; meets limit. Testable by calling get_initializer_prompt(), get_coding_prompt(), and copy_spec_to_project on a temp dir.
