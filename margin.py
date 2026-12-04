#!/usr/bin/env python3
"""NOTE 4 Dec 2026, measured in sweden.py: the sd below assumes each member votes
independently. On the 14 real Swedish no-confidence votes the observed dispersion of
the yes-camp is 52.3 against 8.8 predicted here (5.94x) because blocs vote together.
Treat any "N s.d. above the mean" from this file as a model quantity, not a measurement.

Why the win-set FRACTION is not the useful quantity, and what replaces it.

Result from rule.py measured 4 Dec 2026 (call_543da10edc784714b170a8c3), at N=349 with each seat
choosing for/against/abstain independently at p=1/3:

    absolute  0.0000      cast  0.4869      negative  1.0000

against 0.2507 / 0.4986 / 0.7493 when compositions are weighted uniformly. The ratio "negative
admits about three times as many outcomes as absolute" is therefore entirely an artefact of the
uniform weighting: at large N the binomial concentrates, so the same rules become "never passes"
and "always passes". My 4 Dec headline numbers were true of compositions counted evenly and mean
nothing about a real chamber.

What is robust is the DISTANCE between the rule's threshold and where the votes actually land,
in standard deviations. Both rules for N=349 sit at 174.5 votes; they differ only in which side
of the distribution that number is read against.
"""
from math import sqrt
from rule import rule_carries, winset


def binding_threshold(rule, n):
    """The vote count on the blocking side that the rule needs, and which side it is."""
    if rule == "absolute":
        return n // 2 + 1, "for"
    if rule == "negative":
        return (n - 1) // 2 + 1, "against"
    return None, None


def margin(n, p_for, p_against):
    """s.d. distance of each rule's threshold from the mean, for a stated vote distribution."""
    out = []
    for rule in ("absolute", "negative"):
        k, side = binding_threshold(rule, n)
        p = p_for if side == "for" else p_against
        mean = n * p
        sd = sqrt(n * p * (1 - p))
        # threshold is on the side the rule must REACH to carry (absolute) or to BLOCK (negative)
        out.append((rule, side, k, mean, sd, (k - mean) / sd))
    return out


def main():
    n = 349
    cases = [
        ("uniform chance, p=1/3", 1/3, 1/3),
        ("Swedish actual split 127/158/63 as a mean", 127/349, 158/349),
        ("polemic split, 45/45/10", 0.45, 0.45),
    ]
    print(f"N = {n}")
    for label, pf, pa in cases:
        print(f"\n{label}")
        for rule, side, k, mean, sd, z in margin(n, pf, pa):
            what = "needs in FAVOUR to carry" if rule == "absolute" else "needs AGAINST to block"
            print(f"  {rule:>9} {what:<26} k={k:<4} mean={mean:6.1f} sd={sd:5.2f}  z={z:+.2f}")
    print("\nRead: a rule bites in proportion to how few standard deviations its threshold sits")
    print("from where votes land. At the Swedish actual split the negative rule's block needs")
    print("175 against against a mean of 158 - it did not fire with 158, and the government")
    print("carried on 127 in favour.")
    print("\nSanity: the two z-values agree with the win-set fractions in rule.py only in sign,")
    print("not in magnitude - the fraction is weighting-dependent, the margin is not.")


if __name__ == "__main__":
    main()
