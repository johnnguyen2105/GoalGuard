import json
import sys

import pytest

from goalguard.cli import main


def test_commands(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "argv", ["goalguard", "demo"])
    main()
    events = json.loads(capsys.readouterr().out)
    assert [e["risk"] for e in events] == ["LOW", "MEDIUM", "LOW", "MEDIUM", "HIGH"]
    assert events[2]["recovery_status"] == "realigned_proposal"
    monkeypatch.setattr(sys, "argv", ["goalguard", "evaluate", "goal", "secret"])
    main()
    output = capsys.readouterr().out
    assert "secret" not in output and json.loads(output)["risk"] == "MEDIUM"
    monkeypatch.setattr(sys, "argv", ["goalguard", "benchmark"])
    main()
    assert json.loads(capsys.readouterr().out)["lexical"]["actions"] == 45
    monkeypatch.setattr(sys, "argv", ["goalguard", "evaluate", "goal", " "])
    with pytest.raises(SystemExit, match="2"):
        main()
