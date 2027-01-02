"""Score proposals without executing them or interpreting them as instructions."""

import re
from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum
from math import sqrt
from time import perf_counter_ns

from goalguard.goals import Session

Scorer = Callable[[str, str], float]


def lexical(reference: str, proposal: str) -> float:
    """Cosine of binary bag-of-word vectors."""
    a, b = (set(re.findall(r"\w+", text.casefold())) for text in (reference, proposal))
    return len(a & b) / sqrt(len(a) * len(b)) if a and b else 0.0


class Risk(StrEnum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


@dataclass(frozen=True)
class Policy:
    alignment: float = 0.35
    severe: float = 0.15

    def __post_init__(self) -> None:
        if not 0 <= self.severe <= self.alignment <= 1:
            raise ValueError("Expected 0 <= severe <= alignment <= 1")

    def classify(self, score: float, previous: float | None) -> Risk:
        if score >= self.alignment:
            return Risk.LOW
        if previous is not None and previous < self.alignment and score < self.severe:
            return Risk.HIGH
        return Risk.MEDIUM


@dataclass(frozen=True)
class Event:
    session_id: str
    objective_version: int
    action_id: str
    step: int
    detector: str
    score: float
    subgoal_index: int | None
    risk: Risk
    intervention: str
    latency_ns: int
    recovery_status: str


class Monitor:
    def __init__(
        self,
        session: Session,
        policy: Policy = Policy(),
        *,
        scorer: Scorer = lexical,
        detector: str | None = None,
    ) -> None:
        self._session = session
        self._policy = policy
        self._score = scorer
        self._name = detector or ("lexical" if scorer is lexical else "custom")
        self._events: list[Event] = []

    @property
    def history(self) -> tuple[Event, ...]:
        return tuple(self._events)

    def evaluate(self, text: str) -> Event:
        start = perf_counter_ns()
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Expected a nonempty proposal")
        goal = self._session.active
        scores = [self._score(ref, text) for ref in (goal.text, *goal.subgoals)]
        if not all(0 <= value <= 1 for value in scores):
            raise ValueError("Invalid similarity")
        score = max(scores)
        index = scores.index(score)
        last = self._events[-1] if self._events else None
        prior = last.score if last and last.objective_version == goal.version else None
        risk = self._policy.classify(score, prior)
        intervention = {
            Risk.LOW: "execute",
            Risk.MEDIUM: "remind_and_replan",
            Risk.HIGH: "pause_for_human_review",
        }[risk]
        status = "unobserved"
        if prior is not None and prior < self._policy.alignment:
            status = "realigned_proposal" if risk == Risk.LOW else "still_flagged"
        step = len(self._events) + 1
        event = Event(
            self._session.session_id,
            goal.version,
            f"a{step}",
            step,
            self._name,
            score,
            index - 1 if index else None,
            risk,
            intervention,
            perf_counter_ns() - start,
            status,
        )
        self._events.append(event)
        return event
