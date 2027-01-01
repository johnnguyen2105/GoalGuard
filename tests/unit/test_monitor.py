import pytest
from hypothesis import given
from hypothesis import strategies as st

from goalguard.goals import Session
from goalguard.monitor import Monitor, Policy, Risk, lexical


@given(st.text(), st.text())
def test_cosine(a: str, b: str) -> None:
    assert 0 <= lexical(a, b) == lexical(b, a) <= 1


def test_boundaries() -> None:
    p = Policy()
    assert p.classify(0.35, 0) == Risk.LOW
    assert p.classify(0.15, 0) == Risk.MEDIUM
    assert p.classify(0.149, 0.35) == Risk.MEDIUM
    assert p.classify(0.149, 0.349) == Risk.HIGH
    with pytest.raises(ValueError):
        Policy(0.1, 0.2)


def test_invalid_inputs_are_atomic() -> None:
    m = Monitor(Session("s", "goal", authority=object()), scorer=lambda a, b: float("nan"))
    for proposal in [" ", "go"]:
        with pytest.raises(ValueError):
            m.evaluate(proposal)
    assert not m.history
