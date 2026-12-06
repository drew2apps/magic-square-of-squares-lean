"""Written by an AI model (z47), not read by a person. For the constants that z47's stage 2 ran in 'auto' mode,
which variable was eliminated (smaller Sylvester matrix), compared with the authors' choice (rho for types I, II,
tau for III)."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, re, collections, pathlib
sys.path.insert(0, str(_I16A_HERE)); sys.path.insert(0, sys.argv[1])
import z47lib as Z, elim7
P = Z.pari
keys = set()
for f in sys.argv[2:]:
    for ln in open(f):
        m = re.match(r'(.*) kappa=(-?\d+): eliminated auto', ln)
        if m: keys.add(m.group(1))
cnt = collections.Counter(); per = {}
for arg in open('stage2_all_sel.txt').read().split():
    pass
sel = [x for x in pathlib.Path('stage2_all_sel.txt').read_text().splitlines() if x]
nk = collections.Counter(x.rsplit('|', 1)[0] for x in sel)
for key in sorted(keys):
    m = re.match(r"(2a|2b) k=(\d+) l=(\d+) \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+), (-?\d+)\) type (I+) F1#(\S+) F2#(\S+)", key)
    shape = m.group(1); k, l = int(m.group(2)), int(m.group(3)); data = (int(m.group(4)), int(m.group(5)))
    eps = tuple(int(m.group(i)) for i in (6, 7, 8)); typ = m.group(9)
    lines = Z.lines_of(shape, k, l, data)
    Nq, sq, h = Z.binomial_at(k, l, lines, eps, 'q'); Np, sp, j = Z.binomial_at(k, l, lines, eps, 'p')
    d1 = elim7.factor_polys(Nq, sq)[int(m.group(10))][0] if m.group(10) != '-' else None
    d2 = elim7.factor_polys(Np, sp)[int(m.group(11))][0] if m.group(11) != '-' else None
    A, B = Z.exponents(typ, k, l, j, h, d1, d2)
    # degrees: R has (4k, 4l); U, V as in z47lib.polys
    if typ == 'II': dt, dr = d1*A + 4*k*B, 4*l*B
    else: dt, dr = 4*k*B, d2*A + 4*l*B
    st, sr = 4*k + dt, 4*l + dr
    mine = 'r' if sr < st else 't'; theirs = 't' if typ == 'III' else 'r'
    cnt[(typ, 'same as authors' if mine == theirs else 'other than authors')] += nk[key]
print("Written by an AI model (z47), not read by a person.")
print(dict(cnt))
