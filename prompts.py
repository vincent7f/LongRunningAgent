"""
Prompt loading utilities. Loads initializer and coding prompts from the prompts directory.
"""

import shutil
from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"


def load_prompt(name: str) -> str:
    """Load a prompt template from the prompts directory (e.g. initializer_prompt, coding_prompt)."""
    path = PROMPTS_DIR / f"{name}.md"
    return path.read_text(encoding="utf-8")


def get_initializer_prompt() -> str:
    """Load the initializer agent prompt."""
    return load_prompt("initializer_prompt")


def get_coding_prompt() -> str:
    """Load the coding agent prompt."""
    return load_prompt("coding_prompt")


def copy_spec_to_project(project_dir: Path) -> None:
    """Copy app_spec.txt into the project directory if not already present."""
    src = PROMPTS_DIR / "app_spec.txt"
    dst = project_dir / "app_spec.txt"
    if not dst.exists() and src.exists():
        shutil.copy(src, dst)
        print("Copied app_spec.txt to project directory")
