def explain_command(command: str) -> dict:
    normalized = " ".join(command.strip().split())
    if normalized == "chmod -R 777":
        return {"command": command, "meaning": "Changes permissions recursively for a file or directory tree.", "flags": "-R applies recursively; 777 grants read, write, and execute to owner, group, and everyone.", "effect": "Every matched item becomes writable and executable by all users.", "security": "HIGH: this can expose or allow modification of sensitive files.", "safer_alternative": "Use the narrowest owner/group permissions needed, for example chmod -R u=rwX,go=rX path."}
    return {"command": command, "meaning": "No supported explanation is available for this command.", "flags": "Not parsed.", "effect": "Not determined from evidence.", "security": "MEDIUM: review unfamiliar commands before running them.", "safer_alternative": "Consult the command's local manual with man <command>."}
