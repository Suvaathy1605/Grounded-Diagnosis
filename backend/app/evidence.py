import os
import platform
import time
from datetime import datetime, timezone
from pathlib import Path
import psutil

def _process(item: psutil.Process, kind: str) -> dict:
    try:
        value = item.cpu_percent(None) if kind == "cpu" else item.memory_percent()
        return {"pid": item.pid, "name": item.name(), "value": round(value, 1), "user": item.username()}
    except (psutil.Error, OSError):
        return {"pid": item.pid, "name": "unavailable", "value": 0, "user": "unknown"}

def collect_evidence() -> dict:
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(os.getcwd())
    processes = list(psutil.process_iter(["name", "username"]))
    for process in processes:
        try:
            process.cpu_percent(None)
        except psutil.Error:
            pass
    time.sleep(0.08)
    cpu_processes = sorted((_process(p, "cpu") for p in processes), key=lambda x: x["value"], reverse=True)[:5]
    memory_processes = sorted((_process(p, "memory") for p in processes), key=lambda x: x["value"], reverse=True)[:5]
    partitions = []
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
            partitions.append({"device": part.device, "mountpoint": part.mountpoint, "fstype": part.fstype, "total": usage.total, "used": usage.used, "free": usage.free, "percent": usage.percent})
        except (OSError, psutil.Error):
            continue
    return {
        "collected_at": datetime.now(timezone.utc).isoformat(), "hostname": platform.node(),
        "platform": platform.platform(), "cpu_percent": round(psutil.cpu_percent(interval=0.15), 1),
        "cpu_count": psutil.cpu_count(), "load_average": [round(x, 2) for x in os.getloadavg()] if hasattr(os, "getloadavg") else [],
        "memory": {"total": memory.total, "used": memory.used, "available": memory.available, "percent": memory.percent},
        "disk": {"path": os.getcwd(), "total": disk.total, "used": disk.used, "free": disk.free, "percent": disk.percent},
        "partitions": partitions, "uptime_seconds": int(time.time() - psutil.boot_time()),
        "top_cpu_processes": cpu_processes, "top_memory_processes": memory_processes,
    }
