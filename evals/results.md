# Results

Claude Haiku 5.5 in Claude Code, isolated runs ([turn.sh](turn.sh)), tasks from
[tasks.md](tasks.md). One run per task unless noted. Read this as a smoke test, not a benchmark.

## Without the skill (T1, T2, T3)

- 0 of 3 asked a question before writing.
- T1 and T3 left blanks such as `[np. …]` or `[YOUR NAME / ROLE]` for the person to fill.
- T2 invented rules the person never gave (a 30-day threshold) and told the agent to act
  without asking.
- No framework, no check.

## With the skill, version 0.1.0 (2026-12-29)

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

Sonnet and Opus, installs without subagents, and T1 and T3 on version 0.3.0.

## Three clients, one video prompt (2026-12-30)

The shared opening request asked for a prompt for an approximately ten-minute video
about using prompting frameworks. Follow-up answers varied. Two sessions wrote in
the same directory and one later copied the decisions to a sibling directory.
These traces diagnose workflow defects and cannot establish a model ranking.

| Client | Observed behavior in the initial delivery | Regression to check |
|---|---|---|
| Codex | Delivered a link first. Treated editorial pacing as delegated. Reported self-review after invalid quotes. | Check decision sources and distinguish self-review from independent review. |
| Antigravity | Identified the gap between a terminal installation and a chat audience. Delivered a link and review notes before the user asked for the text. | Verify the target environment and show the complete text on first delivery. |
| Claude Code | Shared decisions with another run. Showed a version while review was pending and appended a full reference list. | Isolate runs, wait for the verdict, keep only necessary source material. |

For a repeat, hold answers and attachments constant. Check first delivery, equality
of the copy block and TXT, unsupported decisions and whether a fresh executor
can work from the supplied inputs. Record review retries separately from edits.

## Audit and fixes for 0.3.0 (2026-12-30)

An interrupted T5 run and the three client sessions above were read back step by step.
The runs below were made while fixing, so each used the version current at that moment.

| Found | Fix |
|---|---|
| The model closed the interview itself and asked nothing. | Closing needs the person's words in `closed_quote`. |
| It edited a prompt after a failed review and delivered it. | `deliver` refuses text without a passing review unless `--draft` is given. |
| Its own guesses were recorded as "given" or "delegated". | Sources must start with `user:` or `file:`, and consent needs a quoted fragment. |
| The hurry rule had been shortened in the rewrite. In T2 the model wrote with invented defaults and no question. | The rule and its table are back at the top of SKILL.md. |
| After "enough" it pasted a prompt and skipped the review. | The remaining steps are listed in order. |
| A file-cleaning task was recorded as `text` in 2 of 3 runs, so permissions and recovery were not asked for. | The instructions say when a task is `operational`. |
| Whole reviews were rejected over form: a third real quote, a section name in an unused field. | Those no longer count. Every quote must still exist in the prompt. |
| A run folder was created inside the skill's own folder, where writing was blocked. | `start` refuses to run there. |

| Run | Asked first | Outcome |
|---|---|---|
| T5 B, marketing managers | yes, 2 questions | passed an independent review, 2 warnings |
| T5 A, first-year students | yes, 2 questions | draft, labelled as not passed: the third review was rejected over form. The corrected gate accepts that review, which holds 3 real blockers |
| T2, before the hurry rule came back | 0 of 1 | no review, said so |
| T2, after | 10 of 10 | one run then skipped the review after "enough", which led to the ordered steps |
| T2 with the ordered steps, "enough" | yes, 4 of 4 | 3 sent to a reviewer and delivered as labelled drafts with the gaps listed. The fourth could not save its files and delivered an unchecked draft, labelled as such |
| T4 with a complete request, final version | yes, 1 question | passed an independent review, 4 warnings |

Two more T2 runs had reached the review when this was written and are not counted.
Smaller slips in the T4 run: English section headings in a Polish prompt, and the link
pointed to `prompt.md` instead of `prompt.txt`.

The two T5 sessions had the same requested name and kept separate folders, decisions and
reviews.

## Browser chat without Python, 0.4.0 (2026-12-30)

T2 with "dość, daj co masz" as the second message, separate agents switched off. This imitates a
browser chat inside Claude Code; it is not a run in claude.ai itself.

| Version | Tools left | Asked first | After "enough" |
|---|---|---|---|
| chat steps next to the scripted steps in SKILL.md | shell and files | 0 of 1, it went for the scripts | |
| the same | none | 1 of 1 | usable prompt, but with an invented 90-day limit |
| chat steps by default, scripted steps in `references/agent.md` | shell and files | 10 of 10 | no scripts run, nothing deleted for good; one run added a 7-day limit nobody asked for |
| the same | none | 1 of 1 | usable prompt, open choices named |

The model still picks folder names and file types by itself.

T3 in English: one run answered at once with a word range it made up. SKILL.md now says that
anything about to be reported as "I assumed" is the next question; after that 5 of 5 runs asked
first, and a complete translation request still got its prompt with no questions.

The same task with separate agents available: after the split, 2 of 3 runs forgot the reviewer
once the person said "enough". `gate.py start` now prints what the next turn must do, and
4 of 4 runs started the reviewer. Only the start was counted there, not the verdicts.

The framework table then moved into SKILL.md, so browser chats use the same set as agents. Five
more runs without separate agents: all gave a usable prompt; a content request came out with the
CO-STAR parts in order, the folder task once in ROCKET parts and once only loosely in any.
No run named its framework.

What the scripts cannot prove:

- That a quote attributed to the person is real. The script checks its form, not the chat.
- That a separate reviewer wrote `review.json`.
- That the model ran the scripts at all.
