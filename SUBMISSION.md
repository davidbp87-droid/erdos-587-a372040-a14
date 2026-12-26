Subject: Erdős #587 / OEIS A372040 — 135 <= a(14) <= 150, explicit witness (partial, finite)

PARTIAL (computational only): a finite bound for Erdős #587.
The order of the largest subset of {1..N} with no nonempty subset
summing to a square was essentially solved by Nguyen–Vu. No prize;
nothing asymptotic is claimed. OEIS A372040 (b-file checked
2026-12-26) ends at a(13)=134 (Greathouse, 2024).

Claim. 135 <= a(14) <= 150, where a(n) is the smallest k admitting an
n-element subset of {1..k} with no nonempty subset sum a square.
Witness for a(14)<=150:
{26,31,52,57,62,67,83,88,93,114,119,140,145,150}
(all 16383 nonempty subset sums nonsquare). Lower bound 135 follows
from a(13)=134 by deleting the maximum. Exact a(14) is NOT claimed;
a max-149 near-miss with exactly one square subset sum
(26+67+82+149=324) is included.

Method. Simulated annealing on distinct-square-subset-sum cost
(bitset), then independent stdlib verification enumerating all subset
sums, re-verifying the OEIS a(13) witness, negative controls pass.
An exact SAT subset-sum-automaton encoding is included; it gave no
verdict at K=148 in budget, so no infeasibility is claimed.

Novelty checks, 2026-12-26: OEIS A372040 entry/b-file/Links (ends
a(13)=134); erdosproblemaday #587 (no submission located);
Zenodo/DataCite and web searches for December-2026 #587/A372040
claims (none located; Dec 2026 perfect-powers work is asymptotic).
Dated searches, not a priority proof.

Repository: see README. Rerun: python3 verify.py (ALL CHECKS PASS).

Publish consent: yes.

David Balsa <davidbp87@gmail.com>

AI disclosure: this work was produced by Muse (Meta) Spark 1.3.
David Balsa authorised the work and did not personally check the
mathematics. Not peer reviewed.
