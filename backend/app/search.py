import os
import time
from pathlib import Path

def search_files(query: str, root: str | None = None) -> dict:
    text = query.lower(); base = Path(root or Path.home()).expanduser().resolve()
    if not base.is_dir(): return {"query": query, "results": [], "scanned_root": str(base), "error": "Search root is not a directory."}
    results = []; size_match = None
    import re
    match = re.search(r"(?:larger|over)\s+(\d+(?:\.\d+)?)\s*(kb|mb|gb)", text)
    if match: size_match = float(match.group(1)) * {"kb": 1024, "mb": 1024**2, "gb": 1024**3}[match.group(2)]
    for current, dirs, files in os.walk(base, topdown=True):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", ".cache", "proc", "sys", "dev"} and not d.startswith(".")]
        for name in files:
            path = Path(current) / name
            try:
                stat = path.stat()
                wanted = ("pdf" in text and path.suffix.lower() == ".pdf") or ("recent" in text and stat.st_mtime >= time.time() - 7 * 86400) or (not any(k in text for k in ("pdf", "recent", "larger", "over")) and text.strip() in name.lower()) or (size_match is not None and stat.st_size > size_match)
                if wanted: results.append({"path": str(path), "size": stat.st_size, "modified": stat.st_mtime})
            except OSError: continue
            if len(results) >= 100: return {"query": query, "results": results, "scanned_root": str(base)}
    return {"query": query, "results": results, "scanned_root": str(base)}
