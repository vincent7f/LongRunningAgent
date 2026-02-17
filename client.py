"""
Claude Agent SDK client factory. Creates a client configured for the project directory.
"""

from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKClient

# Default tools for long-running coding agent (file and shell access in cwd)
DEFAULT_ALLOWED_TOOLS = ["Read", "Write", "Bash"]


def create_client(project_dir: Path, model: str | None = None) -> ClaudeSDKClient:
    """
    Create a ClaudeSDKClient for running the agent in the given project directory.

    Args:
        project_dir: Working directory for the agent (files and bash run here).
        model: Optional model name; ignored if the SDK does not support it (set via env if needed).

    Returns:
        ClaudeSDKClient instance. Use async with client: ... then client.query(prompt).
    """
    opts = ClaudeAgentOptions(
        cwd=str(project_dir.resolve()),
        allowed_tools=DEFAULT_ALLOWED_TOOLS,
    )
    return ClaudeSDKClient(options=opts)
