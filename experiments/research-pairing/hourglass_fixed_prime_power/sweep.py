# Written by an AI model, not read by a person.
"""Sweep: for every prime power p^k <= B (p = 1 mod 4, k >= 1) decide by hgfix.solve_fixed whether a seven-square
configuration with centre root p^k q^l exists for ANY prime q = 1 mod 4, q != p, and ANY l >= 1.
Usage (from the repository root):
  python3 -I experiments/research-pairing/hourglass_fixed_prime_power/sweep.py B [lo]
prints one summary line per decade and a final line; optional lo restricts to lo < p^k <= B (for splitting)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgfix import *
B = int(sys.argv[1]); lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
tot = dict(pk=0, with_cand=0, cands=0, fourth=0, tests=0, zeroC=0, sols=0)
allsols = []
maxk = 0
CH = 2000000
start = 5
while start <= B:
    pr = pari.primes([start, min(B, start + CH - 1)])
    for p in pr:
        p = int(p)
        if p % 4 != 1: continue
        k = 1
        while p**k <= B:
            if p**k > lo:
                sols, st = solve_fixed(p, k)
                tot['pk'] += 1; tot['with_cand'] += (st['cands'] > 0); tot['cands'] += st['cands']
                tot['fourth'] += st['fourth']; tot['tests'] += st['tests']; tot['zeroC'] += st['zeroC']
                tot['sols'] += len(sols); allsols += sols; maxk = max(maxk, k)
            k += 1
    start += CH
print("Written by an AI model, not read by a person.")
print("B =", B, "lo =", lo)
print("prime powers p^k treated:", tot['pk'], " largest k:", maxk)
print("p^k with at least one candidate prime q:", tot['with_cand'], " candidate (p^k, q) pairs:", tot['cands'])
print("fourth-power norms met in the q-free step:", tot['fourth'])
print("exact relation evaluations:", tot['tests'], " zero C (must be 0):", tot['zeroC'])
print("configurations found:", tot['sols'])
for s in allsols: print("SOLUTION", s)
print("# matches" if tot['sols'] == 0 and tot['zeroC'] == 0 else "# DIFFERS")
