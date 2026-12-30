# prompt-me

**Stop prompting. Let it prompt you.**

[Skill](../skills/prompt-me/SKILL.md) · [Reference: frameworks and conditions](reference.md) · [Test results](../evals/results.md)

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
    A[You ask for a prompt] --> B[Picks a framework]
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
real files or accounts, and seven more. It keeps this choice internal. See the
[reference](reference.md).

### 2. It interviews you

One question per message, in everyday words, with a suggested answer and why it matters. "ok"
accepts the suggestion. It keeps going until it knows:

- what should come out, and how a stranger would check it is done,
- what the executor would otherwise have to guess: inputs, names, limits, audience,
- the shape and length of the result,
- what must never happen, and for agents: where it has to stop and ask you.

Facts about your world come from you. A number, deadline or permission it made up becomes a
question, not a line in the prompt.

**In a hurry?** If a material gap remains it asks one question, the one where a wrong guess costs the most. Say no
again and it writes, checks, and lists the gaps.

### 3. It writes the prompt

During the interview the author records decisions and their sources in `decisions.json`.
When a choice changes, the interview gate reopens dependent decisions and generates
`brief.md`. It rejects a decision without a source and an approval without your own
words, and it only lets the interview end when you ended it. A changed audience, for instance, can reopen tone and detail. The author
checks the framework again before writing. A closed interview with outstanding
decisions produces a labelled draft.
The prompt goes to `.prompt-me/<name>/prompt.md` in your project, one section per field.

### 4. Someone else checks it

This is the part that does not rely on the writer's own opinion.

1. A script looks for blanks, missing required fields and conflicting file paths.
2. A fresh reviewer reads the prompt first. It records how to start, what it would
   have to guess and where instructions conflict. Material guesses and contradictions
   block approval. Discretionary choices can be warnings.
3. The reviewer then checks the rubric and the decisions in the brief, looking for
   lost requirements and unsupported additions. For operational tasks and ROCKET or
   RISEN it walks through a fictional success and failure without taking action.
4. The script checks the revision, coverage, verdicts and quoted evidence. A failed
   report gets one retry. A missing decision goes back to you unless you ended the
   interview. A wording problem goes back to the author.

The author reviews the initial draft and up to three revisions with fresh reviewers.
Repeated blockers without progress end the loop early. A blocked or unchecked draft
is labelled as such. To review a prompt from an older version, reconstruct the brief
from the original decisions and prepare a fresh review. Old reports lack a revision ID.

### 5. You get it

The last part of the chat response is the full copyable prompt. The identical
text is available in `.prompt-me/<name>/prompt.txt`. The working file `prompt.md`
keeps the framework tokens for parsing. Each run has an independent folder
created by `gate.py start <short-name>`. The reviewer sees the exported text.
Run `gate.py deliver <framework> <folder>` to print the copy block again. It refuses
a text that has no passing review unless you add `--draft`, which labels it as one.

## It's working if

- It asks only about missing decisions.
- The prompt carries forward your latest corrections.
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

**Does it need Python?**
No. In a browser chat, or in an agent without subagents, it asks, writes and checks the prompt
itself, runs no scripts, and says the check was not independent. The sections above about scripts
and the reviewer describe an agent with subagents. There Python adds checks on the reviewer;
without it the review is still independent and you are told the script checks were skipped.

**Does it read my files to fill gaps?**
Only files you point it to. It asks instead of exploring your computer or accounts.

## Limits

- A skill cannot force an agent. The check is instructions plus a script, and a model can still
  skip a step.
- Tested so far on a few runs with Claude Haiku 5.5 in Claude Code. See the
  [results](../evals/results.md).
- The reviewer is a model. It can miss things; the quote check only guarantees that a pass
  points at real text.
