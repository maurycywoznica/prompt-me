"""Validate the interview, reopen dependent choices and derive brief.md."""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

SETTLED = {"given", "confirmed", "delegated"}
OPEN = {"proposed", "unresolved", "invalidated"}
QUOTED = re.compile(r"""["'“”„«‘][^"'“”„«»‘’]*\w[^"'“”„«»‘’]*["'“”»’]""")
PRIORITIES = ("scope", "risk", "result", "preference")


def write(path: Path, text: str):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        f.write(text)
    Path(f.name).replace(path)


def line(value):
    return isinstance(value, str) and value.strip() and len(value.splitlines()) == 1


def check_source(key, status, source):
    """An inference must not pass as the person's decision."""
    source = source.strip()
    if status == "given" and not source.startswith(("user:", "file:")):
        raise ValueError(f"{key}: a given fact needs source 'user: ...' or 'file: ...'. "
                         "If you inferred it, use proposed and ask, or drop it")
    if status in ("confirmed", "delegated") and not (
            source.startswith("user:") and QUOTED.search(source[5:])):
        raise ValueError(f"{key}: {status} needs the person's own words, source 'user: \"...\"'. "
                         "If they never said it, use proposed and ask, or drop a harmless choice")


def read_tree(data):
    if not isinstance(data, dict) or data.get("mode") not in ("text", "operational"):
        raise ValueError("mode must be text or operational")
    if type(data.get("closed", False)) is not bool or not isinstance(data.get("decisions"), list):
        raise ValueError("expected decisions list and optional closed boolean")
    if data.get("closed") and not line(data.get("closed_quote")):
        raise ValueError("closed=true needs closed_quote with the person's words ending the questions. "
                         "If they did not end them, set closed=false and ask")
    nodes = {}
    for item in data["decisions"]:
        if not isinstance(item, dict):
            raise ValueError("each decision must be an object")
        key = item.get("id")
        if not line(key) or not key.isascii() or not key.replace("-", "_").isidentifier() or key in nodes:
            raise ValueError(f"invalid or duplicate decision id: {key}")
        status = item.get("status")
        if not isinstance(status, str) or status not in SETTLED | OPEN:
            raise ValueError(f"{key}: unknown status")
        if not line(item.get("text")) or (status in SETTLED and not line(item.get("source"))):
            raise ValueError(f"{key}: give single-line text and a source for settled decisions")
        if status in SETTLED:
            check_source(key, status, item["source"])
        deps = item.get("depends_on", [])
        if not isinstance(deps, list) or not all(line(d) for d in deps) or len(deps) != len(set(deps)):
            raise ValueError(f"{key}: depends_on must list distinct decision ids")
        if item.get("priority", "result") not in PRIORITIES:
            raise ValueError(f"{key}: unknown priority")
        nodes[key] = item

    required = ["goal", "input", "output", "limits"]
    if data["mode"] == "operational":
        required += ["authority", "recovery"]
    for key in required:
        if key not in nodes:
            nodes[key] = dict(id=key, text=f"Missing {key}", status="unresolved",
                              priority="scope" if key == "goal" else "risk" if key in ("authority", "limits") else "result")
    ancestors = {}
    visiting = set()

    def visit(key):
        if key not in nodes or key in visiting:
            raise ValueError(f"unknown dependency or cycle at {key}")
        if key not in ancestors:
            visiting.add(key)
            parents = nodes[key].get("depends_on", [])
            ancestors[key] = set(parents)
            for parent in parents:
                ancestors[key].update(visit(parent))
            visiting.remove(key)
        return ancestors[key]

    for key in nodes:
        visit(key)
    return nodes, ancestors


def evaluate(folder):
    path = folder / "decisions.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    nodes, ancestors = read_tree(data)
    snapshot = folder / ".interview-state.json"
    previous = json.loads(snapshot.read_text(encoding="utf-8")) if snapshot.exists() else {}
    quote = previous.get("closed_quote") or data.get("closed_quote")
    closed = bool(previous.get("closed") and quote) or data.get("closed", False)
    old = previous.get("nodes", {})
    changed = {key for key, node in nodes.items() if key in old and old[key] != node}
    pending = {key for key, node in nodes.items() if node["status"] in OPEN}
    for key, parents in ancestors.items():
        if parents & pending or (key in old and parents & changed):
            if nodes[key]["status"] in SETTLED:
                nodes[key]["status"] = "invalidated"
                pending.add(key)
    if closed:
        data.update(closed=True, closed_quote=quote)
    data["decisions"] = list(nodes.values())
    if data != json.loads(path.read_text(encoding="utf-8")):
        write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    state = {"nodes": nodes, "closed": closed, "closed_quote": quote if closed else None}
    if state != previous:
        write(snapshot, json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    lines = [data["mode"]]
    for key, item in nodes.items():
        if key in pending:
            lines.append(f"- UNRESOLVED: {key}. Do not assume a value.")
        else:
            lines.append(f"- {key} ({item['status']}, {item['source']}): {item['text']}")
    brief = "\n".join(lines) + "\n"
    if not (folder / "brief.md").exists() or (folder / "brief.md").read_text(encoding="utf-8") != brief:
        write(folder / "brief.md", brief)
    if not pending:
        return "READY", []
    available = [key for key in nodes if key in pending and not ancestors[key] & pending]

    def rank(key):
        priority = PRIORITIES.index(nodes[key].get("priority", "result"))
        unlocked = sum(key in ancestors[other] for other in pending)
        return min(priority, 2), -unlocked, priority

    available.sort(key=rank)
    return ("DRAFT" if closed else "ASK"), available


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 interview_gate.py <directory>")
    try:
        result, questions = evaluate(Path(sys.argv[1]))
    except (ValueError, OSError) as exc:
        sys.exit(f"INVALID INTERVIEW: {exc}")
    if questions:
        print("Next decision:", questions[0])
    print("RESULT:", result)


if __name__ == "__main__":
    main()
