#!/usr/bin/env python3
"""
Long-running agent entry point. Run with project venv Python:
  venv/bin/python run_agent.py --project-dir ./my_project
  venv\\Scripts\\python.exe run_agent.py --project-dir ./my_project
"""

import argparse
import asyncio
import os
from pathlib import Path

from agent import run_autonomous_agent

DEFAULT_MODEL = "claude-sonnet-4-5-20250929"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Long-running agent harness - initializer + coding agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  venv/bin/python run_agent.py --project-dir ./my_project
  venv/bin/python run_agent.py --project-dir ./my_project --max-iterations 5
  venv/bin/python run_agent.py --project-dir ./my_project --model claude-sonnet-4-5-20250929

Environment: ANTHROPIC_API_KEY (required)
""",
    )
    parser.add_argument(
        "--project-dir",
        type=Path,
        default=Path("./agent_project"),
        help="Project directory for the agent (default: ./agent_project)",
    )
    parser.add_argument(
        "--max-iterations",
        type=int,
        default=None,
        help="Max agent sessions (default: unlimited)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help=f"Model name (default: {DEFAULT_MODEL})",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY is not set.")
        print("Get a key from https://console.anthropic.com/ then:")
        print("  export ANTHROPIC_API_KEY='your-key'")
        return
    project_dir = args.project_dir.resolve()
    try:
        asyncio.run(
            run_autonomous_agent(
                project_dir=project_dir,
                model=args.model,
                max_iterations=args.max_iterations,
            )
        )
    except KeyboardInterrupt:
        print("\n\nInterrupted. Run the same command again to resume.")
    except Exception as e:
        print(f"\nFatal error: {e}")
        raise


if __name__ == "__main__":
    main()
