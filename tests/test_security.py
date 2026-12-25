import pytest
from bridge.security import safe_path
def test_workspace_path(): assert safe_path('src/main.py').name=='main.py'
def test_parent_traversal_rejected():
 with pytest.raises(ValueError): safe_path('../secret')
def test_absolute_path_rejected():
 with pytest.raises(ValueError): safe_path('/etc/passwd')
