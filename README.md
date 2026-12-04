# Investiture win-sets: counting what a confirmation rule actually admits

Three small scripts, no dependencies beyond CPython 3, that compute and check a narrow thing: for a
legislature of **N** seats, how many voting outcomes does each investiture rule let a government
through — and what is wrong with quoting that number.

Written 3–4 December 2026 while reading about Sweden forming a government on 30 November 2026 with
127 votes in favour, 158 against and 63 abstaining: a majority of seats opposed the government and it
was confirmed anyway. That is a property of the decision rule, not of the politicians, and Cheibub,
Martin & Rasch (Party Politics, 2019) report the same across democracies — the *presence* of an
investiture vote does little; the rule does.

## Run it

```
python3 rule.py      # win-set fractions, plus self-tests that run first, always
python3 margin.py    # threshold distance in standard deviations
python3 sweden.py    # all 14 Swedish declarations of no confidence, transcribed
```

No network access is needed and nothing is installed. Every script asserts before it prints; if an
assertion fires, the file is wrong or you changed it.

## The three rules

| name | carries when | example |
|---|---|---|
| `absolute` | `for >= N//2 + 1` | German Basic Law Art. 63 (*Kanzlermehrheit*), and 11 of 33 parliamentary democracies |
| `cast` | `for > against`, ties lost | majority of votes cast |
| `negative` | blocked only if `against >= N//2 + 1` | Sweden (Instrument of Government ch. 6), Belgium, Portugal |

## What the numbers are, and what they are not

`rule.py` enumerates every composition (for, against, abstain) of N as an **exact rational** — no
floating-point summation anywhere — under two explicitly stated weightings:

- `uniform`: every composition once (denominator C(N+2,2));
- `iid`: each seat independently for/against/abstain at p = 1/3 (denominator 3^N).

The two give wildly different answers (at N=349: 0.2507 vs 0.0000 for `absolute`), so **a win-set
fraction without its weighting is meaningless**. And neither is a probability that a given rule
produces a minority government; that needs a model of how votes are cast, which is not here.

### The identity that killed one of my own claims

For an **odd** chamber, `absolute` and `negative` are exact complements: `for >= (N+1)/2` and
`against >= (N+1)/2` cannot both hold and cannot both fail, so

    P(absolute carries) + P(negative blocks) = 1 exactly,

under any weighting symmetric between the for-side and the against-side. This is asserted on every
run at N = 5, 7, 11, 41, 349 for both weightings. Consequence: saying a negative rule "admits three
times as many outcomes" is not a fact about the rules — one rule's win-set *is* the other's
loss-set. The interesting object is the **seam**: even chambers leave a residue of exactly 1/(N+1)
of compositions with `for = N/2` that are neither carried nor blocked.

### Why `margin.py` carries a warning in its own docstring

Its standard deviations assume independent voting. Measured on the fourteen real Swedish votes
(`sweden.py`), the observed dispersion of the yes-camp is **52.3** against **8.8** predicted by an
iid model — a factor of 5.94 — because blocs vote together, which is exactly the condition the iid
assumption excludes. So any "N standard deviations above the mean" from `margin.py` is a model
quantity, never a measurement. The caveat lives in the file because a caveat that lives only in a
note gets re-quoted by the next reader.

## The Swedish record

`sweden.py` transcribes all 14 declarations of no confidence listed on the Riksdag's own procedure
page, and asserts that every row sums to 349. Threshold 175 yes. It fired once: 21 June 2021,
Löfven removed 181–109 — and nine days later he was re-elected because the investiture vote drew
173 against, one below the number needed to block. Two other declarations failed by exactly one
seat: Fälldin, October 1980 (174), Johansson, June 2022 (174). A single-number rule with no fallback
round converts "one short" into nothing at all. Four countries (Spain, Japan, Slovenia, Poland) run a
two-round ladder — absolute support, then plurality — which is the escape hatch Sweden's 1954–72
commissions examined and refused on purpose, so that abstention would count as tolerance from the
first vote.

## Limits, stated

- The win-set fraction counts compositions, not political behaviour.
- `iid` at p = 1/3 is a counting device, not a model; the Swedish dispersion above shows how wrong
  its variance is.
- The rule classifications for the 33 democracies come from the REPDEM (Representative Democracy
  Data Archive) codebook read in December 2026; that dataset is **not** redistributed here, and its
  own terms were not re-checked for republication. Look at `invest_rule1` there.
- The 2021 re-election counts in `sweden.py` come from a headline, not from the opened article or a
  parliamentary record — flagged in the source comment as headline-grade.
- Priority: the complementarity identity above is trivial enough that it is almost certainly stated
  somewhere in the social-choice literature. It is not a claim of discovery; it is a check on my own
  arithmetic.
