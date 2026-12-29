from typing import Literal

from pydantic import BaseModel, Field


class TicketRequest(BaseModel):
    ticket_id: str = Field(..., min_length=1, examples=["INC-1042"])
    subject: str = Field(..., min_length=3)
    body: str = Field(..., min_length=5)


class TriageDecision(BaseModel):
    category: Literal["billing", "access", "bug", "feature_request", "other"]
    priority: Literal["high", "medium", "low"]
    confidence: float = Field(..., ge=0.0, le=1.0)
    needs_human_review: bool
    summary: str = Field(..., max_length=200)
