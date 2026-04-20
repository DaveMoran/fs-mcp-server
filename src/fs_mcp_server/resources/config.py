import os
from pathlib import Path


def get_allowed_root() -> Path:
    FS_MCP_ROOT = os.getenv("FS_MCP_ROOT")
    if not FS_MCP_ROOT:
        raise Exception("Allowed Root not defined")
    return Path(FS_MCP_ROOT)
