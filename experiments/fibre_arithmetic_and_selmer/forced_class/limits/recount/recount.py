# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/recount/recount.py`); copied into the repository by
# INT31 for release 0.9.1; its argument <r27dir> is now the programs folder ../../programs (it was <r27>, whose item2/ held
# the programs). Not checked by a person.
"""r30 (AI-written, unreviewed): recount by partner classes {both-odd m:n, opposite-parity r:s}, r = (m+n)/2, s = (m-n)/2
(fullSquares_partner, tier A). For each class, on both members:
  - c = (1, sqf(2b)) in Sel^2(E') (repository full_selmer2) and <c, s> for every basis element s (r27 cassels_own);
  - rank-0 tests: PARI ellrank upper bound 0 on E08, ELU, E' (Ep), E'' (Epp) of that member (r26 timebox definitions);
  - ellrank (r, R) on E' and whether c lies in the span of torsion and the points found;
  - the predictions of Theorem B (F, s = 4 mod 8), Theorem B' (group E) and the OP analogue (round 29 sec. 3).
A class is closed if either member closes (c not in Sel, a pairing -1, or rank 0 on one of the four curves).
Usage: python3 -I recount.py <repo> <r27dir> density_out.txt LO HI COUNT SEED NPROC out.jsonl
(density_out from r29 density.py, both-parity version; samples both-odd survivors with LO <= m < HI)"""
import sys, os, random, math, json
from fractions import Fraction as Fr
from multiprocessing import Pool
repo, r27 = sys.argv[1], sys.argv[2]
DEFS = ['ff0(m,n,t)=m^2+n^2*t^2', 'ff8(m,n,t)=n^2+m^2*t^2', 'ff4(m,n,t)=2*(m^2+n^2)*(t^2+1)',
 'ffL(m,n,t)=(m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2', 'ffU(m,n,t)=(m-n)^2*(t-1)^2+(m+n)^2*(t+1)^2',
 'ev(f)={my(d=poldegree(f,t),g=0);for(k=0,d,my(c=polcoef(f,k,t));if(k%2,if(c,error("odd")),g+=c*X^(k/2)));g}',
 'qell(q)=ellinit(ellfromeqn(y^2-q))',
 'Ep(m,n)=qell(ev(ff0(m,n,t)*ff8(m,n,t)*ff4(m,n,t)))', 'Epp(m,n)=qell(ev(ffL(m,n,t)*ffU(m,n,t)*ff4(m,n,t)))',
 'ELU(m,n)=qell(subst(ffL(m,n,t)*ffU(m,n,t),t,X))', 'E08(m,n)=qell(subst(ff0(m,n,t)*ff8(m,n,t),t,X))']
def init():
    global RS, own_pairing, pari, sqf
    sys.path.insert(0, repo + '/scripts/census/g1_full'); sys.path.insert(0, r27)
    import compare as CMP
    RS = CMP.RS
    from cassels_own import pairing as own_pairing, sqf as _s
    sqf = _s
    import cypari2; pari = cypari2.Pari()
    try: pari.allocatemem(10**9)
    except Exception: pass
    for s in DEFS: pari(s)
def factor(N):
    f = {}; p = 2
    while p * p <= N:
        while N % p == 0: f[p] = f.get(p, 0) + 1; N //= p
        p += 1 if p == 2 else 2
    if N > 1: f[N] = f.get(N, 0) + 1
    return f
def predict(m, n):
    """Theorem B / B' (both odd) or OP analogue (opposite parity): predicted <c, s0> if the class is in Sel, else None."""
    if (m - n) % 2 == 0:
        N = (m*m + n*n)//2; r, s = (m+n)//2, (m-n)//2
        if r % 2 == 0: r, s = s, r
        r, s = abs(r), abs(s)
        fa = factor(N)
        five = {p: k for p, k in fa.items() if p % 8 == 5}
        if any(k % 2 for k in five.values()): return ('none', None)
        if math.isqrt(N)**2 == N: return ('square', None)
        if not five: return ('B', (-1)**(s//4 % 2) if s % 4 == 0 else None)
        d = 1
        for p, k in fa.items():
            if k % 2: d *= p
        if all(pow(d % p, (p-1)//2, p) == 1 for p in five):
            return ('Bprime', (-1)**((s//4 + sum(k//2 for k in five.values())) % 2) if s % 4 == 0 else None)
        return ('none', None)
    N = m*m + n*n; fa = factor(N); d = 1
    for p, k in fa.items():
        if k % 2: d *= p
    if d == 1: return ('square', None)
    five = {p: k for p, k in fa.items() if p % 8 == 5}
    if all(pow(2*d % p, (p-1)//2, p) == 1 for p in five):
        return ('OPan', (-1)**(sum(k//2 for k in five.values()) % 2))
    return ('none', None)
def core(v): return int(pari.core(int(v)))
def cls(x, es):
    e1, e2, e3 = es
    if x == e1: return (core((e1-e2)*(e1-e3)), core(e1-e2))
    if x == e2: return (core(x-e1), core((e2-e1)*(e2-e3)))
    q1 = x - e1; q2 = x - e2
    return (core(q1.numerator*q1.denominator), core(q2.numerator*q2.denominator))
def span(gens):
    sp = {(1, 1)}
    for g in gens: sp |= {(core(u[0]*g[0]), core(u[1]*g[1])) for u in sp}
    return sp
def side(m, n):
    out = {'m': m, 'n': n}
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]; c = (1, core(2*b))
    out['pred'] = predict(m, n)
    try:
        sel = RS.full_selmer2(es, random.Random(1))[2]
        out['seldim'] = len(sel)
        out['c_in_sel'] = c in span(sel)
        out['pair'] = [own_pairing(m, n, s, seed=1) for s in sel] if out['c_in_sel'] else []
    except Exception as e: out['sel_err'] = repr(e)[:60]
    out['rank0'] = []
    for f in ('E08', 'ELU', 'Ep', 'Epp'):
        try:
            R = pari.ellrank(pari('%s(%d,%d)' % (f, m, n)))
            if int(R[1]) == 0: out['rank0'].append(f)
        except Exception: out.setdefault('rank_err', []).append(f)
    try:
        s1 = sum(es); s2 = es[0]*es[1] + es[0]*es[2] + es[1]*es[2]; s3 = es[0]*es[1]*es[2]
        E = pari.ellinit([0, -s1, 0, s2, -s3]); R = pari.ellrank(E)
        gens = [cls(Fr(str(P[0])), es) for P in R[3]]
        out['rR'] = (int(R[0]), int(R[1])); out['c_real'] = c in span([cls(Fr(es[0]), es), cls(Fr(es[1]), es)] + gens)
    except Exception as e: out['ell_err'] = repr(e)[:60]
    cl = []
    if out.get('c_in_sel') is False: cl.append('c_not_in_Sel')
    if -1 in out.get('pair', []): cl.append('pairing')
    if out['rank0']: cl.append('rank0:' + ','.join(out['rank0']))
    out['closes'] = cl
    if not cl:
        rR = out.get('rR')
        out['status'] = ('ceiling' if rR and rR[0] == rR[1] and out.get('c_in_sel') else 'undecided')
    else: out['status'] = 'closed'
    return out
def work(row):
    m, n = row; r, s = (m+n)//2, (m-n)//2
    if r < s: r, s = s, r
    A = side(m, n); B = side(r, s)
    if A['status'] == 'closed' or B['status'] == 'closed': st = 'closed'
    elif A['status'] == 'ceiling' and B['status'] == 'ceiling': st = 'ceiling'
    else: st = 'undecided'
    return {'odd': A, 'op': B, 'class': st}
if __name__ == '__main__':
    LO, HI, COUNT, SEED, NP = map(int, sys.argv[4:9])
    surv_op = set(); rows = []
    for l in open(sys.argv[3]):
        if l.startswith('H'): continue
        x = l.split(); m, n = int(x[0]), int(x[1])
        if x[2] == 'OP':
            if x[3] == 'False': surv_op.add((m, n))
            continue
        if LO <= m < HI and math.isqrt((m*m+n*n)//2)**2 != (m*m+n*n)//2: rows.append((m, n))
    random.Random(SEED).shuffle(rows); rows = rows[:COUNT]
    miss = [r for r in rows if tuple(sorted(((r[0]+r[1])//2, (r[0]-r[1])//2), reverse=True)) not in surv_op]
    with Pool(NP, initializer=init) as P, open(sys.argv[9], 'w') as f:
        print(json.dumps({'header': {'LO': LO, 'HI': HI, 'COUNT': len(rows), 'SEED': SEED, 'partner_not_survivor': miss}}), file=f, flush=True)
        for r in P.imap_unordered(work, rows): print(json.dumps(r), file=f, flush=True)
