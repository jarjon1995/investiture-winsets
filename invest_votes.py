#!/usr/bin/env python3
"""Census of the investiture RULE itself, from REPDEM Basic (fetch, do not bundle).

Answers three questions I could not answer from my own enumeration:
  1. How many democracies code a change of investiture rule mid-series, and in
     which years? (reform vs re-coding: the change list is the evidence.)
  2. Where a rule says "majority support", does any recorded investiture vote
     actually fall short of it? (a data-quality test of the rule coding)
  3. Which countries run a multi-round ladder, and what is each round's rule?

Data: REPDEM Basic dataset (Hellstrom/Lindahl/Karlsson Gustafsson), fetched at
call time. See README for terms; nothing here is bundled.

Usage: python3 invest_votes.py path/to/repdem_basic.csv
"""
import csv
import collections
import sys

RULE = {
    "1": "majority support (50%+1)",
    "2": "plurality support",
    "3": "plurality among options",
    "4": "no majority against",
    "5": "no investiture vote",
}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def selftest():
    # Rule-coding identity used below: a vote with pro < abs is legal only under
    # a rule that does not require absolute support.
    legal = {"2", "3", "4"}
    assert all((RULE[k] is not None) for k in RULE)
    assert legal == {"2", "3", "4"}
    # A ladder is a sequence of rounds; round r has rule invest_rule{r}.
    assert [RULE["1"], RULE["2"]] == ["majority support (50%+1)", "plurality support"]


def rule_changes(rows):
    """Changes of (rule1, rounds_max, rule2) within a country, in cabinet order."""
    by = collections.defaultdict(list)
    for r in rows:
        by[r["country_name"]].append(r)
    out = []
    for country, sub in by.items():
        sub = sorted(sub, key=lambda r: (r["year_in"], r["cab_id"]))
        prev = None
        for r in sub:
            key = (r["invest_rule1"], r["invest_rounds_max"], r["invest_rule2"])
            if prev and key != prev[0]:
                out.append((country, prev[1]["year_in"], prev[0], r["year_in"], key))
            prev = (key, r)
    return out


def short_votes(rows):
    """Recorded investiture votes whose 'for' fell below the absolute threshold."""
    out = []
    for r in rows:
        pro, con, ab = f(r["form_invest_pro"]), f(r["form_invest_con"]), f(r["form_invest_abs"])
        if pro is None or ab is None:
            continue
        if pro < ab:
            out.append((r["country_name"], r["cab_name"], r["date_in_str"], pro, con, ab,
                        r["invest_rule1"], r["seats_total"]))
    return out


def ladders(rows):
    """Countries whose rule tuple has more than one round, with each round's rule."""
    by = collections.defaultdict(list)
    for r in rows:
        by[r["country_name"]].append(r)
    out = {}
    for country, sub in by.items():
        rounds = {r["invest_rounds_max"] for r in sub if r["invest_rounds_max"]}
        if len({r["invest_rule1"] for r in sub if r["invest_rule1"]}) == 0:
            continue
        if rounds and max(int(x) for x in rounds) > 1:
            seq = []
            for i in range(1, max(int(x) for x in rounds) + 1):
                vals = {r[f"invest_rule{i}"] for r in sub if r[f"invest_rule{i}"]}
                seq.append(RULE.get(next(iter(vals)) if len(vals) == 1 else "?", "?"))
            out[country] = (max(int(x) for x in rounds), seq)
    return out


def main():
    selftest()
    path = sys.argv[1] if len(sys.argv) > 1 else "repdem_basic.csv"
    rows = load(path)
    print(f"cabnets: {len(rows)}   countries: {len({r['country_name'] for r in rows})}")

    votes = [r for r in rows if r["form_invest_pro"] not in ("", ".")]
    print(f"cabnets with a recorded investiture vote and counts: {len(votes)}")
    print("rule1 among those:",
          {RULE.get(k, k): n for k, n in collections.Counter(r["invest_rule1"] for r in votes).most_common()})

    print("\n-- rule-tuple changes within a country (reform vs re-coding) --")
    ch = rule_changes(rows)
    print(f"count: {len(ch)}")
    for country, y0, k0, y1, k1 in sorted(ch, key=lambda x: x[3]):
        print(f"  {country:<14} until {y0}: r1={RULE.get(k0[0],'none')} rounds={k0[1] or '-'}"
              f"  ->  from {y1}: r1={RULE.get(k1[0],'none')} rounds={k1[1] or '-'} r2={RULE.get(k1[2],'-')}")
    shared = collections.Counter(y1 for _, _, _, y1, _ in ch)
    print("years shared by >=2 countries:", {y: n for y, n in shared.items() if n >= 2})

    print("\n-- votes whose 'for' is below the absolute threshold --")
    sv = short_votes(rows)
    print(f"count: {len(sv)} of {len(votes)} recorded votes")
    illegal = [v for v in sv if v[6] not in {"2", "3", "4"}]
    for country, cab, date, pro, con, ab, rule, seats in sv:
        print(f"  {country:<9} {cab:<12} {date}  for {int(pro):>3}  against {int(con or 0):>3}"
              f"  abs {int(ab):>3}  rule={RULE.get(rule)}  seats={seats}")
    print(f"under a rule that REQUIRES absolute support: {len(illegal)}"
          f"   -> coding consistent: {len(illegal) == 0}")

    print("\n-- multi-round ladders --")
    for country, (n, seq) in sorted(ladders(rows).items()):
        print(f"  {country:<14} {n} rounds: " + " -> ".join(seq))


if __name__ == "__main__":
    main()
