"""Written by an AI model, not read by a person.

The contracted locus on random lines (round 17, sub-agent g1z).  Usage, from the repository root:
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_line.py PRIME WHICH NLINES [SEED]
PRIME = 67108763 or 67108859, WHICH = 14 (all tensors; first prime only) or 9 (Klein eigenspace (+,+)).
For each of NLINES lines y = c1 x + c0 (c1, c0 from random.Random(SEED), default seed 2026113017):
  three F_p-combinations M_0, M_1, M_2 of the 3 x 3 minors of (N; a; b) restricted to the line (polynomials in
  x and u), R01 = Res_u(M_0, M_1), R02 = Res_u(M_0, M_2) with formal degrees (evaluation at x = 0..T-1 and
  interpolation, T - 1 >= the degree bound), g = gcd(R01, R02) in F_p[x].  Every point (x0, u0), u0 in the
  projective line over the algebraic closure, of the locus rank(N; a; b) <= 2 on the line has g(x0) = 0.
  Then every irreducible factor of g is examined (cl_lib.fibre) and classified.  The interpolation is checked
  against direct resultants at 5 further points per line.
Writes cl_line_p<PRIME>_<WHICH>[_seed<SEED>].txt (one block per line) and prints `# matches` / `# DIFFERS` against it.
Needs numpy, python-flint, cypari2.  UNREVIEWED input data (see cl_lib.py).
"""
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import cl_lib as cl                                                # noqa: E402
import flint                                                       # noqa: E402

p = int(sys.argv[1])
which = int(sys.argv[2])
nlines = int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 2026113017
A = cl.load(p, which)
rnd = random.Random(seed)
out = ['prime %d, %d tensors, seed %d' % (p, which, seed)]
ok = True
t00 = time.time()
for ln in range(nlines):
    c1, c0 = rnd.randrange(2, p), rnd.randrange(2, p)
    t0 = time.time()
    res = cl.line_gcd(A, c1, c0, p, rnd, log=lambda s: print(s, time.time() - t0, file=sys.stderr, flush=True))
    g = res['g']
    out.append('line %d: y = %d x + %d' % (ln + 1, c1, c0))
    out.append('  x-degree bound of the minors %d; formal u-degrees of the three combinations %s; %d evaluation points '
               '(%d of them with a degree drop, done by Sylvester determinants); degrees of the two resultants %d, %d; '
               'degree of the gcd %d' % (res['DX'], res['degs'], res['T'], res['nfix'], res['deg01'], res['deg02'],
                                         g.degree()))
    # spot check of the interpolation: direct resultants at 5 points outside the evaluation range
    rs = random.Random(seed + 1000 * (ln + 1))
    spot = True
    for _ in range(5):
        xs = rs.randrange(res['T'], p)
        Ms = cl.minors_at(res['G'], xs, p)
        assert [mm.degree() for mm in Ms] == res['degs']
        spot &= int(Ms[0].resultant(Ms[1])) == int(res['f01'](xs)) and int(Ms[0].resultant(Ms[2])) == int(res['f02'](xs))
    ok &= spot
    out.append('  the interpolated resultants agree with direct resultants at 5 further points: %s' % spot)
    print('\n'.join(out[-3:]), time.time() - t0, file=sys.stderr, flush=True)
    special = cl.branch_points_on_line(c1, c0, p)
    inv = {}
    for name, v in special.items():
        inv.setdefault(v, []).append(name)
    fac = g.factor()[1] if g.degree() > 0 else []
    fac = sorted(fac, key=lambda hm: (hm[0].degree(), [int(c) for c in hm[0].coeffs()]))
    accounted = 0
    tally = {}
    unexplained = []
    ninf = 0
    for h, mult in fac:
        pts, degs_here = cl.fibre(res, h, p)
        ninf += sum(1 for q in pts if q['u'].startswith('infinity'))
        if h.degree() == 1:
            root = (-int(h.coeffs()[0])) * pow(int(h.coeffs()[1]), -1, p) % p
            name = ', '.join(inv.get(root, [])) or None
        else:
            root, name = None, None
        desc = '; '.join('u = %s%s%s%s' % (q['u'],
                                         '' if 'rank' not in q else ', rank %d, N %s' % (q['rank'], '= 0' if q['N_zero'] else '!= 0'),
                                         '' if 'rank_sample' not in q else ', at a sample u: rank %d, N %s' % (q['rank_sample'], '= 0' if q['N_zero_sample'] else '!= 0'),
                                         '' if 'mult' not in q else ', multiplicity %d in the gcd of the combinations' % q['mult'])
                         for q in pts)
        # classification, root by root
        y0 = None if root is None else (c1 * root + c0) % p
        perp = None
        if name == 'alpha=beta':                                   # y = x + 2; centre of the homology (1, -1)
            perp = (y0 + 1) * pow(root - 1, -1, p) % p
        elif name == 'alpha=-beta':                                # y = x - 2; centre (-1, 1)
            perp = (y0 - 1) * pow(root + 1, -1, p) % p
        elif name == 'x=y':                                        # alpha = 0; centre P3, direction dx + dy = 0
            perp = p - 1
        labels = []
        for q in pts:
            if q['u'].startswith('all u'):
                lab = ('DEGENERATE (cell line %s: the minors vanish identically in u)' % name) if name else 'UNEXPLAINED'
            elif q['u'].startswith('none'):
                lab = 'ARTEFACT (no common root)'
            elif q.get('N_zero'):
                lab = 'BASE LOCUS (N = 0)' + (': tangent lift of alpha = 0' if name == 'x=y' and q.get('deg_u') == 1
                                              and q['u_obj'] == 1 else '')
            elif perp is not None and q.get('deg_u') == 1 and q['u_obj'] == perp:
                lab = ('MIRROR %s, direction through the centre of the reflection: a curve of fixed points in P(T), '
                       'NOT a tangent lift' % name)
            elif name in ('alpha=beta', 'alpha=-beta') and q.get('deg_u') == 1 and q['u_obj'] == 1:
                lab = 'TANGENT LIFT OF THE MIRROR LINE %s' % name
            else:
                lab = 'UNEXPLAINED'
            labels.append(lab)
        if any(l == 'UNEXPLAINED' for l in labels):
            unexplained.append((h, mult))
        else:
            accounted += h.degree() * mult
        cls = ' | '.join(labels)
        for l in labels:
            key = l.split(' (')[0].split(',')[0].split(':')[0]
            tally[key] = tally.get(key, 0) + 1
        out.append('  factor of degree %d, multiplicity %d%s: %s  [%s]'
                   % (h.degree(), mult, '' if root is None else ' (x0 = %d)' % root, desc, cls))
        print(out[-1], file=sys.stderr, flush=True)
    missing = [n for n, v in special.items() if int(g(v)) != 0]
    out.append('  special points of the line that are NOT roots of the gcd: %s' % (missing or 'none'))
    out.append('  roots (x0, u0) by type: %s; roots with u0 = infinity: %d; factors of degree > 1: %d'
               % (sorted(tally.items()), ninf, sum(1 for h, m in fac if h.degree() > 1)))
    out.append('  degree of the gcd accounted for by identified loci: %d of %d; unexplained factors: %s'
               % (accounted, g.degree(), [(h.degree(), m) for h, m in unexplained] or 'none'))
    for h, m in unexplained:
        out.append('    UNEXPLAINED factor: %s' % str(h))
    print('line done', time.time() - t0, file=sys.stderr, flush=True)

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / ('cl_line_p%d_%d%s.txt' % (p, which, '' if seed == 2026113017 else '_seed%d' % seed))
if not ok:
    print(body + '# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print(body + '# matches')
else:
    print(body + ('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS'))
