# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/descent4/undecided.py`); copied into the repository by
# INT31 for release 0.9.1; give it the repository's scripts/census/g1_full/rank_second.py as <patched> (INT31 added one
# statement that turns on its opt-in fallback WIDE_LOCAL_XS). Not checked by a person.
"""r30 (AI-written, unreviewed): extra tools on partner classes left undecided by recount.py.
For each class {m:n odd, r:s OP}:
 (a) PARI ellrank (effort EFF) on every curve in the isogeny classes of Ep, Epp, ELU, E08 of m:n (ellisomat).
     The partner map sends the op member's Ep, Epp, ELU, E08 into the classes of m:n's Epp, Ep, E08, ELU
     (checked numerically by quotients.py), so this covers both members. Rank 0 on a class of Ep or Epp: c is in
     Sel^2 of a rank-0 curve and not torsion-image, so D_c(Q) is empty; rank 0 on ELU or E08 closes as in r26.
 (b) the full Cassels-Tate matrix on Sel^2(E') of both members (ctmatrix.py's method): rank bound dim ker - 2.
Usage: python3 -I undecided.py <repo> <patched_rank_second.py> EFF in.jsonl ... > out.txt"""
import sys, os, random, importlib.util, json
repo, patched, EFF = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path.insert(0, os.path.join(repo, 'scripts/census/g1_full'))
spec = importlib.util.spec_from_file_location('rank_second_patched', patched); RS = importlib.util.module_from_spec(spec); spec.loader.exec_module(RS); RS.WIDE_LOCAL_XS = True   # INT31: the repository's file has round 30's fix as an opt-in (0.9.1)
RI = RS.RI
import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9)
here = os.path.dirname(os.path.abspath(sys.argv[0]))
src = open(os.path.join(here, '..', 'recount', 'recount.py')).read()
DEFS = eval(src.split('DEFS = ', 1)[1].split('\ndef init', 1)[0])
for s in DEFS: pari(s)
def rank2(rows):
    rows = [int(''.join('1' if v == -1 else '0' for v in r) or '0', 2) for r in rows]; rk = 0
    for bit in reversed(range(64)):
        piv = next((i for i, r in enumerate(rows) if r >> bit & 1), None)
        if piv is None: continue
        p = rows.pop(piv); rk += 1; rows = [r ^ p if r >> bit & 1 else r for r in rows]
    return rk
def ct(m, n):
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    sel = RS.full_selmer2(es, random.Random(1))[2]
    M = [[RS.DFull(es, (RI.sqfree_part(si[0]), RI.sqfree_part(si[1]))).pairing(sj)[0] for sj in sel] for si in sel]
    return len(sel), rank2(M)
classes = []
for fn in sys.argv[4:]:
    for l in list(open(fn))[1:]:
        c = json.loads(l)
        if c['class'] == 'undecided': classes.append((c['odd']['m'], c['odd']['n'], c['op']['m'], c['op']['n']))
for m, n, r, s in sorted(set(classes)):
    out = {}
    for nm in ('Ep', 'Epp', 'ELU', 'E08'):
        E = pari('%s(%d,%d)' % (nm, m, n)); res = []
        for cur in pari.ellisomat(E)[0]:
            rr = pari.ellrank(pari.ellinit(cur[0]), EFF); res.append((int(rr[0]), int(rr[1])))
        out[nm] = res
    best = {nm: (max(x[0] for x in v), min(x[1] for x in v)) for nm, v in out.items()}
    closes = [nm for nm, (lo, hi) in best.items() if hi == 0]
    try: cto = ct(m, n); ctp = ct(r, s)
    except AssertionError as e: cto = ctp = ('assert', str(e.args))
    print(json.dumps({'odd': [m, n], 'op': [r, s], 'isog_ellrank': out, 'best_bounds': best, 'rank0_in_isog_class': closes,
                      'CT_odd_seldim_rank': cto, 'CT_op_seldim_rank': ctp, 'closed_now': bool(closes)}), flush=True)
