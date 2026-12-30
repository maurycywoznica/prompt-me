#!/usr/bin/env python3
"""Self-check of the gate script: python3 evals/test_gate.py"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

GATE = Path(__file__).resolve().parent.parent / "skills/prompt-me/scripts/gate.py"
PROMPT = """## O — Cel
Napisz listę 5 pomysłów na obiad. Gotowe, gdy każdy ma czas przygotowania.

## C — Kontekst
Dwie dorosłe osoby, bez ryb.
"""


def gate(command, workdir, *extra):
    run = subprocess.run([sys.executable, str(GATE), command, "rocket", str(workdir), *extra],
                         capture_output=True, text=True)
    return run.returncode, run.stdout


def review(workdir, fail=()):
    rules = (workdir / "rules.md").read_text(encoding="utf-8")
    task = (workdir / "review-task.md").read_text(encoding="utf-8")
    revision = re.search(r'"revision": "([a-f0-9]+)"', task).group(1)
    verdicts = []
    for rule_id, field in re.findall(r'^## (\S+) \| field_id: "([^"]*)"', rules, re.M):
        quote = "Dwie dorosłe osoby, bez ryb." if field == "rocket-c" else "Napisz listę 5 pomysłów na obiad."
        verdicts.append({"rule_id": rule_id, "field_id": field, "quotes": [quote],
                         "searched_in": [], "reason": "fixture",
                         "verdict": "fail" if rule_id in fail else "pass"})
    return {"revision": revision, "verdicts": verdicts,
            "cold_run": {"start": "Przeczytaj ograniczenia.", "guesses": [], "contradictions": []}}


def check(directory, data, expected, code=0):
    (directory / "review.json").write_text(json.dumps(data), encoding="utf-8")
    actual, out = gate("check", directory)
    assert actual == code and expected in out, (actual, out)


with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    (d / "prompt.md").write_text(PROMPT, encoding="utf-8")

    brief = d / "brief.md"
    brief.write_text("text\n- Podane przez użytkownika: 5 pomysłów, bez ryb.\n", encoding="utf-8")
    code, out = gate("prepare", d)
    assert code == 0 and "READY FOR REVIEW" in out, out
    rules_md = (d / "rules.md").read_text(encoding="utf-8")
    assert "GOAL-1" in rules_md and "CONTEXT-1" in rules_md and "ROLE-1" not in rules_md, "rules follow filled fields"
    assert str(d.resolve() / "review.json") in (d / "review-task.md").read_text(encoding="utf-8")

    assert all(key in rules_md for key in ("BRIEF-1", "BRIEF-ORIGIN", "RUN-NORMAL", "RUN-ERROR"))
    check(d, review(d), "RESULT: PASS")
    for rule in ("GOAL-2", "BRIEF-1", "BRIEF-ORIGIN", "RUN-ERROR"):
        check(d, review(d, fail={rule}), "RESULT: FAIL")
    check(d, review(d, fail={"HANDOFF-3"}), "warnings: 1")
    for severity, expected in (("block", "RESULT: FAIL"), ("warn", "warnings: 1")):
        data = review(d)
        data["cold_run"]["guesses"].append({"severity": severity, "reason": "Test"})
        check(d, data, expected)
    data = review(d)
    data["cold_run"]["contradictions"].append({"severity": "block", "reason": "Sprzeczne limity"})
    check(d, data, "RESULT: FAIL")
    data = review(d)
    del data["cold_run"]
    check(d, data, "INVALID REVIEW", 2)
    data = review(d)
    data["verdicts"].insert(0, dict(data["verdicts"][0], verdict="fail"))
    check(d, data, "duplicate", 2)
    data = review(d)
    data["verdicts"].pop()
    check(d, data, "no verdict", 2)
    for change, error in [
        ({"quotes": ["zmyślone"]}, "quote is not in the prompt"),
        ({"quotes": ["Dwie dorosłe osoby, bez ryb."]}, "assigned field"),
        ({"quotes": "zmyślone"}, "quotes must be a list"),
        ({"verdict": "n/a", "quotes": []}, "n/a is not allowed"),
        ({"field_id": "rocket-c"}, "unknown"),
        ({"reason": ""}, "verdict must be"),
        ({"verdict": "fail", "quotes": [], "searched_in": ["fake"]}, "searched_in must list field IDs"),
    ]:
        data = review(d)
        goal = next(v for v in data["verdicts"] if v["rule_id"] == "GOAL-1")
        goal.update(change)
        check(d, data, error, 2)

    data = review(d)
    for verdict in data["verdicts"]:  # typography and wraps differ, words do not
        verdict["quotes"] = [q.replace("listę 5", "**listę**\n5") for q in verdict["quotes"]]
    check(d, data, "RESULT: PASS")

    old = review(d)
    (d / "prompt.md").write_text(PROMPT + "Dodaj łososia.", encoding="utf-8")
    check(d, old, "STALE REVIEW", 2)
    (d / "prompt.md").write_text(PROMPT, encoding="utf-8")
    brief.write_text("operational\n- Zapisz pomysły do pliku.\n", encoding="utf-8")
    check(d, old, "STALE REVIEW", 2)
    gate("prepare", d)
    check(d, old, "STALE REVIEW", 2)
    data = review(d)
    autonomy = next(v for v in data["verdicts"] if v["rule_id"] == "HANDOFF-2")
    autonomy.update(verdict="n/a", quotes=[])
    check(d, data, "autonomy check", 2)

    (d / "prompt.md").write_text("## O — Cel\n## Dane wejściowe\nTreść", encoding="utf-8")
    assert "FIX FIRST" in gate("prepare", d)[1]
    assert not any((d / name).exists() for name in ("review-task.md", "rules.md", "review.json"))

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


def interview(directory, data, expected):
    (directory / "decisions.json").write_text(json.dumps(data), encoding="utf-8")
    result = subprocess.run([sys.executable, str(GATE.with_name("interview_gate.py")), str(directory)],
                            capture_output=True, text=True)
    assert expected in result.stdout + result.stderr, (result.stdout, result.stderr)
    return json.loads((directory / "decisions.json").read_text(encoding="utf-8"))


with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    (d / "prompt.md").write_text(PROMPT, encoding="utf-8")
    data = {"mode": "text", "decisions": [
        {"id": "goal", "status": "given", "text": "Pomysły na obiad", "source": "user: pomysły"},
        {"id": "input", "status": "given", "text": "Dwie osoby", "source": "user: dwie osoby"},
        {"id": "limits", "status": "given", "text": "Bez ryb", "source": "file: dieta.md"},
        {"id": "audience", "status": "proposed", "text": "Dorośli", "priority": "scope"},
        {"id": "output", "status": "unresolved", "text": "Format", "depends_on": ["audience"]},
        {"id": "detail", "status": "unresolved", "text": "Szczegóły", "depends_on": ["output"]},
    ]}
    data = interview(d, data, "Next decision: audience")
    assert "RESULT: ASK" in gate("prepare", d)[1]
    assert "Dorośli" not in (d / "brief.md").read_text(encoding="utf-8")
    for item in data["decisions"][3:]:
        item.update(status="confirmed", source='user: "ok"')
    # Settle the parent first, then confirm downstream decisions.
    data = interview(d, data, "Next decision: output")
    data["decisions"][4].update(status="delegated", text="Lista", source="user: „wybierz sam”")
    data = interview(d, data, "Next decision: detail")
    data["decisions"][5].update(status="given", text="Czas", source="user: czas")
    data = interview(d, data, "RESULT: READY")
    assert "READY FOR REVIEW" in gate("prepare", d)[1]
    assert (d / "prompt.txt").read_text(encoding="utf-8") == PROMPT.replace("O — ", "").replace("C — ", "")
    (d / "prompt.txt").write_text("wrong version", encoding="utf-8")
    check(d, review(d), "STALE REVIEW", 2)
    data["decisions"][3]["text"] = "Dzieci"
    data = interview(d, data, "Next decision: output")
    assert [item["status"] for item in data["decisions"][4:]] == ["invalidated", "invalidated"]
    data["closed"] = True
    interview(d, data, "closed_quote")  # a model may not end the interview on its own
    data["closed"] = False
    data = interview(d, data, "RESULT: ASK")
    data.update(closed=True, closed_quote="dość")
    data = interview(d, data, "RESULT: DRAFT")
    data["closed"] = False
    assert interview(d, data, "RESULT: DRAFT")["closed"]
    assert "READY FOR REVIEW" in gate("prepare", d)[1]
    check(d, review(d), "RESULT: FAIL")
    assert (d / "prompt.txt").read_text(encoding="utf-8") == PROMPT.replace("O — ", "").replace("C — ", "")
    assert "NOT DELIVERED" in gate("deliver", d)[1]
    assert gate("deliver", d, "--draft")[1].startswith("STATUS: DRAFT. RESULT: FAIL")
    for status, source in (("delegated", "user did not name it, granted by 'lista'"),
                           ("delegated", "user: did not say"), ("confirmed", "editorial choice"),
                           ("given", "follows from the format")):
        bad = json.loads(json.dumps(data))
        bad["decisions"][0].update(status=status, source=source)
        interview(d, bad, "INVALID INTERVIEW: goal")
    data["decisions"][3]["depends_on"] = ["detail"]
    interview(d, data, "cycle")
    data["decisions"][3]["depends_on"] = ["missing"]
    interview(d, data, "unknown dependency")
    data["decisions"][3]["depends_on"] = []
    data["decisions"][3].pop("source")
    interview(d, data, "source for settled decisions")


with tempfile.TemporaryDirectory() as tmp:
    data = interview(Path(tmp), {"mode": "operational", "decisions": []}, "Next decision: goal")
    assert {"authority", "recovery"} <= {item["id"] for item in data["decisions"]}

print("interview and export ok")

with tempfile.TemporaryDirectory() as tmp:
    def start():
        return Path(subprocess.check_output([sys.executable, str(GATE), "start", "same"],
                                            cwd=tmp, text=True).splitlines()[0])

    inside = subprocess.run([sys.executable, str(GATE), "start", "same"], cwd=GATE.parent,
                            capture_output=True, text=True)
    assert inside.returncode == 2 and "project folder" in inside.stdout, inside.stdout
    d = start()
    assert d.is_dir() and d != start()
    (d / "brief.md").write_text("text\n- Porównaj RTF i CREATE.\n", encoding="utf-8")
    example = "Porównaj RTF i CREATE.\n```md\n## O — literal\n```\n## Dane wejściowe\n## C — literal\n"
    (d / "prompt.md").write_text("## O — Cel\n" + example, encoding="utf-8")
    assert "READY FOR REVIEW" in gate("prepare", d)[1]
    assert str(d.resolve() / "prompt.txt") in (d / "review-task.md").read_text(encoding="utf-8")
    code, out = gate("deliver", d)
    assert code == 2 and "NOT DELIVERED" in out and "Porównaj" not in out, out
    block = "````text\n## Cel\n" + example + "````\n"
    code, out = gate("deliver", d, "--draft")
    assert code == 0 and out.startswith("STATUS: DRAFT.") and out.split("\n", 1)[1] == block, out
    data = review(d)
    for verdict in data["verdicts"]:
        # Extra real quotes and a loose searched_in on a pass are not a reason to lose a review.
        verdict.update(quotes=["Porównaj RTF i CREATE."] * 3, searched_in=["Cel"])
    check(d, data, "RESULT: PASS")
    code, out = gate("deliver", d)
    assert code == 0 and out.startswith("STATUS: RESULT: PASS") and out.split("\n", 1)[1] == block, out
    (d / "prompt.txt").write_text("wrong", encoding="utf-8")
    assert gate("deliver", d)[0] == 2
print("unique runs and chat delivery ok")

# SKILL.md carries the framework parts for chats that open no other file. Keep it in step.
skill = (GATE.parents[1] / "SKILL.md").read_text(encoding="utf-8")
for path in sorted((GATE.parents[1] / "frameworks").glob("*.json")):
    parts = ", ".join(f["label"].lower() for f in json.loads(path.read_text(encoding="utf-8"))["fields"])
    assert f"| `{path.stem}` |" in skill and f"| {parts} |" in skill, path.stem
print("framework table ok")
