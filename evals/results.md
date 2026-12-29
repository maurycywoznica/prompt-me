# Results

Claude Haiku 5.5 in Claude Code, isolated runs ([turn.sh](turn.sh)), tasks from
[tasks.md](tasks.md). One run per task unless noted. Read this as a smoke test, not a benchmark.

## Without the skill (T1, T2, T3)

- 0 of 3 asked a question before writing.
- T1 and T3 left blanks such as `[np. …]` or `[YOUR NAME / ROLE]` for the person to fill.
- T2 invented rules the person never gave (a 30-day threshold) and told the agent to act
  without asking.
- No framework, no check.

## With the skill, current version (2026-12-29)

| Run | Questions before writing | Review rounds | Result |
|---|---|---|---|
| T3, English | 4 | 2 | passed |
| T2, Polish, hurried, first run | 3, until told "enough" | 3 | not passed, delivered with the gaps listed |
| T2, Polish, hurried, second run | 1 | 2 | passed |
| `/prompt-me` with nothing else | asked what the prompt is for | | |

A full run cost a few US cents.

What still goes wrong:

- While closing review findings it can still make small choices of its own. In T3 it decided
  where the meeting date goes. It listed them as choices to correct.
- The reviewer can miss things. In the second T2 run it passed a prompt with one garbled
  verification step. Its cold reading had flagged the step as unclear, and the report said so.
- Fixes can introduce new contradictions. In the first T2 run three rounds were not enough.

## Without Python (2026-12-29)

T2, Polish, hurried, with `python3` replaced by a command that fails.

| Fallback in SKILL.md | Independent review | What happened |
|---|---|---|
| "check `rules.json` by hand" | no, the model checked itself | said the prompt had not passed a formal check and asked for Python |
| reviewer gets `reviewer.md` and `rules.json` | yes, 3 rounds | not passed, gaps listed; trusted the reviewer's reply and did not say the script had not run |
| the same, reading `review.json` as its own step and saying so in the delivery | yes, 2 rounds | passed and said the script had not run; `gate.py check`, run afterwards with Python, also passed it |

In this mode the reviewer also judges the six conditions the script normally checks.

## Earlier drafts

Before the rules and framework notes were translated from Polish, T1, T2 and T3 passed in
1, 3 and 2 review rounds. Found by testing and fixed along the way:

- "Just give it to me" made the model skip the interview and the check. Asking before writing
  went from 0 of 5 runs to 6 of 6 after the hurry rule.
- While fixing review findings, the model added rules the person never chose.
- It edited a prompt after the last review and delivered the unreviewed version.
- It kept editing a prompt that had already passed.
- It tried to list the real Downloads folder to fill a gap (stopped by permissions).
- The script flagged an intended `[TBD]` marker as a blank.

## Not tested yet

Sonnet and Opus, agents other than Claude Code, installs without subagents, and T1
on the current version.
