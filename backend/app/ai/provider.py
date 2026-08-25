from abc import ABC, abstractmethod

class AIProvider(ABC):
    """Provider boundary for optional Ollama/open-source reasoning."""
    @abstractmethod
    def generate(self, prompt: str, evidence: dict) -> str: ...

class DeterministicProvider(AIProvider):
    def generate(self, prompt: str, evidence: dict) -> str:
        return "Reasoning is generated from the validated evidence snapshot."
