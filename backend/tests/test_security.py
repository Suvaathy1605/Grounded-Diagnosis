import sys
sys.path.insert(0, "backend")
from app.safety import assess

def test_destructive_commands_are_blocked():
    assert assess("rm -rf /").allowed is False
    assert assess("echo ok; rm file").risk == "BLOCKED"

def test_unknown_commands_are_not_executable():
    result = assess("curl example.com")
    assert result.allowed is False
    assert result.risk == "HIGH"

def test_read_only_allowlist():
    assert assess("df -h").allowed is True
