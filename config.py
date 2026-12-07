"""Ollama model configuration."""
import os
from langchain_ollama import ChatOllama


def get_llm() -> ChatOllama:
    """Create a local Ollama chat model; values may be overridden by env vars."""
    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=float(os.getenv("OLLAMA_TEMPERATURE", "0.3")),
    )
