#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

L(E,1) > 0 without PARI for the closing curves of the 60 census closures by "rank 0, PARI ellrank alone"; with
modularity and Kolyvagin (or Kato), rank E(Q) = 0.  A second program for the rank-0 step that shares nothing with
PARI's ellrank (which proves these by the Cassels-Tate pairing; descent2.py shows that no curve of any of these classes
has a 2-descent certificate).

The certificate is the repository's own machinery, imported and not changed: scripts/census/second_descent/lball_exact.py
and lball_exact53.py (N by Tate's algorithm; a_p by point counting below 1000 and by the exact order certificate above;
a_n; w = +1 from F = sum a_n exp(-2 pi n / sqrt N) != 0; L(E,1) by integer interval arithmetic with directed rounding
and the tail bound |a_n| <= 2n; the guard: the enclosures at the cut-offs y = 1 and y = 6/5 meet and the Fricke
residual contains 0), in the memory-saving form of scripts/census/g1_full/census_lvalue_big.py (arrays, a_p resumable).
The curves are those of closing_curves_192.tsv; for each pair the closing curve of smallest conductor; one curve per
isogeny class is certified (the first pair of the class in the order of N, then m), and every other pair of the class
by an exact chain of rational 2-isogenies from it (Velu; census_lvalue_exact.isogeny_chain), since isogenous curves have
the same L-function.

usage: rank0_lvalue.py --plan                 the classes, N (Tate), terms
       rank0_lvalue.py --run [--maxN X]       certify, appending to rank0_lvalue.jsonl (hours: N up to 1.7e14)
       rank0_lvalue.py --check [--write]      no series: the records against the .tsv (model, N by Tate), the
                                              isogeny chains, the flags; writes rank0_lvalue.txt
"""
import json
import math
import os
import sys
import time
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'census', 'g1_full'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'census', 'second_descent'))
import lball_exact as LX            # noqa: E402
import lball_exact53 as L53         # noqa: E402
import census_lvalue_exact as CLE   # noqa: E402

JSONL = os.path.join(HERE, 'rank0_lvalue.jsonl')
TXT = os.path.join(HERE, 'rank0_lvalue.txt')
SCRATCH = os.environ.get('RANK0_LVALUE_SCRATCH') or __import__('tempfile').mkdtemp(prefix='rank0_lvalue_')   # 0.9.0: a new temporary folder (was /tmp)


def closing():
    rows = {}
    for l in open(os.path.join(ROOT, 'scripts', 'census', 'g1_full', 'closing_curves_192.tsv')):
        f = l.rstrip('\n').split('\t')
        if len(f) > 3 and f[3] == 'rank 0 (ellrank)':
            a = tuple(int(x) for x in f[6].strip('[]').split(','))
            rows.setdefault((int(f[1]), int(f[2])), []).append((f[5], a))
    return rows


def plan():
    """{N: [(pair, curve, model), ...]}: per pair the closing curve of smallest N"""
    classes = {}
    for p, cs in sorted(closing().items()):
        best = min(((LX.local_data(a)['N'], name, a) for name, a in cs), key=lambda t: t[0])
        classes.setdefault(best[0], []).append((p, best[1], best[2]))
    return {N: sorted(v, key=lambda t: t[0]) for N, v in classes.items()}


def certify(N, pair, name, a):
    LD = LX.local_data(a); assert LD['N'] == N
    M = LX.max_terms(N); t0 = time.time()
    binf = os.path.join(SCRATCH, 'rank0_lvalue_%d_%d.bin' % pair)
    ps = L53.primes_upto(M)
    done = os.path.getsize(binf) // 4 if os.path.exists(binf) else 0
    st = L53.new_stats(); fh = open(binf, 'ab'); buf = array('i')
    for i in range(done, len(ps)):
        buf.append(L53.ap_one(a, LD, ps[i], st))
        if len(buf) == 50000 or i == len(ps) - 1:
            fh.write(buf.tobytes()); fh.flush(); buf = array('i')
    fh.close(); tap = time.time() - t0
    v = array('i'); v.frombytes(open(binf, 'rb').read()); assert len(v) == len(ps)
    ap_of = array('q', bytes(8 * (M + 1)))
    for p, x in zip(ps, v):
        assert x * x <= 4 * p; ap_of[p] = x
    for p, T in LD['rows'].items():
        if T['red'] != 'good' and p <= M:
            assert ap_of[p] == T['ap']
    del ps, v
    an = L53.an_array(ap_of, LD, M); tan = time.time() - t0 - tap
    PI = LX.pi_interval(); t1 = time.time()
    ev = LX.evaluate(an, N, 1, PI, M); tser = time.time() - t1
    F = ev['F']; wF = 1 if F[0] > 0 or F[1] < 0 else None
    L1 = ev['L_y1']; L2 = ev['L_y2']
    os.remove(binf)
    return dict(pair=list(pair), curve=name, model=list(a), N=N, fN=CLE.fN(LD), w_local=LD['w_local'], w_fricke=wF,
                F=[LX.lower_str(F[0], 3), LX.upper_str(F[1], 3)], terms=list(ev['M']), Mmax=M,
                L_y1=[L53.dec(L1[0]), L53.dec(L1[1], up=True)], L_y2=[L53.dec(L2[0]), L53.dec(L2[1], up=True)],
                guard=ev['guard'], positive=(L1[0] > 0 and wF == 1), ap_stats=st,
                time=dict(ap=round(tap, 1), an=round(tan, 1), series=round(tser, 1), resumed_at=done))


def run(maxN):
    have = set()
    if os.path.exists(JSONL):
        for l in open(JSONL):
            have.add(json.loads(l)['N'])
    for N, v in sorted(plan().items()):
        if N > maxN or N in have:
            continue
        p, c, a = v[0]
        r = certify(N, p, c, a)
        print(CLE.line(r), r['time'], flush=True)
        open(JSONL, 'a').write(json.dumps(r) + '\n')


def check(write):
    recs = {}
    for l in open(JSONL):
        r = json.loads(l); recs[r['N']] = r
    P = plan(); out = []; done = notdone = 0
    out.append('# Written by an AI model (h18, run 18), not read by a person. rank0_lvalue.py --check: the records of')
    out.append('# rank0_lvalue.jsonl (L(E,1) > 0 certified without PARI) against the closing curves of closing_curves_192.tsv.')
    for N, v in sorted(P.items()):
        r = recs.get(N)
        for i, (p, c, a) in enumerate(v):
            if r is None:
                out.append('%d,%d %s N = %d: not certified (not reached in this run)' % (p[0], p[1], c, N)); notdone += 1
                continue
            assert r['N'] == N and LX.local_data(tuple(r['model']))['N'] == N, 'N'
            assert r['positive'] and r['guard'] and r['w_fricke'] == 1, 'record not certified'
            if tuple(r['pair']) == p:
                assert r['curve'] == c and tuple(r['model']) == a, 'model'
                out.append('%d,%d %s N = %d: L(E,1) in [%s, %s], %d terms, w = +1, guard passes: certified positive' % (
                    p[0], p[1], c, N, r['L_y1'][0], r['L_y1'][1], r['terms'][0]))
            else:
                src = (r['model'][1], r['model'][3]); dst = (a[1], a[3])
                assert r['model'][0] == r['model'][2] == r['model'][4] == 0 and a[0] == a[2] == a[4] == 0
                ch = CLE.isogeny_chain(src, dst)
                assert ch is not None, ('no isogeny chain', p)
                out.append('%d,%d %s N = %d: an exact chain of %d rational 2-isogenies (Velu) from the curve of (%d,%d) '
                           'certified above: certified by isogeny' % (p[0], p[1], c, N, len(ch) - 1, r['pair'][0], r['pair'][1]))
            done += 1
    out.append('certified: %d of %d pairs (%d classes of %d); not reached: %d' % (
        done, done + notdone, len([N for N in P if N in recs]), len(P), notdone))
    text = '\n'.join(out) + '\n'
    if write:
        open(TXT, 'w').write(text)
    elif open(TXT).read() != text:
        sys.exit('rank0_lvalue: the check differs from rank0_lvalue.txt')
    print('rank0_lvalue: OK (' + out[-1] + ')')


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--plan' in a:
        for N, v in sorted(plan().items()):
            print(N, LX.max_terms(N), [(p, c) for p, c, _ in v])
    elif '--run' in a:
        run(int(float(a[a.index('--maxN') + 1])) if '--maxN' in a else 10 ** 15)
    elif '--check' in a:
        check('--write' in a)
    else:
        print(__doc__)
