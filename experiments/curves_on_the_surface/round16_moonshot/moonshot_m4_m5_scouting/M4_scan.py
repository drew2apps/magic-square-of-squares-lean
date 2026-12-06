"""Written by an AI model, not read by a person.

M4_scan.py -- lane M4, first computation, part 1 (the scan; slow).

For every ratio m:n (coprime, m > n > 0, m <= MMAX) with m^2 + n^2 a square ("square type") or twice a square
("twice-square type"), run the repository's four-class first descent (scripts/census/cover_descent/tuple_descent.py:
classes d0, d8, dL, dU; bad primes and good primes up to 150; then up to 600 when more than the degenerate tuples
are left) and record the descent set.  One JSON line per ratio is appended to M4_scan.jsonl (a checkpoint: ratios
already present are skipped), so the job can be stopped and resumed.  M4_analyse.py reads that file.

Run from the repository root:
    python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M4_scan.py [MMAX] [part] [parts]
MMAX default 3000; "part parts" splits the list (ratio index modulo parts) for two processes.
Uses sympy only (through tuple_descent).  The delivered M4_scan.jsonl was made with MMAX = 6400 in two parts
(about 12 minutes of wall time each on the shared machine); with the file present a rerun does nothing and takes
a few seconds; delete the file to recompute.  Not done: m > MMAX; good primes
above 600 (for the exceptions see M4_witness.py).  The local test of tuple_descent can leave too many tuples,
never too few (its docstring); the descent set recorded here is therefore an upper bound of the exact one.
"""
import sys, pathlib, json, time
from math import gcd, isqrt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from tuple_descent import magic, descend

def ratios(MMAX):
    out = []
    for m in range(2, MMAX + 1):
        for n in range(1, m):
            if gcd(m, n) != 1: continue
            S = m*m + n*n
            if isqrt(S)**2 == S: out.append((m, n, 'sq'))
            elif isqrt(2*S)**2 == 2*S: out.append((m, n, 'tw'))
    return out

def main():
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    parts = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    ck = HERE / 'M4_scan.jsonl'
    done = set()
    if ck.exists():
        for l in ck.read_text().splitlines():
            if l.strip():
                d = json.loads(l); done.add((d['m'], d['n']))
    R = ratios(MMAX)
    todo = [x for i, x in enumerate(R) if i % parts == part and (x[0], x[1]) not in done]
    print('Written by an AI model, not read by a person.')
    print('ratios of the two types with m <= %d: %d; this part: %d to do' % (MMAX, len(R), len(todo)))
    for (m, n, ty) in todo:
        forms, sup, known = magic(m, n)
        S, used, sizes = descend(forms, sup, known, 150)
        pm = 150
        if S != known:
            S, used, sizes = descend(forms, sup, known, 600); pm = 600
        rec = dict(m=m, n=n, type=ty, known=[list(t) for t in known], S=[list(t) for t in S], pmax=pm,
                   sizes=sizes)
        with open(ck, 'a') as f: f.write(json.dumps(rec) + '\n')
    print('# matches')

if __name__ == '__main__':
    main()
