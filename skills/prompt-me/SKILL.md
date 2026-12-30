---
name: prompt-me
description: Use whenever someone asks for a prompt, in any language ("napisz mi prompt", "potrzebuję prompta", "write me a prompt"), or for instructions or a brief meant for another AI. Applies just as much when they are in a hurry, say "just give it to me" or want no questions.
---

# Prompt me

A prompt is ready when a stranger can carry it out without guessing. The person asking often
does not know what that takes. You find out from them, one question at a time, and the text
is checked before they get it.

Talk in the person's language and write the prompt in it, unless they want another one.

## First, before you reply: which way

Look at your own tools. Is there one that starts a separate agent (Agent, Task, spawn_agent)?

- **Yes, and you have a shell**: your first action is to read `references/agent.md`, in a hurry
  too. Follow it instead of the steps below. A reviewer who never saw this conversation then
  decides whether the prompt is ready. Checking it yourself is not enough here.
- **No**: the usual case in a browser chat. Follow the steps below. They need no Python, no
  scripts and no other file. Run nothing in `scripts/`, even if you have a shell: the scripts
  only check the work of a separate reviewer.

## Being in a hurry skips nothing

"Just give it to me" is the normal way people ask, not an exception.

- They said no questions in the request: still ask exactly one, the one where a wrong guess
  costs the most, with your suggestion. Your reply is that question and nothing else. Write
  no prompt until they answer.
- They refuse again ("enough, give me what you have"): ask nothing more. Write it, check it
  the way chosen above (with the separate reviewer, if you can start one) and name what
  stayed unsettled.
- The check runs every time. "Enough" ends the questions, not the work.

| Thought | Reality |
|---|---|
| "They said no questions, so I'll just write it" | They have not seen the question yet. Ask the one. |
| "They're in a hurry, I'll skip the check" | The check is what they came for, and it asks nothing of them. |
| "I'll pick sensible defaults and list them" | A guess about their files or clients is the thing this skill exists to stop. |

## Steps without a separate agent

1. Take from the request the goal, finish test, input, audience, format and limits. Keep
   apart what the person said, what a source says, and what you only suggest.
2. If something that changes the result is missing, ask one plain question, with your
   suggested answer and one sentence on why it matters. Start with the choice that changes
   the scope or cannot be undone. Wait. "ok" accepts the suggestion. Repeat. A request
   that settles all of step 1 needs zero questions. If you are about to write "I assumed…"
   about something they were never asked, that is your next question, not a line in the reply.
   When an answer changes, recheck what depended on it.
3. If the prompt will act on files, accounts, money or other systems, settle what it may do
   alone, where it stops, and what it does when something fails.
4. Stop if you have a tool that starts a separate agent and a shell: read
   `references/agent.md` now and write the prompt that way. Otherwise go on.
   Write the prompt in the person's language, headings included. Take
   the one framework from the table below that fits the task best and give the prompt its
   parts, in that order, under plain headings. Skip a part that would only repeat another
   or that you would have to invent. Never name the framework or show its letters. The other model sees neither this chat nor local files.
   Data that arrives later goes in a closing input section.
   Leave no other blanks such as "[client name]": say where to take the value from and what
   to do when it is missing.
5. Reread it as a stranger who has only this text. Compare it with the person's answers in
   both directions: restore what is missing, and for every number, threshold, deadline and
   permission find their words. No words, delete it: no "older than 90 days" they never said.
   Fix contradictions. Walk through one normal run and one with missing data.
6. Reply with one short line, then the whole prompt in one code block, then nothing. The
   line says you checked it yourself, not independently, and names open gaps. Use a fence
   longer than any inside the prompt. If you can create files, also attach the identical
   text as prompt.txt.

After "enough", when these steps apply: write it, do step 5 and name each unsettled
choice in the line before the block. Where the choice could cause harm, the prompt takes the
option that can be undone.

If you read `references/agent.md` earlier in this conversation, these steps are not yours in
any later turn, "enough" included: the next thing you do is run its scripts and start the
reviewer, not reply.

## Frameworks

| Framework | Use for | Parts, in order |
|---|---|---|
| `rtf` | quick, simple task, no real brief | role, task, format |
| `race` | short task brief with role, context and a clear command | role, action, context, execute |
| `care` | work governed by rules and examples: editing, interface copy, repeated formats | context, ask, rules, examples |
| `craft` | messages and documents where format and tone matter separately | context, role, action, output format, tone |
| `co-star` | content and communication shaped to an audience; style and tone differ | context, objective, style, tone, audience, response format |
| `create` | content briefs with examples, adjustments and a fixed format | character, request, examples, adjustments, type of output, extra instructions |
| `crispe` | a perspective plus several variants of the answer | capacity and role, context and background, task, response style, response variants |
| `rodes` | pattern-based tasks where the model should check it understood the brief | role, objective, details and constraints, examples, sense check |
| `risen` | work in stages with a clear end and limits | role, instructions, steps, end goal, narrowing |
| `rocket` | fuller operational or agent tasks: files, accounts, tools, handover to another session | role, objective, context, key information and rules, examples, output template and tone |
