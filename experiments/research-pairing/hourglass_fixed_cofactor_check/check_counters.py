# Written by an AI model, not read by a person.
"""Review script: the counters of the sweep 0 < M <= 10^6 that do not depend on the Gaussian arithmetic, recomputed
from a plain smallest-prime-factor sieve: number of eligible M (all prime factors 1 mod 4, M >= 5), sum and maximum
of tau(M) = prod(2 k_i + 1), triples = 4 * sum C(tau, 3), pairs = 2 * sum C(tau, 2).  They are compared with the
COUNTERS line of sweep_rerun_0_1000000.txt (this folder; produced on 28 Nov 2026 by the current hgm_sweep.c) and
with the line of ../hourglass_fixed_cofactor/sweep_0_1000000.txt (which lacks the fields vsum and pure, i.e. was
written by an earlier build of the program); the two files must agree on every field they share and contain no
event line.
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_counters.py"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
N = 10**6
spf = list(range(N + 1))
for i in range(2, int(N**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, N + 1, i):
            if spf[j] == j: spf[j] = i
cM = stau = mtau = trip = pairs = 0
for M in range(5, N + 1):
    m = M; tau = 1; good = True
    while m > 1:
        r = spf[m]
        if r % 4 != 1: good = False; break
        k = 0
        while m % r == 0: m //= r; k += 1
        tau *= 2*k + 1
    if not good: continue
    cM += 1; stau += tau; mtau = max(mtau, tau)
    trip += 4 * (tau*(tau-1)*(tau-2)//6); pairs += 2 * (tau*(tau-1)//2)
mine = dict(M=cM, tau=stau, maxtau=mtau, triples=trip, pairs=pairs)
def counters(path):
    lines = [l for l in open(path) if l.strip()]
    ev = [l for l in lines if not l.startswith('COUNTERS')]
    d = dict(x.split('=') for x in lines[-1].split()[1:])
    return {k: int(v) for k, v in d.items()}, len(ev), len(lines)
new, evn, nl1 = counters(HERE / 'sweep_rerun_0_1000000.txt')
old, evo, nl2 = counters(HERE.parent / 'hourglass_fixed_cofactor' / 'sweep_0_1000000.txt')
ok = True
for k, v in mine.items():
    print(k, "sieve", v, "rerun", new[k], "stored", old[k]); ok &= (v == new[k] == old[k])
shared = sorted(set(new) & set(old)); same = all(new[k] == old[k] for k in shared)
print("fields shared by the two files:", len(shared), "all equal:", same, "; fields only in the rerun:", sorted(set(new) - set(old)),
      "=", [new[k] for k in sorted(set(new) - set(old))])
print("event lines: rerun", evn, "stored", evo, "; flagged", new['flagged'], "sol0", new['sol0'], "zero", new['zero'])
ok &= same and evn == 0 and evo == 0 and new['flagged'] == 0 and new['sol0'] == 0 and new['zero'] == 0
print("# matches" if ok else "# DIFFERS")
