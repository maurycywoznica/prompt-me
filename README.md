<p align="center">
  <a href="docs/productivity/prompt-me.md">
    <img src="assets/banner.svg" alt="/prompt-me: Stop prompting. Let it prompt you." width="100%">
  </a>
</p>

# Skills

[![test](https://github.com/maurycywoznica/skills/actions/workflows/test.yml/badge.svg)](https://github.com/maurycywoznica/skills/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-ff8a3d)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-14181f)
![No dependencies](https://img.shields.io/badge/dependencies-none-2ea043)

Agent skills by Maurycy Woźnica. The first one is **[prompt-me](docs/productivity/prompt-me.md)**:
ask your agent for a prompt and it interviews you instead of guessing. [Po polsku](README.pl.md)

## Quickstart

```bash
npx skills@latest add maurycywoznica/skills
```

Then type `/prompt-me`, or ask as you normally would: "write me a prompt for…", in any language.

<details>
<summary><b>Claude Code plugin</b></summary>

Inside Claude Code (2.1.275 or later):

```
/plugin install maurycywoznica-skills --marketplace maurycywoznica/skills
```

Or from your terminal:

```bash
claude plugin marketplace add maurycywoznica/skills
claude plugin install maurycywoznica-skills@maurycywoznica
```

</details>

## Why

A model asked for a prompt fills the gaps with guesses, and the guesses look just as
confident as the facts. On three test tasks without the skill (Claude Haiku 5.5) it asked
nothing. In two it left `[blanks]` for you to fill, and in the third it made up a 30-day rule
and told the agent to act without asking.

prompt-me fixes that in three moves:

- **It asks first.** One question at a time, each with a suggested answer. "ok" is enough.
- **It uses a framework.** 10 to choose from, picked for your task and explained in one line.
- **Someone else checks.** A reviewer that never saw your chat must quote the prompt to pass
  it, and a script verifies every quote.

## What it looks like

From a test run, shortened:

> **You:** Write me a prompt that turns my messy meeting notes into a follow-up email to the client.
>
> **prompt-me:** I'm using **CRAFT**. A follow-up email is a message where layout and tone need to
> be set separately. First question: what should the email do?
> *My suggestion:* recap the decisions made, then list each action item with its owner and due date.
>
> **You:** Yes, decisions plus who does what and by when. Under 200 words.
>
> **prompt-me:** What should happen when the notes don't name an owner or a due date?
> *My suggestion:* the email shows "TBC", and nobody gets a name or date the notes don't give.
> *Why it matters:* a guessed deadline sent to a client becomes a commitment you then have to keep
> or walk back.
>
> **You:** ok

Two more questions later, the prompt was written and passed the check on the second review.

## How it works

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

The full story is in the [guide](docs/productivity/prompt-me.md); every framework and all 33
quality conditions are in the [reference](docs/productivity/prompt-me-reference.md).

## Skills

### Productivity

- **[prompt-me](skills/productivity/prompt-me/SKILL.md)**: get interviewed, get a checked
  prompt. [Guide](docs/productivity/prompt-me.md)

## Good to know

- **Needs** an agent that can run commands and start subagents. With Python 3.9+ a script also
  checks the reviewer's answer; without it the review is still independent. Without subagents it
  says the check was not independent.
- **Tested** on a few runs with Claude Haiku 5.5 in Claude Code ([results](evals/results.md)).
  Other models and agents are not tested yet.
- **A skill is not a lock.** It is instructions plus a script, and a model can still skip a step.

Found a case where it guessed instead of asking? [Open an issue](https://github.com/maurycywoznica/skills/issues)
([how to report](CONTRIBUTING.md)).

## License

[MIT](LICENSE)
