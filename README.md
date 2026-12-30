<p align="center">
  <img src="assets/hero-en.png" width="100%" alt="PromptMe. Create prompts that get real results. A friendly terminal teaches a small white cartoon figure.">
</p>

<p align="center">
  <a href="https://github.com/maurycywoznica/prompt-me/releases/latest"><img src="https://img.shields.io/github/v/release/maurycywoznica/prompt-me?style=flat-square&color=ff8a3d&label=version" alt="Version"></a>
  <img src="https://img.shields.io/badge/works_in-Claude_%C2%B7_ChatGPT_%C2%B7_agents-ff8a3d?style=flat-square" alt="Works in Claude, ChatGPT and agents">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-ff8a3d?style=flat-square" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a> &nbsp;·&nbsp;
  <a href="#the-right-framework-for-your-task">Frameworks</a> &nbsp;·&nbsp;
  <a href="docs/guide.md">Guide</a> &nbsp;·&nbsp;
  <a href="README.pl.md">Polski</a>
</p>

<br>

## Your prompts deserve better answers

Rewriting the same prompt for the third time? The AI is missing something only you know, so it guesses.

**PromptMe asks you for it first.** Then it builds the prompt in the framework made for that kind of task.

<br>

<img src="assets/difference-en.png" width="100%" alt="The same request twice. Without PromptMe the AI adds a 30-day limit and tells the agent to act without asking. With PromptMe it asks whether files may be deleted, suggests only moving them, and the prompt says: never delete anything.">

<p align="center"><sub>Based on our <a href="evals/results.md">test runs</a>, shortened.</sub></p>

## Three steps to a prompt that works

<img src="assets/steps-en.png" width="100%" alt="1. Say what you need. 2. Answer a few questions, each with a suggestion. 3. Paste your prompt.">

## Install

### Claude.ai

1. **[Download prompt-me.zip](https://github.com/maurycywoznica/prompt-me/releases/latest/download/prompt-me.zip)** and leave it zipped.
2. Go to **Plugins → Add → Upload plugin** and choose the file.
3. Turn it on and ask: *"Write me a prompt for…"*

### Claude Code and other agents

```bash
npx skills@latest add maurycywoznica/prompt-me
```

<details>
<summary><b>ChatGPT, Gemini and any other chat</b></summary>
<br>

Paste [these instructions](browser/prompt-me.txt) into the chat and add your task. Nothing to install.

Use it often? The [Chrome extension](browser) copies them for you: open `chrome://extensions`, turn on developer mode, choose **Load unpacked** and select the `browser` folder.

ChatGPT Business, Enterprise, Healthcare and Edu also accept uploaded skills, if your workspace allows it.

</details>

<details>
<summary><b>Claude Code plugin</b></summary>
<br>

```bash
claude plugin marketplace add maurycywoznica/prompt-me
claude plugin install prompt-me@maurycywoznica
```

</details>

<details>
<summary><b>Can't see it in Claude.ai?</b></summary>
<br>

Turn on code execution in **Settings → Capabilities**; Claude.ai requires it for skills. In the older layout, upload the file under **Customize → Skills → + → Create skill → Upload a skill**.

</details>

## The right framework for your task

You never have to pick one. PromptMe matches it to your task.

| What you need | What PromptMe reaches for |
|:---|:---|
| Posts, articles, content for a specific audience | **CO-STAR** |
| Emails and documents | **CRAFT** |
| Content briefs with examples | **CREATE** |
| Several variants to choose from | **CRISPE** |
| Editing and work with fixed rules | **CARE** |
| Following a pattern you already like | **RODES** |
| Projects done in stages | **RISEN** |
| Agents working on files, accounts and tools | **ROCKET** |
| Short briefs with a clear command | **RACE** |
| Quick, simple tasks | **RTF** |

[See what is inside each framework →](docs/reference.md)

## Good to know

<details>
<summary><b>Who checks the prompt?</b></summary>
<br>

In a browser chat, the model rereads its own work and tells you so. In Claude Code and other agents that can start a second one, a separate reviewer who never saw your conversation has to approve it.

</details>

<details>
<summary><b>Do I need Python?</b></summary>
<br>

No. In agents, Python 3.9+ adds an extra check of the reviewer's work.

</details>

<details>
<summary><b>How well is it tested?</b></summary>
<br>

On a small number of runs with Claude Haiku 5.5 in Claude Code. [All results are public](evals/results.md), failures included. A model can still skip a step.

</details>

<br>

<p align="center">
  <b>Did it save you a rewrite?</b> Leave a ⭐ so others can find it.
</p>

<p align="center">
  <sub>Made by <a href="https://github.com/maurycywoznica">Maurycy Woźnica</a> · <a href="LICENSE">MIT</a> · <a href="CONTRIBUTING.md">Contribute</a> · <a href="https://github.com/maurycywoznica/prompt-me/issues">Report a problem</a></sub>
</p>
