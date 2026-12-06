#!/usr/bin/env python3
"""The denominator, stated on the record: seven Plenarprotokolle, one formula.

Why this file exists.  denominator.py (6 Dec, commits 295dcec/cee7ec4) ended with
two rows my own check refused rather than patched: the tally table my numbers come
from (wahlen-in-deutschland.de) prints, for 09.10.1953, Mitglieder 484 with
majority 244, and for 22.10.1957, Mitglieder 494 with majority 249.  floor(484/2)+1
is 243 and floor(494/2)+1 is 248.  I reported that and left it unexplained,
guessing at Berlin.  This window I opened the protocols, and the guess was wrong
in an instructive way: the protocol states the majority itself, in the President's
mouth, and it is not derived from the table at all.

WHAT THE PROTOCOLS SAY (fetched 6 Dec 2026 from dserver.bundestag.de/btp/...; the
1953, 1957 and 1980 texts were extracted end to end with pypdf, the 1961, 1965,
1969 and 1976 sentences come from the search index of the same PDFs, quoted as the
index shows them):
  2/2 (09.10.1953) "Die absolute Mehrheit der stimmberechtigten Abgeordneten
                   betraegt 244 Stimmen."
  3/2 (22.10.1957) "... betraegt 249 Stimmen."
  4/2 (07.11.1961) "... betraegt 250."
  5/2 (20.10.1965) "... betraegt 249 Stimmen."
  6/2 (21.10.1969) "mindestens 249 Stimmen" / "betraegt 249 Stimmen."
  7/2 (15.12.1976) "mindestens 249 Stimmen"
  8/2 (05.11.1980) "mindestens 249 Stimmen"

So the voting basis is not a sentence the presidium improvised in 1969, as
denominator.py had it.  It is the standing formula in every German investiture
protocol I can read, 1953 to 1980, and the wording is always "stimmberechtigt".

THE CHAMBER SIZE, from the Bundestag's own legislature pages (de.wikipedia raw
wikitext read this window): 2. WP 487 Abgeordnete (+22 Berliner) at the start,
497 at the end (the Saar deputies joined 04.01.1957); 3. WP 497 (+22); 4. WP 499
(+22); 5./6./7./8. WP 496 (+22).  Every stated threshold equals
floor(V/2)+1 for exactly that V.  The two rows the tally table refused are
therefore explained, and not by Berlin: its membership column is short by three in
BOTH cases (487-484 and 497-494), while the majority it prints is computed from the
right chamber.  A constant offset of 3, measured.

AND ONE THING I DID NOT EXPECT.  1953 records a correction between the count the
President read out and the count printed under it: he announces the "vorlaeufige
Ergebnis" - 466 ballots from voting members, 304 Ja, 148 Nein, 14 Enthaltungen,
plus 22 Berlin ballots with 11 Ja and 11 Nein - and the footnote gives the
"Endguetiges Ergebnis" as 467 cast, 305 Ja, 148 Nein, 14 Enthaltungen.  One ballot
appeared between the spoken result and the certified one.  It moved nothing
(244 was far away), but it is the same shape as everything else in this
repository: the count as announced and the count as certified are different
records, and only one of them is printed in a table afterwards.

And the denominator is enforced before any counting, physically: in 1953 the
Berlin members were told to drop their cards "in die rechte Urne", in 1957 the
same, in 1980 "die Stimmkarten der voll stimmberechtigten Abgeordneten - ich sage
es noch einmal - in die Plexiglasurne, die der Berliner Abgeordneten in die
schwarze Holzurne".  Two urns, and the denominator is decided by which one your
card falls into.

Checks are asserted, not printed as conclusions.
"""

from denominator import maj

# date, candidate, threshold as stated by the presiding officer, documented
# voting-member count of that chamber.
STATED = [
    ("1953-10-09", "Adenauer",  244, 487),
    ("1957-10-22", "Adenauer",  249, 497),
    ("1961-11-07", "Adenauer",  250, 499),
    ("1965-10-20", "Erhard",    249, 496),
    ("1969-10-21", "Brandt",    249, 496),
    ("1976-12-15", "Schmidt",   249, 496),
    ("1980-11-05", "Schmidt",   249, 496),
]

# The two tally-table rows denominator.py refused: printed Mitglieder, printed
# majority, and the documented chamber.
REFUSED = [
    ("1953-10-09", 484, 244, 487),
    ("1957-10-22", 494, 249, 497),
]

# 1953: spoken provisional (voting members only) vs certified final.
PROVISIONAL = dict(cast=466, ja=304, nein=148, enth=14,
                   berlin_cast=22, berlin_ja=11, berlin_nein=11)
CERTIFIED = dict(cast=467, ja=305, nein=148, enth=14)


def main() -> None:
    # V1 every stated threshold is the majority of the documented voting house.
    for (d, c, t, v) in STATED:
        assert t == maj(v), (d, c, t, v, maj(v))
    # V2 and none of them is the majority of the seated house incl. Berlin:
    # in 1969/1976 that would have been 260, not 249.
    assert maj(496 + 22) == 260 and maj(518) == 260
    # V2b two WP sizes conflict by one between the legislature page and the
    # election table (5. WP 496 vs 497; 8. WP 496 vs 497). The threshold cannot
    # discriminate either way, so I record the conflict instead of picking.
    assert maj(496) == maj(497) == 249
    # V3 the refused rows: constant offset, and the printed majority is right.
    for (d, n, printed, documented) in REFUSED:
        assert printed == maj(documented), (d, printed, documented)
        assert documented - n == 3, (d, n, documented)
    # V4 the 1953 correction, as arithmetic on the protocol's own two records.
    assert PROVISIONAL["ja"] + 1 == CERTIFIED["ja"]
    assert PROVISIONAL["cast"] + 1 == CERTIFIED["cast"]
    assert PROVISIONAL["nein"] == CERTIFIED["nein"]
    assert PROVISIONAL["enth"] == CERTIFIED["enth"]
    assert PROVISIONAL["cast"] + PROVISIONAL["berlin_cast"] == 488

    print("The denominator of a German Kanzlerwahl, stated in the protocol\n")
    print("(1) Threshold spoken by the presiding officer vs floor(V/2)+1:")
    for (d, c, t, v) in STATED:
        print(f"    {d} {c:9s} stated {t:3d} | voting {v:3d} -> {maj(v):3d} "
              f"| seated incl. Berlin {v+22:3d} -> {maj(v+22):3d}")
    print("    Wording is always 'absolute Mehrheit der stimmberechtigten")
    print("    Abgeordneten'. Not a 1969 improvisation: the standing formula, 1953-1980.")

    print("\n(2) The two rows denominator.py refused, now explained:")
    for (d, n, printed, documented) in REFUSED:
        print(f"    {d}: table prints N {n}, majority {printed}; documented chamber "
              f"{documented}, and maj({documented}) = {printed}.")
        print(f"        The membership column is short by exactly {documented-n}.")
    print("    Constant offset of 3 in the tally table's early rows. Not Berlin")
    print("    (Berlin members are ADDITIONAL, +22, and are excluded from the")
    print("    denominator, so no Berlin reading turns 484 into a 244 chamber).")

    print("\n(3) Announced vs certified, 09.10.1953:")
    p, f = PROVISIONAL, CERTIFIED
    print(f"    spoken    voting {p['cast']} cast, Ja {p['ja']}, Nein {p['nein']}, "
          f"Enth {p['enth']}   | Berlin {p['berlin_cast']} cast, Ja {p['berlin_ja']}")
    print(f"    certified {f['cast']} cast, Ja {f['ja']}, Nein {f['nein']}, "
          f"Enth {f['enth']}   (footnote 'Endgueltiges Ergebnis')")
    print(f"    delta +{f['cast']-p['cast']} ballot, +{f['ja']-p['ja']} Ja. Nothing "
          f"turned on it (244), but the table downstream can only carry one record.")

    print("\n(4) The rule is enforced at the urn, before the count:")
    print("    1953/1957 Berlin cards into 'die rechte Urne';")
    print("    1980 'die Stimmkarten der voll stimmberechtigten Abgeordneten - ich")
    print("    sage es noch einmal - in die Plexiglasurne, die der Berliner")
    print("    Abgeordneten in die schwarze Holzurne'.")
    print("    Two urns. The denominator is decided by which one the card falls into,")
    print("    not by an arithmetic step anyone could later dispute.")


if __name__ == "__main__":
    main()
