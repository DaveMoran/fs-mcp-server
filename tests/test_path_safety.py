from pathlib import Path

import pytest

import os

from fs_mcp_server.resources.config import get_allowed_root
from fs_mcp_server.resources.exceptions import PathTraversalError
from fs_mcp_server.resources.utils import resolve_safe_path


def test_valid_path(temp_project: Path) -> None:
    safe_path = resolve_safe_path("src", get_allowed_root())

    assert safe_path


def test_invalid_path(temp_project: Path) -> None:
    with pytest.raises(FileNotFoundError, match="specified path"):
        resolve_safe_path("abc123", get_allowed_root())


def test_path_traversal_attempt(temp_project: Path) -> None:
    with pytest.raises(PathTraversalError, match="escapes allowed root"):
        resolve_safe_path("../tests", get_allowed_root())


def test_symlink_escape_attempt(temp_project: Path) -> None:
    symlink = temp_project / "escape_link"
    symlink.symlink_to("/tmp")

    with pytest.raises(PathTraversalError, match="escapes allowed root"):
        resolve_safe_path("escape_link", get_allowed_root())


def test_path_outside_root(temp_project: Path) -> None:
    with pytest.raises(PathTraversalError, match="escapes allowed root"):
        resolve_safe_path("/Users/", get_allowed_root())
