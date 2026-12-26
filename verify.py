#!/usr/bin/env python3
"""Verify Erdős #587 / OEIS A372040 witnesses. Stdlib only.
a(n) = smallest k with an n-element subset of {1..k} having no nonempty
subset summing to a square."""
import itertools, json, math
from pathlib import Path

def bad_subsets(A):
    return [(S, sum(S)) for r in range(1, len(A)+1)
            for S in itertools.combinations(A, r)
            if math.isqrt(sum(S))**2 == sum(S)]

def main():
    data = json.loads((Path(__file__).parent / 'data' / 'witness.json').read_text())
    A = data['a14_witness']
    assert len(A) == 14 and max(A) == 150 and len(set(A)) == 14
    assert bad_subsets(A) == [], bad_subsets(A)
    print(f"a(14) <= 150 witness {A}: all {2**14-1} nonempty subset sums nonsquare OK")
    B = data['a13_witness_oeis']
    assert len(B) == 13 and max(B) == 134 and bad_subsets(B) == []
    print('OEIS a(13)=134 witness re-verified OK')
    # near miss: exactly one bad subset
    C = data['near_miss_K149_cost1']
    bad = bad_subsets(C)
    assert bad == [(tuple(data['near_miss_bad_subset']), 324)], bad
    print('near-miss K=149 set has exactly one square subset sum (324) OK')
    # negative controls
    assert bad_subsets([1, 2, 3]) != []          # 1 is square
    assert bad_subsets(A[:-1] + [149]) != []     # mutated witness rejected
    assert bad_subsets(list(range(2, 16))) != []
    print('negative controls OK')
    print('ALL CHECKS PASS')

if __name__ == '__main__':
    main()
