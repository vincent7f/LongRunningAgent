# T07: Main entry point

## Goal

CLI entry to run the autonomous agent with project-dir, max-iterations, and model. One file: `run_agent.py` (≤3).

## Design

- **parse_args()**: --project-dir (Path, default ./agent_project), --max-iterations (int, default None), --model (str, default claude-sonnet-4-5-20250929).
- **main()**: Require ANTHROPIC_API_KEY; resolve project_dir; asyncio.run(run_autonomous_agent(...)); catch KeyboardInterrupt and print resume message; re-raise other exceptions.

## Implementation

- run_agent.py: argparse, agent.run_autonomous_agent, asyncio.run. Docstring notes venv Python usage.

## Review

- One file. Meets limit. Testable by running with --max-iterations 1 and no API key (expect key error) or with key (agent runs one session).
