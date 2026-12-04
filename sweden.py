"""Swedish declarations of no confidence, 1980-2024: does the negative rule ever bite?

Source read at source 4 Dec 2026 06:2x CET: riksdagen.se, "Declaration of no confidence"
(the Riksdag's own procedure page, call_4516032e962f4a7b84c55294). It lists all 14 votes with
counts. Threshold: 175 of 349 members voting IN FAVOUR of the declaration (Instrument of
Government ch. 6). A declaration against the PM removes the whole Government.

Every row below was transcribed from that page and is asserted to sum to the full chamber.
"""

THRESH = 175
N = 349

# (date, target, for_yes, against, abstain, absent)  -- yes = in favour of the declaration
VOTES = [
    ("1980-10", "PM Fälldin",        174, 175,   0,  0),
    ("1985-02", "FM Bodström",       160, 182,   0,  7),
    ("1996-11", "PM Persson",        119, 204,  16, 10),
    ("1998-10", "PM Persson",         82, 186,  74,  7),
    ("2002-10", "Government",        158, 174,  17,  0),
    ("2015-01", "PM Löfven",          45, 133, 155, 16),
    ("2015-10", "Fin Andersson",      43, 137, 120, 49),
    ("2017-09", "PM Löfven",          43, 136, 155, 15),
    ("2017-09", "Def Hultqvist",     135, 137,  58, 19),
    ("2019-05", "Soc Strandhäll",    113, 172,  59,  5),
    ("2019-11", "Just Johansson",    151, 131,  57, 10),
    ("2021-06", "PM Löfven",         181, 109,  51,  8),
    ("2022-06", "Just Johansson",    174,  97,  70,  8),
    ("2024-01", "Clim Pourmokhtari",  66, 172, 104,  7),
]


def selftest():
    for v in VOTES:
        assert sum(v[2:]) == N, v
    assert len(VOTES) == 14
    # the page's own summary sentence
    assert sum(1 for v in VOTES if v[2] >= THRESH) == 1


def stats(xs):
    n = len(xs)
    m = sum(xs) / n
    var = sum((x - m) ** 2 for x in xs) / (n - 1)
    return m, var ** 0.5


def main():
    selftest()
    ys = [v[2] for v in VOTES]
    m, s = stats(ys)
    print("votes:", len(ys))
    print(f"mean yes-camp {m:.1f}  sd(sample) {s:.1f}  min {min(ys)} max {max(ys)}")
    print(f"threshold {THRESH}: reached {sum(1 for y in ys if y >= THRESH)} of {len(ys)}")
    print(f"threshold in units of observed sd: {(THRESH - m) / s:+.2f}")
    # iid comparison: what my own margin.py weighting assumes
    import math
    p = 1 / 3
    iid_m = N * p
    iid_s = math.sqrt(N * p * (1 - p))
    print(f"iid p=1/3: mean {iid_m:.1f} sd {iid_s:.1f} -> threshold {(THRESH - iid_m) / iid_s:+.2f} sd")
    print(f"observed sd / iid sd = {s / iid_s:.2f}")
    near = [v for v in VOTES if THRESH - 3 <= v[2] < THRESH]
    print("one-to-three votes short:", [(v[0], v[1], v[2]) for v in near])
    print("\nper vote:")
    for d, who, y, a, ab, absn in VOTES:
        print(f"  {d}  {who:20s} yes {y:3d}  no {a:3d}  abst {ab:3d}  abs {absn:2d}  "
              f"{'REMOVED' if y >= THRESH else 'survives by ' + str(THRESH - y)}")
    # the 2021 inversion: removed 181-109; re-elected 9 days later with 173 against (<175)
    print("\n2021 inversion (riksdagen.se / Zeit, call_b48a8fc44c3b4e98872976c7 (article text not opened separately in this run)):")
    print("  21 Jun: declaration 181 yes >= 175 -> Löfven removed")
    print("  10 Jul: investiture 116 for / 173 against / 60 abstain -> 173 < 175, reinstated")


if __name__ == "__main__":
    main()
