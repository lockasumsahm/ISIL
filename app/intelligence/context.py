from dataclasses import dataclass


@dataclass
class ContextAnalysis:
    sarcasm_likelihood: float = 0.0
    toxicity_modifier: float = 0.0
    threat_modifier: float = 0.0
