from pathlib import Path

from fs_mcp_server.resources.exceptions import PathTraversalError


def resolve_safe_path(raw_path: str, allowed_root: Path) -> Path:
    if not allowed_root:
        raise ValueError("Root folder not specified, exiting.")

    resolved = (allowed_root / raw_path).resolve()
    if not str(resolved).startswith(str(allowed_root.resolve())):
        raise PathTraversalError(f"Path '{raw_path}' escapes allowed root")
    
    if not resolved.exists():
        raise FileNotFoundError(f"The specified path does not exist: {resolved}")
    return resolved
