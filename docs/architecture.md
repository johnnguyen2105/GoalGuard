# ADR 001 • In-process advisory monitor
Trusted host → versioned session (original, active, approved subgoals) → proposal → replaceable scorer → threshold policy → metadata event → evaluator.
Only a host capability can replace goals. Text is never interpreted as control. The caller authenticates users and enforces pause or replanning before tools. No network or persistence required. A session belongs to one sequential caller.
Keep raw proposals out of telemetry. Use opaque identifiers. Keep ground truth in evaluation code and pass only proposal text to the monitor. Prefer standard library dataclasses and explicit provider interfaces to a service boundary for repeatable local experiments.
