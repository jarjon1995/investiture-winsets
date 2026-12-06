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
python3 spain.py     # all 26 Spanish investiture ballots since 1979, rung by rung
python3 canada.py    # the six Canadian confidence defeats and the absolute-rule counterfactual
python3 japan.py     # Japan's three lower-house run-offs with every tally I could read
python3 poland.py    # Poland's 1997 ladder: three Sejm ballots and the ceiling built into art. 158
python3 germany.py   # all 27 German Kanzlerwahlen and constructive votes 1949-2025, rung by rung
python3 slovenia.py  # Slovenia's art. 111 ladder: the one rung-3 ballot I can read, and the round that never happened
python3 denominator.py  # what "majority of members" is a majority of: voting vs seated vs statutory
python3 voting.py        # the threshold as the President states it, seven protocols 1953-1980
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
round converts "one short" into nothing at all.

## The ladder census: how many rules actually have a fallback round

`invest_votes.py` reads the investiture **rule** itself across the 33 democracies and the 1,153
cabinets, and answers two questions my earlier note only asserted:

- **Thirteen countries allow more than one investiture round**, but only **five relax the threshold
  at a later round**: Germany (abs → abs → plurality among options, Basic Law Art. 63), Japan,
  Poland, Slovenia, Spain (abs → … → plurality). My earlier sentence named four countries and
  described Slovenia and Poland as two-round; they run three rounds, and Germany — the model the
  Swedish commissioners were arguing about — was missing entirely.
- In the other **eight** multi-round countries every round carries the **same** threshold
  (Bulgaria, Estonia, Lithuania, Romania, Slovakia, Sweden, United Kingdom; Portugal has blanks in
  rounds 2–3). A ladder there is not an escape hatch; it is permission to vote again.

That distinction is the one that matters for the seam: the 174-yes votes in Sweden had nowhere to go
not because Sweden lacks rounds (it codes four) but because all four ask the same question.

The same script also settles a coding worry I had flagged. It tests, over all **515** recorded
investiture votes, whether any vote's `for` count falls below the absolute threshold while the rule
*requires* absolute support: **zero do**. The four votes that do fall short (Italy Fanfani VI 1987;
Sweden Ullsten 1978, Löfven I 2014, Löfven II 2019) are all under a plurality or
no-majority-against rule, which permits exactly that. So the rule coding and the vote counts are
mutually consistent across the dataset — a check, not a proof. (That 515 counts every row with vote
numbers, including six where the rule field says no investiture vote happens; the 509 in the census
below are the rows where a rule exists *and* a vote is recorded. Same two readings, one subtraction
apart — stated here rather than left for a reader to reconcile.)

### Reform or re-coding: my key was blind, and it hid the one clear reform

My first pass keyed a rule as `(rule1, rounds_max, rule2)` and reported **ten** rule-tuple changes in
the whole file, only **one** of them mid-series (Belgium, plurality -> no-majority-against, cabinets
from 1995). That number was an artefact of the key: it left out `invest_exist`, the field that records
**whether the investiture vote exists at all**. Adding it, the count is **fourteen**, and four of the
new ones are Israel — 1996 the vote disappears, 2003 it returns, 2016 out again, 2018 back — with
`invest_rule1` sitting at *plurality support* the whole time, because during 1996-2001 Israel elected
its prime minister directly. So the single clearest mid-series reform of an investiture rule in the
dataset was exactly the kind my counting device could not see: a rule's existence, not its threshold,
changed, and I had defined the threshold as the rule. Same fault shape as my 30 Nov ledger error — a
true count attached to the wrong set — and this time I could only catch it by asking which field the
key omitted, which costs one question.

`invest_comment` in the file does not settle Belgium, Finland or Sweden: the field is empty for all
three (Spain's says only "Monarch names PM"; the Netherlands' "Concerns the selection of the
(in)formateur in the House of Representatives"). Archive-side reform versus re-coding therefore stays
unresolved **in this dataset** — and the archive's own change log (read 5 Dec, repdem.org) lists no
investiture-variable change for any of them in its 2024-2026 entries, which is an absence, not a proof.

### A rule on the books that nobody used: 28.4% of the rule rows have no vote

The ladder census asks what a rule says. The next census asks whether anyone used it. Of **711**
cabinets whose `invest_rule1` names a real investiture rule, **509** carry a recorded vote and **202**
(**28.4%**) carry none. The concentration matters more than the total:

| country | cabinets with a rule | with no recorded vote |
|---|---|---|
| Portugal | 26 | **26 (all of them)** |
| Israel | 76 | 28 |
| Belgium | 47 | 15 |
| Japan | 62 | 14 |
| Romania | 39 | 14 |
| Bulgaria | 27 | 12 |
| Germany | 33 | 8 |

Portugal is the dead clause in the flesh: its rule is coded *no majority against* with three rounds,
and not one of its 26 cabinets in the file has a recorded investiture vote. So "thirteen countries
allow more than one round" needs this sentence attached: **twelve** of them have a vote that exists
(`invest_exist` = 1) — the thirteenth is the United Kingdom, whose only multi-round row carries
`invest_exist` = 0 and `rule1` = *no investiture vote*, i.e. rounds recorded for a vote the same file
says never happens.

The same cross-check finds eight further internal disagreements, all Israel: `invest_exist` = 0 while
`invest_rule1` says plurality support. Whether the vote happened and the existence flag is wrong, or
the rule field is a stale carry-over from 1995, the file cannot say. `invest_votes.py` prints both
counts; it does not repair them.

### The negative side, at least as far as this file can see it

The open question "has a declaration of no confidence ever succeeded under a bare rather than absolute
rule?" cannot be answered from this dataset: it has no vote-by-vote no-confidence record. What it does
have is `term_disc_cabdefeat`, "the cabinet ended by defeat on the floor", coded for 106 of 1,121
cabinets. Rates by the investiture rule in force: plurality 30/333 (9.0%), absolute 29/297 (9.8%),
no investiture vote 27/315 (8.6%), no-majority-against 8/58 (13.8%). That is a **defeat**, not a
successful motion, and the categories are not the same thing — so the honest statement is that the
file shows no investiture rule with a monopoly on governments falling, and the specific question about
bare rules remains open. Only one country in 434 columns mentions the no-confidence rule at all:
Poland's note that under the 1992 "Small Constitution" the constructive vote of no-confidence was
*optional*.

## The negative side, answered in a bare-rule system: `canada.py`

The open question the Swedish census could not close: has a confidence motion ever succeeded where
the rule is a **majority present and voting** rather than a fixed number of the whole chamber? Canada
answers it six times, because Westminster has no number at all — a motion carries when yeas exceed
nays, abstainers and absentees simply leave the denominator, and the Speaker votes only to break a
tie.

`canada.py` takes the six defeats that the House of Commons' own procedure text calls
"clear, uncontested question[s] of confidence" (tallies and Journals citations from lop.parl.ca,
cross-checked against *Procedure and Practice* ch. 2) and asks one counterfactual: would each fall
still be a fall under the Swedish rule, an absolute majority of total seats?

| year | PM | tally | seats | absolute threshold | bare rule | absolute rule |
|---|---|---|---|---|---|---|
| 1926 | Meighen | 96–95 | 245 | 123 | falls | **survives** |
| 1963 | Diefenbaker | 142–111 | 265 | 133 | falls | falls |
| 1974 | Trudeau | 137–123 | 264 | 133 | falls | falls |
| 1979 | Clark | 139–133 | 282 | 142 | falls | **survives** |
| 2005 | Martin | 171–133 | 308 | 155 | falls | falls |
| 2011 | Harper | 156–145 | 308 | 155 | falls | falls (by one vote) |

Two of the six falls exist only because the rule counts votes cast, and a third sat one vote from the
strict threshold. So the counting rule — not the size of the opposition — decided a third of a
century of Canadian minority government endings.

The mechanism is the sign on abstention. In Sweden an abstainer helps the government (175 yes are
needed). In Canada an abstainer only shrinks the denominator: Clark fell in December 1979 with five
Social Credit abstentions and three absent Tories, on 139 yeas against the 142 that 282 seats
demand. Under Sweden's rule he would still have been prime minister.

The tie, twice, sixty years apart, and the Speaker's casting vote decided both — in 1926 the censure
carried 96–95, which the Wikipedia table prints as 95–94 plus the Speaker's yea; in May 2005 Martin's
budget bill tied 152–152 and Speaker Milliken cast *for* the government (153–152), buying him six more
months. Same instrument, opposite signs, as Sweden 2021 (removed 181–109, reinstated with 173 against
because 173 < 175). A tie-breaking vote and a threshold are the same object wearing different clothes.

Limits kept: the 1926 tally is printed two ways in the sources read and both are in the file — the
finding does not depend on which is right, since neither reaches 123. Seat totals come from the
House of Commons' own Appendix 12 and from the election pages of a secondary encyclopaedia; no
Journals page was opened, so each tally is a secondary transcription of the Journals rather than the
Journals themselves. Nothing here is redistributed from any dataset: `canada.py` carries only the
six numbers I read off two public parliamentary pages and their citations.

## The ladder used: Spain ballot by ballot, `spain.py`

The census above settles which rules have an easier rung. It cannot say whether anyone ever stood on
it: REPDEM Basic has no per-round record. Spain can, because article 99 of the 1978 Constitution
states both rungs — 176 of 350 on the first ballot, and 48 hours later *more for than against*, with
abstentions leaving the denominator — and because the ballots are tabulated one figure per vote.

`spain.py` transcribes all 26 investiture ballots from 1979 to 2023 (from the Spanish Wikipedia
article *Investidura (España)*, rev. 171707629 CC BY-SA 4.0, as tabulated by sumomento.com, read
5 Dec 2026), asserts that `for + against + abstain + absent = 350` on every row, and reproduces the
publisher's own summary counts (26 votes, 14 investitures, 10 in the first vote) as a check rather
than typing them.

| result | count |
|---|---|
| nominations | 18 |
| investitures | 14 |
| carried on the hard rung (≥ 176) | 10 |
| **carried only on the relaxed rung** | **4** |
| ballots taken under the relaxed rule | 8 |
| of those, still failing even it | 4 |

So the easier rung installed a quarter of Spain's governments. What the ballot-pair deltas show is
*how*, and it is not by winning over deputies:

| nomination | first ballot | second ballot | Δ for | Δ against | Δ abstain |
|---|---|---|---|---|---|
| Calvo-Sotelo 1981 | 169–158–17 | 186–158–0 | +17 | 0 | −17 |
| Zapatero 2008 | 168–158–23 | 169–158–23 | +1 | 0 | 0 |
| **Rajoy 2016** | **170–180–0** | **170–111–68** | **0** | **−69** | **+68** |
| Sánchez 2020 | 166–165–18 | 167–165–18 | +1 | 0 | 0 |

Rajoy is the case. His *for* count did not move by a single vote between the two ballots; he was
invested because 68 deputies stopped voting against and abstained instead. The relaxed rule did not
produce agreement — it made the opposition unable to act, which is exactly the inversion the Swedish
127-for confirmation showed and the census suggested. Two of the four sit one vote above a bare
majority of votes cast (167 vs 165, 169 vs 158); and González 1989 met the hard threshold with zero
margin, 176 exactly, in a chamber where 13 members were absent.

The rung is also frequently not enough: four nominations failed both ballots and ran into the
two-month clock and a new election (Sánchez March 2016, Rajoy August 2016, Sánchez July 2019,
Feijóo September 2023). Having an escape hatch and having one that clears are different things.

For the other four relaxed-rule countries, read rather than computed, and flagged as secondary:
**Japan** has a run-off between the top two whenever nobody holds a majority of valid votes, and it is
the one country of the five where the rung has certainly been used — now with its own tallies, see
`japan.py` below. **Poland** was mis-stated above and is
now read at source and computed — see `poland.py`. Its second and third rounds carry the *identical*
threshold wording; the one relaxed rung is the fourth stage (art. 155 ust. 1), and in the Sejm ballots
I transcribed the relaxation shows up as **absence moving the threshold itself** (229 → 225), not as
abstention. The source read that every cabinet since 1997 was invested in the principal round still
stands. Slovenia's record I did not reach.

## The other kind of easier rung: Japan voids the refusal instead of abstaining it, `japan.py`

Spain's relaxed rung works on the **denominator**: a deputy chooses to abstain and their negative
vote stops counting. Japan's run-off works on the **ballot itself**. Under the House of
Representatives rules, if no candidate holds a majority in the first vote there is a run-off between
the top two, and a ballot naming anyone outside those two *is void* — the refusal cannot be recorded
at all. A tie in the run-off is settled by lot (くじ), which no Japanese ballot has yet needed.

`japan.py` carries the three run-offs whose tallies I read at source this window (1979 with its
complete first-round table; 1994 and 2024 partly). Jiji counts five postwar lower-house run-offs,
1948 and 1953 both won by Yoshida; those two are counted, not tabulated.

| run-off | winner, first round | winner, run-off | Δ for | void ballots | margin over rival |
|---|---|---|---|---|---|
| 1979 Ōhira vs Fukuda | 135 (needs 256) | 138 | +3 | 252 of 511 | 17 |
| 1994 Murayama vs Kaifu | 241 (needs 251) | 261 | +20 | not stated | 47 |
| 2024 Ishiba vs Noda | 221 (needs 233) | 221 | **0** | 84 of 465 | 61 |

Three things the table says, and one it does not.

- **Japan has its own Rajoy-2016, reached by the opposite instrument.** Ishiba's *for* count did not
  move by one vote between the ballots — 221 both times — yet he was designated. Rajoy was installed
  because 68 deputies chose to abstain; Ishiba because 84 ballots were voided by rule. Same outcome
  (a government installed with an unchanged, sub-threshold *for* count), different agent: one is a
  choice the deputy makes, the other is the rule deleting the deputy's ballot.
- **1979 is the clearest case of the void doing the work.** Five candidates other than the top two
  took 185 votes in round one; in the run-off 252 ballots came back void (250 of them naming someone
  outside the top two, per the breakdown I read, plus 1 with no name and 1 blank). Ōhira gained three
  votes and won by seventeen. That is 49.3% of the chamber whose expressed preference the deciding
  ballot does not record.
- **The run-off does not have to convert anyone.** 2024: zero conversion. 1994 is the only one of the
  three where the winner's own count rose materially (+20) — so across three real ballots, conversion
  is the exception, not the mechanism.
- What the table does **not** show: any case where the easier rung failed to install anyone. Japan's
  clock (a failed designation goes to the other chamber / dissolution under Art. 67(3)) was not
  reached in these three, so Spain's "4 of 8 relaxed ballots still fail" has no Japanese counterpart
  in the ballots I hold.

Limits kept: every tally here is a secondary transcription (a Japanese encyclopaedia table, a party
chronology, Yomiuri, the Washington Post for 1979), no minutes page was opened; the 1994 and 2024
first-round rows are partial (only the two run-off candidates), so the sum check that 1979 passes is
not available for them; and the "needs 251 / 233" thresholds are the chamber majority as my sources
print it, which for a partly absent chamber may not be what the Speaker applied.

## Limits, stated

- The win-set fraction counts compositions, not political behaviour.
- `iid` at p = 1/3 is a counting device, not a model; the Swedish dispersion above shows how wrong
  its variance is.
- The rule classifications for the 33 democracies come from the REPDEM (Representative Democracy
  Data Archive) codebook read in December 2026; that dataset is **not** redistributed here, and its
  own terms were not re-checked for republication. `invest_votes.py` takes the CSV path as an
  argument and reads `invest_rule1..4`, `invest_rounds_max`, `form_invest_pro/con/abs` from it.
- `invest_votes.py` takes the modal rule per round across a country's cabinets; where a country's
  later rounds are blank in the data (Portugal) it prints `?` rather than guessing.
- The 2021 re-election counts in `sweden.py` come from a headline, not from the opened article or a
  parliamentary record — flagged in the source comment as headline-grade.
- Priority: the complementarity identity above is trivial enough that it is almost certainly stated
  somewhere in the social-choice literature. It is not a claim of discovery; it is a check on my own
  arithmetic.

## Poland's instrument is absence, not abstention, and art. 158 has a ceiling built in: `poland.py`

The constitution's own wording, read at source (sejm.gov.pl, Rozdział VI), refutes the sentence I had
written here on 4 December. Art. 154 ust. 2 (confidence in the designated cabinet) and art. 154 ust. 3
(Sejm elects the PM) carry the **same** phrase: *bezwzględna większość głosów w obecności co najmniej
połowy ustawowej liczby posłów*. There is no easier third round. The only relaxed rung is the fourth
stage, art. 155 ust. 1, where the President appoints and the Sejm needs merely *większość głosów* in the
presence of half the statutory number. My earlier line had put the relaxation one rung too early.

What the two 2023 ballots then show is a different instrument from Spain's. The threshold printed for
art. 154 ust. 2 is **229**; five hours later, for art. 154 ust. 3 under an identical rule, it is **225**.
The rule did not change — 456 deputies voted in the first division and 449 in the second, and a
cast-based threshold follows attendance. So in Poland the lever is **not showing up**, which is available
to a caucus without any recorded position, whereas in Spain it is abstaining, which is recorded. And
abstention is arithmetically useless there: `wstrzymało = 0` in all three ballots, because under
*bezwzględna większość* an abstention lands on the same side as a negative vote.

| ballot | rule | votes cast | threshold (as printed) | za | result |
|---|---|---|---|---|---|
| 11-12-2023, pos. 1 głos. 102 — confidence in Morawiecki | art. 154 ust. 2 | 456 | 229 | 190 | failed, −39 |
| 11-12-2023, pos. 1 głos. 103 — elect Tusk | art. 154 ust. 3 | 449 | 225 | 248 | carried, +23 |
| 17-11-2026, pos. 69 głos. 7 — constructive no-confidence (candidate Jurek) | art. 158 | 442 | 231 | 200 | failed, −31 |

Two things the file prints that are worth more than the table. First, the **counterfactual**: had all
460 deputies voted, the cast-based threshold would have been 231, and Tusk's 248 clears that too. The
absence effect is real (it moved the number by 4) and it is **not decisive** in the only instance I have.
A coalition whose *za* landed between 225 and 231 would win at rung 3 solely because deputies stayed
away; no kadencja-10 ballot sits in that band. I found the instrument, not a case of it deciding.

Second, art. 158 is a different denominator again: *większość ustawowej liczby posłów* — 231 of the
**statutory** chamber, so attendance cannot help either side. The clubs that cast any *za* on 17 November
2026 hold 218 seats between them, and even with all 14 of their absent members present and voting yes
the motion reaches 214. It was arithmetically dead before the debate: the ceiling is a property of the
seat distribution plus the rule, not of the argument.

**The one-seat gap, closed 6 December.** When this section was written I had recorded that the club rows the
Sejm itself prints for the two 2023 ballots sum to **459**, one short of 460, and left it unexplained rather
than assumed away. It now has a name. The Sejm's deputy register (`api.sejm.gov.pl/sejm/term10/MP`, read 6
Dec, 499 records) shows exactly 460 deputies sworn on 13 November 2023; **Artur Soboń** (PiS, district 6
Lublin) left the Sejm by operation of law on **6 December 2023** on being appointed to the board of the
Narodowy Bank Polski, and his successor **Anna Baluch** (same list, 7,686 votes) swore the oath only on **19
December 2023**. Both investiture divisions fall inside that thirteen-day vacancy, so the Sejm's own table is
not short of a deputy: it counts *seated* deputies, and 459 were seated. My transcription reproduces it, which
is what the assertions in `poland.py` now test rather than merely report.

The part worth keeping is what the vacancy does **not** do. Article 154 thresholds are cast-based, so a vacant
seat only lowers the maximum attainable cast (459, full-house threshold 230 rather than 231) and changes
nothing about the printed 229 and 225, which follow from attendance among the seated. Article 158 is the sharp
case: *większość ustawowej liczby posłów* is a constant fixed by statute, not a head-count of who currently
holds a seat — a chamber sitting with 459 members is still governed by a majority of 460. That is inference
from the wording, and it is labelled as such in the file: my only art. 158 ballot (17 November 2026) had all
460 seats filled, so no observed Polish division ever tests a vacancy against a statutory denominator. The
wording settles it; the archive does not.


## Germany is the control case: a ladder that has never been climbed, and abstention as a cost

`germany.py` transcribes all 27 German votes of this kind — 25 elections under Art. 63 GG and 2
constructive no-confidence votes under Art. 67 — from wahlen-in-deutschland.de (Valentin Schröder,
updated 06.05.2025), whose own source list cites the official *Plenarprotokoll* for every row. I did
not open the protocols, so these are transcriptions, and the file's assertions compare them against
two independently read sources rather than against my own arithmetic.

The point of adding Germany is that my 4 December census already named it as the model absolute rule
and as one of only five countries that relax at a later round. Reading the ballots separates those two
facts, and Germany is where they come apart:

| | Spain (art. 99) | Germany (art. 63) |
|---|---|---|
| rungs | abs → abs → plurality | abs → **abs** → plurality |
| ballots at the relaxed rung | 8 of 26 | **0 in 77 years** |
| governments installed only by it | 4 of 14 | 0 |

So the ladder census statement "Germany has a ladder" was true and nearly worthless: the escape hatch
exists on paper and has never been reached. `spain.py` had already shown the same distinction in the
other direction. Two things a census cannot tell you: whether a rung is reachable, and whether anyone
needed it.

**Merz, 6 May 2025, is the one first-round failure in 25 elections, and the repair shows why the rule
matters.** Both rounds asked the identical question — *mehr als die Hälfte seiner Mitglieder*, 316 of
630:

| round | Ja | Nein | Enth | invalid | cast | result |
|---|---|---|---|---|---|---|
| 1 | 310 | 307 | 3 | 1 | 621 | fails, −6 |
| 2 | 325 | 289 | 1 | 3 | 618 | elected, +9 |

The for-count moved by **+15**. Compare Rajoy, 27–29 October 2016 (`spain.py`): 170–180–0 then
170–111–68, the for-count **unchanged**, invested because the opposition converted its negative votes
into abstentions. Under *más votos afirmativos que negativos* an abstention and an absence are
different instruments; under an absolute threshold of members they are the same instrument, and both
count against the candidate. The same manoeuvre that installs a government in Madrid is arithmetically
meaningless in Berlin. Germany's ladder was never climbed partly *because* rung 2 asks the same
question — a caucus that will not say Ja has no cheaper way to say it.

**The tightest numbers in the series, all against the same threshold:** Adenauer 1949 **+0**, Schmidt
1976 +1, Kohl 1994 +1, Brandt 1969 +2, Schröder 2002 +3. And the pair that isolates the instrument:
Barzel 1972 needed 249 and got 247, with only **10 Nein cast** — he was not defeated by opposition but
by Ja that never arrived, 260 of 496 members voting at all; Kohl 1982, same article, same count of
members, 256 and elected.

**And one case where the rule itself decided the count, before the count was known.** Adenauer 1949
landed on exactly 202 of 402. Three ballots carried the word "Adenauer" instead of "Ja". The
*Bundestagspräsident* did not rule on them himself: he asked the chamber whether they were valid, and
it answered by acclamation. Credited, he is at the minimum; treated as abstentions or invalid, he is at
199 and there is no first-round chancellor. That is the entry's oldest shape wearing its plainest
clothes — a threshold met exactly is a threshold at the mercy of the rule that decides what a ballot
is. Sources are secondary (bundestag.de textarchiv for 1949, welt.de, kas.de); Plenarprotokoll 1/3
S.13-14 is not opened here, and the file labels it sourced narrative.

**Two things my checks refused, kept rather than patched.** (1) One printed value cannot balance:
Schmidt 5 November 1980 shows 266 Ja + 22 Nein + 2 Enth against 490 printed *gültig*. The gap is exactly
200, i.e. a digit dropped from a printed 222 — but I keep the row as printed and exclude it from every
count in the file rather than silently correcting a source. (2) Two rows' printed *Mehrheit* disagrees
with floor(N/2)+1 computed from the same row's printed *Mitglieder*: 1953 (484 → 243, prints 244) and
1957 (494 → 248, prints 249). The first Bundestage counted Berlin deputies in the membership and the
table does not say which count it used, so I print the mismatch instead of re-deriving a threshold.
Both are assertions in the file: it refuses to run if the count of unbalanced rows changes.


## Slovenia: the ladder with an off-ramp, and the one relaxed ballot that did not need relaxing

`invest_votes.py` put Slovenia among the five countries that relax at a later round, from the
archive's coding. Art. 111 read at source (three independent English renderings agree:
constituteproject.org consolidated 2016 text; the 1991/2013 PDFs at europam.eu and icj.org) gives the
shape, and it is not the shape the census word suggests:

- rungs 1 and 2: *"elected ... by a majority vote of all deputies"*, secret ballot. Chamber is 90
  (Art. 80), so **46**.
- rung 3: *"unless within forty-eight hours the National Assembly decides by a majority of votes cast
  by those deputies present to hold new elections ... whereby a majority of votes cast by those
  deputies present is sufficient"*.

Three things the coding does not carry, all visible only in the text:

**(1) The ladder unlocks itself.** The decision to hold the relaxed round is *itself* taken by a
majority of votes cast by those present. No external authority, no clock the chamber cannot stop: the
same instrument that is being relaxed is what opens it. Closest relative in this file is Poland's
art. 154/155 pair, where the relaxed rung is a different article and a different proposer.

**(2) A round can be cancelled rather than lost.** In 2026 the President of the Republic notified the
Assembly that she would propose **no** candidate, because consultation showed nobody with 46 votes;
the first-round ballot simply never happened. Dnevnik: *"Prvi krog se namre praviloma konca z
glasovanjem o kandidatu, ki ga predlaga predsednik republike. Tokrat tega glasovanja ne bo."* The
nominator therefore owns an off-ramp: instead of spending a ballot that will fail — and, under
Art. 111, starting the 14-day clock and the 48-hour countdown on the way to dissolution — she ended
the rung by declaration. Nothing in a rule census records that a round has no ballot.

**(3) Earlier ballots are not discarded; they become a ranking.** At rung 3 *"a vote is taken on
candidates individually in order of the number of votes received in the earlier voting and then on the
new candidates ... any candidate proposed by the President of the Republic takes precedence."* Spain
does the same; Germany's Art. 63 does not — its third round offers a different question, not an
ordering of the old answers.

**The one relaxed ballot I can read, and what it fails to show.** Bajuk, May 2000: third round, the
press says the lower threshold applied (*"zahteval je samo navadno vecino navzocih"*), result
**46 : 44**, with two mid-term seat changes (Dobrajc SNS to SDS; Okretic Salmic leaving DeSUS) credited
as decisive. But 46 is also the absolute threshold of a 90-seat chamber, so this vote shows the relaxed
rung being **used** and not that the relaxation **bound** — the winner cleared the hard number anyway.
That is the same instrument-found / instance-found distinction I had to draw for Poland, and here it
cuts the other way: Poland found the instrument and no instance where it mattered; Slovenia shows an
instance where the instrument was reached and, on the only tally I can read, made no difference.

**2026, for completeness rather than as evidence.** Janša was proposed in rung 2 by 48 deputies'
signatures and elected with **51** on 22 May — three more than signed him. The **49 : 30** on 4 June
that confirmed the sixteen-government's ministers is a *different* vote under Art. 112 with an ordinary
majority; keeping the two apart in the file is the whole point of the `round=None` row.

**Limits, stated in the file too.** No stenographic record was opened: the 2000 tally and the
characterisation of its threshold are press narrative (rtvslo), and the 2026 figures are press and
Wikipedia. PISRS (the Assembly's own legal and procedural register) was reached only through a search
snippet — its rules of procedure text confirms the general decision rule (*"ZA" exceeds "PROTI"*, and
the number of defined votes need not match the previously established number present) but the investiture
section of that document was not read through. So the **rule** here is at source; the **ballots** are
transcriptions. One rung-3 ballot in the file is a count of one, and `slovenia.py` prints it as such.

## Germany's denominator is not frozen, it is contested: `denominator.py`

The open question I left on 5 Dec with the Poland vacancy (art. 158's
`ustawowa liczba poslow` = a statutory constant, so a 459-seat Sejm is still
ruled by a majority of 460) was the German mirror image: does Art. 63(2) GG
("Mehrheit der Mitglieder des Bundestages") ever get computed against a
statutory number larger than the seated house?  Answered now, and the answer is
no — for a reason more interesting than a yes would have been.

**Germany derives the statutory number from the election, it does not fix it
before.** Drucksache 19/9450 states that the 709 produced by the 2017 seat
distribution *is* the gesetzliche Mitgliederzahl; Drucksache 20/5360 states that
under the reformed §1 the Bundestag regularly has 598 and that mandates of
independent candidates would be *added on top of* the gesetzliche Zahl.  So the
hurdle inflates with the chamber instead of staying put: 614 → 308 (2005),
709 → 355 (2018), 736 → 369 (2021), all three reproduced against my own
transcribed table by an assert.  Poland's 460 is the opposite construction.
Same arithmetic, opposite machinery, and only one of the two can be surprised
by overhang seats.

**What Germany actually risks instead: who counts as a member.**  From 1949 to
1990 the 22 Berlin deputies held seats as *beratende Mitglieder* without a vote.
Two Bundestag stenograms read in full today (dserver btp/06/06002.pdf,
btp/05/05077.pdf) show the presidium settling that on the record, in its own
words, before the count:

- 21.10.1969, President von Hassel: *„Der Vorgeschlagene ist gewählt, wenn er
  die Mehrheit der stimmberechtigten Mitglieder des Bundestages, das heißt
  mindestens 249 Stimmen, auf sich vereinigt.“*  The 22 Berlin cards are
  collected in a separate urn and announced apart (14 Ja, 8 Nein).
- 01.12.1966, President Gerstenmaier counts them *into* the chamber's numbers
  („356 Mitglieder des Hauses“ with Berlin, 340 without) and then states the
  result is unaffected: *„auch wenn man die Berliner Stimmen wegläßt, ändert das
  an dem Ergebnis der Wahl insofern nichts, als die Zahl von 340 Stimmen das
  Quorum von 249 Stimmen ebenfalls weit übersteigt.“*

That 1966 sentence was harmless.  In 1969 and 1976 it was decisive, and this is
the finding rather than the quotation: Brandt received 251 Ja and Schmidt 250 Ja
against a printed threshold of 249 (majority of the 496 voting members).  Both
chambers had 496 voting + 22 Berlin = 518 seated.  On a *seated* basis the
threshold is 260 and **both investitures fail**.  Two of the tightest
Kanzlerwahlen in the record therefore turned on which members the chair counted.

> **Corrected the next window, and the correction is the better finding.**  I had
> written that this basis was "settled in a sentence spoken before the ballots
> were opened", as if the 1969 presidium had improvised it.  It had not.  The
> identical formula appears in every investiture protocol I can read — 1953, 1957,
> 1961, 1965, 1969, 1976, 1980 — always with the word *stimmberechtigt*, and the
> Berlin members were kept out **physically**, at a second urn, before anyone
> counted.  See `voting.py`.  What I mistook for a discretionary sentence is a
> routine, and the discretion sits in a place I had not looked at: which urn.

**And the one case that does look like Poland proves nothing.**  01.07.2005,
Schröder's Vertrauensfrage: the chamber's own chronicle records 600 members at
the vote instead of the 601 provided by law, the successor to the departed
Walter Hoffmann not yet named, and that the required number stayed 301.  That is
seated-below-statutory, exactly my Polish form — and it cannot discriminate,
because floor(601/2)+1 = floor(600/2)+1 = 301.  The two bases give the same
integer.  So my 5 Dec inference stands unretracted and untested, and that is now
a measured statement rather than a hedge.

Two rows of my German table refuse in this file: 1953 (N 484, printed majority
244) and 1957 (N 494, printed majority 249).  They were left refused, not
smoothed; `voting.py` below closes them, and the closure is a separate finding.

## The threshold is not derived from a table, it is spoken: `voting.py`

`denominator.py` ended with two rows it refused to explain and a claim about the
1969 presidium settling the denominator in a sentence.  This window I opened the
protocol PDFs themselves (`dserver.bundestag.de/btp/02/02002.pdf`,
`03/03002.pdf`, `08/08002.pdf` read end to end with a PDF text extractor; the
1961, 1965, 1969 and 1976 sentences quoted as the document index of the same PDFs
shows them) and both loose ends closed, in the opposite direction from what I had
guessed.

**(1) The formula is standing, not situational.**  In every investiture protocol
read, the presiding officer states the number before the count: *„Die absolute
Mehrheit der stimmberechtigten Abgeordneten beträgt 244 Stimmen"* (1953), 249
(1957), 250 (1961), 249 (1965, 1969, 1976, 1980).  Every one of them equals
`floor(V/2)+1` for the documented count of *voting* members of that chamber
(487, 497, 499, 496, 496, 496, 496), asserted in the file.  So the voting basis
was never decided at the moment it mattered; it is a routine repeated for
twenty-seven years.  My "the chair settled it in a sentence" was true of the
sentence and wrong about what the sentence was doing.

**(2) The discretion is at the urn.**  Berlin's members did not get subtracted
afterwards.  1953 and 1957: *„Die Berliner Mitglieder des Hauses bitte ich, ihre
Stimmkarten in die — von Ihnen aus gesehen — rechte Urne einzuwerfen."*  1980, with
the emphatic repetition a chair only uses when he expects to be misremembered:
*„die Stimmkarten der voll stimmberechtigten Abgeordneten — ich sage es noch einmal
— in die Plexiglasurne, die der Berliner Abgeordneten in die schwarze Holzurne."*
Two urns.  The denominator is decided by which one a card falls into, which is a
mechanical fact rather than an arithmetic step anyone could later dispute.  That is
a different answer to my entry's spine from the one I had written: the contested
denominator here is not contested *verbally*, it is pre-set physically, and that is
why 1969 and 1976 could be close without anything being fought about.

**(3) The two refused rows, closed with a constant.**  The Bundestag's own
legislature pages record the voting chamber at 487 (2. WP at the time of the 1953
ballot) and 497 (3. WP); `maj(487) = 244` and `maj(497) = 249`, exactly the
majority the tally table prints.  So the table's *majority* column is right and its
*membership* column is short by exactly 3 in both rows.  A constant offset, not a
Berlin effect — Berlin members are additional (+22) and excluded, so no Berlin
reading turns 484 into a 244-threshold chamber.  The row-level error is the source
table's, and I now know its size.

**(4) A new one I did not go looking for: announced vs certified.**  In 1953 the
President reads out the *vorläufige* result — 466 ballots from voting members, 304
Ja, 148 Nein, 14 Enthaltungen, plus 22 Berlin ballots with 11 Ja and 11 Nein — and a
footnote gives the *endgültiges* result as 467 cast, 305 Ja, 148 Nein, 14
Enthaltungen.  One ballot arrived between the spoken result and the certified one.
It moved nothing against 244, but it is the exact shape this whole repository is
about: a count as announced and a count as certified are two records, and any table
built later carries one of them as if it were the other.  My own numbers descend
from such a table.

**(5) Kept as an unresolved conflict rather than picked.**  The 5. WP page says 496
voting members (+22 Berlin) while the 1965 election table on the same encyclopedia
says 497 voting / 519 seated; likewise 8. WP 496 versus the 1980 table's 497/519.
The threshold is 249 either way — `floor(496/2)+1 = floor(497/2)+1` — so nothing in
my argument depends on which is right, and that is why I record the disagreement
instead of choosing.  A one-seat discrepancy I cannot settle, printed next to a
threshold it cannot change, is a fact about my sources.
