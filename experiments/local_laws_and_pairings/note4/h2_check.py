"""Written by an AI model, not read by a person.

Formula (2) of PAIRING_FORMULA_4.md against the general Cassels engine, with and without hypothesis H2; also the
set S' and the pairing Theta of section 4 of that note.  Replaces note2/h2_check.py, which imported modules from
folders outside the repository and could not run.

Run from the repository root:   python3 -I experiments/local_laws_and_pairings/note4/h2_check.py
(about 10 s).  Output: h2_check.txt next to this file.  Last line: `# matches` or `# DIFFERS`.

What is compared, on five curves E: y^2 = x(x - A^2)(x - C^2):
  * for every a = (1, delta, delta) in Sel^2 and every b in Sel^2: formula (2) (note2/closed_formula.py, no local
    point, no conic) against the general engine (explore3/cassels.py: conics by qfsolve, local points by search);
  * S' computed from factorisations (note2/isogeny_part.py) against {b in Sel^2 : b_r = 1};
  * Theta (formula (3)) against the engine on S' x S'.
Sel^2 is computed by explore3/sel.py (local images by search).  Every printed number is a count over all of Sel^2
or over all of S', so it does not depend on the basis PARI or the search returns.  The engine is seeded (seed 5 for
the pairing, 7 for the local images).  An engine value None (no decision) is counted separately and never as a sign.

The modules are loaded from their files inside the repository by explicit path; afterwards any entry of sys.path
that is not inside the repository or the Python installation is removed (the committed modules insert the session's
old folders, which are not used here)."""
import sys, collections, itertools, random, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
RP = HERE.parent                                  # experiments/local_laws_and_pairings (0.9.0; was experiments/research-pairing)
_KEEP = list(sys.path)

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    sys.path[:] = _KEEP                           # drop whatever the module inserted
    return mod

CS = _load('cassels', RP / 'explore3' / 'cassels.py')
SL = _load('sel', RP / 'explore3' / 'sel.py')
CF = _load('closed_formula', RP / 'note2' / 'closed_formula.py')
IP = _load('isogeny_part', RP / 'note2' / 'isogeny_part.py')

def sel2_basis(e, seed=7):
    """basis of Sel^2 as pairs (c at e1, c at e2), by the local images (same steps as explore4/pipeline.Curve)"""
    rng = random.Random(seed)
    S = sorted({2} | set().union(*[CS.primes_of(abs(e[i] - e[j])) for i in range(3) for j in range(i)]))
    LI = {p: SL.local_image(e, p, rng) for p in S}
    g2 = [-1] + S
    gp = [(g, 1) for g in g2] + [(1, g) for g in g2]
    def t(x):
        return [(LI[p], SL.cls2(x[0], x[1], p)) for p in S] + [([], 1 if x[0] < 0 else 0)]
    basis = []
    for k in SL.nullspace(gp, t):
        c1 = c2 = 1
        for i, x in enumerate(gp):
            if k >> i & 1:
                c1 *= x[0]; c2 *= x[1]
        basis.append((CS.sqf(c1), CS.sqf(c2)))
    return basis

def run(m, n, cv):
    A, C = CF.triple(m, n, cv)
    e = (0, A * A, C * C)
    basis = sel2_basis(e)
    h2 = (A % 2 == 0) or ((C - A) % 32 == 0) or ((C + A) % 32 == 0)
    els = [(1, 1)]
    for b in basis:
        els += [(CS.sqf(x[0] * b[0]), CS.sqf(x[1] * b[1])) for x in els]
    assert len(set(els)) == 2 ** len(basis)
    res = collections.Counter(); th = collections.Counter()
    SP = IP.Sprime(A, C)
    sp_ok = ({x[1] for x in els if x[0] == 1} == SP)
    for a in els:
        if a[0] != 1:
            continue
        dl = a[1]
        for b in els:
            ref = CS.cassels(e, CS.triple(a), CS.triple(b), seed=5)[0]
            if ref is None:
                res['engine undecided'] += 1
                continue
            b3 = CS.triple(b)
            val = CF.closed(A, C, dl, b3[0], b3[1])
            res['formula undefined' if val is None else 'agree' if val == ref else 'disagree'] += 1
            if b[0] == 1:
                th['agree' if IP.Theta(A, C, dl, b[1]) == ref else 'disagree'] += 1
    return dict(A=A, C=C, h2=h2, dim=len(basis), agree=res['agree'], disagree=res['disagree'],
                undefined=res['formula undefined'], undecided=res['engine undecided'], sp=sp_ok,
                th_agree=th['agree'], th_disagree=th['disagree'])

# (m, n, curve) -> expected (H2, dim Sel^2, agree, disagree, Theta agree, Theta disagree); the first five numbers of
# each line are those of note2/h2_check.txt and of reviews/checks/z13/h2_rerun_z13.txt (rank_second's values)
EXPECT = {
    (725, 497, 'LU'): (False, 4, 32, 32, 16, 0),
    (725, 497, '08'): (True, 4, 64, 0, 16, 0),
    (535, 23, '08'): (True, 4, 64, 0, 16, 0),
    (465, 416, 'LU'): (True, 6, 256, 0, 16, 0),
    (465, 416, '08'): (True, 5, 512, 0, 256, 0),
}
ok = True
for key, exp in EXPECT.items():
    r = run(*key)
    got = (r['h2'], r['dim'], r['agree'], r['disagree'], r['th_agree'], r['th_disagree'])
    good = (got == exp and r['undefined'] == 0 and r['undecided'] == 0 and r['sp'])
    ok = ok and good
    print(key[:2], key[2], '(A,C)=', (r['A'], r['C']), 'H2' if r['h2'] else 'H2 fails', 'dim Sel2', r['dim'],
          'formula (2): agree', r['agree'], 'disagree', r['disagree'], 'undefined', r['undefined'],
          'engine undecided', r['undecided'], "| S' = {b_r = 1}:", r['sp'],
          '| Theta: agree', r['th_agree'], 'disagree', r['th_disagree'], '| as expected:', good)
print('# matches' if ok else '# DIFFERS')
