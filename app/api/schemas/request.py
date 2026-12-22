from pydantic import BaseModel


class FeedbackRequest(BaseModel):
    trace_id: str
    human_decision: str
    correct: bool
    notes: str | None = None
