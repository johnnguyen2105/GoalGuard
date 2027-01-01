# Trusted session boundary

Create a fresh capability per session in the host. Pass an opaque, non-sensitive identifier for telemetry. The host authenticates each user change before calling update.

```python
from goalguard.goals import Session

key = object()
session = Session("s1", "Optimize inference", authority=key, subgoals=("Profile GPU",))
session.update("Compare image models", authority=key)
assert session.active.version == 2 and not session.active.subgoals
```

The snapshot returned by history persists in memory and contains potentially sensitive text. Avoid exporting it. Every approved update replaces all subgoals and increments the version even if the text repeats. Reset detector state on version changes.

This is an in-process control API for a sequential caller. Keep the capability, session internals and executable Python access away from untrusted agents. Accept proposals as data only. Identity checks cannot secure a process against arbitrary code execution.
