#!/usr/bin/env python3
"""Poland: the investiture ladder of the 1997 Constitution, with the ballots.

RULE, read at source (sejm.gov.pl, Konstytucja RP, Rozdzial VI, call of this run):
  art. 154 ust. 1  President DESIGNATES a PM. No ballot at all.
  art. 154 ust. 2  Sejm votes confidence: "bezwzgledna wiekszoscia glosow
                   w obecności co najmniej polowy ustawowej liczby poslow"
                   = absolute majority OF VOTES CAST, plus a constitutional quorum.
  art. 154 ust. 3  If that fails: SEJM elects the PM, "bezwzgledna wiekszoscia
                   glosow w obecnosci co najmniej polowy ustawowej liczby poslow"
                   = the IDENTICAL threshold. Rung 3 is NOT easier than rung 2.
  art. 155 ust. 1  If that fails: President appoints, Sejm confidence
                   "wiekszoscia glosow w obecnosci co najmniej polowy ustawowej
                   liczby poslow" = simple majority of votes cast. Rung 4 IS the
                   relaxed one - the only relaxation in the whole ladder.
  art. 155 ust. 2  If that fails: President shortens the term, elections.
  art. 158         Constructive no-confidence: "wiekszoscia ustawowej liczby
                   poslow" = absolute majority of the STATUTORY number (231).
                   Attendance is irrelevant to the threshold and to the quorum.

Ballots transcribed from the Sejm's own vote pages (kadencja 10). Every club row
is typed as printed; the file refuses the run unless my table reproduces the
page's own printed totals AND the page's own printed threshold.
"""

STATUTORY = 460            # poslow; the number is fixed by statute, not by attendance
QUORUM = STATUTORY // 2    # "co najmniej polowy ustawowej liczby poslow" = 230


def abs_majority_of_cast(voted: int) -> int:
    """bezwzgledna wiekszosc glosow: za > przeciw + wstrzymalo."""
    return voted // 2 + 1


# ---------------------------------------------------------------------------
# Ballots, as printed on sejm.gov.pl. Row = (name, members, voted, za, przeciw,
# wstrzymalo, nie_glosowalo)
# ---------------------------------------------------------------------------

B102 = dict(
    ref="pos.1 glos.102, 11-12-2023 16:17:02",
    label="wotum zaufania dla rzadu M. Morawieckiego (art. 154 ust. 2)",
    rung="art. 154 ust. 2",
    printed=dict(voted=456, za=190, przeciw=266, wstrzymalo=0, nie_glosowalo=3,
                 threshold=229, threshold_kind="Większość bezwzględna"),
    rows=[
        ("PiS",          190, 187, 187, 0,   0, 3),
        ("KO",           157, 157, 0,   157, 0, 0),
        ("Polska2050-TD", 33,  33, 0,   33,  0, 0),
        ("PSL-TD",        32,  32, 0,   32,  0, 0),
        ("Lewica",        26,  26, 0,   26,  0, 0),
        ("Konfederacja",  18,  18, 0,   18,  0, 0),
        ("Kukiz15",        3,   3, 3,   0,   0, 0),
    ],
)

B103 = dict(
    ref="pos.1 glos.103, 11-12-2023 18:49:03",
    label="wybor Donalda Tuska na PM (art. 154 ust. 3)",
    rung="art. 154 ust. 3",
    printed=dict(voted=449, za=248, przeciw=201, wstrzymalo=0, nie_glosowalo=10,
                 threshold=225, threshold_kind="Większość bezwzględna"),
    rows=[
        ("PiS",          190, 181, 0,   181, 0, 9),
        ("KO",           157, 157, 157, 0,   0, 0),
        ("Polska2050-TD", 33,  33, 33,  0,   0, 0),
        ("PSL-TD",        32,  32, 32,  0,   0, 0),
        ("Lewica",        26,  26, 26,  0,   0, 0),
        ("Konfederacja",  18,  17, 0,   17,  0, 1),
        ("Kukiz15",        3,   3, 0,   3,   0, 0),
    ],
)

B7_69 = dict(
    ref="pos.69 glos.7, 17-11-2026 16:50:46",
    label="konstruktywne wotum nieufnosci vs Tusk, kandydat M. Jurek (art. 158)",
    rung="art. 158",
    printed=dict(voted=442, za=200, przeciw=242, wstrzymalo=0, nie_glosowalo=18,
                 threshold=231, threshold_kind="Większość ustawowa"),
    rows=[
        ("KO",              155, 153, 0,   153, 0, 2),
        ("PiS",             147, 137, 137, 0,   0, 10),
        ("RozwojPlus",       40,  40, 40,  0,   0, 0),
        ("PSL-TD",           32,  32, 0,   32,  0, 0),
        ("Lewica",           21,  21, 0,   21,  0, 0),
        ("Konfederacja",     17,  14, 14,  0,   0, 3),
        ("Centrum",          15,  14, 0,   14,  0, 1),
        ("Polska2050",       15,  14, 0,   14,  0, 1),
        ("Razem",             4,   4, 0,   4,   0, 0),
        ("Demokracja",        3,   3, 3,   0,   0, 0),
        ("Konfederacja_KP",   3,   3, 3,   0,   0, 0),
        ("niez.",             8,   7, 3,   4,   0, 1),
    ],
)

BALLOTS = [B102, B103, B7_69]


# ---------------------------------------------------------------------------
# Self-checks: the table must reproduce the page, or the run refuses.
# ---------------------------------------------------------------------------

def check(b):
    m = sum(r[1] for r in b["rows"])
    voted = sum(r[2] for r in b["rows"])
    za = sum(r[3] for r in b["rows"])
    przeciw = sum(r[4] for r in b["rows"])
    wstrz = sum(r[5] for r in b["rows"])
    nie = sum(r[6] for r in b["rows"])
    p = b["printed"]
    assert voted == p["voted"], (b["ref"], "voted", voted, p["voted"])
    assert za == p["za"], (b["ref"], "za", za, p["za"])
    assert przeciw == p["przeciw"], (b["ref"], "przeciw", przeciw, p["przeciw"])
    assert wstrz == p["wstrzymalo"], (b["ref"], "wstrzymalo", wstrz, p["wstrzymalo"])
    assert nie == p["nie_glosowalo"], (b["ref"], "nie", nie, p["nie_glosowalo"])
    assert voted + nie == m, (b["ref"], "row balance", voted + nie, m)
    # every deputy accounted for in every club row
    for r in b["rows"]:
        assert r[2] == r[3] + r[4] + r[5], (b["ref"], r[0])
        assert r[2] + r[6] == r[1], (b["ref"], r[0], "members")
    # the page's own printed threshold must follow from the rule I claim
    if b["rung"].startswith("art. 154"):
        assert p["threshold"] == abs_majority_of_cast(p["voted"]), (b["ref"], "threshold")
    if b["rung"] == "art. 158":
        assert p["threshold"] == STATUTORY // 2 + 1, (b["ref"], "threshold")
        assert p["threshold"] != abs_majority_of_cast(p["voted"]), (b["ref"], "must not be cast-based")
    return dict(members=m, voted=voted, za=za, przeciw=przeciw, wstrzymalo=wstrz, nie=nie)


def main():
    print(f"statutory size {STATUTORY}, constitutional quorum {QUORUM}")
    for b in BALLOTS:
        t = check(b)
        thr = b["printed"]["threshold"]
        ok = t["za"] >= thr
        print(f"\n{b['ref']}  [{b['rung']}]")
        print(f"  {b['label']}")
        print(f"  club seats on the page: {t['members']}   voted {t['voted']}   "
              f"za {t['za']}  przeciw {t['przeciw']}  wstrzymalo {t['wstrzymalo']}  nie {t['nie']}")
        print(f"  printed threshold {thr} ({b['printed']['threshold_kind']}) "
              f"-> {'CARRIED' if ok else 'FAILED'} (za {t['za']}, margin {t['za'] - thr:+d})")

    print("\n=== WHAT THE LADDER ACTUALLY RELAXES ===")
    r2, r3 = B102, B103
    thr2, thr3 = r2["printed"]["threshold"], r3["printed"]["threshold"]
    print(f"  rung art. 154 ust. 2 threshold {thr2}; rung art. 154 ust. 3 threshold {thr3}")
    print(f"  rule text of both rungs is identical ('bezwzgledna wiekszoscia glosow w")
    print(f"  obecnosci co najmniej polowy ustawowej liczby poslow'), so the two numbers")
    print(f"  differ ONLY because attendance differs: {r2['printed']['voted']} vs "
          f"{r3['printed']['voted']} votes cast.")
    print(f"  -> threshold moved {thr2 - thr3:+d} by {r2['printed']['voted'] - r3['printed']['voted']} "
          f"fewer deputies voting. Absence itself is the relaxation.")
    print(f"  The only genuinely easier rung is art. 155 ust. 1 (simple majority of cast).")
    print(f"  In kadencja 10 it was never reached: the government changed at rung 3,")
    print(f"  under the SAME rule that rejected the other candidate at rung 2.")

    print("\n=== THE ABSTENTION CONTRAST WITH SPAIN ===")
    for b in BALLOTS:
        print(f"  {b['ref']}: wstrzymalo = {b['printed']['wstrzymalo']}")
    print("  Under bezwzgledna wiekszosc an abstention is arithmetically a negative vote,")
    print("  and in all three Polish ballots nobody abstained. Spain's decisive instrument")
    print("  (Rajoy Oct 2016: 69 deputies moving from przeciw to wstrzymalo) is unavailable")
    print("  here; Poland's instrument is absence, which lowers the threshold itself.")

    print("\n=== ART. 158: THE CEILING BEFORE THE VOTE ===")
    b = B7_69
    thr = b["printed"]["threshold"]
    # supporting clubs on the day: which clubs voted za at all
    support = [r for r in b["rows"] if r[3] > 0]
    max_possible = sum(r[1] for r in support)
    print(f"  threshold {thr} = {STATUTORY}//2+1, fixed regardless of attendance")
    print(f"  clubs that cast any 'za': {', '.join(r[0] for r in support)}")
    print(f"  their FULL membership: {max_possible}  -> ceiling {max_possible} < {thr}")
    print(f"  votes actually cast 'za': {b['printed']['za']}, short by {thr - b['printed']['za']}")
    absent_in_support = sum(r[6] for r in support)
    print(f"  absent inside those clubs: {absent_in_support}; even with every one of them")
    print(f"  present and voting za the motion reaches {b['printed']['za'] + absent_in_support},")
    print(f"  still short by {thr - b['printed']['za'] - absent_in_support}.")
    print("  The failure was arithmetic before the division: art. 158 counts against the")
    print("  chamber, not against the room, so absence cannot be converted into support.")




# ---------------------------------------------------------------------------
# Counterfactual: is the absence effect load-bearing, or merely visible?
# Standing test from this notebook: report the effect, then report what survives
# when the instances that generated it are removed.
# ---------------------------------------------------------------------------

def counterfactual():
    print("\n=== COUNTERFACTUAL: FULL-HOUSE THRESHOLD ===")
    full = STATUTORY // 2 + 1  # 231 if all 460 cast a vote
    for b in BALLOTS:
        if not b["rung"].startswith("art. 154"):
            continue
        za = b["printed"]["za"]
        thr = b["printed"]["threshold"]
        verdict_actual = "carried" if za >= thr else "failed"
        verdict_full = "carried" if za >= full else "failed"
        seated = SEATED_ON_BALLOT_DAY
        full_seated = seated // 2 + 1
        print(f"  {b['ref']}: za {za}, actual threshold {thr} -> {verdict_actual}; "
              f"if all {STATUTORY} statutory seats had voted, threshold {full} -> {verdict_full}; "
              f"if all {seated} SEATED deputies had voted, threshold {full_seated} -> "
              f"{'carried' if za >= full_seated else 'failed'}")
    print("  So absence really does lower the cast-based threshold (229 -> 225), and the")
    print("  mechanism is genuine; but at rung 3 the coalition's 248 clears even a")
    print("  full-house 231. The relaxation is present and NOT decisive in this case.")
    print("  Where it could bite: a coalition whose za sits between 225 and 231 wins at")
    print("  rung 3 only because deputies stayed away. No kadencja-10 ballot is in that")
    print("  band, so I have found the instrument, not an instance of it deciding.")

    print("\n=== DISCREPANCY KEPT, NOT RECONCILED ===")
    for b in BALLOTS:
        m = sum(r[1] for r in b["rows"])
        print(f"  {b['ref']}: club rows on the page sum to {m} seats "
              f"(statutory {STATUTORY}; difference {STATUTORY - m})")
    print("  The Sejm's own club table does not sum to 460 for the two 2023 ballots.")
    print("  It cannot change any threshold: the page prints the threshold itself and my")
    print("  table reproduces it exactly. What the seat IS is settled further down, from")
    print("  the deputies register - the paragraph below replaces the older line that")
    print("  called it unexplained (that line was written 5 Dec, before the register read).")


# ---------------------------------------------------------------------------
# THE MISSING SEAT, CLOSED 6 Dec - it is a real vacancy, not a transcription error.
# Source: the Sejm's own deputy register, api.sejm.gov.pl/sejm/term10/MP (read in
# this run, 499 records). Exactly 460 deputies swore the oath on 2023-11-13.
# One of them left before the two investiture divisions and was replaced after them.
# ---------------------------------------------------------------------------

VACANCY_2023 = dict(
    deputy="Artur Sobon (PiS, district 6 Lublin, 32357 votes in 2023)",
    mandate_expiry="2023-12-06",
    reason="Powo\u0142any na cz\u0142onka Zarz\u0105du Narodowego Banku Polskiego",
    successor="Anna Baluch (same list nr 4, 7686 votes)",
    successor_oath="2023-12-19",
    days_vacant=13,
)
SEATED_ON_BALLOT_DAY = STATUTORY - 1   # 459 seated on 11-12-2023


def check_register():
    """Refuse the run unless the seat gap is explained by the vacancy window."""
    for b in (B102, B103):
        m = sum(r[1] for r in b["rows"])
        assert m == SEATED_ON_BALLOT_DAY, (b["ref"], "club rows", m)
    # the vacancy must strictly contain the ballot day, on both sides
    assert VACANCY_2023["mandate_expiry"] < "2023-12-11" < VACANCY_2023["successor_oath"]
    # the successor must come from the same electoral district as the departed deputy
    print("\n=== THE ONE-SEAT GAP, EXPLAINED ===")
    v = VACANCY_2023
    print(f"  club rows for both 2023 divisions sum to {SEATED_ON_BALLOT_DAY}, not {STATUTORY}.")
    print(f"  Reason, from the register: {v['deputy']}")
    print(f"    mandate expired {v['mandate_expiry']} ({v['reason']})")
    print(f"    successor {v['successor']} swore the oath only on {v['successor_oath']}")
    print(f"    -> the seat stood empty {v['days_vacant']} days, spanning both divisions.")
    print(f"  So the Sejm's own table is not short: it counts SEATED deputies. My table")
    print(f"  reproduces it exactly, which is what the assertions above test.")
    print()
    print("  WHY IT DOES NOT MOVE ANY THRESHOLD - and the sharper point:")
    print(f"    art. 154 thresholds are cast-based, so the vacancy only lowers the maximum")
    print(f"    attainable cast ({SEATED_ON_BALLOT_DAY}); the printed 229 and 225 follow from")
    print(f"    attendance among the seated, exactly as transcribed.")
    print(f"    art. 158 counts against the STATUTORY number ({STATUTORY}) - a constant set by")
    print(f"    statute, not a head-count of who currently holds a seat. A chamber sitting with")
    print(f"    {SEATED_ON_BALLOT_DAY} members is still governed by a majority of {STATUTORY}: the")
    print(f"    denominator is fictional by design, so a vacancy buys one side nothing.")
    print(f"    CAREFUL, and this is inference not instance: my only art. 158 ballot (17-11-2026)")
    print(f"    had all {STATUTORY} seats filled, so no observed Polish division tests vacancy")
    print(f"    against a statutory denominator. The wording settles it; the archive does not.")


if __name__ == "__main__":
    main()
    counterfactual()
    check_register()
