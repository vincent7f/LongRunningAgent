# T06: Agent session logic

## Goal

Implement one-shot session run and the autonomous loop (initializer then coding agent). One file: `agent.py` (≤3).

## Design

- **run_agent_session(client, message, project_dir)**: Call `await client.query(message)`, then `async for msg in client.receive_response()`; print tool use and text; return ("continue" | "error", response_text).
- **run_autonomous_agent(project_dir, model, max_iterations)**: Create project_dir if needed; if no feature_list.json run initializer else coding; copy_spec_to_project on first run; loop: print_session_header, create_client, get prompt (initializer vs coding), run_agent_session, delay, repeat until max_iterations or user stops. Print final summary and run instructions.

## Implementation

- agent.py: imports from client, progress, prompts; AUTO_CONTINUE_DELAY_SECONDS=3; message type/block type checked by type name for compatibility.

## Review

- One file. Meets limit. Testable by mocking client and calling run_agent_session; run_autonomous_agent with max_iterations=1 and a temp dir.
