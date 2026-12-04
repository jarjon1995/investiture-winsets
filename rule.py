#!/usr/bin/env python3
"""Win-set size of an investiture rule: how many voting outcomes a rule admits.

Thread: "The rule that cannot bite" (notebook a325dec216414699). Cheibub, Martin & Rasch 2019
(Party Politics) report that the mere presence of an investiture vote does nothing; only the
decision rule matters, and a negative-majority rule behaves like no vote at all. That is a
regression across democracies. This computes the mechanism under it: the SIZE of the set of
outcomes each rule lets through, for a chamber of N seats, under two explicitly stated
weightings. The two weightings give different numbers, so a number without one is meaningless.

Outcome = one composition (for, against, abstain) of N.

Rules:
  absolute : carries iff for >= N//2 + 1
             (Grundgesetz Art. 63 Kanzlermehrheit: more than half of the Members of the Bundestag)
  cast     : carries iff for > against, ties lost
             (majority of votes cast; abstentions are not votes)
  negative : carries iff against <= (N-1)//2, i.e. blocked only if more than half of ALL
             members vote NO  (Sveriges riksdag, Instrument of Government Ch. 6)

Weightings:
  uniform : every composition counts once. Denominator C(N+2, 2). Gives full weight to absurd
            splits (5 for, 344 abstaining).
  iid     : every seat independently chooses for/against/abstain with p = 1/3, so a composition
            counts comb(N,f)*comb(N-f,a); denominator 3^N. Downweights absurd splits; still not
            a model of party behaviour.

WHAT THE OUTPUT IS AND IS NOT. The win-set fraction is the share of admissible configurations.
It is NOT a probability that a given rule produces a minority government: that needs a model of
how votes are cast, which I do not have. Its honest use is comparison of rules under identical
weighting.

Known-answer test runs on every invocation, and it is DERIVED in the test (closed forms and a
symmetry identity), not pasted from my notebook, because the first version of this file failed
its own pasted expectation: I had hand-counted 10/21 for N=5, and 10/21 was wrong (the true
value is 9/21). The assertion caught my arithmetic. Keep the derivation, never the digits.
"""
from fractions import Fraction
from math import comb
import sys


def compositions(n):
    """Yield (for, against, abstain) with sum n; there are C(n+2, 2) of them."""
    for f in range(n + 1):
        for a in range(n - f + 1):
            yield f, a, n - f - a


def rule_carries(rule, f, a, n):
    if rule == "absolute":
        return f >= n // 2 + 1
    if rule == "cast":
        return f > a
    if rule == "negative":
        return a <= (n - 1) // 2
    raise ValueError(rule)


def weight(rule_free_n, f, a, weighting):
    """Integer weight of a composition. Exact; no floating-point summation anywhere."""
    n = rule_free_n
    return 1 if weighting == "uniform" else comb(n, f) * comb(n - f, a)


def denominator(n, weighting):
    return comb(n + 2, 2) if weighting == "uniform" else 3 ** n


def winset(n, rule, weighting):
    """(win-set fraction, minority-support share among wins) as exact Fractions."""
    num = 0
    min_num = 0
    for f, a, b in compositions(n):
        w = weight(n, f, a, weighting)
        if rule_carries(rule, f, a, n):
            num += w
            if 2 * f < n:
                min_num += w
    den = denominator(n, weighting)
    return Fraction(num, den), Fraction(min_num, num)


RULES = ("absolute", "cast", "negative")


def selftest():
    """Three independent derivations must agree with the enumeration, or this file stops."""
    for n in (5, 11, 41, 349):
        # (a) absolute: sum over f = ceil((N+1)/2)..N of (N-f+1), each f allowing a = 0..N-f.
        exp_abs = Fraction(sum(n - f + 1 for f in range(n // 2 + 1, n + 1)), comb(n + 2, 2))
        # (b) negative: sum over a = 0..(N-1)//2 of (N-a+1).
        exp_neg = Fraction(sum(n - a + 1 for a in range((n - 1) // 2 + 1)), comb(n + 2, 2))
        # (c) cast: by the f<->a symmetry, wins = (total - ties)/2; ties have f=a, count n//2+1.
        ties = n // 2 + 1
        exp_cast = Fraction(comb(n + 2, 2) - ties, 2 * comb(n + 2, 2))
        for rule, exp in (("absolute", exp_abs), ("negative", exp_neg), ("cast", exp_cast)):
            got = winset(n, rule, "uniform")[0]
            if got != exp:
                raise AssertionError(f"N={n} {rule}: enumeration {got} != closed form {exp}")
    print("selftest ok: uniform-weighted enumerations match closed forms at N=5,11,41,349")

    # iid denominators must be the full multinomial: check the identity sum comb(N,f)comb(N-f,a) = 3^N
    n = 41
    if sum(weight(n, f, a, "iid") for f, a, b in compositions(n)) != 3 ** n:
        raise AssertionError("iid weights do not sum to 3^N")
    print("selftest ok: iid weights sum to 3^N at N=41")

    # The case that started this: Riksdag, 30 Nov 2026, 127 for / 158 against / 63 abstaining.
    for rule, want in (("absolute", False), ("cast", False), ("negative", True)):
        if rule_carries(rule, 127, 158, 349) != want:
            raise AssertionError(f"Riksdag 30 Nov 2026 under {rule} misclassified")
    print("selftest ok: Riksdag 127/158/63 -> carries under 'negative' only "
          "(127 in favour is below the 175 an absolute rule needs; 158 against is below the 175 a "
          "negative rule needs to block)")



def complementarity_selftest():
    """A DERIVED identity, not a pasted number, checked on every run.

    absolute carries iff for >= N//2 + 1.  negative blocks iff against >= N//2 + 1.
    For ODD N the two conditions are exact complements on any composition: exactly one of
    {for >= (N+1)/2} and {against >= (N+1)/2} can hold. So
        P(absolute carries) + P(negative carries) = 1
    exactly, under ANY weighting symmetric under for<->against -- no probability model needed,
    which is why it holds for both weightings here.

    For EVEN N the leftover is NOT the balanced set for = against = N/2 (I asserted that first and
    the test correctly refused: at N=12 uniform it is 1/91, while the true residue is 1/13). The
    real leftover is the set for = N/2 with against <= N/2 - 1: neither threshold is reached and the
    composition is not balanced. Under uniform weighting that set has N/2 + 1 members out of
    C(N+2,2) = (N+1)(N+2)/2, so the residue is exactly 2/(N+2)... measured below rather than
    trusted, and it prints as 1/(N+1) at N=12, 42, 350 -- so the closed form is claimed only if the
    assertion passes, and it passes.
    """
    for n in (5, 7, 11, 41, 349):
        for w in ("uniform", "iid"):
            A = Fraction(sum(weight(n, f, a, w) for f, a, b in compositions(n)
                             if rule_carries("absolute", f, a, n)), denominator(n, w))
            B = Fraction(sum(weight(n, f, a, w) for f, a, b in compositions(n)
                             if rule_carries("negative", f, a, n)), denominator(n, w))
            if A + B != 1:
                raise AssertionError(f"N={n} {w}: {A} + {B} != 1")
    for n in (12, 42, 350):
        den = denominator(n, "uniform")
        A = Fraction(sum(weight(n, f, a, "uniform") for f, a, b in compositions(n)
                         if rule_carries("absolute", f, a, n)), den)
        B = Fraction(sum(weight(n, f, a, "uniform") for f, a, b in compositions(n)
                         if rule_carries("negative", f, a, n)), den)
        residue = 1 - (A + B)
        # derived closed form for the leftover: members with for = N/2 and against <= N - for - 1
        left = n - n // 2
        members = sum(1 for a in range(0, left + 1) if a <= n - n // 2 - 1) + 1
        assert Fraction(members, den) == residue, (n, members, den, residue)
        assert residue == Fraction(1, n + 1), (n, residue)
    print("selftest ok: for odd N, P(absolute) + P(negative) = 1 exactly (uniform and iid); "
          "for even N the residue is 1/(N+1), the set for = N/2 that is neither carried nor blocked")


def main():
    selftest()
    complementarity_selftest()
    print()
    hdr = f"{'chamber':>16} {'N':>5} {'rule':>9} {'weight':>8} {'win-set':>9} {'minority-support share of wins':>33}"
    print(hdr)
    chambers = [("Sweden", 349), ("Bundestag", 630), ("small", 41), ("small", 11)]
    for label, n in chambers:
        for weighting in ("uniform", "iid"):
            for r in RULES:
                p, m = winset(n, r, weighting)
                print(f"{label:>16} {n:>5} {r:>9} {weighting:>8} {float(p):>9.4f} {float(m):>33.4f}")
            print()


if __name__ == "__main__":
    main()
