from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import QueryRequest, SearchRequest, ExplainRequest, ExecuteRequest
from .evidence import collect_evidence
from .analysis import analyze
from .search import search_files
from .explain import explain_command
from .safety import assess

app = FastAPI(title="GROUNDed Diagnosis", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
def health(): return {"status": "ok", "service": "grounded-diagnosis"}

@app.get("/api/system")
def system(): return collect_evidence()

@app.post("/api/query")
def query(request: QueryRequest): return analyze(request.query)

@app.post("/api/search")
def search(request: SearchRequest): return search_files(request.query, request.root)

@app.post("/api/explain")
def explain(request: ExplainRequest): return {**explain_command(request.command), "risk": assess(request.command).risk}

@app.post("/api/execute")
def execute(request: ExecuteRequest):
    safety = assess(request.command)
    if not safety.allowed or not request.confirmed:
        return {"executed": False, "risk": safety.risk, "reason": safety.reason}
    # The allowlist contains read-only commands only; shell=True is intentionally never used.
    import subprocess
    # Map approved strings to fixed argv; never pass user text through a shell.
    commands = {"df -h": ["df", "-h"], "uptime": ["uptime"], "free -h": ["free", "-h"]}
    if request.command.strip() not in commands:
        return {"executed": False, "risk": "HIGH", "reason": "Approved command has no fixed execution mapping."}
    args = commands[request.command.strip()]
    result = subprocess.run(args, capture_output=True, text=True, timeout=5, check=False)
    return {"executed": True, "risk": safety.risk, "output": (result.stdout or result.stderr)[:4000], "return_code": result.returncode}
