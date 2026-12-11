# IDEA.md — It Works on My Machine: One Line Excuse

## The line

> My laptop's hosts file still pointed the API at localhost, so every test passed — until the CTO clicked it live at 9 a.m. and got my grocery list instead.

## Why this line

The brief asks for the excuse right after "it works on my machine": specific,
sayable out loud, funny on the first read, with one true detail beating a
generic bug joke. The judge weighs, in order: (1) it is a one-line excuse
after "it works on my machine"; (2) humour lands in one read; (3) it names the
exact thing that differed; (4) it names the exact hour or the exact person
watching; (5) it sounds like something every reader has said after a green
local test.

This line is built to hit all five:

- **Exact thing that differed:** the laptop's `hosts` file still pointed the
  API at `localhost`. Not "the cache" or "an env var" in the abstract — a
  concrete, checkable, self-inflicted misconfiguration. It also explains *why*
  the tests were green: every call never left the machine.
- **Exact hour + exact person:** 9 a.m., live, clicked by the CTO. The
  failure is not hypothetical; it happens in front of the worst possible
  witness, at a specific time.
- **The twist lands in one read:** the payoff is not an error page — the CTO
  gets the author's *grocery list* instead of the product. Mundane, visual,
  embarrassing, and it needs no second pass to get.
- **Relatable:** every developer has shipped something that only worked
  because of a leftover local hack. The confession is specific but the shame
  is universal.
- **No烂梗:** no "have you tried turning it off and on again", no demo gods,
  no blaming the user. The joke is the gap between "every test passed" and
  the grocery list.

## Alternatives considered and rejected

- *Timezone/clock skew* ("my clock was three days behind, so the expired
  certificate looked fine") — specific, but the payoff is an abstract expiry
  error; less visual than the grocery list.
- *Stale shell session holding the API key* — plausible, but "the shell
  closed" is a weak punchline; the failure mode is invisible to the reader.
- *Demo database with one user (me)* — funny, but the confession is softer:
  it blames test data rather than the author's own machine lying to them.

## Implementation

`main.py` holds the line as a single constant and writes it (plus one trailing
newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output/entry.txt`.
Python 3.13 standard library only, no network, no secrets, no reading of
anything outside the repository. The line is 154 characters (155 with the
trailing newline), within the 200-character gate, exactly one line, UTF-8.
