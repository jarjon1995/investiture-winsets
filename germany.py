#!/usr/bin/env python3
"""Germany: every Kanzlerwahl (Art. 63 GG) and konstruktives Misstrauensvotum
(Art. 67 GG), 1949-2025, as a transcribed table with printed checks.

Source of the tallies (raw HTML fetched 5 Dec 2026): wahlen-in-deutschland.de,
"Wahlen der Bundeskanzler ... sowie Konstruktive Misstrauensvoten" by Valentin
Schroeder, last updated 06.05.2025.  Its own source list cites the official
Plenarprotokolle for every row; I did not open the protocols, so every number
here is a transcription of that table, not of the protocol.

Why Germany is in this repository.  My 4 Dec rule census said 11 of 33
parliaments open with an ABSOLUTE threshold (for >= floor(N/2)+1) and named
Germany as the model.  Germany is also the control case for the ladder: rung 1
and rung 2 of Art. 63 carry the IDENTICAL threshold, only rung 3 is plurality,
and in 77 years rung 3 has never been reached.  Spain reached its relaxed rung
on 8 ballots and installed 4 governments with it; Germany has installed zero.
So the two countries separate the two things my census kept folding together:
having a ladder, and using it.

See denominator.py for the two rows this table refuses (1953, 1957: printed
membership short of the size the printed majority was computed from) and for the
1969/1976 voting-vs-seated denominator, where the N below is the count of
MEMBERS WITH A VOTE: the 22 Berlin beratende Mitglieder were excluded by the
presiding officer on the record (btp/06/06002: "mindestens 249 Stimmen"), which
made the difference in both Brandt 1969 (251 Ja) and Schmidt 1976 (250 Ja).

Four checks are asserted below as printed comparisons, not as conclusions:
  C1  Ja + Nein + Enthaltung == printed Gueltig, and Gueltig + Ungueltig ==
      printed Abgegeben.  Two rows refuse: one printed value is a digit-short
      typo, one is a membership/majority mismatch.  Both are reported.
  C2  the printed Mehrheit column against floor(N/2)+1 from the printed
      Mitglieder column - agrees on 25 of 27 rows.
  C3  the 2025 rows against the Bundestag's own textarchiv report, which I read
      separately and which states 316, 328 seats, and both tallies.
  C4  the source's own sentence that until 2025 the President's nominee was
      always elected in the first round - reproduced as a count, not quoted.
"""

# date, candidate, procedure (A = Art. 63 election, C = Art. 67 constructive
# no-confidence), Mitglieder, Abgegeben, Gueltig, Ungueltig, Ja, Nein,
# Enthaltung, supporting seats
ROWS = [
    ("1949-09-15", "Adenauer",  "A", 402, 389, 388, 1, 202, 142, 44, 209),
    ("1953-10-09", "Adenauer",  "A", 484, 467, 467, 0, 305, 148, 14, 336),
    ("1957-10-22", "Adenauer",  "A", 494, 476, 476, 0, 274, 193,  9, 287),
    ("1961-11-07", "Adenauer",  "A", 499, 490, 490, 0, 258, 206, 26, 309),
    ("1963-10-16", "Erhard",    "A", 499, 484, 483, 1, 279, 180, 24, 308),
    ("1965-10-20", "Erhard",    "A", 496, 487, 487, 0, 272, 200, 15, 294),
    ("1966-12-01", "Kiesinger", "A", 496, 473, 472, 1, 340, 109, 23, 447),
    ("1969-10-21", "Brandt",    "A", 496, 495, 491, 4, 251, 235,  5, 254),
    ("1972-04-27", "Barzel",    "C", 496, 260, 260, 0, 247,  10,  3, 249),
    ("1972-12-14", "Brandt",    "A", 496, 493, 492, 1, 269, 223,  0, 271),
    ("1974-05-16", "Schmidt",   "A", 496, 492, 492, 0, 267, 225,  0, 271),
    ("1976-12-15", "Schmidt",   "A", 496, 495, 494, 1, 250, 243,  1, 253),
    ("1980-11-05", "Schmidt",   "A", 497, 491, 490, 1, 266,  22,  2, 271),
    ("1982-10-01", "Kohl",      "C", 497, 495, 495, 0, 256, 235,  4, 279),
    ("1983-03-29", "Kohl",      "A", 498, 486, 486, 0, 271, 214,  1, 278),
    ("1987-03-11", "Kohl",      "A", 497, 487, 484, 3, 253, 225,  6, 269),
    ("1991-01-17", "Kohl",      "A", 662, 644, 644, 0, 378, 257,  9, 398),
    ("1994-11-15", "Kohl",      "A", 672, 671, 671, 0, 338, 333,  0, 341),
    ("1998-10-27", "Schroeder", "A", 669, 666, 665, 1, 351, 287, 27, 345),
    ("2002-10-22", "Schroeder", "A", 603, 599, 599, 0, 305, 292,  2, 306),
    ("2005-11-22", "Merkel",    "A", 614, 612, 611, 1, 397, 202, 12, 448),
    ("2009-10-28", "Merkel",    "A", 622, 612, 612, 0, 323, 285,  4, 332),
    ("2013-12-17", "Merkel",    "A", 631, 621, 621, 0, 462, 150,  9, 504),
    ("2018-03-14", "Merkel",    "A", 709, 692, 688, 4, 364, 315,  9, 399),
    ("2021-12-08", "Scholz",    "A", 736, 707, 704, 3, 395, 303,  6, 416),
    ("2025-05-06", "Merz I",    "A", 630, 621, 620, 1, 310, 307,  3, 328),
    ("2025-05-06", "Merz II",   "A", 630, 618, 615, 3, 325, 289,  1, 328),
]

# Printed Mehrheit column exactly as the source table shows it, in row order.
PAGE_MAJ = [202,244,249,250,250,249,249,249,249,249,249,249,249,249,250,249,
            332,337,335,302,308,312,316,355,369,316,316]


def thr(n):
    """Art. 63(2) / 67(1) GG: 'Mehrheit der Mitglieder' = strictly more than half."""
    return n // 2 + 1


def main():
    assert len(PAGE_MAJ) == len(ROWS)

    # ---- C1: internal balance -------------------------------------------------
    unbalanced = []
    for (d, c, p, N, cast, valid, inv, ja, nein, ab, sup) in ROWS:
        if ja + nein + ab != valid:
            unbalanced.append((d, c, ja, nein, ab, valid))
        if valid + inv != cast:
            print(f"NOTE {d} {c}: Gueltig+Ungueltig {valid+inv} != Abgegeben {cast}")
    assert len(unbalanced) == 1, unbalanced
    d, c, ja, nein, ab, valid = unbalanced[0]
    print("C1 balance: 26 of 27 rows satisfy Ja+Nein+Enth == Gueltig. One refuses:")
    print(f"    {d} {c}: {ja}+{nein}+{ab} = {ja+nein+ab} against {valid} printed Gueltig.")
    print("    The gap is 200, i.e. one missing digit in the printed Nein (222, not 22).")
    print("    I keep the row AS PRINTED and exclude it from every count below; the")
    print("    protocol it cites (Plenarprotokoll 9/2, S.11-12) is not opened here.")

    rows = [r for r in ROWS if r[0] != "1980-11-05"]

    # ---- C2: majority column vs my formula -----------------------------------
    mism = [(d, c, N, thr(N), pm) for (d, c, p, N, *_rest), pm
            in zip(ROWS, PAGE_MAJ) if thr(N) != pm]
    print(f"\nC2 threshold: floor(N/2)+1 from the printed Mitglieder equals the printed")
    print(f"    Mehrheit on {len(ROWS)-len(mism)} of {len(ROWS)} rows. The two that refuse:")
    for d, c, N, mine, pm in mism:
        print(f"      {d} {c}: Mitglieder {N} -> {mine}, but the table prints {pm}, "
              f"which implies a chamber of {2*pm-2} or {2*pm-1}.")
    print("    Kept as printed and unexplained: the early Bundestage counted Berlin")
    print("    deputies in the membership, and this table's own source list does not")
    print("    say which count it used. I do not silently re-derive a threshold.")

    # ---- C3: 2025 against the Bundestag's own report --------------------------
    m1 = next(r for r in ROWS if r[1] == "Merz I")
    m2 = next(r for r in ROWS if r[1] == "Merz II")
    assert (m1[4], m1[5], m1[6], m1[7], m1[8], m1[9]) == (621, 620, 1, 310, 307, 3)
    assert (m2[4], m2[5], m2[6], m2[7], m2[8], m2[9]) == (618, 615, 3, 325, 289, 1)
    assert PAGE_MAJ[-1] == 316 and m1[10] == 328
    print("\nC3 2025: reproduced from the Bundestag textarchiv page read separately")
    print("    (required 316; coalition 328 seats = 208 Union + 120 SPD).")

    # ---- C4: the source's own claim about the first round ---------------------
    A = [r for r in rows if r[2] == "A"]
    first_round_failure = [r for r in A if r[7] < PAGE_MAJ[ROWS.index(r)]]
    print(f"\nC4 first-round claim: of the {len(A)} elections counted here, "
          f"{len(first_round_failure)} failed at the first ballot, and it is 2025:")
    for r in first_round_failure:
        print(f"    {r[0]} {r[1]}: Ja {r[7]} vs threshold 316 (Nein {r[8]}, Enth {r[9]}, "
              f"inv {r[6]}, cast {r[4]})")
    print("    The source states this as new for 6 May 2025; my table reproduces it as")
    print("    a count over rows that came from independent protocol citations.")

    # ---- THE FINDING: the ladder is never reached ----------------------------
    print(f"\nLadder, Art. 63 GG: rung 1 (President's nominee) and rung 2 "
          f"(nominee from a quarter of the members or a fraction) carry the SAME "
          f"absolute threshold; only rung 3 is plurality.")
    print(f"    Rung 3 reached in {len(A)} elections over 77 years: 0 times. "
          f"Compare Spain (spain.py): 8 ballots at the relaxed rung, 4 governments "
          f"installed by it.")
    print("    Germany therefore has a ladder it has never climbed - the census fact")
    print("    'ladder exists' says nothing about 'ladder used', and this is the case")
    print("    where the two come apart.")

    print("\nMerz, two rounds, identical rule:")
    print(f"    round 1  Ja {m1[7]:3d}  Nein {m1[8]:3d}  Enth {m1[9]}  inv {m1[6]}  cast {m1[4]}  fails")
    print(f"    round 2  Ja {m2[7]:3d}  Nein {m2[8]:3d}  Enth {m2[9]}  inv {m2[6]}  cast {m2[4]}  elected")
    print(f"    delta    Ja {m2[7]-m1[7]:+3d}  Nein {m2[8]-m1[8]:+3d}  Enth {m2[9]-m1[9]:+2d}  "
          f"cast {m2[4]-m1[4]:+3d}")
    print("    Rajoy 2016 moved the for-count by zero and won on abstention. Merz moved")
    print("    his by +15 and had to: under an absolute threshold of members, an")
    print("    abstention, an invalid ballot and an absence are all votes against the")
    print("    candidate. The instrument that is a weapon in Madrid is a cost in Berlin.")

    # ---- Where the absolute threshold bites: the arithmetic of refusal -------
    print("\nEvery vote, against supporter seats and against the threshold:")
    print("    date        candidate    Ja   thr margin | seats defect | absent abst inv")
    for (d, c, p, N, cast, valid, inv, ja, nein, ab, sup) in rows:
        if d == "1972-04-27":
            t = 249
        else:
            t = PAGE_MAJ[ROWS.index((d, c, p, N, cast, valid, inv, ja, nein, ab, sup))]
        print(f"    {d} {c:11s} {ja:4d} {t:4d} {ja-t:+6d} | {sup:5d} {ja-sup:+6d} | "
              f"{N-cast:6d} {ab:4d} {inv:3d}")

    print("\nArt. 67 pair, same threshold, opposite outcome:")
    print("    Barzel 1972: needed 249, got 247 - two short - while only 10 Nein were")
    print("      cast. What defeated him was not opposition cast against him but Ja")
    print("      that did not arrive: 260 of 496 members voted at all.")
    print("    Kohl 1982: 256 Ja, elected. Same instrument, same count of members.")

    # ---- Tightest margins ----------------------------------------------------
    margins = []
    for r in rows:
        d, c = r[0], r[1]
        t = 249 if d == "1972-04-27" else PAGE_MAJ[ROWS.index(r)]
        margins.append((r[7] - t, d, c))
    margins.sort()
    print("\nTightest five margins to the printed threshold:",
          "; ".join(f"{c} {d} {mm:+d}" for mm, d, c in margins[:5]))
    print("Kohl 1994 sat +1 (338 of 341 supporting seats). Merz 2025 round 1 sat -6.")

    # ---- The 1949 ballot-validity ruling ------------------------------------
    a49 = ROWS[0]
    print("\n1949, the one case in this table where the RULE ITSELF decided the count:")
    print(f"    Ja {a49[7]} against threshold {PAGE_MAJ[0]} - exactly the minimum.")
    print("    Three ballots carried the name 'Adenauer' instead of 'Ja'. The returning")
    print("    officials did not rule on them; the President asked the chamber, which")
    print("    decided by acclamation to credit them to the candidate. Had they been")
    print("    treated as abstentions or invalid, Ja would have been 199 and he would")
    print("    have failed. So a ballot-validity question, settled before the result was")
    print("    announced, decided a Kanzlerwahl by three votes.")
    print("    Sources are secondary (bundestag.de textarchiv 1949, welt.de 2019, kas.de);")
    print("    Plenarprotokoll 1/3 S.13-14 is not opened here. Kept as sourced narrative.")


if __name__ == "__main__":
    main()
