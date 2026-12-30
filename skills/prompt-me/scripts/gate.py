#!/usr/bin/env python3
"""Quality gate for the prompt-me skill. Standard library only.

  gate.py start <short-name>          create a unique project-local run folder
  gate.py deliver <framework> <dir>   print the copy block of a prompt that passed review
                  [--draft]           print it unreviewed or failed, labelled as a draft
  gate.py prepare <framework> <dir>   lint <dir>/prompt.md, write review-task.md and rules.md
  gate.py check   <framework> <dir>   verify <dir>/review.json against the prompt, print the verdict

Read the RESULT line for the outcome. Exit code 2 means bad input or an invalid review.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import sys
import tempfile
from pathlib import Path

import interview_gate
import lint

ROOT = Path(__file__).resolve().parent.parent
PASS, FAIL, NA = "pass", "fail", "n/a"
MAX_QUOTES = 4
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
TYPOGRAPHY = str.maketrans({**dict.fromkeys("„“”«»", '"'), **dict.fromkeys("‘’", "'"),
                             **dict.fromkeys("–—", "-"), "*": None})
INLINE_CODE = re.compile(r"`[^`\n]+`")


def plain(text: str) -> str:
    """Compare quotes by their words: ignore line wraps, quote marks, dashes and bold."""
    return " ".join(text.translate(TYPOGRAPHY).split())


def die(message: str) -> None:
    print(message)
    sys.exit(2)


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
    text = prompt.read_text(encoding="utf-8")
    if not text.strip():
        die("Empty prompt.md")
    if (workdir / "decisions.json").exists() or (workdir / ".interview-state.json").exists():
        try:
            status, questions = interview_gate.evaluate(workdir)
        except (ValueError, OSError) as exc:
            die(f"INVALID INTERVIEW: {exc}")
        if status == "ASK":
            die(f"RESULT: ASK. Resolve {questions[0]} before review.")
    return rules, fields, text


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


def review_plan(workdir, framework, rules, fields, text, parsed):
    brief = workdir / "brief.md"
    if not brief.is_file():
        die("Missing brief.md. Record the person's decisions before preparing a review.")
    lines = [line.strip() for line in brief.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(lines) < 2 or lines[0] not in ("text", "operational") or any(
        not line.startswith("- ") or not line[2:].strip() for line in lines[1:]
    ):
        die("brief.md needs text or operational on line one and one '- ' line per decision.")
    conditions = judged_conditions(rules, fields, parsed)

    def require(key, condition, check):
        conditions[key, ""] = dict(blocking=True, condition=condition, check=check)

    require("DELIVERY", "The copy is a direct instruction for the target executor.",
            "Fail on appended framework catalogues, planning notes or reviewer commentary. "
            "Preserve requested subject matter, including teaching frameworks, in the task itself. "
            "Only include a full reference appendix if explicitly requested. Check source access.")
    require("DECISIONS", "The stated sources support the brief's material choices.",
            "Flag a model inference presented as given or delegated. A source containing ten entries "
            "does not by itself require covering all ten. Check important numbers, CTA and scope.")
    for index, line in enumerate(lines[1:], 1):
        require(f"BRIEF-{index}", line[2:],
                "Quote where the prompt preserves this requirement. Fail on omission, change or unresolved material decision.")
    require("BRIEF-ORIGIN", "All material choices are supported by the brief.",
            "Check the reverse direction. Fail on invented facts, limits, actions or permissions. Cite the prompt.")
    if lines[0] == "operational" or framework in ("rocket", "risen"):
        require("RUN-NORMAL", "Simulate a successful run using fictional inputs only.",
                "Describe input, resulting artefact and completion check in reason. Fail if execution needs a guess.")
        require("RUN-ERROR", "Simulate missing data or tool failure without executing anything.",
                "Describe the failure and expected stop or recovery in reason. Fail on unclear authority or recovery.")
    labels = [field["id"] for field in fields if parsed.get(field["id"])]
    blocks = ["Field IDs in framework order: " + ", ".join(labels) +
              ". Match by meaning. Quote prompt text, not headings."]
    for (rule_id, field_id), rule in conditions.items():
        level = "blocking" if rule["blocking"] else "warning"
        block = (f'## {rule_id} | field_id: "{field_id}" ({field_id or "whole prompt"}, {level})\n'
                 f"Condition: {rule['condition']}\nHow to check: {rule['check']}\n")
        if "bad" in rule:
            block += f"Fails: {rule['bad']}\nPasses: {rule['good']}\n"
        blocks.append(block)
    rubric = "\n".join(blocks)
    template = (ROOT / "reviewer.md").read_text(encoding="utf-8")
    payload = json.dumps([framework, fields, text, lines, rubric, template], sort_keys=True)
    revision = hashlib.sha256(payload.encode()).hexdigest()
    task = template.replace("{revision}", revision)
    task = task.replace("{prompt.md}", str(workdir.resolve() / "prompt.txt"))
    for name in ("prompt.md", "rules.md", "review.json"):
        task = task.replace("{" + name + "}", str(workdir.resolve() / name))
    return conditions, rubric, task, revision, lines[0]


def export_text(fields, text):
    """Hide internal field tokens while preserving fenced examples and input data."""
    tokens = {field["token"] for field in fields}
    heading = re.compile(r"^##[ \t]+(?:\[([A-Z]{1,3})\]|([A-Z]{1,3})[ \t]*[—–:-])[ \t]*(.+)")
    lines = []
    fenced = False
    inputs = False
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and INPUT_SECTION.match(line):
            inputs = True
        match = heading.match(line)
        if not inputs and not fenced and match and (match[1] or match[2]) in tokens:
            line = "## " + line[match.start(3):]
        lines.append(line)
    return "".join(lines)


def review_status(framework, workdir):
    """Run check quietly. Return whether it passed and its verdict line."""
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        try:
            check(framework, workdir)
        except SystemExit:
            pass
    lines = log.getvalue().strip().splitlines()
    verdict = next((x for x in lines if x.startswith("RESULT:")), lines[0])
    return verdict.startswith("RESULT: PASS"), verdict


def deliver(framework, workdir, draft=False):
    _, fields, text = load(framework, workdir)
    path = workdir / "prompt.txt"
    output = export_text(fields, text)
    if not path.is_file() or path.read_text(encoding="utf-8") != output:
        die("STALE EXPORT: run prepare before delivery.")
    passed, verdict = review_status(framework, workdir)
    if not passed and not draft:
        die(f"NOT DELIVERED. This exact text has no passing review. {verdict}\n"
            "Fix or ask, then prepare, fresh reviewer, check. Use deliver ... --draft only when the "
            "person ended the questions, no reviewer works, or the revisions are used up.")
    print("STATUS: " + ("" if passed else "DRAFT. ") + verdict)
    longest = max((len(run) for run in re.findall(r"`+", output)), default=0)
    fence = "`" * max(3, longest + 1)
    print(f"{fence}text")
    print(output, end="" if output.endswith("\n") else "\n")
    print(fence)
    return 0


def prepare(framework: str, workdir: Path) -> int:
    rules, fields, text = load(framework, workdir)
    interview_gate.write(workdir / "prompt.txt", export_text(fields, text))
    out = script_findings(framework, fields, text)
    for name in ("review.json", "rules.md", "review-task.md"):
        (workdir / name).unlink(missing_ok=True)
    print_findings(out["findings"])
    if out["blocking_count"]:
        print("RESULT: FIX FIRST. Script rules fail; fix prompt.md and run prepare again.")
        return 0
    workdir = workdir.resolve()
    conditions, rubric, task, _, _ = review_plan(workdir, framework, rules, fields, text, out["parsed_fields"])
    (workdir / "rules.md").write_text(rubric, encoding="utf-8")
    (workdir / "review-task.md").write_text(task, encoding="utf-8")
    print(f"RESULT: READY FOR REVIEW ({len(conditions)} conditions). Start a new subagent with "
          f"exactly this message:\nRead {workdir / 'review-task.md'} and follow it.")
    return 0


def nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check(framework: str, workdir: Path) -> int:
    rules, fields, text = load(framework, workdir)
    copy = workdir / "prompt.txt"
    exported = export_text(fields, text)
    if not copy.exists() or copy.read_text(encoding="utf-8") != exported:
        die("STALE REVIEW: prompt.txt differs from the prepared export. Run prepare again.")
    review_file = workdir / "review.json"
    if not review_file.is_file():
        die("INVALID REVIEW: there is no review.json. The reviewer has not finished.")
    out = script_findings(framework, fields, text)
    parsed = out["parsed_fields"]
    expected, rubric, task, revision, mode = review_plan(workdir, framework, rules, fields, text, parsed)
    for name, content in (("rules.md", rubric), ("review-task.md", task)):
        path = workdir / name
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            die("STALE REVIEW: run prepare and request a fresh review.")
    try:
        review = json.loads(review_file.read_text(encoding="utf-8"))
    except ValueError as error:
        die(f"INVALID REVIEW: {error}")
    if not isinstance(review, dict) or not isinstance(review.get("verdicts"), list):
        die("INVALID REVIEW: expected an object with a verdicts list.")
    if review.get("revision") != revision:
        die("STALE REVIEW: revision mismatch. Run prepare and request a fresh review.")

    findings = list(out["findings"])
    for key, rule in expected.items():
        if key[0].startswith("BRIEF-") and rule["condition"].startswith("UNRESOLVED:"):
            findings.append(dict(rule_id=key[0], reason=rule["condition"], severity="block"))
    cold = review.get("cold_run")
    if not isinstance(cold, dict) or not nonempty(cold.get("start")):
        die("INVALID REVIEW: missing cold_run or start.")
    for category in ("guesses", "contradictions"):
        items = cold.get(category)
        if not isinstance(items, list):
            die(f"INVALID REVIEW: missing list cold_run.{category}")
        for item in items:
            if (not isinstance(item, dict) or not nonempty(item.get("reason"))
                    or item.get("severity") not in ("block", "warn")
                    or (category == "contradictions" and item["severity"] != "block")):
                die(f"INVALID REVIEW: invalid cold_run.{category} finding.")
            findings.append(dict(rule_id=category, severity=item["severity"], reason=item["reason"]))

    whole = plain(exported)
    parts = {name: plain(value) for name, value in parsed.items()}
    problems = []
    answered = set()
    for entry in review["verdicts"]:
        if not isinstance(entry, dict):
            die("INVALID REVIEW: expected a verdict object.")
        rule_id, field = entry.get("rule_id"), entry.get("field_id")
        if not isinstance(rule_id, str) or not isinstance(field, str):
            die("INVALID REVIEW: rule_id and field_id must be strings.")
        key = (rule_id, field)
        if key not in expected or key in answered:
            problems.append(f"{key}: unknown or duplicate verdict")
            continue
        answered.add(key)
        verdict = VERDICTS.get(str(entry.get("verdict", "")).strip().lower())
        quotes, searched = entry.get("quotes"), entry.get("searched_in")
        if not verdict or not nonempty(entry.get("reason")):
            problems.append(f"{key}: verdict must be pass, fail or n/a, with a reason")
            continue
        if not isinstance(quotes, list) or len(quotes) > MAX_QUOTES:
            problems.append(f"{key}: quotes must be a list of at most {MAX_QUOTES} fragments")
            continue
        if verdict == FAIL and not quotes and (  # the only case where searched_in is the evidence
                not isinstance(searched, list)
                or any(f != "" and (not isinstance(f, str) or f not in parsed) for f in searched)):
            problems.append(f"{key}: searched_in must list field IDs, got {searched}")
            continue
        if verdict == NA and rule_id not in ("HANDOFF-2", "HANDOFF-3", "EXAMPLE-3", "FORMAT-2"):
            problems.append(f"{key}: n/a is not allowed")
        if verdict == NA and rule_id == "HANDOFF-2" and mode == "operational":
            problems.append("HANDOFF-2: operational tasks require an autonomy check")
        if verdict == PASS and not quotes:
            problems.append(f"{key}: pass needs a quote")
        if verdict == FAIL and not quotes and (not searched or (field and not {field, ""} & set(searched))):  # "" is the whole prompt
            problems.append(f"{key}: missing evidence or searched_in")
        wrong = [q for q in quotes if not nonempty(q) or not plain(q) or plain(q) not in whole]
        if wrong:
            problems.append(f"{key}: quote is not in the prompt: {wrong}")
        elif field and quotes and expected[key]["blocking"] and not any(plain(q) in parts[field] for q in quotes):
            problems.append(f"{key}: quote the assigned field, not only other sections: {quotes}")
        if verdict == FAIL:
            findings.append(dict(rule_id=" ".join(key).strip(), reason=entry["reason"], quotes=quotes,
                                 severity="block" if expected[key]["blocking"] else "warn"))
    problems.extend(f"{key}: no verdict" for key in expected if key not in answered)
    if problems:
        die("INVALID REVIEW:\n" + "\n".join(problems))
    blocking = sum(f["severity"] == "block" for f in findings)
    print_findings(findings)
    print(f"RESULT: {'FAIL' if blocking else 'PASS'}. Blocking: {blocking}, "
          f"warnings: {len(findings) - blocking}, judged conditions: {len(expected)}.")
    return 0


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "start":
        name = sys.argv[2]
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", name):
            die("Use a short name with letters, digits, hyphens or underscores.")
        cwd = Path.cwd().resolve()
        if cwd == ROOT or ROOT in cwd.parents:
            die("You are inside the skill's own folder. Run start from the person's project folder.")
        base = cwd / ".prompt-me"
        base.mkdir(exist_ok=True)
        print(tempfile.mkdtemp(prefix=name + "-", dir=base))
        print("NEXT TURN: whatever they answer, \"enough\" included, update decisions.json, run "
              "interview_gate.py and go on with references/agent.md. A prompt typed into the chat "
              "without the separate reviewer and deliver is a failed run.")
        return 0
    commands = {"prepare": prepare, "check": check, "deliver": deliver}
    if len(sys.argv) == 5 and sys.argv[1] == "deliver" and sys.argv[4] == "--draft":
        return deliver(sys.argv[2].lower(), Path(sys.argv[3]), draft=True)
    if len(sys.argv) != 4 or sys.argv[1] not in commands:
        die(__doc__)
    command = commands[sys.argv[1]]
    return command(sys.argv[2].lower(), Path(sys.argv[3]))


if __name__ == "__main__":
    sys.exit(main())
