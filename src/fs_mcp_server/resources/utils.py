from pathlib import Path


def resolve_safe_path(raw_path: str, allowed_root: Path) -> Path:
    if not allowed_root:
        raise ValueError("Root folder not specified, exiting.")

    resolved = (allowed_root / raw_path).resolve()
    if not str(resolved).startswith(str(allowed_root.resolve())):
        raise PermissionError(f"Path '{raw_path}' escapes allowed root")
    return resolved
