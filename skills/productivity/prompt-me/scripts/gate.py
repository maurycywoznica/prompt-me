#!/usr/bin/env python3
"""Quality gate for the prompt-me skill. Standard library only.

  gate.py prepare <framework> <dir>   lint <dir>/prompt.md, write review-task.md and rules.md
  gate.py check   <framework> <dir>   verify <dir>/review.json against the prompt, print the verdict

Read the RESULT line for the outcome. Exit code 2 means bad input or an invalid review.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import lint

ROOT = Path(__file__).resolve().parent.parent
PASS, FAIL, NA = "pass", "fail", "n/a"
VERDICTS = {"pass": PASS, "spełnia": PASS, "fail": FAIL, "nie spełnia": FAIL,
            "n/a": NA, "nie dotyczy": NA}
# Data that only arrives when the prompt is run lives in a closing input section.
INPUT_SECTION = re.compile(
    r"(?im)^##\s+(?:dane wejściowe|dane wejsciowe|zmienne wejściowe|input data|inputs?)\b[\s\S]*$")
# "[np. …]", "[e.g. …]", "[a / b]": blanks the author left for the person to fill.
BLANK = re.compile(
    r"\[(?:(?:np\.|e\.g\.|eg\.|for example|na przykład)[^\]\n]*|[^\]\n]*\s/\s[^\]\n]*)\](?!\()",
    re.IGNORECASE)
MARKER = re.compile(r"\[[^\]]*\]|<[^>]*>|TODO|TBD|FIXME|\?{3,}")
INLINE_CODE = re.compile(r"`[^`\n]+`")


def die(message: str) -> None:
    print(message)
    sys.exit(2)


def as_list(value) -> list:
    return value if isinstance(value, list) else [value] if value else []


def load(framework: str, workdir: Path):
    fw_file = ROOT / "frameworks" / f"{framework}.json"
    if not fw_file.is_file():
        known = ", ".join(sorted(p.stem for p in fw_file.parent.glob("*.json")))
        die(f"Unknown framework '{framework}'. Known: {known}")
    prompt = workdir / "prompt.md"
    if not prompt.is_file():
        die(f"No prompt at {prompt}")
    rules = json.loads((ROOT / "rules.json").read_text(encoding="utf-8"))
    fields = json.loads(fw_file.read_text(encoding="utf-8"))["fields"]
    return rules, fields, prompt.read_text(encoding="utf-8")


def script_findings(framework: str, fields: list, text: str) -> dict:
    out = lint.run({"framework_key": framework, "fields": fields, "body": text})
    outside = INLINE_CODE.sub(" ", lint.strip_fenced_code(text))
    findings = []
    for f in out["findings"]:  # a marker in `backticks` is one the executor is told to write
        if f["rule_id"] == "STRUCTURE-2" and f.get("quotes"):
            f["quotes"] = [q for q in f["quotes"] if not MARKER.fullmatch(q) or q in outside]
            if not f["quotes"]:
                continue
            f["reason"] += " A marker the executor is meant to write goes in `backticks`."
        findings.append(f)
    out["findings"] = findings
    blanks = BLANK.findall(INPUT_SECTION.sub("", outside))
    if blanks:
        out["findings"].append({
            "rule_id": "STRUCTURE-2", "severity": "block", "quotes": list(dict.fromkeys(blanks)),
            "reason": "Blanks left for the person to fill. Ask them, or move run-time data "
                      "to a closing '## Input data' section."})
    out["blocking_count"] = sum(f["severity"] == "block" for f in out["findings"])
    return out


def judged_conditions(rules: dict, fields: list, parsed: dict) -> dict:
    """Every (rule_id, field_id) the reviewer must answer; global rules have field ''."""
    by_id = {r["id"]: r for r in rules["rules"]}
    keys = [(i, "") for i in rules["global_rule_ids"]]
    for field in fields:
        if not parsed.get(field["id"], "").strip():
            continue
        ids = [i for role in field.get("roles") or [] for i in rules["role_rules"].get(role, [])]
        ids += field.get("extra_rule_ids") or []
        excluded = set(field.get("exclude_rule_ids") or [])
        keys += [(i, field["id"]) for i in ids if i not in excluded]
    return {k: by_id[k[0]] for k in dict.fromkeys(keys)
            if k[0] in by_id and by_id[k[0]]["kind"] == "judge"}


def print_findings(findings: list) -> None:
    for f in findings:
        level = "BLOCKS" if f["severity"] == "block" else "warning"
        quotes = f"  quotes: {f['quotes']}" if f.get("quotes") else ""
        print(f"- [{level}] {f['rule_id']}: {f['reason']}{quotes}")


def prepare(framework: str, workdir: Path) -> int:
    rules, fields, text = load(framework, workdir)
    out = script_findings(framework, fields, text)
    (workdir / "review.json").unlink(missing_ok=True)
    print_findings(out["findings"])
    if out["blocking_count"]:
        print("RESULT: FIX FIRST. Script rules fail; fix prompt.md and run prepare again.")
        return 0
    workdir = workdir.resolve()
    conditions = judged_conditions(rules, fields, out["parsed_fields"])
    blocks = []
    for (rule_id, field_id), rule in conditions.items():
        where = field_id or "whole prompt"
        level = "blocking" if rule["blocking"] else "warning"
        blocks.append(
            f"## {rule_id} | field_id: \"{field_id}\" ({where}, {level})\n"
            f"Condition: {rule['condition']}\nHow to check: {rule['check']}\n"
            f"Fails: {rule['bad']}\nPasses: {rule['good']}\n")
    (workdir / "rules.md").write_text("\n".join(blocks), encoding="utf-8")
    task = (ROOT / "reviewer.md").read_text(encoding="utf-8")
    for name in ("prompt.md", "rules.md", "review.json"):
        task = task.replace("{" + name + "}", str(workdir / name))
    (workdir / "review-task.md").write_text(task, encoding="utf-8")
    print(f"RESULT: READY FOR REVIEW ({len(conditions)} conditions). Start a new subagent with "
          f"exactly this message:\nRead {workdir / 'review-task.md'} and follow it.")
    return 0


def check(framework: str, workdir: Path) -> int:
    rules, fields, text = load(framework, workdir)
    review_file = workdir / "review.json"
    if not review_file.is_file():
        die("INVALID REVIEW: there is no review.json. The reviewer has not finished.")
    if review_file.stat().st_mtime_ns < (workdir / "prompt.md").stat().st_mtime_ns:
        die("INVALID REVIEW: prompt.md changed after the review. Run prepare and a new reviewer.")
    try:
        review = json.loads(review_file.read_text(encoding="utf-8"))
        verdicts = [v for v in review["verdicts"] if isinstance(v, dict)]
    except (ValueError, KeyError, TypeError) as error:
        die(f"INVALID REVIEW: review.json is not the required JSON ({error}).")

    out = script_findings(framework, fields, text)
    expected = judged_conditions(rules, fields, out["parsed_fields"])

    def plain(s: str) -> str:  # ponytail: forgives markdown marks and line breaks, nothing else
        return " ".join(str(s).replace("*", "").replace("`", "").split())

    corpus, problems, answered = plain(text), [], {}
    for v in verdicts:
        rule_id, field_id = v.get("rule_id"), v.get("field_id") or ""
        key = (rule_id, field_id)
        if key not in expected:  # small models often drop or add field_id
            same_rule = [k for k in expected if k[0] == rule_id]
            if len(same_rule) != 1:
                problems.append(f"{rule_id} {field_id}: not a condition on the list")
                continue
            key = same_rule[0]
        verdict = VERDICTS.get(str(v.get("verdict", "")).strip().lower())
        quotes = as_list(v.get("quotes"))  # a bare string would be "verified" letter by letter
        v["quotes"] = quotes
        if verdict is None:
            problems.append(f"{rule_id}: verdict must be pass, fail or n/a")
        for quote in quotes:
            if not plain(quote) or plain(quote) not in corpus:
                problems.append(f"{rule_id}: quote is not in the prompt: {str(quote)[:80]!r}")
        if verdict == PASS and not quotes:
            problems.append(f"{rule_id}: pass needs a quote")
        if verdict == FAIL and not quotes and not v.get("searched_in"):
            problems.append(f"{rule_id}: fail needs a quote or searched_in")
        answered[key] = (verdict, v)
    problems += [f"{r} {f}: no verdict" for r, f in expected if (r, f) not in answered]
    if problems:
        print("INVALID REVIEW:")
        print("\n".join(f"- {p}" for p in problems))
        print("Send these to the reviewer to correct review.json, or run prepare and a new one.")
        return 2

    findings = list(out["findings"])
    for (rule_id, field_id), (verdict, v) in answered.items():
        if verdict == FAIL:
            findings.append({
                "rule_id": f"{rule_id} {field_id}".strip(),
                "severity": "block" if expected[(rule_id, field_id)]["blocking"] else "warn",
                "reason": v.get("reason", ""), "quotes": v.get("quotes") or []})
    blocking = sum(f["severity"] == "block" for f in findings)
    print_findings(findings)
    cold = review.get("cold_run")
    cold = cold if isinstance(cold, dict) else {}
    for title, key in (("must guess", "guesses"), ("contradictions", "contradictions")):
        for item in as_list(cold.get(key)):
            print(f"- [cold reader, {title}] {item}")
    print(f"RESULT: {'FAIL' if blocking else 'PASS'}. Blocking: {blocking}, "
          f"warnings: {len(findings) - blocking}, judged conditions: {len(expected)}.")
    return 0


def main() -> int:
    if len(sys.argv) != 4 or sys.argv[1] not in ("prepare", "check"):
        die(__doc__)
    command = prepare if sys.argv[1] == "prepare" else check
    return command(sys.argv[2].lower(), Path(sys.argv[3]))


if __name__ == "__main__":
    sys.exit(main())
