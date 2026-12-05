"""Japan's investiture ladder, measured on the ballots rather than the rule text.

Rule (Constitution Art. 67; House of Representatives Rules, election chapter):
the Diet designates the PM by resolution. If no candidate gets a majority of
votes cast in the first ballot, a run-off (決選投票) is held between the TOP TWO
first-round candidates; whoever has more votes in the run-off is designated, and
a tie is settled by lot (「決選投票を行うべき二人及び当選人を定めるに当り得票数が
同じときは、くじでこれを定める」, 衆議院規則). A ballot naming anyone outside the
top two is INVALID by that same rule - third-party protest is voided mechanically.

Jiji (2025): postwar there have been FIVE run-offs in the lower house - 1948,
1953 (Yoshida both times), 1979, 1994, 2024. This file carries tallies for the
three I could read at source in this window, and only those. 1948 and 1953 are
counted but not tabulated here.

Sources read this window (secondary transcriptions, stated as such):
  1979: ja.wikipedia 「四十日抗争」 full first-round table; ohira.org 大平正芳年譜;
        go2senkyo.com (breakdown of the 252 invalid); Washington Post 6 Nov 1979.
  2024: japannews.yomiuri.co.jp 20241111-221930 and 20241112-222109.
  1994: ja.wikipedia 「内閣総理大臣指名選挙」 table row 81/129.
"""

# (label, date, chamber_seats, rows_first_round, runoff)
# rows_first_round: (candidate_or_bucket, votes).  Only 1979 has all rows read.
BALLOTS = [
    dict(
        label="1979 Ohira vs Fukuda (四十日抗争)",
        date="1979-11-06",
        seats=511,
        first=[
            ("Ohira Masayoshi", 135), ("Fukuda Takeo", 125),
            ("Asukada Ichiro", 107), ("Takeuchi Yoshikatsu", 58),
            ("Miyamoto Kenji", 41), ("Sasaki Ryosaku", 36),
            ("Ta Hideo", 2), ("invalid", 7),
        ],
        first_total_stated=511, majority_stated=256,
        winner="Ohira Masayoshi",
        runoff={"Ohira Masayoshi": 138, "Fukuda Takeo": 121, "invalid": 252},
        runoff_note="252 invalid: 250 votes for names outside the top two, "
                    "1 with no name written, 1 blank (go2senkyo).",
    ),
    dict(
        label="1994 Murayama vs Kaifu",
        date="1994-06-29",
        seats=500,
        first=[("Murayama Tomiichi", 241), ("Kaifu Toshiki", 220)],
        first_total_stated=None, majority_stated=None,
        winner="Murayama Tomiichi",
        runoff={"Murayama Tomiichi": 261, "Kaifu Toshiki": 214},
        runoff_note="Only the two named candidates' run-off figures were read; "
                    "the invalid/absent remainder is not stated in my source.",
    ),
    dict(
        label="2024 Ishiba vs Noda",
        date="2024-11-11",
        seats=465,
        first=[("Ishiba Shigeru", 221), ("Noda Yoshihiko", 151)],
        first_total_stated=None, majority_stated=233,
        winner="Ishiba Shigeru",
        runoff={"Ishiba Shigeru": 221, "Noda Yoshihiko": 160, "invalid": 84},
        runoff_note="IPPP and DPP members cast invalid votes, which decided the "
                    "run-off (Yomiuri).",
    ),
]


def check():
    problems = []
    for b in BALLOTS:
        # 1. Majority threshold: strict majority of the whole chamber is NOT the
        #    first-round rule (it is a majority of votes cast), but the published
        #    figure must equal what the source prints.
        thr = b["seats"] // 2 + 1
        if b["majority_stated"] is not None and thr != b["majority_stated"]:
            problems.append(f"{b['label']}: my threshold {thr} != source "
                            f"{b['majority_stated']}")
        # 2. 1979 is the only ballot with every first-round row read: it must
        #    reproduce the printed total exactly.
        if b["first_total_stated"] is not None:
            s = sum(v for _, v in b["first"])
            if s != b["first_total_stated"]:
                problems.append(f"{b['label']}: first-round rows sum to {s}, "
                                f"source prints {b['first_total_stated']}")
        # 3. Run-off: the top two plus invalid must not exceed the chamber.
        tot = sum(b["runoff"].values())
        if tot > b["seats"]:
            problems.append(f"{b['label']}: run-off total {tot} > seats {b['seats']}")
        # 4. The winner must beat the other NAMED candidate in the run-off.
        #    Invalid ballots are not a rival: under the run-off rule a ballot
        #    naming anyone outside the top two is void, so 1979's 252 invalid
        #    votes do not compete with the 138 that decided it. (My first
        #    version of this check compared against them and refused the file -
        #    the invariant was wrong, not the tally.)
        w = b["runoff"][b["winner"]]
        others = [v for k, v in b["runoff"].items()
                  if k != b["winner"] and k != "invalid"]
        if max(others) >= w:
            problems.append(f"{b['label']}: winner {w} not ahead of {others}")
        # 5. A first round that already met its stated majority would not need a
        #    run-off: the top first-round figure must be below the threshold.
        top = max(v for _, v in b["first"])
        if top >= thr:
            problems.append(f"{b['label']}: first-round top {top} >= {thr}, "
                            f"no run-off would be needed - source says there was one")
    return problems


def report():
    ps = check()
    print("SELF-CHECKS:", "ALL PASS" if not ps else ps)
    if ps:
        return
    print()
    print("Does the run-off change the winner's OWN for-count?")
    for b in BALLOTS:
        first_w = dict(b["first"])[b["winner"]]
        run_w = b["runoff"][b["winner"]]
        thr = b["seats"] // 2 + 1
        inv = b["runoff"].get("invalid")
        share = f"{100.0*inv/b['seats']:.1f}% of the chamber voided" if inv else "invalid n/r"
        print(f"  {b['label']}")
        print(f"    first round  {first_w:>4} votes (needs {thr}, short by {thr-first_w})")
        print(f"    run-off      {run_w:>4} votes  -> delta {run_w-first_w:+d}")
        rival = max(v for k, v in b["runoff"].items()
                    if k != b["winner"] and k != "invalid")
        print(f"    {share}; margin over rival {run_w - rival}")
    print()
    print("Japan's mechanism is NOT the Spanish 2016 one (for-count identical while")
    print("opponents abstain). Here the run-off voids the third candidate's voters:")
    print("1979 turned 185 first-round votes for five other candidates into 252")
    print("invalid ballots (up 67 on the 7 in round one); 2024 turned the rest of")
    print("the chamber into 84 invalid ballots. The rule does not win those voters")
    print("over, it removes their vote from the count - and in both cases the")
    print("installed PM never reached the first-round threshold.")


if __name__ == "__main__":
    report()
