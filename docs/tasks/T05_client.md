# T05: Claude SDK client

## Goal

Provide a single place to build the Claude Agent SDK client with project directory and tools. One file: `client.py` (≤3).

## Design

- **create_client(project_dir, model=None)**: Returns `ClaudeSDKClient` with `ClaudeAgentOptions(cwd=project_dir, allowed_tools=["Read", "Write", "Bash"])`. Model is accepted for API compatibility but not passed to options if the SDK does not support it.
- Agent code uses `async with create_client(project_dir, model) as client: await client.query(prompt); async for msg in client.receive_response(): ...`.

## Implementation

- client.py: import ClaudeAgentOptions, ClaudeSDKClient from claude_agent_sdk; DEFAULT_ALLOWED_TOOLS; create_client resolving project_dir to absolute path.

## Review

- One file. Meets limit. Testable by creating a temp dir and create_client(path) and checking options.cwd.
