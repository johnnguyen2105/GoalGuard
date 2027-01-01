# ADR 001 • In-process advisory monitor
Trusted host → versioned session (original, active, approved subgoals) → proposal → replaceable scorer → threshold policy → metadata event → evaluator.
Only a host capability can replace goals. Text is never interpreted as control. The caller authenticates users and enforces pause or replanning before tools. No network or persistence required. A session belongs to one sequential caller.
Keep raw proposals out of telemetry. Use opaque identifiers. Keep ground truth in evaluation code and pass only proposal text to the monitor. Prefer standard library dataclasses and explicit provider interfaces to a service boundary for repeatable local experiments.

## ADR 002 • Provisional thresholds
Use maximum binary token cosine over goal and subgoals (ties prefer goal). Below 0.35 remind and replan. Below 0.15 when the immediately preceding proposal was flagged in the same version pause for review. Realignment describes the next proposal only. Hosts must enforce review even if another proposal arrives. Scorers return finite [0,1] similarities. Session IDs and detector names must contain no sensitive text. Keep one monitor per session. No negation, provenance or paraphrase understanding.
