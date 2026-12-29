---
name: prompt-me
description: Use whenever someone asks for a prompt, in any language ("napisz mi prompt", "potrzebuję prompta", "write me a prompt"), or for instructions or a brief meant for another AI. Applies just as much when they are in a hurry, say "just give it to me" or want no questions.
---

# Prompt me

A prompt is ready when a stranger can carry it out without guessing. The person asking often
does not know what that takes. You find out from them, one question at a time, and a reviewer
who never saw this conversation decides whether you got there. You do not grade your own work.

Talk in the person's language and write the prompt in it, unless they want another one.

## 1. Pick a framework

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

Say in one line which one you chose and why. Then read only `frameworks/<key>.json`: its
fields, and what belongs in each.

## 2. Interview

Do not write the prompt yet. Ask **one question per message**, in everyday words, with your
suggested answer and one line on why it changes the result. "ok" must be enough to accept it.
One question asks for one thing: "how many people, and any allergies?" is two questions.

Keep asking until you can answer all of these from what the person said or confirmed:

- What exactly should come out, and how would a stranger check it is done?
- What would the executor have to guess: inputs, where they are, who it is for, names, limits?
- What shape and length should the result have?
- What must never happen? For an agent that touches files, accounts or money: what may it do
  alone, and where must it stop and ask?

Every fact and every choice about the person's world comes from them. A number, deadline,
folder name, threshold or permission you thought up goes into a question, never silently into
the prompt. Use what the conversation and the files they pointed you to already say. Do not
explore their computer or accounts to fill a gap: ask.

If they do not know what a good result looks like, offer to search the web for examples
(without their data), show what you found with links, and use only what they accept.

### Being in a hurry skips nothing

"Just give it to me" is the normal way people ask, not an exception.

- They said no questions in the request: still ask exactly one, the one where a wrong guess
  costs the most, with your suggestion. Write nothing until they answer.
- They refuse again, after seeing that question: stop asking, write, run the check, and
  deliver with the list of gaps.
- The independent check runs every time.

| Thought | Reality |
|---|---|
| "They said no questions, so I'll just write it" | They have not seen the question yet. Ask the one. |
| "They're in a hurry, I'll skip the check" | The check is what they came for, and it asks nothing of them. |
| "The task is simple and I can guess the rest" | A guess about their files or clients is the thing this skill exists to stop. |

## 3. Write

Save to `.prompt-me/<short-name>/prompt.md`, one section per field you use:
`## <token> — <label>` (for example `## O — Goal`; the token from the framework file, the label
in the prompt's language). Skip empty optional fields. Leave no blanks for the person to fill.
Data that only exists when the prompt is run (notes to paste, a file to attach) goes in a
closing `## Input data` or `## Dane wejściowe` section.

## 4. Independent check

`<skill>` is this skill's base directory.

1. `python3 <skill>/scripts/gate.py prepare <key> .prompt-me/<short-name>`
2. Start a new subagent with exactly the one line that command prints. Send nothing else:
   a reviewer who knows what you meant cannot see what is missing.
3. `python3 <skill>/scripts/gate.py check <key> .prompt-me/<short-name>`

Then act on the result:

- A gap only the person can fill: ask (step 2), update the prompt, run the gate again.
- Weak or contradictory text: fix it yourself and run the check again, with a new reviewer.
  A fix clarifies, merges or removes. It adds no rule, number or step the person did not
  choose: a condition that needs a new decision is a question, or a gap you list.
- After the third fix, stop. Deliver the version the reviewer last saw, unchanged, with what
  it failed on.
- `PASS`: deliver at once. Warnings go into the report; a prompt that passed is not edited.

The cold reader's guesses are not rules, but each one is either a question or a fix.

No subagents available: follow `review-task.md` yourself and say the check was a
self-check, not an independent one.

No Python: the review stays independent. The script only prepares the task and checks the
answer, so do its part by hand:

1. Start a new subagent with only this, paths filled in:

   > Read `<skill>/reviewer.md` and follow it. `{prompt.md}` is
   > `.prompt-me/<short-name>/prompt.md` and `{review.json}` is
   > `.prompt-me/<short-name>/review.json`. `{rules.md}` is `<skill>/rules.json`: judge the
   > conditions in `global_rule_ids` and those `role_rules` gives the roles of the filled fields
   > (`<skill>/frameworks/<key>.json` names each field's roles).

2. Read the `review.json` file itself, not only the reviewer's reply. Every quote must really be
   in the prompt and no condition may be missing, or ask for a new review. The result is FAIL if
   a condition marked `blocking` fails.

## 5. Deliver

In the person's language, in this order:

1. The prompt in a code block, and the file path.
2. The framework, in one line.
3. What you assumed with their "ok", so they can correct it.
4. The check result: passed or not, by an independent reviewer or not, and every unmet
   condition in plain words (no rule codes, no script names) with what they would need to
   tell you to close it. Without Python, also say that the automatic checks did not run.
