import json

import pytest

from app.core.fusion import FusionEngine
from app.intelligence.context import ContextAnalysis

@pytest.fixture
def fusion(tmp_path):
    # Exercise the scoring algorithm without inventing a deployed policy.
    weights_path = tmp_path / "weights.json"
    weights_path.write_text(json.dumps({"default": {"toxicity": 1, "scam": 1, "threat": 1}}))
    thresholds_path = tmp_path / "thresholds.json"
    thresholds_path.write_text(json.dumps({
        "GLOBAL": {"block": 85, "review": 70, "warn": 50},
        "EU": {"block": 80, "review": 70, "warn": 50},
    }))
    return FusionEngine(weights_path, thresholds_path)


def test_fusion_aggregation(fusion):
    scores = {"toxicity": 70, "scam": 90, "threat": 10}
    ctx = ContextAnalysis(sarcasm_likelihood=0.0)
    result = fusion.aggregate_signals(scores, "GLOBAL", ctx, memory_modifier=5)
    assert 0 <= result.final_score <= 100
    assert result.breakdown["scam"] == 90


def test_sarcasm_reduces_score(fusion):
    scores = {"toxicity": 60, "scam": 10}
    ctx = ContextAnalysis(sarcasm_likelihood=0.9, toxicity_modifier=-20)
    with_ctx = fusion.aggregate_signals(scores, "GLOBAL", ctx)
    without = fusion.aggregate_signals(scores, "GLOBAL", None)
    assert with_ctx.final_score < without.final_score


def test_decision_thresholds(fusion):
    assert fusion.decide(90, "GLOBAL")[0] == "block"
    assert fusion.decide(75, "GLOBAL")[0] == "review"
    assert fusion.decide(55, "GLOBAL")[0] == "warn"
    assert fusion.decide(10, "GLOBAL")[0] == "allow"


def test_eu_stricter_block(fusion):
    decision_global, _ = fusion.decide(82, "GLOBAL")
    decision_eu, _ = fusion.decide(82, "EU")
    assert decision_eu == "block"
    assert decision_global == "review"


def test_update_thresholds_writes_to_loaded_file(fusion, tmp_path):
    fusion.update_thresholds("GLOBAL", {"block": 90})
    reloaded = FusionEngine(tmp_path / "weights.json", tmp_path / "thresholds.json")
    assert reloaded.decide(85, "GLOBAL")[0] == "review"
