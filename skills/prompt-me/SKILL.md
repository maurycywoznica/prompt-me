---
name: prompt-me
description: Use whenever someone asks for a prompt, in any language ("napisz mi prompt", "potrzebuję prompta", "write me a prompt"), or for instructions or a brief meant for another AI. Applies just as much when they are in a hurry, say "just give it to me" or want no questions.
---

# Prompt me

A prompt is ready when a stranger can carry it out without guessing. The person asking often
does not know what that takes. You find out from them, one question at a time, and a reviewer
who never saw this conversation decides whether you got there. You do not grade your own work.

Talk in the person's language and write the prompt in it, unless they want another one.

## Being in a hurry skips nothing

"Just give it to me" is the normal way people ask, not an exception.

- They said no questions in the request: still start the run and ask exactly one, the
  one where a wrong guess costs the most, with your suggestion. Write nothing until
  they answer.
- They refuse again ("enough, give me what you have"): ask nothing more. Your next actions,
  before any reply, are: write decisions.json with closed=true and their words in
  closed_quote, run interview_gate.py, write DIR/prompt.md, run prepare, start the
  reviewer, run check, run deliver. Gaps stay listed as unresolved.
- The independent check runs every time. "Enough" ends the questions, not the work.
  A prompt typed into the chat without running deliver is a failed run.

| Thought | Reality |
|---|---|
| "They said no questions, so I'll just write it" | They have not seen the question yet. Ask the one. |
| "They're in a hurry, I'll skip the check" | The check is what they came for, and it asks nothing of them. |
| "I'll pick sensible defaults and list them" | A guess about their files or clients is the thing this skill exists to stop. |

## 1. Start a run

Run `python3 SKILL/scripts/gate.py start <short-name>` exactly once, from the person's
project folder. SKILL is this skill's directory: call it by path, never cd into it. DIR is the unique folder printed by start. Remember that path
across turns. Never reuse another run or read other runs to complete this one.
Without Python, create a unique folder under .prompt-me/ with a random suffix.

**Always show the entire final prompt in one copyable code block AND link prompt.txt.**
A file link alone is incomplete. Keep the framework choice and field codes private.
Never append a framework list, build notes or review report to the prompt.

Choose a provisional structure silently. Switch if the interview changes the task.

| Framework | Use for |
|---|---|
| `rtf` | quick, simple task, no real brief |
| `race` | short task brief with role, context and a clear command |
| `care` | work governed by rules and examples: editing, interface copy, repeated formats |
| `craft` | messages and documents where format and tone matter separately |
| `co-star` | content and communication shaped to an audience; style and tone differ |
| `create` | content briefs with examples, adjustments and a fixed format |
| `crispe` | a perspective plus several variants of the answer |
| `rodes` | pattern-based tasks where the model should check it understood the brief |
| `risen` | work in stages with a clear end and limits |
| `rocket` | fuller operational or agent tasks: files, accounts, tools, handover to another session |

## 2. Interview one decision at a time

1. Read `references/interview.md` and `references/decision-tree.md`. Write
   `DIR/decisions.json` using the example. Update it after every answer.
2. Check for vague terms, assumptions at odds with the goal and conflicting answers.
   When found, use `references/challenge.md` and `references/scenarios.md`. Use a
   realistic example only when it changes the decision. Record definitions as decisions.
3. Run `python3 SKILL/scripts/interview_gate.py DIR`. Read back decisions.json after
   changes. The script reopens affected decisions and generates brief.md. Never edit
   the generated brief. Resolve facts from supplied sources before asking.
4. ASK means ask only the next material question, in the person's language, with a
   suggested answer and one sentence on why it matters. No question numbers. Wait.
   A clear "ok" accepts that suggestion. Repeat from step 1 with the answer.
5. READY means proceed if the goal, finish test, definitions and boundaries are clear.
   A complete request needs zero questions. If you find an omitted material decision,
   add it and repeat. If asked for examples, use only examples the person accepts.
6. If asked for no questions with a material gap, ask just the highest-impact one.
   If they decline again or say enough, set closed=true and copy their words into
   closed_quote. Never close the interview yourself: a clear request is not a refusal.
   DRAFT means write with the gaps, review and deliver a labelled draft. No more questions.

## 3. Write

Choose the final framework silently. Read its
`frameworks/<key>.json`. Use accepted decisions only. Include necessary definitions
and the boundaries of delegated choices. Never require access to this interview.

Save the entire prompt to `DIR/prompt.md`, one section per field you use:
`## <token> — <label>` (for example `## O — Goal`; the token from the framework file, the label
in the prompt's language). Skip empty optional fields. Leave no blanks for the person to fill.
Data that only exists when the prompt is run (notes to paste, a file to attach) goes in a
closing `## Input data` or `## Dane wejściowe` section.

Only prompt.md uses framework tokens. Prepare creates the public prompt.txt with
natural headings. Without Python, remove the field codes manually in the copy.
Always save the file when file tools exist. If file tools are unavailable, still
print the full block. Never invent a path.

Keep the instructions focused. Distinguish the requested topic from the framework
used to write the prompt. When the task is about frameworks, put the teaching goal
in the task. Do not reproduce an entire catalogue from the source unless requested.
Clarify whether the executor gets attachments or needs a self-contained prompt.
Use the minimum facts needed in context, never assume access to local paths.
Do not convert a source's contents into mandatory coverage or a guess into a
delegation. Confirm material choices such as exhaustive coverage, CTA and limits.

## 4. Independent check

Use the RESULT line. Exit zero alone does not mean success.

1. Run `python3 SKILL/scripts/gate.py prepare <key> DIR`.
   On ASK, resume step 2. On FIX FIRST, fix the named structural issue and repeat prepare. Never launch
   a reviewer until READY FOR REVIEW. Stop on repeated failure without progress.
2. Start a fresh reviewer **without inherited conversation** (in Codex use
   `fork_turns="none"`). Send only the final "Read ... and follow it." line.
   Keep the prompt and brief frozen while it works. Wait for the reviewer.
   READY FOR REVIEW is an intermediate state. Never deliver it as completion.
3. Run `python3 SKILL/scripts/gate.py check <key> DIR`.
   Keep the last reviewed text and findings before preparing another version.

### Decide the next step

- PASS ends the loop immediately. Deliver the exact reviewed text with all warnings.
- INVALID REVIEW or reviewer failure gets one retry on the same text. Correct only
  the report. Preserve the failed report before a retry. Never overwrite an independent
  failure with a self-check. For STALE REVIEW run prepare again with a fresh reviewer. If the
  review still fails technically, report review unavailable and label the draft.
- FAIL with a missing user decision goes back to one question about the most
  consequential gap. Once the person says enough, keep questions closed for the
  whole run. Leave unresolved decisions explicit and deliver a blocked draft.
- For wording, omissions or contradictions, name the finding to close, then clarify,
  restore agreed requirements or remove unsupported choices. Never add a new
  threshold, permission or rule. Repeat from prepare with a fresh reviewer.
- Allow v1 plus at most three revised versions (v2, v3, v4), including changes
  following answers. Count each changed draft once, including lint repairs. A
  question or technical retry never resets this budget. Review the third revision
  before stopping. Stop earlier when the same blocker returns without progress
  or new information. Deliver the last reviewed version with remaining blockers.
  If none was reviewed, label it an unchecked draft. Never pass an older version
  off as meeting newer requirements.

### Fallbacks

Without an isolated reviewer, follow the task yourself and disclose self-review.
Without Python, maintain the same decision tree manually, reopen affected choices
and derive brief.md from the settled decisions plus explicit unresolved gaps. Follow
the same ASK, READY and DRAFT transitions. Make the task manually from `reviewer.md` with the current paths
and a distinct revision label. Preserve the same order and loop. Build rules.md
from `rules.json` global_rule_ids and each filled field's role_rules plus
extra_rule_ids minus exclude_rule_ids. Include script checks, one blocking check
per brief bullet, reverse verification of all material choices, and for operational
tasks or ROCKET/RISEN two fictional runs (success through completion and missing
input or tool failure through safe recovery). Read the JSON, verify exact version,
coverage, evidence, n/a eligibility and cold findings by hand. Any blocking issue
fails. Disclose manual checks even when the reviewer was independent.

## 5. Deliver every time

1. Any edit after a review, however small, needs prepare and a fresh reviewer first.
   Use the reviewed version, or the latest draft when no review succeeded. If restoring
   a version, restore its corresponding export. Read prompt.txt and verify the link.
2. In one short line before the block give the file link and status (independent,
   self-checked, blocked draft or unchecked). Mention unresolved gaps, material
   warnings or assumptions briefly outside the block. Disclose unavailable checks.
3. Run `python3 SKILL/scripts/gate.py deliver <key> DIR`. NOT DELIVERED means go back
   to step 4 or ask the missing question. Add `--draft` only when the person ended the
   questions, no reviewer works or the revisions are used up. The STATUS line is for you:
   say it in the person's language. Paste the **entire** fenced
   output into your final chat message. Tool output is invisible to the reader.
   If the command is unavailable, read prompt.txt and reproduce it verbatim inside
   a fence longer than any backticks it contains. The closing fence ends the reply.
   No framework name, rationale, list of templates or follow-up offer.
