import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from triage_agent.schemas import TicketRequest, TriageDecision

load_dotenv()


async def classify_ticket(ticket: TicketRequest) -> TriageDecision:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_key_here":
        raise RuntimeError("Missing valid GEMINI_API_KEY in .env")

    client = genai.Client(api_key=api_key)
    prompt = (
        "Classify this incoming support ticket accurately.\n"
        f"Ticket ID: {ticket.ticket_id}\n"
        f"Subject: {ticket.subject}\n"
        f"Body: {ticket.body}"
    )

    response = await client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TriageDecision,
            temperature=0.1,
        ),
    )

    decision = TriageDecision.model_validate_json(response.text)

    # Deterministic guardrail: low confidence always routes to human review
    if decision.confidence < 0.75:
        decision.needs_human_review = True

    return decision
