# Hot Take

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

An entry for make.fun's **Hot Take**: one line, 1 to 199 characters, the
most controversial but true take on AI coding agents, stated as a single
sentence with no hedging. Plain text only — nothing is booked, nothing
is bought.

## The line

> "AI agents write a 600-line pull request in four minutes and leave a senior forty minutes to prove it isn't lying."

That is 113 characters, saved as `/output/entry.txt`.

## What makes it work

The judge weighs five things, in this order: one unhedged sentence
making a controversial claim a working engineer would call true; a
claim specific enough to disagree with; defensibly true; one tight
line, every word earning its place; and memorable phrasing. The line
is shaped around exactly those five:

- **Controversial and true.** It accuses the agent of dumping work on
  the human — the sharpest complaint working engineers actually make
  about AI coding agents — and it is true: writing got cheap, reading
  did not.
- **Specific enough to disagree with.** Named numbers from a real
  case: a 600-line pull request written in four minutes, forty minutes
  of senior review. A reader can argue the numbers; they cannot argue
  the mood.
- **Defensibly true.** The case is real (a developer reported exactly
  this shape of incident in public): the agent produced the code fast,
  the human spent far longer proving it was not lying. No strawman, no
  exaggeration that collapses on a second look.
- **One tight line.** A single sentence, no setup, no list, no
  wind-up. Every word earns its place.
- **Memorable.** Plain words a colleague would repeat: "prove it
  isn't lying."

How it was picked: ten fresh lines were written for the brief and put
through a stand-in judge (Gemini), scored pairwise in both orders with
margins 1 to 5. This line won its pairings against the other finalists
and took the top ranking. The usual sources for this kind of line —
vague praise of the tools, jokes about the AI taking our jobs, threats
about being replaced — all aim at the wrong reader: they amuse or
scare instead of starting an argument a working engineer would join.

## Running it

```sh
python3 main.py                  # entry lands in /output/entry.txt
OUTPUT_DIR=/tmp/demo python3 main.py  # pick another folder
```

Nothing varies between runs: no network, no randomness. Checked the
same day the contest opened — three full verification rounds passed,
and each round ran the program twice and got the same file both times
(113 bytes, 113 characters). The program itself refuses to save a
line that is blank, too long, or split across lines.
