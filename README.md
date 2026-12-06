# DuCO-Agent

Local demo for transparent coordination-of-benefits (COB) scenarios for fictional members Priya and Aarav Sen. All policy values are editable mock assumptions; results are simulations, not insurer decisions.

## Run

Requires Python 3.11+. From the repository root:

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.duco.main:app --reload
```

Open http://127.0.0.1:8000/docs. The API runs without paid services or credentials. Example inputs may be placed in `demo_inputs/`; supported formats are PNG/JPG/PDF/TXT. `.env.example` documents optional integrations.

## Architecture

```mermaid
flowchart LR
 U[Local uploads] --> I[Intake validation] --> E[Deterministic demo extractors]
 E --> V[Evidence validation] --> O[Stateful orchestrator]
 O --> P[Editable mock policy fixtures] --> C[Deterministic COB calculator]
 C --> R[Validation and human review] --> X[Ledger, draft letters, audit]
```

COB flow: `Billed amount → primary adjudication → secondary consideration (only when explicitly configured) → estimated member responsibility`.

## Assumptions and limitations

Fixtures are explicitly synthetic and incomplete by default. Missing terms block a definitive estimate. No birthday rule is used. Candidate codes are suggestions requiring provider/biller confirmation; no diagnosis is inferred for Priya. The included extraction adapter preserves source text and can be replaced with local OCR or an optional multimodal adapter. No insurer API is contacted. Letters are drafts, not authorization or payment guarantees.
