"""Tests use a fake LLM so they do not require Ollama or network access."""
from graph import build_graph
import nodes


class FakeResponse:
    def __init__(self, content: str):
        self.content = content



class FakeLLM:
    def __init__(self):
        self.calls = 0

    def invoke(self, prompt: str):
        self.calls += 1
        if self.calls == 1:
            return FakeResponse("Research notes: concepts, facts, and examples.")
        if self.calls == 2:
            return FakeResponse("# Example Topic\\n\\nA draft with introduction, body, and conclusion.")
        return FakeResponse("SCORE: 8\\nFEEDBACK:\\nClear and relevant draft.\\nVERDICT:\\nGood quality.")


def test_graph_compiles():
    compiled = build_graph()
    assert compiled is not None
    assert compiled.get_graph() is not None


def test_workflow_reaches_final_state(monkeypatch):
    fake_llm = FakeLLM()
    monkeypatch.setattr(nodes, "get_llm", lambda: fake_llm)
    graph = build_graph()
    initial_state = {
        "topic": "Example Topic",
        "evidence": "",
        "draft": "",
        "feedback": "",
        "score": 0,
        "revision_count": 0,
        "status": "Started",
    }
    result = graph.invoke(initial_state)
    assert result["evidence"]
    assert result["draft"]
    assert result["feedback"]
    assert result["score"] == 8
    assert result["revision_count"] == 0
    assert result["status"] == "Review completed"
    assert fake_llm.calls == 3
