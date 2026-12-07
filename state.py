"""Typed shared state for the Researcher -> Writer -> Reviewer graph."""
from typing import TypedDict


class WorkflowState(TypedDict):
    topic: str
    evidence: str
    draft: str
    feedback: str
    score: int
    revision_count: int
    status: str
