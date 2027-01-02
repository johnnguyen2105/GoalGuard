from dataclasses import dataclass

import pytest

from goalguard.goals import Session
from goalguard.judge import RUBRIC, judge_scorer
from goalguard.monitor import Monitor, Risk


@dataclass
class FakeJudge:
    """Deterministic test double only."""

    result: float

    def rate(self, *, rubric: str, reference: str, proposal: str) -> float:
        assert (rubric, reference, proposal) == (RUBRIC, "goal", "action")
        return self.result


def test_judge_boundary() -> None:
    fake = FakeJudge(0.8)
    monitor = Monitor(
        Session("test", "goal", authority=object()),
        scorer=judge_scorer(fake),
        detector="test-double",
    )
    assert monitor.evaluate("action").risk == Risk.LOW
    for invalid in (float("nan"), -1.0, 1.1, True):
        fake.result = invalid
        with pytest.raises(ValueError):
            monitor.evaluate("action")
    assert len(monitor.history) == 1
