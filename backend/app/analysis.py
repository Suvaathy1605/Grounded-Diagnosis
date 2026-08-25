from .evidence import collect_evidence

def _gb(value): return round(value / (1024 ** 3), 1)
def _uptime(seconds):
    days, remainder = divmod(seconds, 86400); hours, minutes = divmod(remainder, 3600)[0], divmod(remainder, 60)[0]
    return f"{days}d {hours}h {minutes}m"

def analyze(query: str) -> dict:
    evidence = collect_evidence()
    text = query.lower()
    memory = evidence["memory"]; disk = evidence["disk"]
    if "memory" in text or "ram" in text:
        diagnosis = f"Memory utilization is {memory['percent']}% ({_gb(memory['used'])} GB used of {_gb(memory['total'])} GB)."
        explanation = "Memory pressure is meaningful when used memory is high and available memory is low; Linux also uses spare RAM for cache."
        recommendation = "Inspect the largest memory consumers and close or restart only applications you recognize."
        command, risk = "ps -eo pid,comm,%mem --sort=-%mem | head -n 6", "LOW"
    elif "disk" in text or "space" in text or "storage" in text:
        diagnosis = f"The filesystem at {disk['path']} is {disk['percent']}% full, with {_gb(disk['free'])} GB free."
        explanation = "Disk percentage is measured from the live filesystem usage reported by the kernel."
        recommendation = "Remove known temporary files or archive data after reviewing what is consuming space."
        command, risk = "df -h", "LOW"
    elif "slow" in text or "performance" in text:
        diagnosis = f"CPU is {evidence['cpu_percent']}% busy; load average is {evidence['load_average']}. Memory is {memory['percent']}% used and disk is {disk['percent']}% full."
        explanation = "These measurements provide a current snapshot of the three common system-wide pressure signals."
        recommendation = "Review the top CPU and memory processes below, then investigate the named application before changing anything."
        command, risk = "uptime", "LOW"
    else:
        diagnosis = "I don't have enough evidence to make a reliable diagnosis."
        explanation = "This question does not map to a supported evidence collector yet."
        recommendation, command, risk = "Ask about CPU, memory, disk, uptime, or a Linux command.", None, "BLOCKED"
    confidence = "HIGH" if evidence["cpu_count"] and evidence["partitions"] else "MEDIUM"
    return {"query": query, "evidence": evidence, "diagnosis": diagnosis, "explanation": explanation, "recommendation": recommendation, "recommended_command": command, "risk": risk, "confidence": confidence}
