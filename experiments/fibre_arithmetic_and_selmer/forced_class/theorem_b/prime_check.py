# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/prime/prime_check.py`); copied into the repository by
# INT31 for release 0.9.1; its second argument is now the programs folder (it was <r27>, whose item2/ held the programs). Not checked by a person.
"""r28 (AI-written, unreviewed): check the prime case of item 3's Part B on every prime p = 1 (mod 8) in a range.
For p = x^2 + y^2 (x odd, y even), m = x + y, n = |x - y|, b = 2p.  Prediction: <(1,2b,2b), (p,1,p)> = (2/p)_4,
the rational quartic symbol 2^((p-1)/4) mod p.  Computes Sel^2 membership of s0 with the repository's
full_selmer2 (optional), the pairing with the repository's DFull (two seeds) and with r27 item2/cassels_own.py
(two seeds).
Usage: python3 -I prime_check.py <repo> <r27dir> PMIN PMAX STEP OFFSET out.txt [nosel]
(primes p in [PMIN, PMAX) with index = OFFSET mod STEP among them, for splitting across processes)"""
import sys, os, random, time
repo, r27 = sys.argv[1], sys.argv[2]
sys.path.insert(0, repo + '/scripts/census/g1_full'); sys.path.insert(0, r27)
import compare as CMP
RS = CMP.RS; RI = RS.RI
from cassels_own import factor, sqf, pairing as own_pairing
import cypari2; pari = cypari2.Pari()
def two_squares(p):
    v = pari.qfbsolve(pari.Qfb(1, 0, 1), p); x, y = abs(int(v[0])), abs(int(v[1]))
    if x % 2 == 0: x, y = y, x
    assert x*x + y*y == p and x % 2 == 1
    return x, y
def in_span(sel, s):
    span = {(1, 1)}
    for t in sel: span |= {(sqf(u[0]*t[0]), sqf(u[1]*t[1])) for u in span}
    return (sqf(s[0]), sqf(s[1])) in span
def run(p, do_sel=True):
    x, y = two_squares(p); m, n = x + y, abs(x - y); b = m*m + n*n
    es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    s0 = (p, 1)
    dim = ins = None
    if do_sel:
        bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(1))
        dim = len(sel); ins = in_span(sel, s0)
    cls = (1, RI.sqfree_part(2*b))
    r = []
    for sd in (None, 1):
        try:
            r.append(RS.DFull(es, cls).pairing(s0)[0] if sd is None else RS.DFull(es, cls).pairing(s0, seed=sd)[0])
        except AssertionError as e:
            r.append('F')
    o = [own_pairing(m, n, s0, seed=1), own_pairing(m, n, s0, seed=2)]
    q4 = 1 if pow(2, (p - 1)//4, p) == 1 else -1
    return x, y, m, n, dim, ins, r, o, q4
if __name__ == '__main__':
    PMIN, PMAX, STEP, OFF = map(int, sys.argv[3:7]); out = open(sys.argv[7], 'w')
    do_sel = not (len(sys.argv) > 8 and sys.argv[8] == 'nosel')
    ps = [int(q) for q in pari.primes([PMIN, PMAX - 1]) if int(q) % 8 == 1]
    ok = bad = 0
    for i, p in enumerate(ps):
        if i % STEP != OFF: continue
        t = time.time()
        x, y, m, n, dim, ins, r, o, q4 = run(p, do_sel)
        vals = set(v for v in r + o if v in (1, -1))
        gauss = (-1 if y % 8 == 4 else 1)
        verdict = 'OK' if vals == {q4} and gauss == q4 and ins is not False else 'FAIL'
        ok += verdict == 'OK'; bad += verdict == 'FAIL'
        print(p, 'x', x, 'y', y, 'm', m, 'n', n, 'dimSel', dim, 'inSel', ins, 'repo', r, 'own', o, 'q4', q4,
              verdict, round(time.time() - t, 2), file=out, flush=True)
    print('DONE OK', ok, 'FAIL', bad, file=out, flush=True)
