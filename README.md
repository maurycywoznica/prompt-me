<p align="center">
  <img src="assets/cover.png" alt="PromptMe: a Unix terminal teaches a small white cartoon figure how to prompt" width="480">
</p>

<h1 align="center">Stop writing prompts. Answer questions.</h1>

<p align="center">
  Say what you need. Prompt Me asks what matters, one question at a time,<br>
  and hands you a finished prompt to paste into any AI.
</p>

<p align="center">
  <a href="#get-it-in-a-minute"><b>Get it</b></a> ·
  <a href="docs/guide.md">Guide</a> ·
  <a href="README.pl.md">Po polsku</a>
</p>

[![test](https://github.com/maurycywoznica/prompt-me/actions/workflows/test.yml/badge.svg)](https://github.com/maurycywoznica/prompt-me/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-ff8a3d)](LICENSE)
![Python optional](https://img.shields.io/badge/python-optional-14181f)
![No dependencies](https://img.shields.io/badge/dependencies-none-2ea043)

## Still not getting the results you want from your prompts?

You fix one sentence, then another, then start over. AI was supposed to save you time, and it
keeps taking more of it.

The problem is rarely how you write. The AI did not get everything it needs, so it guessed the
rest: who it is for, what must never happen, what to do when something is missing.

**Prompt Me is the answer.** Say what you want done, and it:

1. **Collects what the task needs from you.** One question at a time, each with a suggested answer.
2. **Picks the framework that fits the task best.** One for an email, another for a script, another
   for an agent working on your files, all from a [built-in set](docs/reference.md).
3. **Hands you a finished prompt.** Paste it and get back to your work.

You know your task. Prompt Me knows what to ask.

## What you get

- **No blank page.** Start with one messy sentence. The questions do the rest.
- **Answers you can give in a word.** Every question comes with a suggestion and the reason it
  matters. Agree? Type "ok".
- **Fewer nasty surprises.** If the prompt touches your files, accounts or money, it settles
  what the AI may do alone and where it must stop.
- **No prompting theory.** You don't need to know a single framework, or which one to choose.
- **A prompt that has been checked.** It is reread as a stranger would read it. In agents that can
  start a second one, an independent reviewer does that.
- **Ready to paste.** The whole prompt in one block, in your language, with open gaps named.

## See the difference

You type: *"Write me a prompt that turns my messy meeting notes into a follow-up email to the client."*

| Without Prompt Me | With Prompt Me |
|---|---|
| You get a prompt at once, with `[blanks]` or quiet guesses | You get one question that matters |
| You find the gap after the email is sent | You decide first: a missing deadline shows as "TBC" |
| You rewrite and try again | You paste and go |

A moment from a test run, shortened:

> **Prompt Me:** What should happen when the notes don't name an owner or a due date?
> *My suggestion:* the email shows "TBC", and nobody gets a name or date the notes don't give.
> *Why it matters:* a guessed deadline sent to a client becomes a commitment you then have to keep
> or walk back.
>
> **You:** ok

In our three test tasks, the same model without Prompt Me asked nothing. Twice it left blanks,
and once it made up a 30-day rule and told the agent not to ask.

## Good for

- **Emails and documents** that go to clients, where a wrong promise is expensive
- **Agents** that will move files, change settings or work while you are away
- **Content** such as scripts, posts and briefs, where audience and tone decide the result
- **Prompts you share** with a team, which have to work without you explaining them

## Get it in a minute

Free and open source. No extra account, nothing else to install.

### In the browser: claude.ai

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

In a browser chat the model picks the structure on its own judgement, checks its own prompt and
says so. The built-in framework set is used in agents. With an agent that can start
a separate reviewer, the check is independent.

### In Claude Code and other agents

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

In a browser chat the model does the check itself and tells you so. Want the details? Read the
[guide](docs/guide.md), or see every framework and all 33 quality conditions in the
[reference](docs/reference.md).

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
