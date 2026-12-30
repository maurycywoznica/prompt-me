# Contributing

Issues are welcome. The most useful one shows what you typed, what the agent did, and what you
expected, with the agent and model you used. Remove anything private from the transcript first.

## Layout

```
skills/prompt-me/   the skill, self-contained: this folder is what gets installed
browser/             starter text and extension for browser chats
docs/                guide and generated reference
evals/               test tasks, results and the gate test
scripts/             repo tooling
```

## Changing prompt-me

- **A condition or a framework:** edit `rules.json` or `frameworks/<key>.json`, then run
  `python3 scripts/build_docs.py` to refresh the reference page.
- **Always run** `python3 evals/test_gate.py` and `python3 scripts/build_docs.py --check`.
  Both need only the standard library.
- **Wording in `SKILL.md`:** it changes how agents behave, so show a run before and after.
  [evals/turn.sh](evals/turn.sh) starts an isolated Claude Code turn with no user settings,
  plugins or MCP servers. [evals/tasks.md](evals/tasks.md) holds the test tasks.

## README images

Edit the texts in `assets/src/build.py` and run it (macOS with Google Chrome).

## Releasing

Raise the version in `.claude-plugin/` and `browser/manifest.json`, then attach the browser ZIP.
It must hold the `prompt-me` folder at its root:

```bash
(cd skills && zip -r ../prompt-me.zip prompt-me -x '*/__pycache__/*')
gh release create vX.Y.Z prompt-me.zip
```

## Style

Plain words, short sentences. A new rule needs a failure it prevents.
