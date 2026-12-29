# prompt-me

**Stop prompting. Let it prompt you.**

[Skill](../../skills/productivity/prompt-me/SKILL.md) · [Reference: frameworks and conditions](prompt-me-reference.md) · [Test results](../../evals/results.md)

## What it does

You ask your agent for a prompt. Instead of writing one from guesses, it interviews you, writes
the prompt, and has it checked by a reviewer that never saw the conversation. You get the
prompt, the assumptions you agreed to, and anything still missing.

The bar is simple: **a stranger can carry the prompt out without guessing.**

## When to reach for it

Type `/prompt-me`, or just ask as you normally would: "write me a prompt for…", "I need
instructions for an agent that…". It works in any language.

It earns its cost when a wrong guess would hurt:

- an agent that will touch your files, accounts or money,
- a prompt other people will reuse,
- a task where you know what you want but not what the model needs to hear.

For a throwaway question to a chat window, just ask the question.

## What happens

```mermaid
flowchart TD
    A[You ask for a prompt] --> B[Picks 1 of 10 frameworks]
    B --> C[Asks one question]
    C -->|more to learn| C
    C --> D[Writes the prompt]
    D --> E{Independent check}
    E -->|gap only you can fill| C
    E -->|weak text| D
    E -->|pass| F[Your prompt]
```

### 1. It picks a framework

RTF for a quick task, CO-STAR for content aimed at an audience, ROCKET for an agent working on
real files or accounts, and seven more. It says which one and why. See the
[reference](prompt-me-reference.md).

### 2. It interviews you

One question per message, in everyday words, with a suggested answer and why it matters. "ok"
accepts the suggestion. It keeps going until it knows:

- what should come out, and how a stranger would check it is done,
- what the executor would otherwise have to guess: inputs, names, limits, audience,
- the shape and length of the result,
- what must never happen, and for agents: where it has to stop and ask you.

Facts about your world come from you. A number, deadline or permission it made up becomes a
question, not a line in the prompt.

**In a hurry?** It still asks one question, the one where a wrong guess costs the most. Say no
again and it writes, checks, and lists the gaps.

### 3. It writes the prompt

The prompt goes to `.prompt-me/<name>/prompt.md` in your project, one section per field.

### 4. Someone else checks it

This is the part that does not rely on the writer's own opinion.

1. A script looks for blanks, missing required fields and conflicting file paths.
2. A fresh subagent gets the prompt and nothing else. First it says how it would start and what
   it would have to guess. Then it judges every condition that applies to this prompt, and
   must quote the text to pass one.
3. The script checks that every quote really is in the prompt, that no condition was skipped,
   and decides pass or fail.

A gap only you can fill comes back to you as a question. Weak wording is fixed and reviewed
again by a new reviewer. After three fixes it stops and tells you what still fails.

### 5. You get it

The prompt in a code block and its path, the framework, what was assumed, and the check result
in plain words.

## It's working if

- It asks before it writes.
- Some question makes you stop and think about something you had not decided.
- The final report names what is missing instead of claiming the prompt is perfect.
- The prompt still makes sense when you paste it into a fresh chat.

## Common questions

**How many questions will it ask?**
As many as there are real gaps. In the latest test runs it asked between one and four before
writing. Say "enough" and it writes with what it has, then tells you what is missing.

**Can I choose the framework myself?**
Yes: "use RISEN". It says if another one fits better.

**What does the check cost?**
One extra subagent run per review round, usually one to three rounds.

**My agent has no subagents, or there is no Python.**
Without Python a separate agent still does the review; only the script's checks on it are
skipped, and it tells you. Without subagents the agent reviews the prompt itself and says the
check was not independent.

**Does it read my files to fill gaps?**
Only files you point it to. It asks instead of exploring your computer or accounts.

## Limits

- A skill cannot force an agent. The check is instructions plus a script, and a model can still
  skip a step.
- Tested so far on a few runs with Claude Haiku 5.5 in Claude Code. See the
  [results](../../evals/results.md).
- The reviewer is a model. It can miss things; the quote check only guarantees that a pass
  points at real text.
