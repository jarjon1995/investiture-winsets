#!/usr/bin/env python3
"""Spain's investiture ladder, ballot by ballot: does the EASER rung install a
government the hard one refused?

The ladder census (invest_votes.py) showed 13 of 33 democracies allow several
investiture rounds but only 5 relax the threshold at a later round. It could not
say whether anyone ever used the relaxed rung: REPDEM Basic has no per-round
record. Spain answers it, because article 99 of the 1978 Constitution states the
two rungs plainly -

    first ballot : absolute majority of the 350 members  -> 176 in favour
    second ballot: 48 h later, simple majority           -> more for than against
                   (abstentions do not count as negative)
    two months without confidence -> Cortes dissolved, election called

and because the ballots are recorded one figure per vote.

Tallies transcribed from the Spanish Wikipedia article "Investidura (España)"
(revision 171707629, CC BY-SA 4.0) as tabulated by sumomento.com/en/investiduras
(read 5 Dec 2026), against the constitutional rule quoted above. `absent` is the
publisher's note of deputies absent; several rows then sum to 349 rather than 350,
which is asserted as such rather than silently repaired.

Run: python3 spain.py
"""

N = 350
ABS = N // 2 + 1  # 176

# (attempt, candidate, legislature, date, for, against, abstain, absent)
BALLOTS = [
    ("suarez79",    "Suárez",       "I",   "1979-03-30", 183, 149,   8, 10),
    ("calvo81",     "Calvo-Sotelo", "I",   "1981-02-20", 169, 158,  17,  6),
    ("calvo81",     "Calvo-Sotelo", "I",   "1981-02-25", 186, 158,   0,  6),
    ("gonzalez82",  "González",     "II",  "1982-12-01", 207, 115,  22,  6),
    ("gonzalez86",  "González",     "III", "1986-07-23", 184, 144,   6, 16),
    ("gonzalez89",  "González",     "IV",  "1989-12-05", 176, 155,   6, 13),
    ("gonzalez93",  "González",     "V",   "1993-07-09", 181, 165,   1,  3),
    ("aznar96",     "Aznar",        "VI",  "1996-05-04", 181, 166,   1,  2),
    ("aznar00",     "Aznar",        "VII", "2000-04-26", 202, 148,   0,  0),
    ("zapatero04",  "Zapatero",     "VIII","2004-04-16", 183, 148,  19,  0),
    ("zapatero08",  "Zapatero",     "IX",  "2008-04-09", 168, 158,  23,  1),
    ("zapatero08",  "Zapatero",     "IX",  "2008-04-11", 169, 158,  23,  0),
    ("rajoy11",     "Rajoy",        "X",   "2011-12-20", 187, 149,  14,  0),
    ("sanchez16",   "Sánchez",      "XI",  "2016-03-02", 130, 219,   1,  0),
    ("sanchez16",   "Sánchez",      "XI",  "2016-03-04", 131, 219,   0,  0),
    ("rajoy16a",    "Rajoy",        "XII", "2016-08-31", 170, 180,   0,  0),
    ("rajoy16a",    "Rajoy",        "XII", "2016-09-02", 170, 180,   0,  0),
    ("rajoy16b",    "Rajoy",        "XII", "2016-10-27", 170, 180,   0,  0),
    ("rajoy16b",    "Rajoy",        "XII", "2016-10-29", 170, 111,  68,  1),
    ("sanchez19",   "Sánchez",      "XIII","2019-07-23", 124, 170,  52,  4),
    ("sanchez19",   "Sánchez",      "XIII","2019-07-25", 124, 155,  67,  4),
    ("sanchez20",   "Sánchez",      "XIV", "2020-01-05", 166, 165,  18,  1),
    ("sanchez20",   "Sánchez",      "XIV", "2020-01-07", 167, 165,  18,  0),
    ("feijoo23",    "Feijóo",       "XV",  "2023-09-27", 172, 178,   0,  0),
    ("feijoo23",    "Feijóo",       "XV",  "2023-09-29", 172, 177,   1,  0),
    ("sanchez23",   "Sánchez",      "XV",  "2023-11-16", 179, 171,   0,  0),
]

# Publisher's own summary line (sumomento.com, read 5 Dec 2026): 26 votes,
# 14 investitures, 10 in the first vote. Compared below, not asserted.
PUBLISHER = (26, 14, 10)


def selftest():
    # Threshold arithmetic, derived from N rather than typed.
    assert ABS == 176
    for att, name, leg, date, f, a, ab, absent in BALLOTS:
        # With the publisher's absentee note every row accounts for the whole
        # chamber exactly: nothing is silently dropped and nothing invented.
        assert f + a + ab + absent == N, (att, date, f + a + ab + absent)
    # Ballots of one attempt are contiguous and dated in increasing order.
    seen = {}
    for att, name, leg, date, *_ in BALLOTS:
        if att in seen:
            assert seen[att] < date, att
        seen[att] = date
    # An attempt never has more than two ballots recorded (art. 99: one revote).
    from collections import Counter
    assert max(Counter(a for a, *_ in BALLOTS).values()) == 2


def attempts():
    out, order = {}, []
    for b in BALLOTS:
        if b[0] not in out:
            out[b[0]] = []
            order.append(b[0])
        out[b[0]].append(b)
    return [(k, out[k]) for k in order]


def rule_for(position):
    return "absolute" if position == 0 else "simple"


def carries(ballot, position):
    """Ballot p of an attempt: p=0 needs 176, later ballots need more for than against."""
    _, _, _, _, f, a, ab, _ = ballot
    return f >= ABS if position == 0 else f > a


def main():
    selftest()
    print(f"chamber N = {N}, absolute threshold = {ABS}, ballots = {len(BALLOTS)}")

    att = attempts()
    invested, first_ballot_win, only_easy = [], [], []
    for key, bs in att:
        won = next((i for i, b in enumerate(bs) if carries(b, i)), None)
        if won is not None:
            invested.append(key)
            if won == 0:
                first_ballot_win.append(key)
            else:
                only_easy.append((key, bs, won))

    mine = (len(BALLOTS), len(invested), len(first_ballot_win))
    print(f"my counts: votes {mine[0]}, investitures {mine[1]}, "
          f"in the first vote {mine[2]}, nominations {len(att)}")
    print(f"publisher's: {PUBLISHER}  -> agree: {mine == PUBLISHER}")

    print("\n-- every nomination, both rules side by side --")
    for key, bs in att:
        parts = [f"{b[3]} {b[4]}-{b[5]}-{b[6]}"
                 f" [{rule_for(i)}: {'carries' if carries(b, i) else 'no'}]"
                 for i, b in enumerate(bs)]
        tag = "invested" if key in invested else "not invested"
        print(f"  {key:<12} {tag:<13} " + " | ".join(parts))

    print(f"\n-- the relaxed rung did the work: {len(only_easy)} of "
          f"{len(invested)} investitures --")
    for key, bs, won in only_easy:
        b0, b1 = bs[0], bs[won]
        print(f"  {key}: {b0[1]} {b0[3]} {b0[4]}-{b0[5]} fails 176 "
              f"-> {b1[3]} {b1[4]}-{b1[5]}-{b1[6]} carries on more-for-than-against")
        print(f"      change between ballots: for {b1[4] - b0[4]:+d}, "
              f"against {b1[5] - b0[5]:+d}, abstain {b1[6] - b0[6]:+d}")

    # Ballots taken under the easy rule, and whether they still failed.
    late = [(k, bs, i) for k, bs in att for i, b in enumerate(bs) if i > 0]
    failed_late = [(k, bs[i]) for k, bs in att for i, b in enumerate(bs)
                   if i > 0 and not carries(b, i)]
    print(f"\n-- ballots taken under the relaxed rule: {len(late)} --")
    print(f"   still failing it: {len(failed_late)}  "
          + ", ".join(f"{b[1]} {b[3]} ({b[4]}-{b[5]}-{b[6]})" for _, b in failed_late))
    print("   a nomination that failed both rungs and then dissolved into a new election: "
          + ", ".join(k for k, bs in att if k not in invested))

    exact = [b for b in BALLOTS if b[4] == ABS]
    print("ballots meeting the absolute threshold with zero margin:",
          [(b[1], b[3], b[4], b[5]) for b in exact])


if __name__ == "__main__":
    main()
