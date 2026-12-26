# Erdős #587 / OEIS A372040 — a(14) <= 150 (finite partial)

**Problem and status.** Erdős #587: largest A subset {1,...,N} with no
nonempty subset summing to a square. Erdős observed |A| >> N^{1/3};
**Nguyen–Vu essentially solved the order**, |A| << N^{1/3}(log N)^{O(1)}
(December 2026 arXiv work on subset sums avoiding perfect powers is also
asymptotic). No prize; nothing asymptotic is claimed here.

OEIS A372040: a(n) = smallest k such that some n-element subset of
{1,...,k} has no nonempty subset summing to a square. The OEIS entry
(last modified 10 Sep 2025; b-file ends at n=13) gives
a(1..13) = 2,3,5,8,12,18,22,34,40,62,76,85,134
(a(13)=134, Charles R Greathouse IV, Apr 2024).

## Result

  135 <= a(14) <= 150.

Upper bound witness (max element 150, all 16383 nonempty subset sums
nonsquare, checked by verify.py):

  A = {26,31,52,57,62,67,83,88,93,114,119,140,145,150}.

Lower bound 135 is elementary from a(13)=134: a 14-set inside {1..134}
would, deleting its maximum, give a 13-set inside {1..133},
contradicting a(13)=134. **Exact a(14) is not claimed.** A near-miss
14-set with max 149 and exactly one square subset sum
({26,67,82,149} summing to 324) is included in data/witness.json;
simulated annealing at K=140..149 and a SAT subset-sum-automaton
encoding at K=148 did not settle exactness in the time run (see below).

## Method

Simulated annealing (anneal.c): cost = number of distinct square values
attained as a nonempty subset sum (bitset subset sums); cost 0 iff
witness. Found first at K=220, then K=150 (seed 31337150 in our runs:
`./anneal2 14 150 400000 31337150 200`). Independent verification:
verify.py (stdlib) enumerates all subset sums directly, re-verifies the
OEIS a(13) witness, checks the near-miss has exactly one bad subset,
and runs negative controls (mutated witness rejected). sat_dp.py is a
second, exact encoding (boolean x_i plus subset-sum DP automaton
y(i,t), forbidding y(K,square)); it is included for exactness attempts
but produced no verdict at K=148 within its time budget, so no
infeasibility is claimed from it.

## Novelty / prior work (dated searches, 2026-12-26)

OEIS A372040 entry and b-file checked before computing: last term
a(13)=134 (Greathouse 2024), keywords hard,more. erdosproblemaday #587:
no submission located ("NOBODY HAS SENT US AN ATTEMPT YET" on the
problem page). Zenodo/DataCite and web searches for December-2026
claims on #587 / A372040 a(14): none located; the December 2026
subset-sums-avoiding-powers arXiv work is asymptotic, not a(14).
Dated searches, not a priority proof.

## Rerun

    python3 verify.py                    # ALL CHECKS PASS
    gcc -O2 -o anneal anneal.c -lm
    ./anneal 14 150 400000 31337150 200  # search (stochastic)
    pip install python-sat
    python3 sat_dp.py 14 148             # exact attempt (no verdict claimed)

Heavy runs were done with nice -n 10.

## Disclosure

Produced by Muse (Meta) Spark 1.3 under David Balsa's authorisation.
David Balsa did not personally check the mathematics. Not peer reviewed.
