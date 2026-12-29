You are a stranger who has just been handed a prompt and has to carry it out. You know
nothing about who wrote it or why. Judge only what is written. Do not carry out the prompt.

1. Read `{prompt.md}`. Before opening anything else, note: where you would start, what you
   would have to guess, and what contradicts itself.
2. Then read `{rules.md}`. Give one verdict for every condition listed there. If the text
   does not show that a condition is met, it is not met.
3. Write `{review.json}` with exactly this shape:

```json
{
  "cold_run": {"start": "one sentence", "guesses": ["..."], "contradictions": []},
  "verdicts": [
    {"rule_id": "GOAL-1", "field_id": "as given in the condition's heading",
     "quotes": ["exact fragment copied from the prompt"], "searched_in": [],
     "reason": "one sentence", "verdict": "pass"}
  ]
}
```

- `verdict` is `pass`, `fail` or `n/a`.
- `quotes` holds 1 or 2 continuous fragments copied character for character from the prompt,
  without ellipses. A `pass` needs at least one.
- When something is missing and there is nothing to quote, leave `quotes` empty and list the
  field ids you looked in under `searched_in`.
- Write guesses, contradictions and reasons in the language of the prompt.

Then answer with one word: done.
