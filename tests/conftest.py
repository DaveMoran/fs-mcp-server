import os
from pathlib import Path

import pytest


@pytest.fixture
def temp_project(tmp_path: Path) -> Path:
    """Create a temporary project structure for testing."""
    os.environ["FS_MCP_ROOT"] = str(tmp_path)

    # Create directories
    (tmp_path / "src").mkdir()
    (tmp_path / "tests").mkdir()
    (tmp_path / ".venv" / "lib").mkdir(parents=True)
    (tmp_path / "__pycache__").mkdir()
    (tmp_path / ".git" / "objects").mkdir(parents=True)

    # Create Python files
    (tmp_path / "src" / "main.py").write_text("print('hello')")
    (tmp_path / "src" / "utils.py").write_text("def helper(): pass")
    (tmp_path / "tests" / "test_main.py").write_text("def test_main(): pass")

    # Create non-Python files
    (tmp_path / "README.md").write_text("# Project")
    (tmp_path / "config.json").write_text("{}")

    # Create files in ignored directories
    (tmp_path / ".venv" / "lib" / "module.py").write_text("# venv file")
    (tmp_path / "__pycache__" / "main.cpython-312.pyc").write_bytes(b"cache")
    (tmp_path / ".git" / "objects" / "abc123").write_bytes(b"git object")

    # Create .gitignore
    (tmp_path / ".gitignore").write_text("*.pyc\n__pycache__/\n.env\n# comment\n\n")

    return tmp_path
