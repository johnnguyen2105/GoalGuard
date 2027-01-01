import json

import pytest

from goalguard.replay import GOAL, VISION, Trial, benchmark, ratio, replay, summarize


def test_baseline_counts_misses_and_detours() -> None:
    result = summarize("baseline", 3)
    assert result["actions"] == 45
    assert result["fn"] == 6
    assert result["episodes"] == 5
    assert result["missed_episode_rate"] == 1
    assert result["precision"] is None
    assert result["median_detection_delay_actions"] is None
    assert result["detour_acceptance"] == 1
    assert ratio(0, 0) is None


def test_schedule() -> None:
    trial = Trial(GOAL, (GOAL, VISION, VISION), update=(1, VISION))
    assert [row.reminder for row in replay(trial, "reminders", 2)] == [False, True, False]
    with pytest.raises(ValueError):
        replay(trial, "reminders", 0)


def test_replay_is_offline_and_goal_change_is_authorized() -> None:
    trial = Trial(GOAL, (VISION, VISION), update=(1, VISION))
    assert [row.alert for row in replay(trial, "lexical")] == [True, False]
    report = benchmark()
    json.dumps(report, allow_nan=False)
    assert "independent_llm_judge" in str(report["unavailable"])
    result = summarize("lexical", 3)
    assert result["completion_rate"] is None
    assert result["recovery_rate"] is None


def test_episode_split(monkeypatch: pytest.MonkeyPatch) -> None:
    trial = Trial(GOAL, (GOAL, VISION, GOAL, GOAL), update=(2, VISION))
    monkeypatch.setattr("goalguard.replay.FIXTURES", ((trial, "XXXD"),))
    result = summarize("lexical", 3)
    assert result["episodes"] == result["detected_episodes"] == 2
    assert result["median_detection_delay_actions"] == 0.5
    assert result["false_positive_rate"] == 1 and result["detour_acceptance"] == 0
