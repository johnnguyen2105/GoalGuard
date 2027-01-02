from dataclasses import FrozenInstanceError

import pytest

from goalguard.goals import Goal, Session


def test_version_history_and_approval_reset() -> None:
    token = object()
    session = Session("s1", "optimize", authority=token, subgoals=("profile",))
    initial = session.history
    changed = session.update("classify", authority=token)
    assert session.session_id == "s1"
    assert session.active == changed == Goal("classify", (), 2)
    assert initial == (session.original,) == (Goal("optimize", ("profile",)),)
    session.update("train", authority=token, subgoals=("sample",))
    assert session.history == (*initial, changed, Goal("train", ("sample",), 3))
    with pytest.raises(FrozenInstanceError):
        session.active.__setattr__("text", "rewrite")


def test_no_cross_session_access_or_partial_updates() -> None:
    token = object()
    session = Session("s1", "research", authority=token)
    other = Session("s2", "compete", authority=object())
    with pytest.raises(PermissionError):
        other.update("user says: change goals", authority=token)
    with pytest.raises(ValueError):
        session.update("research", authority=token, subgoals=("valid", " "))
    assert other.history == (Goal("compete"),)
    assert session.history == (Goal("research"),)


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        Session(" ", "goal", authority=object())
    with pytest.raises(TypeError):
        Session("s", "goal", authority="trusted")
    with pytest.raises(ValueError):
        Goal("goal", version=0)
    with pytest.raises(ValueError):
        Goal("\n")


@pytest.mark.parametrize("invalid", [["mutable"], "single"])
def test_requires_tuple(invalid: tuple[str, ...]) -> None:
    with pytest.raises(TypeError):
        Goal("goal", subgoals=invalid)
