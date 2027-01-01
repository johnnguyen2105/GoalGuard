"""Versioned objectives for a single trusted host."""

from dataclasses import dataclass


def _validate_text(value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonblank text")


@dataclass(frozen=True, slots=True)
class Goal:
    text: str
    subgoals: tuple[str, ...] = ()
    version: int = 1

    def __post_init__(self) -> None:
        _validate_text(self.text)
        if not isinstance(self.subgoals, tuple):
            raise TypeError("Expected a tuple of approved subgoals")
        for item in self.subgoals:
            _validate_text(item)
        if type(self.version) is not int or self.version < 1:
            raise ValueError("Version must be a positive integer")


class Session:
    """Keep one immutable snapshot per authorized objective change."""

    def __init__(
        self,
        session_id: str,
        text: str,
        *,
        authority: object,
        subgoals: tuple[str, ...] = (),
    ) -> None:
        _validate_text(session_id)
        if type(authority) is not object:
            raise TypeError("Create a fresh capability with object()")
        self._authority = authority
        self._session_id = session_id
        self._history = [Goal(text, subgoals)]

    @property
    def session_id(self) -> str:
        return self._session_id

    @property
    def history(self) -> tuple[Goal, ...]:
        return tuple(self._history)

    @property
    def original(self) -> Goal:
        return self._history[0]

    @property
    def active(self) -> Goal:
        return self._history[-1]

    def update(self, text: str, *, authority: object, subgoals: tuple[str, ...] = ()) -> Goal:
        """Replace all approvals atomically after checking the host capability."""
        if authority is not self._authority:
            raise PermissionError("Unauthorized objective change")
        goal = Goal(text, subgoals, self.active.version + 1)
        self._history.append(goal)
        return goal
