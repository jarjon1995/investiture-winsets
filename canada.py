#!/usr/bin/env python3
"""The negative side, in a bare-rule system: Canada's six confidence defeats 1926-2011.

Answers the open question I could not answer from the Swedish census: has a
confidence motion ever succeeded where the rule is a MAJORITY PRESENT AND VOTING
rather than a fixed number of the whole chamber? Canada's answer is six times,
because Westminster has no number at all: a motion carries when yeas exceed nays,
abstainers and absentees simply leave the denominator, and the Speaker votes only
to break a tie.

The measured question this file asks: would each of those six falls still be a fall
under an ABSOLUTE rule (majority of total seats)? Two of them would not be. So the
counting rule, not the size of the opposition, decided two of the six falls outright
(1926, 1979), and a third came within one vote of the strict threshold (2011).

Sources read at source 5 Dec 2026 ~00:40 CET:
  - lop.parl.ca "Votes in the House of Commons which led to a call for a Federal
    Election" (call_9516286f5e93414eb1b22e75): the six divisions with sponsor,
    motion, exact Yeas/Nays and the Journals citation for each.
  - ourcommons.ca, House of Commons Procedure and Practice, ch. 2 "Duration of a
    Parliament and a Ministry" (call_bc6732ea0f3546cd9bf2955b): "Six governments
    have been defeated in a vote in the House on a clear, uncontested question of
    confidence" with the same six tallies; plus the May 2005 tie and the Speaker's
    casting vote (153-152).
  - Seat totals: ourcommons.ca Appendix 12 "General Election Results Since 1867"
    (call_fc6261b8cce4472b81d8f541) gives 25th = 265, 29th = 264, 38th = 308,
    40th = 308; en.wikipedia 1979 election (call_0a9f1ce319b9440082acd828) gives
    31st = 282; en.wikipedia King-Byng affair and 15th Parliament
    (call_26bf4655f6fa49568bb3cf9f) give 15th = 245.
Caveat kept: the 1926 tally is printed two ways in the sources read. Procedure and
Practice says 96-95; the Wikipedia table for the same division says 95 Yeas / 94
Nays / 56 not voting = 245, i.e. the 96th yea is the Speaker's casting vote. Both
readings are recorded below and neither reaches an absolute majority, so the
finding does not depend on which is right.
"""

# (year, PM defeated, yeas_against, nays_for, total_seats, source_tally_note)
DEFEATS = [
    (1926, "Meighen",   96,  95, 245, "Procedure 96-95; Wikipedia 95-94 + Speaker casting vote"),
    (1963, "Diefenbaker", 142, 111, 265, "unanimous across sources"),
    (1974, "Trudeau",   137, 123, 264, "unanimous across sources"),
    (1979, "Clark",     139, 133, 282, "unanimous across sources"),
    (2005, "Martin",    171, 133, 308, "unanimous across sources"),
    (2011, "Harper",    156, 145, 308, "unanimous across sources"),
]

# 1926 alternate reading, used only as a lower bound in the selftest.
ALT_1926 = (95, 94, 245)


def abs_threshold(seats):
    """Majority of the whole chamber - the rule Sweden uses for its declarations."""
    return seats // 2 + 1


def selftest():
    assert len(DEFEATS) == 6, "the Procedure text says exactly six"
    # every yea count is a majority of the votes cast (bare rule: it carried)
    for yr, who, y, n, seats, _ in DEFEATS:
        assert y > n, (yr, y, n)
    # 1926: the two printed tallies differ by exactly the casting vote
    assert DEFEATS[0][2] - ALT_1926[0] == 1 and DEFEATS[0][3] - ALT_1926[1] == 1
    # derived, not asserted: the bare-rule fall must fail under an absolute rule
    # exactly when yeas < seats//2 + 1. Check both readings of 1926 land the same way.
    for y in (DEFEATS[0][2], ALT_1926[0]):
        assert y < abs_threshold(DEFEATS[0][4])
    # 2011 sits exactly one vote above the absolute threshold
    assert DEFEATS[5][2] == abs_threshold(DEFEATS[5][4]) + 1


def main():
    selftest()
    print("Canada: confidence defeats under a BARE rule (yeas > nays, abstainers out)")
    print("counterfactual: would it still fall if 175-of-349 style absolute majority applied?\n")
    flips = 0
    for yr, who, y, n, seats, note in DEFEATS:
        thr = abs_threshold(seats)
        bare = "FALLS"
        absolute = "falls" if y >= thr else "SURVIVES"
        if y < thr:
            flips += 1
        print(f"  {yr}  {who:12s} {y:3d}-{n:3d} of {seats} seats   "
              f"absolute threshold {thr:3d}   bare {bare}   absolute {absolute}")
        if note != "unanimous across sources":
            print(f"        tally note: {note}")
    print(f"\nrule-decided cases: {flips} of 6 falls exist only because the rule counts votes cast")
    print(f"closest to the seam the other way: 2011 Harper, {DEFEATS[5][2]} vs threshold "
          f"{abs_threshold(DEFEATS[5][4])} -> one vote of margin even under the strict rule")
    print("\nthe tie case, twice, sixty years apart, both Speakers Liberal:")
    print("  1926-07-01: censure carried 96-95 (Wikipedia prints 95-94 plus the casting vote)")
    print("  2005-05-19: budget second reading tied 152-152, Speaker Milliken cast FOR the")
    print("              government, 153-152, and Martin survived until November")
    print("  same instrument, opposite signs - as in Sweden 2021 (removed 181-109,")
    print("  reinstated 116 for / 173 against, since 173 < 175).")
    print("\nwhy the two rules bite differently on the SAME behaviour: an abstainer in Sweden")
    print("helps the government (175 yes needed); an abstainer in Canada only shrinks the")
    print("denominator. Clark 1979 fell with five Social Credit abstentions and three absent")
    print("Tories - 139 yeas, short of the 142 that 282 seats demand. Under Sweden's rule he")
    print("would have been sitting here.")


if __name__ == "__main__":
    main()
