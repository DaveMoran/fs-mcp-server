import os
from pathlib import Path

FS_MCP_ROOT = os.getenv("FS_MCP_ROOT")


def get_allowed_root() -> Path:
    if not FS_MCP_ROOT:
        raise Exception("Allowed Root not defined")
    allowed_root = Path(FS_MCP_ROOT)
    return allowed_root
