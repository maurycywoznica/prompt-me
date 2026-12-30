"""Script rules of the prompt-me gate: structure checks with no model and no network.

Blocking: STRUCTURE-1, STRUCTURE-2, WHOLE-1. Warnings: STRUCTURE-3, RULES-3, STEPS-2.
No scores and no minimum-length rules.

run() input:
  {"framework_key": "rtf",                         # optional, used in messages
   "fields": [{"id", "token", "label", "example", "required"}, ...],
   "body": "<the prompt text>"                     # text mode
   | "field_values": {"<field.id>": "<content>"}}  # form mode, takes precedence
"""

from __future__ import annotations

import re
from typing import Any

# XML tag names (lowercase, without Polish diacritics) mapped to field ids.
XML_TAG_ALIASES: dict[str, set[str]] = {
    # CO-STAR
    "co-star-c": {"kontekst", "context", "c"},
    "co-star-o": {"cel", "objective", "o"},
    "co-star-s": {"styl", "style", "s"},
    "co-star-t": {"ton", "tone", "t"},
    "co-star-a": {"odbiorca", "audience", "a"},
    "co-star-r": {"forma", "forma_odpowiedzi", "odpowiedz", "response", "r"},
    # ROCKET
    "rocket-r": {"rola", "role", "r"},
    "rocket-o": {"cel", "objective", "o"},
    "rocket-c": {"kontekst", "context", "c"},
    "rocket-k": {
        "kluczowe_dane",
        "kluczowe_dane_i_reguly",
        "dane",
        "reguly",
        "key_information",
        "key_info",
        "k",
    },
    "rocket-e": {"przyklady", "examples", "e"},
    "rocket-t": {
        "szablon",
        "szablon_wyniku",
        "szablon_wyniku_i_ton",
        "format",
        "template",
        "template_for_output",
        "t",
    },
    # RTF
    "rtf-r": {"rola", "role", "r"},
    "rtf-t": {"zadanie", "task", "t"},
    "rtf-f": {"format", "f"},
    # RISEN
    "risen-r": {"rola", "role", "r"},
    "risen-i": {"instrukcje", "instructions", "i"},
    "risen-s": {"etapy", "kroki", "steps", "s"},
    "risen-e": {"wynik", "wynik_koncowy", "efekt_koncowy", "end_goal", "e"},
    "risen-n": {"ograniczenia", "zawezenia", "narrowing", "n"},
    # CARE
    "care-c": {"kontekst", "context", "c"},
    "care-a": {"polecenie", "ask", "a"},
    "care-r": {"zasady", "reguly", "rules", "r"},
    "care-e": {"przyklady", "examples", "e"},
    # CREATE
    "create-c": {"rola", "rola_modelu", "character", "c"},
    "create-r": {"zadanie", "request", "r"},
    "create-examples": {"przyklady", "examples", "e1"},
    "create-a": {"doprecyzowania", "adjustments", "a"},
    "create-t": {"format", "format_wyniku", "type_of_output", "t"},
    "create-extras": {"dodatkowe", "dodatkowe_instrukcje", "extras", "e2"},
    # CRISPE
    "crispe-cr": {"rola", "kompetencje_i_rola", "capacity_and_role", "cr"},
    "crispe-i": {"kontekst", "kontekst_i_tlo", "tlo", "insight", "i"},
    "crispe-s": {"zadanie", "statement", "s"},
    "crispe-p": {"styl", "styl_odpowiedzi", "personality", "p"},
    "crispe-e": {"warianty", "warianty_odpowiedzi", "experiment", "e"},
    # RACE
    "race-r": {"rola", "role", "r"},
    "race-a": {"zadanie", "action", "a"},
    "race-c": {"kontekst", "context", "c"},
    "race-e": {"wykonanie", "polecenie_wykonania", "execute", "e"},
    # CRAFT
    "craft-c": {"kontekst", "context", "c"},
    "craft-r": {"rola", "role", "r"},
    "craft-a": {"zadanie", "action", "a"},
    "craft-f": {"format", "format_wyniku", "f"},
    "craft-t": {"ton", "tone", "t"},
    # RODES
    "rodes-r": {"rola", "role", "r"},
    "rodes-o": {"cel", "objective", "o"},
    "rodes-d": {"szczegoly", "szczegoly_i_ograniczenia", "details", "d"},
    "rodes-e": {"przyklady", "examples", "e"},
    "rodes-s": {"sprawdzenie", "sprawdzenie_zrozumienia", "sense_check", "s"},
}

FILE_EXTENSIONS = {
    "md", "txt", "csv", "tsv", "json", "jsonl", "html", "htm", "pdf",
    "xml", "yaml", "yml", "toml", "ini", "env", "sql", "py", "sh", "bash",
    "js", "jsx", "ts", "tsx", "go", "css", "scss", "svg", "png", "jpg",
    "jpeg", "webp", "gif", "docx", "doc", "xlsx", "xls", "pptx", "log",
    "zip", "tar", "gz",
}

GENERIC_FILENAMES = {"index.html", "readme.md", "package.json", "makefile"}

# Placeholder patterns (STRUCTURE-2)
BRACKET_PLACEHOLDER_RE = re.compile(
    r"\[(?:"
    r"(?:TODO|TBD|FIXME|XXX)\b[^\]]*"
    r"|(?:wpisz|uzupełnij|uzupelnij|wstaw|dodaj|podaj|tu\s+wpisz|tutaj|"
    r"placeholder|insert|fill\s+in|your\s+[^\]]*|nazwa\s+[^\]]*)\b[^\]]*"
    r"|\.{3}"
    r")\]",
    re.IGNORECASE,
)
ANGLE_PLACEHOLDER_RE = re.compile(
    r"<(?:"
    r"wstaw|wpisz|uzupełnij|uzupelnij|podaj|tu|tutaj|insert|placeholder|todo|tbd"
    r")\b[^>]*>",
    re.IGNORECASE,
)
BARE_PLACEHOLDER_RE = re.compile(
    r"(?<![A-Za-z0-9_-])(?:TODO|TBD|FIXME)(?![A-Za-z0-9_-])|\?{3,}"
)

# Tips, threats and shouting (RULES-3)
TIP_THREAT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "promised tip (PL)",
        re.compile(
            r"\b(?:dam|zapłacę|zaplace|dostaniesz|otrzymasz|oferuję|oferuje)\b[^.!?\n]{0,45}\bnapiw\w*"
            r"|\bnapiw(?:ek|ku|kiem)\b[^.!?\n]{0,35}(?:\d+|zł|zl|usd|eur|\$|€)",
            re.IGNORECASE,
        ),
    ),
    (
        "promised tip (EN)",
        re.compile(
            r"\b(?:i(?:'ll|\s+will)\s+tip\s+you|tip\s+you\s+\$?\d+|here(?:'s|\s+is)\s+a\s+\$?\d+\s+tip)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "emotional threat (PL)",
        re.compile(
            r"\b(?:stracę|strace|wylecę|wylece|zwolnią|zwolnia|wyrzucą|wyrzuca)\s+(?:mnie\s+)?(?:z\s+)?prac[ęe]\b"
            r"|\bmoja\s+(?:praca|kariera)\s+zale[żz]y\b"
            r"|\bmoje\s+[żz]ycie\s+zale[żz]y\b",
            re.IGNORECASE,
        ),
    ),
    (
        "emotional threat (EN)",
        re.compile(
            r"\b(?:i(?:'ll|\s+will)\s+(?:lose\s+my\s+job|be\s+fired|get\s+fired)"
            r"|my\s+(?:job|career|life)\s+depends\s+on\s+(?:this|it)"
            r"|you\s+will\s+be\s+(?:punished|penalized|terminated))\b",
            re.IGNORECASE,
        ),
    ),
]

SHOUT_KEYWORDS = {
    "CRITICAL", "MUST", "NEVER", "ALWAYS", "ABSOLUTELY", "MANDATORY",
    "IMPORTANT", "WARNING", "STRICTLY", "REQUIRED", "FORBIDDEN", "OBLIGATORY",
    "MUSISZ", "NIGDY", "ZAWSZE", "ABSOLUTNIE", "KRYTYCZNE", "KRYTYCZNIE",
    "ZAKAZ", "BEZWZGLĘDNIE", "BEZWZGLEDNIE", "KONIECZNIE", "OBOWIĄZKOWO",
    "OBOWIAZKOWO", "UWAGA",
}
SHOUT_RUN_RE = re.compile(
    r"\b[A-ZĄĆĘŁŃÓŚŹŻ]{2,}(?:[:!\s-]+[A-ZĄĆĘŁŃÓŚŹŻ]{2,}){2,}\b"
)
SHOUT_PAIR_RE = re.compile(
    r"\b(?:"
    r"CRITICAL\s*:?\s*(?:MUST|NEVER|ALWAYS|YOU)"
    r"|ABSOLUTELY\s+(?:NEVER|MUST|ALWAYS|FORBIDDEN)"
    r"|STRICTLY\s+(?:FORBIDDEN|REQUIRED|PROHIBITED)"
    r"|ABSOLUTNIE\s+(?:NIGDY|ZAWSZE|MUSISZ|ZAKAZANE)"
    r"|BEZWZGL[ĘE]DNIE\s+(?:MUSISZ|NIGDY|ZAKAZANE)"
    r")\b"
)

# Bare chain-of-thought commands and demands to reveal reasoning (STEPS-2)
COT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "bare step-by-step (EN)",
        re.compile(r"\b(?:let'?s\s+)?think\s+step[\s-]+by[\s-]+step\b", re.IGNORECASE),
    ),
    (
        "bare step-by-step (PL)",
        re.compile(r"\b(?:po)?myśl\w*\s+krok\s+po\s+kroku\b", re.IGNORECASE),
    ),
    (
        "reveal reasoning (PL)",
        re.compile(
            r"\b(?:wypisz|pokaż|pokaz|ujawnij|przedstaw)\s+"
            r"(?:cały\s+|caly\s+|pełny\s+|pelny\s+)?"
            r"(?:swój\s+|swoj\s+)?"
            r"(?:wewnętrzn\w+\s+|wewnetrzn\w+\s+)?"
            r"tok\s+(?:myślenia|myslenia|rozumowania)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "reveal chain of thought (EN)",
        re.compile(
            r"\b(?:show|reveal|output|print|write\s+out)\s+(?:your\s+)?"
            r"(?:full\s+|internal\s+)?"
            r"(?:chain[\s-]+of[\s-]+thought|reasoning\s+trace|internal\s+(?:monologue|thoughts|reasoning))\b",
            re.IGNORECASE,
        ),
    ),
    (
        "demand for a <thinking> tag",
        re.compile(
            r"(?:w\s+tagach|in\s+tags?)\s*`?<thinking>`?"
            r"|(?:wypisz|show|output|reveal)[^.\n]{0,40}`?<thinking>`?",
            re.IGNORECASE,
        ),
    ),
]

# A sentence about moving or copying is exempt from the path-conflict rule (WHOLE-1)
MOVE_COPY_RE = re.compile(
    r"\b(?:kopiuj\w*|skopiuj\w*|przenieś\w*|przenies\w*|przenoś\w*|przenos\w*|"
    r"zamiast|mv|cp|copy|copied|move|moved|rename|renamed)\b"
    r"|\bz\s+`?[^\s`]+/[^\s`]+`?\s+do\s+`?[^\s`]+/[^\s`]+`?",
    re.IGNORECASE,
)


def strip_diacritics(s: str) -> str:
    table = str.maketrans(
        "ąćęłńóśźżĄĆĘŁŃÓŚŹŻ",
        "acelnoszzACELNOSZZ",
    )
    return s.translate(table)


def norm_ws(s: str) -> str:
    return " ".join(s.split()).strip()


def strip_fenced_code(text: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", text)


def resolve_field_id(
    fields: list[dict[str, Any]],
    token: str | None,
    label_hint: str,
    xml_tag: str | None,
    assigned_ids: set[str],
) -> str | None:
    if xml_tag is not None:
        norm_tag = strip_diacritics(xml_tag.lower()).replace("-", "_")
        # An alias from XML_TAG_ALIASES or the normalised field label
        matches = [
            f["id"]
            for f in fields
            if norm_tag in XML_TAG_ALIASES.get(f["id"], set())
            or norm_tag == _norm_label(f.get("label", ""))
        ]
        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            for fid in matches:
                if fid not in assigned_ids:
                    return fid
            return matches[0]
        return None

    assert token is not None
    tok = token.upper()
    candidates = [f for f in fields if str(f.get("token", "")).upper() == tok]
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]["id"]

    # Repeated tokens (the two `E` fields of CREATE: Examples and Extras)
    hint = strip_diacritics(label_hint.lower())
    for cand in candidates:
        cand_label = strip_diacritics(cand.get("label", "").lower())
        if cand_label and cand_label in hint:
            return cand["id"]
        if cand["id"].endswith("examples") and ("przyklad" in hint or "example" in hint):
            return cand["id"]
        if cand["id"].endswith("extras") and ("dodatkow" in hint or "extra" in hint):
            return cand["id"]

    for cand in candidates:
        if cand["id"] not in assigned_ids:
            return cand["id"]
    return candidates[0]["id"]


def parse_prompt_sections(
    text: str,
    fields: list[dict[str, Any]],
) -> tuple[dict[str, str], dict[str, str]]:
    """
    Split the prompt into framework fields. Three heading styles are recognised:
      - dash:    `## R — Role` (also `–`, `-`, `:`)
      - bracket: `## [R] Role`
      - xml:     `<role>...</role>` (block or single line)

    Returns `(field_values_by_id, {style: first heading line in that style})`.
    """
    dash_re = re.compile(r"^##\s+([A-Z]{1,3})\s*(?:—|–|-|:)\s*(.+?)\s*$")
    bracket_re = re.compile(r"^##\s+\[([A-Z]{1,3})\]\s*(.*?)\s*$")
    xml_open_re = re.compile(r"^<([a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ0-9_-]+)>\s*$")
    xml_inline_re = re.compile(
        r"^<([a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ0-9_-]+)>(.*?)</\1>\s*$"
    )
    xml_close_re = re.compile(r"^</([a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ0-9_-]+)>\s*$")

    lines = text.splitlines()
    in_fence = False
    styles_used: dict[str, str] = {}
    assigned_ids: set[str] = set()
    field_chunks: dict[str, list[str]] = {}
    current_field: str | None = None
    open_xml_tag: str | None = None

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            if current_field is not None:
                field_chunks[current_field].append(line)
            continue

        if in_fence:
            if current_field is not None:
                field_chunks[current_field].append(line)
            continue

        # Closing tag of the open XML section
        if open_xml_tag is not None:
            m_close = xml_close_re.match(stripped)
            if m_close and m_close.group(1).lower() == open_xml_tag.lower():
                open_xml_tag = None
                current_field = None
                continue

        # 1. `## [R] ...`
        m_br = bracket_re.match(line)
        if m_br:
            fid = resolve_field_id(
                fields, m_br.group(1), m_br.group(2), None, assigned_ids
            )
            if fid is not None:
                styles_used.setdefault("bracket", stripped)
                assigned_ids.add(fid)
                field_chunks.setdefault(fid, [])
                current_field = fid
                open_xml_tag = None
                continue

        # 2. `## R — ...`
        m_dash = dash_re.match(line)
        if m_dash:
            fid = resolve_field_id(
                fields, m_dash.group(1), m_dash.group(2), None, assigned_ids
            )
            if fid is not None:
                styles_used.setdefault("dash", stripped)
                assigned_ids.add(fid)
                field_chunks.setdefault(fid, [])
                current_field = fid
                open_xml_tag = None
                continue

        # 3a. `<tag>text</tag>` on one line
        m_xi = xml_inline_re.match(stripped)
        if m_xi:
            fid = resolve_field_id(
                fields, None, "", m_xi.group(1), assigned_ids
            )
            if fid is not None:
                styles_used.setdefault("xml", stripped)
                assigned_ids.add(fid)
                field_chunks.setdefault(fid, []).append(m_xi.group(2).strip())
                current_field = None
                open_xml_tag = None
                continue

        # 3b. `<tag>\n...\n</tag>`
        m_xo = xml_open_re.match(stripped)
        if m_xo:
            fid = resolve_field_id(
                fields, None, "", m_xo.group(1), assigned_ids
            )
            if fid is not None:
                styles_used.setdefault("xml", stripped)
                assigned_ids.add(fid)
                field_chunks.setdefault(fid, [])
                current_field = fid
                open_xml_tag = m_xo.group(1)
                continue

        if current_field is not None:
            field_chunks[current_field].append(line)

    parsed = {fid: "\n".join(chunks).strip() for fid, chunks in field_chunks.items()}
    return parsed, styles_used


def remove_input_variables_block(text: str) -> str:
    """
    Drop the closing section that declares run-time input (`## Input data`), which may
    legitimately hold placeholders.
    """
    return re.sub(
        r"(?im)^##\s+(?:dane\s+wejściowe|dane\s+wejsciowe|zmienne\s+wejściowe|zmienne\s+wejsciowe|input\s+data|inputs?)\b[\s\S]*$",
        "",
        text,
    )


def extract_file_paths(text: str) -> list[tuple[str, str, str]]:
    """
    Collect `(dir_prefix, filename, raw)` for `folder/file.ext` paths. URLs, domains,
    bare file names and sentences about copying or moving are skipped.
    """
    cleaned = strip_fenced_code(text)
    results: list[tuple[str, str, str]] = []

    # By line, then by sentence, without splitting at dots inside file names
    for line in cleaned.splitlines():
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ`„\"(])", line)
        for sent in sentences:
            if MOVE_COPY_RE.search(sent):
                continue

            # 1. Paths in backticks (may contain spaces)
            candidates: list[str] = []
            for m in re.finditer(r"`([^`\n]+)`", sent):
                candidates.append(m.group(1).strip())
            # 2. Paths outside backticks (no spaces)
            outside = re.sub(r"`[^`\n]+`", " ", sent)
            for m in re.finditer(r"(?<![A-Za-z0-9_])((?:~|\.\.?|[A-Za-z0-9_.-]+)(?:/[A-Za-z0-9_. -]*?[A-Za-z0-9_.-]+\.[A-Za-z0-9]{1,6}))", outside):
                # No spaces outside backticks
                token = m.group(1).split()[0]
                candidates.append(token)

            seen_in_sent: set[str] = set()
            for raw_cand in candidates:
                cand = raw_cand.strip(".,;:()[]{}\"'„”«»")
                if not cand or "/" not in cand:
                    continue
                if re.match(r"^(?:https?|ftp|mailto|file)://", cand, re.IGNORECASE):
                    continue
                # Skip paths with an ellipsis or a glob
                if "…" in cand or "*" in cand:
                    continue
                # Drop a leading `./`
                if cand.startswith("./"):
                    cand = cand[2:]
                if "/" not in cand:
                    continue

                dir_part, filename = cand.rsplit("/", 1)
                if "." not in filename:
                    continue
                ext = filename.rsplit(".", 1)[1].lower()
                if ext not in FILE_EXTENSIONS:
                    continue
                # Skip domains that look like folders (`example.com/a/b.html`)
                first_seg = dir_part.split("/", 1)[0]
                if (
                    "." in first_seg
                    and first_seg not in {".", "..", ".claude", ".gemini", ".github"}
                    and not first_seg.startswith(".")
                    and first_seg.rsplit(".", 1)[1].lower()
                    in {"pl", "com", "org", "net", "io", "ai", "dev", "edu", "gov", "eu"}
                ):
                    continue
                # Skip incidental slashes in descriptions such as `a | b/c.md`
                if "|" in dir_part or "=" in dir_part:
                    continue

                norm_dir = dir_part.rstrip("/")
                key = f"{norm_dir}/{filename}"
                if key in seen_in_sent:
                    continue
                seen_in_sent.add(key)
                results.append((norm_dir, filename, raw_cand.strip(".,;:()[]{}\"'„”«»")))

    return results


def prefixes_conflict(p1: str, p2: str) -> bool:
    """Two prefixes conflict when they differ and neither is a path suffix of the other."""
    if p1 == p2:
        return False
    if p1.endswith("/" + p2) or p2.endswith("/" + p1):
        return False
    return True


def _norm_label(label: str) -> str:
    return re.sub(r"\s+", "_", strip_diacritics(label.strip().lower()))


SEVERITY = {
    "STRUCTURE-1": "block", "STRUCTURE-2": "block", "WHOLE-1": "block",
    "STRUCTURE-3": "warn", "RULES-3": "warn", "STEPS-2": "warn",
}


def _prose(text: str) -> str:
    # ponytail: code becomes "\n" so patterns do not join text across a code block
    return re.sub(r"`[^`\n]+`", "\n", re.sub(r"```[\s\S]*?```", "\n", text))


def _placeholders(text: str) -> list[str]:
    scan = remove_input_variables_block(strip_fenced_code(text))
    hits: list[str] = []
    for regex in (BRACKET_PLACEHOLDER_RE, ANGLE_PLACEHOLDER_RE):
        hits += [m.group(0) for m in regex.finditer(scan)]
        scan = regex.sub(" ", scan)
    hits += [m.group(0) for m in BARE_PLACEHOLDER_RE.finditer(scan)]
    return list(dict.fromkeys(hits))


def _shouting(text: str) -> list[str]:
    prose = _prose(text)
    hits = [m.group(0) for _, pat in TIP_THREAT_PATTERNS if (m := pat.search(prose))]
    hits += [m.group(0) for m in SHOUT_PAIR_RE.finditer(prose)]
    for m in SHOUT_RUN_RE.finditer(prose):
        words = re.findall(r"[A-ZĄĆĘŁŃÓŚŹŻ]{2,}", m.group(0))
        if len(words) >= 3 and any(w in SHOUT_KEYWORDS for w in words):
            hits.append(m.group(0))
    return list(dict.fromkeys(hits))


def _bare_cot(text: str) -> list[str]:
    prose = _prose(text)
    return list(dict.fromkeys(m.group(0) for _, pat in COT_PATTERNS if (m := pat.search(prose))))


def _path_conflicts(text: str) -> list[list[str]]:
    """Return the conflicts: the raw paths under which one file name appears."""
    by_name: dict[str, dict[str, str]] = {}
    for prefix, fname, raw in extract_file_paths(text):
        if fname.lower() not in GENERIC_FILENAMES:
            by_name.setdefault(fname, {}).setdefault(prefix, raw)
    conflicts = []
    for fname, prefixes in sorted(by_name.items()):
        p = list(prefixes)
        if any(prefixes_conflict(p[i], p[j]) for i in range(len(p)) for j in range(i + 1, len(p))):
            conflicts.append(list(prefixes.values()))
    return conflicts


def run(input_data: dict[str, Any]) -> dict[str, Any]:
    fields: list[dict[str, Any]] = input_data.get("fields") or []
    fw_name = input_data.get("framework_key") or "the chosen framework"
    form_mode = isinstance(input_data.get("field_values"), dict)
    findings: list[dict[str, Any]] = []

    def add(rule: str, reason: str, *, field_id: str | None = None,
            quotes: list[str] | None = None, searched_in: list[str]) -> None:
        findings.append({
            "rule_id": rule,
            "severity": SEVERITY[rule],
            "verdict": "fail",
            "field_id": field_id,
            "quotes": quotes or [],
            "searched_in": searched_in,
            "reason": reason,
        })

    if form_mode:
        parsed = {str(k): str(v or "").strip() for k, v in input_data["field_values"].items()}
        header_style = "form"
        segments = {k: v for k, v in parsed.items() if v}  # pattern rules run per field
        full_text = "\n\n".join(segments.values())
        all_scope = list(segments) or [f["id"] for f in fields]
    else:
        full_text = input_data.get("body") or ""
        parsed, styles = parse_prompt_sections(remove_input_variables_block(full_text), fields)
        header_style = "none" if not styles else ("mixed" if len(styles) > 1 else next(iter(styles)))
        segments = {"body": full_text}
        all_scope = ["body"]
        if not parsed:
            add("STRUCTURE-1",
                f"Cannot split the prompt into {fw_name} fields: no recognised `## X — ...`, "
                "`## [X] ...` or `<tag>` headings.",
                searched_in=["body"])
        if len(styles) > 1:
            add("STRUCTURE-3",
                "Mixed heading styles: " + ", ".join(sorted(styles)) + ".",
                quotes=list(styles.values()), searched_in=["body"])

    # Required fields (in text mode only when the split worked)
    if form_mode or parsed:
        for f in fields:
            if f.get("required") and not parsed.get(f["id"], "").strip():
                add("STRUCTURE-1",
                    f"Required field {f.get('token')} — {f.get('label', f['id'])} is empty or missing.",
                    field_id=f["id"], searched_in=[f["id"]])

    # Placeholders and a field example copied word for word
    for seg_id, seg in segments.items():
        hits = _placeholders(seg)
        if hits:
            add("STRUCTURE-2", "Unfilled placeholder.",
                field_id=seg_id if form_mode else None, quotes=hits, searched_in=[seg_id])
    for f in fields:
        val, example = parsed.get(f["id"], ""), f.get("example", "")
        if val and example and norm_ws(val).lower() == norm_ws(example).lower():
            add("STRUCTURE-2",
                f"Field {f.get('token')} is the framework example copied word for word.",
                field_id=f["id"], quotes=[val], searched_in=[f["id"]])

    # The same file name under conflicting folders, across fields too
    for paths in _path_conflicts(full_text):
        add("WHOLE-1", f"One file appears under {len(paths)} conflicting folder paths.",
            quotes=paths, searched_in=all_scope)

    # Warnings
    for seg_id, seg in segments.items():
        fid = seg_id if form_mode else None
        if hits := [h for h in _shouting(seg) if h in seg]:
            add("RULES-3", "Empty threat, promised tip or shouted capitals.",
                field_id=fid, quotes=hits, searched_in=[seg_id])
        if hits := [h for h in _bare_cot(seg) if h in seg]:
            add("STEPS-2", "Bare \"think step by step\" or a demand to reveal reasoning.",
                field_id=fid, quotes=hits, searched_in=[seg_id])

    blocking = sum(1 for f in findings if f["severity"] == "block")
    return {
        "ok": blocking == 0,
        "parsed_fields": parsed,
        "header_style": header_style,
        "findings": findings,
        "blocking_count": blocking,
        "warning_count": len(findings) - blocking,
    }
