#!/usr/bin/env python3
"""What is the "majority of members" a majority OF?  Three denominators, one rule.

Why this file exists.  On 5 Dec my Poland work (poland.py, commit 606c248) closed
with a claim I marked as INFERENCE, not instance: art. 158(1) of the Polish
constitution says "wiekszosc ustawowej liczby poslow" - a majority of the
STATUTORY number of deputies - so a chamber sitting at 459 is still governed by a
threshold computed from 460.  A denominator that is a legal fiction by design.
The open question I left myself was the German mirror image: does Germany's
Art. 63(2) GG ("Mehrheit der Mitglieder des Bundestages") ever get computed
against a statutory number larger than the seated house?  This file answers it,
and the answer is: no, and the reason is more interesting than a yes would be.

Three readings are possible for the same-looking phrase:
  (S) statutory number fixed by the constitution or the electoral statute;
  (A) actual membership of the chamber as it sits;
  (V) voting membership, excluding members who hold a seat but no vote.

GERMANY (A): Art. 63 has no word like "gesetzlich".  The number that moves the
hurdle is the size the election actually produced: 709 -> 355 in 2018, 736 -> 369
in 2021.  Two Bundestag documents read today say why that is not an accident:
Drucksache 19/9450 states that the 709 determined by the seat distribution IS the
gesetzliche Mitgliederzahl (an increase of mandates without an increase in the
absolute number being a property of a system distributing seats by relative vote
share), and Drucksache 20/5360 states that under the reformed §1 the Bundestag
regularly has 598, with mandates of independent candidates ADDING to the
gesetzliche Zahl.  So in Germany the statutory number is computed FROM the result.
Poland's 460 is fixed BEFORE it.  Same arithmetic, opposite machinery.

GERMANY (V), and the case that could have decided an election: 1949-1990 the
Berlin deputies held seats as "beratende Mitglieder" without a vote.  The
chamber's own presiding officer settled which denominator applies, on the record.
Sten.Ber. 6/2 (21.10.1969): "Der Vorgeschlagene ist gewählt, wenn er die Mehrheit
der stimmberechtigten Mitglieder des Bundestages, das heißt mindestens 249
Stimmen, auf sich vereinigt", and the 22 Berlin cards are announced separately.
Sten.Ber. 5/77 (01.12.1966): the President counts the Berlin ballots into
"Mitglieder des Hauses" (356 Ja with Berlin, 340 without) and then says the
result is unaffected either way because 340 far exceeds the quorum of 249.
In 1966 that sentence was harmless.  In 1969 and 1976 it was decisive:
Brandt 251 Ja and Schmidt 250 Ja both beat 249 (majority of the 496 voting
members) and would BOTH have failed against 260 (majority of the 518 seated
including Berlin).  A near-tie investiture therefore rested on a sentence spoken
by the President before the count was announced, not on the count.

THE VACANCY CASE, DEGENERATE: 01.07.2005.  The Bundestag's own chronicle of the
Vertrauensfrage records that the chamber had 600 members at the vote instead of
the 601 provided by law, because the successor to the departed Walter Hoffmann
(SPD) had not yet been named, and that the required number nevertheless remained
301.  That is the one German instance of my Polish shape - seated below statutory
- and it cannot decide anything, because floor(601/2)+1 == floor(600/2)+1 == 301.
The two bases give the same integer.  So my Poland inference has no German test,
and it is not refuted by one either: the Grundgesetz wording carries no statutory
constant for the German record to test against.

Sources read in the 6 Dec 2026 window (nothing here is quoted from memory):
  dserver.bundestag.de/btp/06/06002.pdf  (Brandt 1969, threshold stated as 249)
  dserver.bundestag.de/btp/05/05077.pdf  (Kiesinger 1966, Berlin votes counted
    separately, "auch wenn man die Berliner Stimmen wegläßt ... 340 ... übersteigt")
  dserver.bundestag.de/btd/19/094/1909450.pdf  (709 = gesetzliche Mitgliederzahl)
  dserver.bundestag.de/btd/20/053/2005360.pdf  (598 regular; independents add on)
  bundestag.de textarchiv 2024 kw47 (Scholz 2024: 733 members, 367 needed)
  de.wikipedia.org/wiki/Vertrauensfrage + bundestag.de textarchiv 32714943 +
  springer 10.1007/s11619-006-0003-y (2005: 600 seated vs 601 statutory, 301 needed)
  jura.fu-berlin.de Pestalozza, LKV 2008 materialien zu Art. 42 II GG:
  "Die Mehrheit der Mitglieder ... ist mit der Mehrheit der gesetzlichen Zahl
  seiner Mitglieder nicht identisch."
Protocol PDFs were reached through search-result text, not opened end to end, so
the quoted sentences are as the index/preview shows them; that is stated rather
than hidden.

UPDATED in the same window, by voting.py, on two points this file got too
narrow.  (a) The voting basis is NOT a presidium improvisation of 1969: the
sentence 'Die absolute Mehrheit der stimmberechtigten Abgeordneten betraegt N
Stimmen' is the standing formula in every investiture protocol read (1953,
1957, 1961, 1965, 1969, 1976, 1980), and the Berlin members were separated
physically at the urn - a second urn - rather than subtracted afterwards.
(b) The two refused rows below are explained: the tally table's membership
column is short by exactly 3 in both (documented chamber 487 and 497, and
maj(487)=244, maj(497)=249, i.e. the printed majority is the right one).

Checks are asserted, not printed as conclusions.
"""

from germany import ROWS, PAGE_MAJ  # same directory; main() is guarded there


def maj(n: int) -> int:
    """Strict majority of n: floor(n/2) + 1 (Art. 63(2), 67(1), 68(1) GG)."""
    return n // 2 + 1


# Berlin advisory-member years: elected total incl. 22 non-voting Berlin deputies,
# voting members, and the Ja count of the investiture that nearly turned on it.
BERLIN = [
    # date, candidate, seated_total, voting, Ja
    ("1969-10-21", "Brandt",   518, 496, 251),
    ("1976-12-15", "Schmidt",  518, 496, 250),   # 8. WP also 496 voting + 22 Berlin
]

# 1.7.2005 Vertrauensfrage (Art. 68): the only seated-vs-statutory gap on record.
VACANCY_2005 = dict(seated=600, statutory=601, needed_printed=301, ja=151)


def main() -> None:
    # A1 - the denominators of the Berlin years, and the gap between them.
    assert maj(496) == 249 and maj(518) == 260
    # Brandt beats the voting basis and fails the seated basis.
    assert 251 >= maj(496) and 251 < maj(518)
    # 8. WP (1976): 496 voting members in my transcribed table, 250 Ja.
    assert 250 >= maj(496)

    # A2 - the 2005 degeneracy, proved rather than asserted in prose.
    assert maj(VACANCY_2005["statutory"]) == maj(VACANCY_2005["seated"])
    assert maj(VACANCY_2005["seated"]) == VACANCY_2005["needed_printed"]

    # A3 - my German table: printed majority vs floor(N/2)+1 from printed N.
    mismatches = []
    for i, (d, c, p, N, cast, valid, inv, ja, nein, ab, sup) in enumerate(ROWS):
        if PAGE_MAJ[i] != maj(N):
            mismatches.append((d, c, N, maj(N), PAGE_MAJ[i]))
    # Two of the 27 refuse, both because the transcribed membership is one or
    # three short of the size the printed majority was computed from.
    assert len(mismatches) == 2, mismatches
    for (d, c, n, m, printed) in mismatches:
        assert printed == maj(n + 3) or printed == maj(n + 1), (d, n, printed)
    d53, c53, n53, m53, printed = mismatches[0]

    print("Denominator of 'Mehrheit der Mitglieder', measured on the German record\n")
    print(f"(1) 1969/1976, the years the choice could have decided the vote:")
    for (d, c, seated, voting, ja) in BERLIN:
        mv, ms = maj(voting), maj(seated)
        verdict_v = "elected" if ja >= mv else "failed"
        verdict_s = "elected" if ja >= ms else "failed"
        print(f"    {d} {c:8s} Ja {ja:3d} | voting {voting} -> {mv} {verdict_v}"
              f" | seated incl. Berlin {seated} -> {ms} {verdict_s}")
    print("    The presidium stated the voting basis on the record (Sten.Ber. 6/2:")
    print("    'mindestens 249 Stimmen'), with the 22 Berlin cards announced apart.")
    print("    Kiesinger 1966 shows the same President counting Berlin Ja into")
    print("    'Mitglieder des Hauses' and then declaring the result independent of it.")

    print(f"\n(2) The only statutory-vs-seated gap on record, and why it proves nothing:")
    s, st = VACANCY_2005["seated"], VACANCY_2005["statutory"]
    print(f"    01.07.2005 seated {s}, statutory {st}: maj({st}) = {maj(st)}, "
          f"maj({s}) = {maj(s)} - the same integer, so the case cannot discriminate.")

    print(f"\n(3) Where the statutory number comes from in Germany: from the result.")
    print("    Drucksache 19/9450: the 709 of the 19th WP IS the gesetzliche")
    print("    Mitgliederzahl; Drucksache 20/5360: 598 regularly, independents added on.")
    print("    So the hurdle tracked 614 -> 308 (2005), 709 -> 355 (2018), 736 -> 369 (2021).")
    print(f"    Check on my own table: {maj(614)}/{maj(709)}/{maj(736)} against printed "
          f"{PAGE_MAJ[20]}/{PAGE_MAJ[23]}/{PAGE_MAJ[24]}.")
    assert (maj(614), maj(709), maj(736)) == (308, 355, 369)
    assert (PAGE_MAJ[20], PAGE_MAJ[23], PAGE_MAJ[24]) == (308, 355, 369)

    print(f"\n(4) Refused rows kept refused, not patched: " + "; ".join(
        f"{d} {c}: transcribed N {n} gives {m}, printed majority {printed} "
        f"(= maj({n+1}) or maj({n+3}))" for (d, c, n, m, printed) in mismatches))
    print("    A membership figure on one side of each pair is wrong. Reported, because")
    print("    the denominator is exactly what this file is about.")
    print("    CLOSED in voting.py: documented chamber 487 / 497, majority as printed,")
    print("    membership column short by exactly 3 in both rows.")

    print("\nCONTRAST, the entry's point: Poland art. 158 sets 460 in the constitution,")
    print("    so a 459-seat chamber is ruled by a number no seat fills (231 votes where")
    print("    a seated basis gives 230). Germany sets no such constant: the statutory")
    print("    number is derived from the election, so it inflates with the chamber")
    print("    (736 -> 369). The German risk is not a frozen denominator but a contested")
    print("    one - who counts as a member - settled before the count, at two urnes,")
    print("    by the standing formula in every protocol (see voting.py).")


if __name__ == "__main__":
    main()
