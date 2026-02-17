"""
Agent session logic: run a single session and the autonomous agent loop.
"""

import asyncio
from pathlib import Path
from typing import Optional

from claude_agent_sdk import ClaudeSDKClient

from client import create_client
from progress import print_progress_summary, print_session_header
from prompts import copy_spec_to_project, get_coding_prompt, get_initializer_prompt

AUTO_CONTINUE_DELAY_SECONDS = 3


async def run_agent_session(
    client: ClaudeSDKClient,
    message: str,
    project_dir: Path,
) -> tuple[str, str]:
    """
    Run a single agent session: send the prompt and stream tool use to stdout.

    Returns:
        (status, response_text) where status is "continue" or "error".
    """
    print("Sending prompt to Claude Agent SDK...\n")
    try:
        await client.query(message)
        response_text = ""
        async for msg in client.receive_response():
            msg_type = type(msg).__name__
            if msg_type == "AssistantMessage" and hasattr(msg, "content"):
                for block in msg.content:
                    block_type = type(block).__name__
                    if block_type == "TextBlock" and hasattr(block, "text"):
                        response_text += block.text
                        print(block.text, end="", flush=True)
                    elif block_type == "ToolUseBlock" and hasattr(block, "name"):
                        print(f"\n[Tool: {block.name}]", flush=True)
                        if hasattr(block, "input"):
                            inp = str(block.input)
                            print(f" Input: {inp[:200]}..." if len(inp) > 200 else f" Input: {inp}", flush=True)
            elif msg_type == "UserMessage" and hasattr(msg, "content"):
                for block in msg.content:
                    if type(block).__name__ == "ToolResultBlock":
                        content = getattr(block, "content", "")
                        is_error = getattr(block, "is_error", False)
                        if "blocked" in str(content).lower():
                            print(f" [BLOCKED] {content}", flush=True)
                        elif is_error:
                            print(f" [Error] {str(content)[:500]}", flush=True)
                        else:
                            print(" [Done]", flush=True)
        print("\n" + "-" * 70 + "\n")
        return "continue", response_text
    except Exception as e:
        print(f"Error during agent session: {e}")
        return "error", str(e)


async def run_autonomous_agent(
    project_dir: Path,
    model: Optional[str] = None,
    max_iterations: Optional[int] = None,
) -> None:
    """
    Run the long-running agent loop: initializer once, then coding agent until done or max_iterations.
    """
    print("\n" + "=" * 70)
    print(" LONG-RUNNING AGENT HARNESS")
    print("=" * 70)
    print(f"\nProject directory: {project_dir}")
    if model:
        print(f"Model: {model}")
    print(f"Max iterations: {max_iterations or 'Unlimited'}\n")

    project_dir.mkdir(parents=True, exist_ok=True)
    tests_file = project_dir / "feature_list.json"
    is_first_run = not tests_file.exists()

    if is_first_run:
        print("Fresh start - using initializer agent\n")
        print("=" * 70)
        print(" NOTE: First session can take several minutes.")
        print(" The agent may generate many test cases. Watch for [Tool: ...] output.")
        print("=" * 70 + "\n")
        copy_spec_to_project(project_dir)
    else:
        print("Continuing existing project")
        print_progress_summary(project_dir)

    iteration = 0
    while True:
        iteration += 1
        if max_iterations and iteration > max_iterations:
            print(f"\nReached max iterations ({max_iterations})")
            print("Run the script again without --max-iterations to continue.")
            break

        print_session_header(iteration, is_first_run)
        client = create_client(project_dir, model)
        prompt = get_initializer_prompt() if is_first_run else get_coding_prompt()
        if is_first_run:
            is_first_run = False

        async with client:
            status, _ = await run_agent_session(client, prompt, project_dir)

        if status == "continue":
            print(f"\nAuto-continue in {AUTO_CONTINUE_DELAY_SECONDS}s...")
            print_progress_summary(project_dir)
            await asyncio.sleep(AUTO_CONTINUE_DELAY_SECONDS)
        elif status == "error":
            print("\nSession error; retrying with fresh session...")
            await asyncio.sleep(AUTO_CONTINUE_DELAY_SECONDS)

        if max_iterations is None or iteration < max_iterations:
            print("\nPreparing next session...\n")
            await asyncio.sleep(1)

    print("\n" + "=" * 70)
    print(" SESSION COMPLETE")
    print("=" * 70)
    print(f"\nProject directory: {project_dir}")
    print_progress_summary(project_dir)
    print("\n" + "-" * 70)
    print(" TO RUN THE GENERATED APPLICATION:")
    print("-" * 70)
    print(f"\n  cd {project_dir.resolve()}")
    print("  ./init.sh   # or: npm install && npm run dev")
    print("\n  Then open the URL shown by init.sh (e.g. http://localhost:3000)")
    print("-" * 70 + "\nDone!")
