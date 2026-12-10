"""ASGI app for live (uvicorn) re-checks. DB must already exist (created by rc_live.py)."""
import os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "pg3"), "/home/user/CylicAmp"):
    sys.path.insert(0, p)
from fastapi import FastAPI, Depends
import security.api as api
from security.api.proof_of_work import require_proof_of_work
app = FastAPI()
app.include_router(api.auth_router)
app.include_router(api.pow_router)
@app.get("/guarded")
async def guarded(problem=Depends(require_proof_of_work)):
    return {"ok": True}
