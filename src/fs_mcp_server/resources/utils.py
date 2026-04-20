from pathlib import Path

from fs_mcp_server.resources.exceptions import PathTraversalError


def resolve_safe_path(raw_path: str, allowed_root: Path) -> Path:
    if not allowed_root.exists():
        raise ValueError("Root folder not specified, exiting.")

    resolved = (allowed_root / raw_path).resolve()
    resolved_root = allowed_root.resolve()
    if not resolved.is_relative_to(resolved_root):
        raise PathTraversalError(f"Path '{raw_path}' escapes allowed root")

    return resolved
