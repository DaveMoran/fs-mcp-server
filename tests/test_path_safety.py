import pytest

import os

from fs_mcp_server.resources.config import get_allowed_root
from fs_mcp_server.resources.exceptions import PathTraversalError
from fs_mcp_server.resources.utils import resolve_safe_path

def test_valid_path():
  valid_path = 'tests'
  safe_path = resolve_safe_path(valid_path, get_allowed_root())

  assert safe_path

def test_invalid_path():
  invalid_path = 'abc123'

  with pytest.raises(FileNotFoundError, match="specified path"):
    resolve_safe_path(invalid_path, get_allowed_root())


def test_path_traversal_attempt():
  path_traversal = '../tests'

  with pytest.raises(PathTraversalError, match="escapes allowed root"):
    resolve_safe_path(path_traversal, get_allowed_root())

def test_symlink_escape_attempt():
  pass

def test_path_outside_root():
  absolute_path = '/Users/'

  with pytest.raises(PathTraversalError, match="escapes allowed root"):
    resolve_safe_path(absolute_path, get_allowed_root())