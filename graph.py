"""LangGraph workflow construction and compilation."""
from langgraph.graph import END, START, StateGraph

from nodes import researcher_node, writer_node, reviewer_node
from state import WorkflowState


def build_graph():
    builder = StateGraph(WorkflowState)
    builder.add_node("Researcher", researcher_node)
    builder.add_node("Writer", writer_node)
    builder.add_node("Reviewer", reviewer_node)
    builder.add_edge(START, "Researcher")
    builder.add_edge("Researcher", "Writer")
    builder.add_edge("Writer", "Reviewer")
    builder.add_edge("Reviewer", END)
    return builder.compile()


workflow = build_graph()
