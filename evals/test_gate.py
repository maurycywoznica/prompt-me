#!/usr/bin/env python3
"""Self-check of the gate script: python3 evals/test_gate.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

GATE = Path(__file__).resolve().parent.parent / "skills/productivity/prompt-me/scripts/gate.py"
PROMPT = """## O — Cel
Napisz listę 5 pomysłów na obiad. Gotowe, gdy każdy ma czas przygotowania.

## C — Kontekst
Dwie dorosłe osoby, bez ryb.
"""


def gate(command, workdir):
    run = subprocess.run([sys.executable, str(GATE), command, "rocket", str(workdir)],
                         capture_output=True, text=True)
    return run.returncode, run.stdout


def review(workdir, fail=(), quote="Dwie dorosłe osoby, bez ryb."):
    rules = (workdir / "rules.md").read_text(encoding="utf-8")
    verdicts = []
    for line in rules.splitlines():
        if line.startswith("## ") and "field_id:" in line:
            rule_id, field = line[3:].split(" | field_id: ")
            verdicts.append({"rule_id": rule_id, "field_id": field.split('"')[1], "quotes": [quote],
                             "searched_in": [], "reason": "test",
                             "verdict": "fail" if rule_id in fail else "pass"})
    (workdir / "review.json").write_text(json.dumps({"verdicts": verdicts}), encoding="utf-8")


with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    (d / "prompt.md").write_text(PROMPT, encoding="utf-8")

    code, out = gate("prepare", d)
    assert code == 0 and "READY FOR REVIEW" in out, out
    rules_md = (d / "rules.md").read_text(encoding="utf-8")
    assert "GOAL-1" in rules_md and "CONTEXT-1" in rules_md and "ROLE-1" not in rules_md, "rules follow filled fields"
    assert str(d.resolve() / "review.json") in (d / "review-task.md").read_text(encoding="utf-8")

    review(d)
    code, out = gate("check", d)
    assert code == 0 and "RESULT: PASS" in out, out

    review(d, fail={"GOAL-2"})
    code, out = gate("check", d)
    assert code == 0 and "RESULT: FAIL" in out and "GOAL-2" in out, out

    review(d, fail={"AUDIENCE-1", "HANDOFF-3"})  # warnings do not block
    code, out = gate("check", d)
    assert code == 0 and "warnings: 1" in out, out

    review(d, quote="tego nie ma w prompcie")
    code, out = gate("check", d)
    assert code == 2 and "quote is not in the prompt" in out, out

    review(d)
    data = json.loads((d / "review.json").read_text(encoding="utf-8"))
    data["verdicts"][0]["quotes"] = "zmyślone"
    data["cold_run"] = ["not an object"]
    (d / "review.json").write_text(json.dumps(data), encoding="utf-8")
    code, out = gate("check", d)
    assert code == 2 and "quote is not in the prompt: 'zmyślone'" in out, out

    (d / "review.json").write_text('{"verdicts": []}', encoding="utf-8")
    code, out = gate("check", d)
    assert code == 2 and "no verdict" in out, out

    review(d)
    later = (d / "review.json").stat().st_mtime_ns + 1_000_000_000
    os.utime(d / "prompt.md", ns=(later, later))
    code, out = gate("check", d)
    assert code == 2 and "changed after the review" in out, out

    (d / "prompt.md").write_text(PROMPT + "\nBudżet: [np. 200 zł / tydzień]\n", encoding="utf-8")
    code, out = gate("prepare", d)
    assert "FIX FIRST" in out and "STRUCTURE-2" in out and not (d / "review.json").exists(), out

    (d / "prompt.md").write_text(PROMPT + "\nData: [TBD]\n", encoding="utf-8")
    code, out = gate("prepare", d)
    assert "FIX FIRST" in out and "backticks" in out, out

    (d / "prompt.md").write_text(PROMPT + "\nGdy brakuje daty, wpisz `[TBD]`.\n", encoding="utf-8")
    code, out = gate("prepare", d)
    assert "READY FOR REVIEW" in out, out

    (d / "prompt.md").write_text(PROMPT + "\n## Dane wejściowe\n[np. wklej listę]\n", encoding="utf-8")
    code, out = gate("prepare", d)
    assert "READY FOR REVIEW" in out, out

print("gate ok")
