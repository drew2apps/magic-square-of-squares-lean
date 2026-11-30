"""Written by an AI model (z47), not read by a person.

Stage 2 (exact resultant) of round 13b redone with z47lib on survivor constants of the checkpoint, eliminating the
OTHER variable from the authors' choice (they eliminate rho for types I, II and tau for III), and listing ALL finite
rational points (admissible or not), to see why each constant survives stage 1.
Usage: python3 -I -B z47_stage2_check.py ELIM_DIR SELECTION_FILE [START END]   (one 'KEY|KAPPA' per line)
"""
import sys, re, time, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z47lib as Z
ED = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ED))
import elim7
ck = json.loads((ED / 'elim_checkpoint.txt').read_text().split('\n', 1)[1])
BAD = {0, 1, -1}
print("Written by an AI model (z47), not read by a person.")
import os
MODE = os.environ.get('Z47_ELIM', 'other')     # 'other' (default): the variable the authors did not eliminate; 'auto' for types II, III: smaller Sylvester matrix
SEL = [x for x in pathlib.Path(sys.argv[2]).read_text().splitlines() if x.strip()]
if len(sys.argv) > 4: SEL = SEL[int(sys.argv[3]):int(sys.argv[4])]
_cache = {}
for arg in SEL:
    key, kap = arg.rsplit('|', 1); kap = int(kap)
    m = re.match(r"(2a|2b) k=(\d+) l=(\d+) \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+), (-?\d+)\) type (I+) F1#(\S+) F2#(\S+)", key)
    shape = m.group(1); k, l = int(m.group(2)), int(m.group(3)); data = (int(m.group(4)), int(m.group(5)))
    eps = tuple(int(m.group(i)) for i in (6, 7, 8)); typ = m.group(9); i1, i2 = m.group(10), m.group(11)
    lines = Z.lines_of(shape, k, l, data)
    Nq, sq, h = Z.binomial_at(k, l, lines, eps, 'q'); Np, sp, j = Z.binomial_at(k, l, lines, eps, 'p')
    def pick(N, s, idx):
        if idx == '-': return None, None
        d, L, F = elim7.factor_polys(N, s)[int(idx)]
        tc = sorted((i, jj, int(c)) for (i, jj), c in F.terms())
        for dd, LL, FF in Z.factors(N, s):
            mc = sorted(Z.form_coeffs(FF, dd))
            if dd == d and mc == tc: return dd, FF
            if dd == d and mc == sorted((i, jj, -c) for i, jj, c in tc): return dd, -FF
        raise AssertionError
    d1, F1 = pick(Nq, sq, i1); d2, F2 = pick(Np, sp, i2)
    A, B = Z.exponents(typ, k, l, j, h, d1, d2)
    if key not in _cache: _cache.clear(); _cache[key] = Z.polys(k, l, lines, eps, typ, A, B, F1, F2, j, h)
    R, U, V = _cache[key]
    elim = 'r' if typ == 'III' else 't'
    if MODE == 'auto' and typ != 'I': elim = 'auto'
    t0 = time.time()
    pts = Z.all_finite_points(R, U, V, kap, elim)
    adm = None if pts is None else [p for p in pts if p[0] not in BAD and p[1] not in BAD]
    theirs = ck[key]['exact'].get(str(kap))
    print(f"{key} kappa={kap}: eliminated {elim}; all finite rational points {pts}; admissible {adm}; "
          f"authors (admissible only) {theirs}", flush=True)
    print(f"{key} kappa={kap}: {time.time()-t0:.1f} s", file=sys.stderr, flush=True)
