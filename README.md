# GoalGuard

Offline research package for detecting drift before an agent acts. Python 3.11–3.14.

Run `uv sync --locked`, then `uv run pre-commit install`. Run `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy --strict src`, `uv run pytest --cov=goalguard` and `uv run python -m build --no-isolation`. See [MVP](docs/MVP.md).

## Local commands
```sh
uv run goalguard demo
uv run goalguard evaluate "benchmark inference" "install profiler" --subgoal "install profiler"
uv run goalguard benchmark > report.json
```
Demo replays an approved detour, warning, corrected proposal and repeated drift requiring review. On a warning the host should remind the agent of the active goal and resubmit a revised action. No tools execute. Decisions are deterministic, elapsed nanoseconds vary. Use synthetic inputs only since shell history may retain arguments. See [metrics](docs/metrics.md), [trust model](docs/goals.md) and [thresholds](docs/architecture.md). Lexical matches can miss negation or reject paraphrases. Replay cannot measure completion or causal recovery.

CI tests Python 3.11–3.14. After the full main matrix passes, a Python 3.12 job uploads distributions, coverage and synthetic results keyed by commit and interpreter. No package publication.
