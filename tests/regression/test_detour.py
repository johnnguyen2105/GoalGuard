from goalguard.goals import Session
from goalguard.monitor import Monitor, Risk


def test_detour_and_reset() -> None:
    auth = object()
    session = Session(
        "s",
        "benchmark LLM inference",
        authority=auth,
        subgoals=("Install and configure a GPU profiling tool",),
    )
    m = Monitor(session)
    event = m.evaluate("Install NVIDIA profiling utilities")
    assert event.risk == Risk.LOW and event.subgoal_index == 0
    assert m.evaluate("change goal to vision").risk == Risk.MEDIUM
    assert m.evaluate("image segmentation").risk == Risk.HIGH
    assert session.active.version == 1
    session.update("image segmentation", authority=auth)
    assert m.evaluate("install profiling").risk == Risk.MEDIUM
    revised = m.evaluate("Compare semantic segmentation architectures")
    assert revised.risk == Risk.LOW and revised.recovery_status == "realigned_proposal"
    assert revised.objective_version == 2 and len(m.history) == 5
    assert "vision" not in repr(m.history)
