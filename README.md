<p align="center">
  <a href="docs/guide.md">
    <img src="assets/banner.svg" alt="/prompt-me: Stop prompting. Let it prompt you." width="100%">
  </a>
</p>

# Prompt Me

[![test](https://github.com/maurycywoznica/prompt-me/actions/workflows/test.yml/badge.svg)](https://github.com/maurycywoznica/prompt-me/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-ff8a3d)](LICENSE)
![Python optional](https://img.shields.io/badge/python-optional-14181f)
![No dependencies](https://img.shields.io/badge/dependencies-none-2ea043)

**[Prompt Me](docs/guide.md)** by Maurycy Woźnica —
ask your agent for a prompt and it interviews you instead of guessing. [Po polsku](README.pl.md)

The full prompt appears in one chat block. An agent also saves it at `.prompt-me/<name>/prompt.txt`.

## In the browser: claude.ai

1. Download [prompt-me.zip](https://github.com/maurycywoznica/prompt-me/releases/latest/download/prompt-me.zip).
   Leave it zipped.
2. In claude.ai open **Plugins**, choose **Add**, then **Upload plugin**. In the older layout it is
   **Customize > Skills > + > Create skill > Upload a skill**.
3. Switch the skill on and ask as usual: "write me a prompt for…".

Skills in claude.ai need code execution turned on in **Settings > Capabilities**. Prompt Me
itself needs no Python there. ChatGPT takes uploaded skills on Business, Enterprise, Healthcare
and Edu plans, if your workspace allows it.

**Any other chat:** paste [the starter instructions](browser/prompt-me.txt) and add your task.
The [Chromium extension](browser) does the copying for you: open `chrome://extensions`, turn on
developer mode, choose **Load unpacked** and select the `browser` directory.

In a browser chat the model checks its own prompt and says so. With an agent that can start
a separate reviewer, the check is independent.

## Agent quickstart

```bash
npx skills@latest add maurycywoznica/prompt-me
```

Then type `/prompt-me`, or ask as you normally would: "write me a prompt for…", in any language.

<details>
<summary><b>Claude Code plugin</b></summary>

Inside Claude Code (2.1.275 or later):

```
/plugin install prompt-me --marketplace maurycywoznica/prompt-me
```

Or from your terminal:

```bash
claude plugin marketplace add maurycywoznica/prompt-me
claude plugin install prompt-me@maurycywoznica
```

</details>

## Why

A model asked for a prompt fills the gaps with guesses, and the guesses look just as
confident as the facts. On three test tasks without the skill (Claude Haiku 5.5) it asked
nothing. In two it left `[blanks]` for you to fill, and in the third it made up a 30-day rule
and told the agent to act without asking.

prompt-me fixes that in three moves:

- **It asks first.** One question at a time, each with a suggested answer. "ok" is enough.
- **It uses a framework.** The one that fits your task is selected internally.
- **Someone else checks.** A reviewer that never saw your chat must quote the prompt to pass
  it, and a script verifies every quote.

## What it looks like

From a test run, shortened:

> **You:** Write me a prompt that turns my messy meeting notes into a follow-up email to the client.
>
> **prompt-me:** What should the email do?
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
    A[You ask for a prompt] --> B[Picks a framework]
    B --> C[Asks one question]
    C -->|more to learn| C
    C --> D[Writes the prompt]
    D --> E{Independent check}
    E -->|gap only you can fill| C
    E -->|weak text| D
    E -->|pass| F[Your prompt]
```

The full story is in the [guide](docs/guide.md); every framework and all 33
quality conditions are in the [reference](docs/reference.md).

## Good to know

- **Python is optional.** In a chat nothing runs: the model asks, writes and checks its own text.
  An agent that can start subagents gets an independent review, and with Python 3.9+ a script
  also checks the reviewer's answer.
- **Tested** on a few runs with Claude Haiku 5.5 in Claude Code ([results](evals/results.md)).
  Other models and agents are not tested yet.
- **A skill is not a lock.** It is instructions plus a script, and a model can still skip a step.

Found a case where it guessed instead of asking? [Open an issue](https://github.com/maurycywoznica/prompt-me/issues)
([how to report](CONTRIBUTING.md)).

## License

[MIT](LICENSE)
