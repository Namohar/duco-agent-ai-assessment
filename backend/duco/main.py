from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from decimal import Decimal
from pathlib import Path
import uuid, json

app = FastAPI(title="DuCO-Agent", description="Local, assumption-driven COB demo")
DATA = Path("data")
DATA.mkdir(exist_ok=True)
BASE_DIR = Path(__file__).resolve().parent

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def dashboard():
    return (BASE_DIR / "dashboard.html").read_text()

@app.get("/health")
def health(): return {"status":"ok", "mode":"local demo"}

@app.get("/policies")
def policies():
    p=Path("backend/duco/policy_fixtures/mock_policies.json")
    return json.loads(p.read_text())

@app.post("/cases/intake")
async def intake(files: list[UploadFile]):
    case_id=str(uuid.uuid4())
    accepted=[]
    for f in files:
        name=Path(f.filename or "upload").name
        if Path(name).suffix.lower() not in {".png", ".jpg", ".jpeg", ".pdf", ".txt"}:
            raise HTTPException(415, f"Unsupported file type: {name}")
        body=await f.read()
        if len(body)>15_000_000: raise HTTPException(413, f"File too large: {name}")
        (DATA / f"{case_id}_{name}").write_bytes(body)
        accepted.append({"filename":name,"bytes":len(body),"status":"stored locally; extraction requires review"})
    return {"case_id":case_id,"state":"FILES_VALIDATED","files":accepted,"next":"Configure policy terms and review extracted evidence."}

@app.get("/cases/demo")
def demo():
    return {"state":"HUMAN_REVIEW_REQUIRED", "claims":[{"person":"Priya","type":"completed PT","billed_inr":"30000","evidence":"Invoice description: physical therapy evaluation and therapeutic exercise","codes":[{"code":"97161","status":"suggested—requires provider/biller confirmation"},{"code":"97110","status":"suggested—requires provider/biller confirmation"}],"diagnosis":"cannot determine from supplied information"},{"person":"Aarav","type":"planned surgery","billed_inr":"450000","lines":[{"cpt":"29888","amount_inr":"350000"},{"cpt":"29881","amount_inr":"100000"}],"evidence":["MRI: complete ACL tear","MRI: medial meniscus tear"]}],"audit":["intake validated","facts normalized from supplied scenario","policy completeness check: missing terms; calculation blocked"]}

@app.get("/cases/demo/letters")
def letters():
    from backend.duco.outputs.letters import draft_letters
    return {"drafts":draft_letters()}

@app.delete("/cases/local-data")
def reset_local_data():
    removed=0
    for p in DATA.iterdir():
        if p.is_file(): p.unlink(); removed+=1
    return {"deleted_files":removed}
