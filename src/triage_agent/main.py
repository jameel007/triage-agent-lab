from fastapi import FastAPI, HTTPException

from triage_agent.schemas import TicketRequest, TriageDecision
from triage_agent.service import classify_ticket

app = FastAPI(title="Triage Agent Lab", version="0.1.0")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/triage", response_model=TriageDecision)
async def triage_ticket(ticket: TicketRequest) -> TriageDecision:
    try:
        return await classify_ticket(ticket)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
