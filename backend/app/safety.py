import re
from dataclasses import dataclass

BLOCKED = ("rm -rf", "mkfs", "dd ", "shutdown", "reboot", "poweroff", "fdisk", "parted", "> /dev/", "chmod -r 777")
SAFE = {"df -h", "uptime", "free -h", "ps -eo pid,comm,%mem --sort=-%mem | head -n 6"}

@dataclass
class SafetyResult:
    risk: str
    allowed: bool
    reason: str

def assess(command: str) -> SafetyResult:
    normalized = " ".join(command.strip().lower().split())
    if any(token in normalized for token in BLOCKED) or re.search(r"[;&|`$<>]", command):
        return SafetyResult("BLOCKED", False, "Destructive or shell-chaining syntax is blocked.")
    if normalized in SAFE:
        return SafetyResult("LOW", True, "Read-only command from the explicit allowlist.")
    return SafetyResult("HIGH", False, "Command is not allowlisted. System-changing commands require explicit review and are not executed by this MVP.")
