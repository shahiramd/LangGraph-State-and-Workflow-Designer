"""Agent nodes. Each node reads state and returns only the fields it updates."""
import logging
import re
from typing import Any

from config import get_llm
from state import WorkflowState

logger = logging.getLogger(__name__)


def researcher_node(state: WorkflowState) -> dict[str, Any]:
    logger.info("Researcher node started")
    llm = get_llm()
    prompt = f"""You are a research assistant. Research the topic below using your model knowledge.
Topic: {state['topic']}
Provide key concepts, relevant facts, examples, context, and a concise summary.
Clearly flag uncertainty and do not invent citations or claim live web research.
Do not write the final article; return research notes only."""
    response = llm.invoke(prompt)
    evidence = str(response.content).strip()
    logger.info("Researcher node completed")
    return {"evidence": evidence, "status": "Research completed"}


def writer_node(state: WorkflowState) -> dict[str, Any]:
    logger.info("Writer node started")
    llm = get_llm()
    prompt = f"""You are a clear, professional writer. Write a well-structured article about the topic.
TOPIC: {state['topic']}
RESEARCH NOTES: {state['evidence']}
Requirements: title, introduction, logically organized body with headings, and conclusion.
Use the research notes, avoid unsupported claims, and explain concepts accessibly."""
    response = llm.invoke(prompt)
    draft = str(response.content).strip()
    logger.info("Writer node completed")
    return {"draft": draft, "status": "Draft completed"}


def reviewer_node(state: WorkflowState) -> dict[str, Any]:
    logger.info("Reviewer node started")
    llm = get_llm()
    prompt = f"""You are a quality reviewer evaluating a draft against its topic and research notes.
TOPIC: {state['topic']}
RESEARCH NOTES: {state['evidence']}
DRAFT: {state['draft']}
Evaluate factual consistency, relevance, clarity, organization, and completeness.
Give a score from 1 to 10. Format your response exactly as:
SCORE: <integer 1-10>
FEEDBACK:
<constructive, specific feedback>
VERDICT:
<brief verdict>"""
    response = llm.invoke(prompt)
    feedback = str(response.content).strip()
    match = re.search(r"SCORE\s*:\s*(10|[1-9])(?:\\.0+)?", feedback, re.IGNORECASE)
    score = int(match.group(1)) if match else 0
    if not match:
        logger.warning("Reviewer response did not contain a parseable score")
    logger.info("Reviewer node completed (score=%s)", score)
    return {
        "feedback": feedback,
        "score": score,
        "revision_count": state.get("revision_count", 0),
        "status": "Review completed",
    }
