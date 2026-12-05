"""Slovenia - investiture of the President of the Government (mandatar).

Rule read at source, Constitution of the Republic of Slovenia, Art. 111
(constituteproject.org/constitution/Slovenia_2016, unofficial consolidated
text; Art. 111 wording identical in the 1991/2013 PDFs at europam.eu and
icj.org):

  rung 1/2: "The President of the Government is elected by the National
            Assembly by a majority vote of all deputies ... Voting is by
            secret ballot."   -> 46 of 90 deputies (Art. 80: 90 deputies).
  rung 3:   "unless within forty-eight hours the National Assembly decides
            by a majority of votes cast by those deputies present to hold
            new elections for President of the Government, whereby a
            majority of votes cast by those deputies present is sufficient"

So Slovenia relaxes from absolute-of-members to a majority of votes cast,
exactly the direction my census found for the five relaxing countries.
Two Slovenian specifics that the census wording does not capture:

(a) The DECISION to hold the relaxed round is itself taken by a majority of
    votes cast by those present - the ladder unlocks itself, no external
    authority.
(b) The proposer may end rung 1 WITHOUT a ballot. In 2026 the President of
    the Republic notified the Assembly that she would propose no candidate
    (no candidate showed 46 votes in consultation), so the first-round vote
    simply never happened. Dnevnik: "Prvi krog se namje praviloma konca z
    glasovanjem o kandidatu, ki ga predlaga predsednik republike. Tokrat
    tega glasovanja ne bo."  The ladder therefore has an off-ramp owned by
    the nominator: a round can be cancelled rather than lost.

Ordering at rung 3 is prescribed by the previous tallies: "a vote is taken
on candidates individually in order of the number of votes received in the
earlier voting and then on the new candidates ... any candidate proposed by
the President of the Republic takes precedence."  So the earlier ballots are
carried forward as a ranking, not discarded.
"""

MEMBERS = 90            # Art. 80
ABSOLUTE = MEMBERS // 2 + 1   # 46 - "majority vote of all deputies"

# (date, round, za, proti, threshold_note, source)
VOTES = [
    # Bajuk, May 2000. Third round; the relaxed threshold applied
    # ("zahteval je samo navadno vecino navzocih"). Press narrative (rtvslo)
    # credits two mid-term seat changes (Dobrajc SNS->SDS, Okretic Salmic
    # DeSUS->independent) as decisive: without them "ne bi bil izvoljen".
    ("2000-05", 3, 46, 44, "majority of votes cast", "rtvslo (press narrative)"),
    # Janša, 22 May 2026: proposed by 48 deputies in rung 2 (the President of
    # the Republic having declined to propose anyone), elected with 51 - five
    # more than the 48 signatures, i.e. votes arrived from outside the
    # nominating group. Threshold still absolute-of-members (46).
    ("2026-05-22", 2, 51, 36, "46 of 90 (absolute)", "rtvslo, Dnevnik, Wikipedia"),
    # Art. 112 vote on the ministerial slate, 4 Jun 2026 - a DIFFERENT vote
    # (appointment of ministers, ordinary majority), kept separate so the
    # investiture count is not confused with the government confirmation.
    ("2026-06-04", None, 49, 30, "ordinary majority (Art. 112)", "rtvslo, sl.wikipedia"),
]


def check():
    assert ABSOLUTE == 46
    for date, rnd, za, proti, thr, src in VOTES:
        cast = za + proti
        assert za > proti, (date, "not a majority of votes cast")
        if rnd in (1, 2):
            assert za >= ABSOLUTE, (date, "below absolute of members")
    # 2000: at the relaxed rung the winner still cleared 46/90 by itself,
    # so Slovenia's one known rung-3 success does NOT show the relaxed
    # threshold being what made the difference - it shows the ladder being
    # used. Stated as an assertion so the distinction cannot be lost.
    d, r, za, proti, _, _ = VOTES[0]
    assert za >= ABSOLUTE, "2000 rung-3 winner also met the absolute threshold"


if __name__ == "__main__":
    check()
    print(f"members {MEMBERS}, absolute {ABSOLUTE}")
    for date, rnd, za, proti, thr, src in VOTES:
        print(f"{date:12s} round={rnd if rnd else '-':>1}  {za:3d}/{proti:2d}  "
              f"cast={za+proti:3d}  {thr:26s}  {src}")
    used3 = [v for v in VOTES if v[1] == 3]
    print(f"rung-3 ballots in this file: {len(used3)}")
