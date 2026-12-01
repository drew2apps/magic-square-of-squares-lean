"""Written by an AI model, not read by a person.

G2B_ranks.py: PARI's proved upper bounds for the rank and the root numbers of the 16 elliptic isogeny classes of Jac(C) (G2B_decomp.py) at
exceptional pairs (r, s).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_ranks.py RMIN RMAX [PART NPARTS]
            [--list=r,s;r,s;...] [--only=V,W,...] [--tag=NAME] [--step=K (every K-th pair)]

Appends one JSON line per pair to G2B_ranks_data/ranks_RMIN_RMAX_PART.jsonl (a checkpoint: pairs already there are
skipped).  Per pair, with (m, n) the square-type ratio and (m', n') the twice-square ratio (partners):
    Mix   = Jac(y^2 = F0 L)                      at (m, n)     (mu_Q = 4)
    V     = w^2 = x F0 F4(x)                     at (m, n)     (mu_Q = 2;  = Jac(F0 F4) up to 2-isogeny)
    W     = the same at (m', n')                               (mu_Q = 2;  isogenous to the twist of V by -2)
    EaS, EaT = y^2 = F0 F8 F4 (x)                at (m, n), (m', n')     (mu_Q = 2 each; the curve E_a of M2-U)
    BpT, BmT = y^2 = F0 LU(x), w^2 = x F0 LU(x)  at (m', n')   (mu_Q = 2 each; the curves E+-, of the square type)
    BpS, BmS = the same at (m, n)                              (mu_Q = 2 each; E+- of the twice-square type, rank >= 2)
    D2S, D2T = y^2 = F0 F4 LU(x)                 at (m, n), (m', n')     (mu_Q = 2 each)
    E08, ELU = Jac(F0 F8), Jac(L U)              at (m, n)     (mu_Q = 1 each; twists of each other by -1)
    D1a, D1b, D1c = the three elliptic quotients of y^2 = F0 F8 L U at (m, n)  (mu_Q = 1 each)
For each: [w, hi] = root number and PARI's proved upper bound for the rank (ellrank, effort 1: 2-descent and Cassels
pairing), and as a third entry the order of the torsion group when hi = 0 (not in ranks_list*.jsonl, which were
written before that entry was added).  PARI's lower bound is NOT stored: it depends on PARI's random state (review,
item 1); the files written before the review had it and it was removed from them.
Needs cypari2.  The stored values do not depend on PARI's random state.  About 3 s per pair.
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
pari = G.pari
x = pari('x'); t = pari('t')


def curves(r, s):
    m, n = G.ratio(r, s, 'sq'); mp, np_ = G.ratio(r, s, 'tw')
    Ft = G.forms_t(m, n); S = m * m + n * n
    Xs = G.xcurves(m, n); Xt = G.xcurves(mp, np_)
    Fx = G.forms_x(m, n); Fxp = G.forms_x(mp, np_)
    out = {'Mix': G.jac_of(Ft['0'] * Ft['L'], 't'), 'V': G.jac_of(Xs['P04']), 'W': G.jac_of(Xt['P04']),
           'EaS': G.jac_of(Xs['Ea']), 'EaT': G.jac_of(Xt['Ea']),
           'BpT': G.jac_of(Xt['Bp']), 'BmT': G.jac_of(Xt['Bm']), 'BpS': G.jac_of(Xs['Bp']), 'BmS': G.jac_of(Xs['Bm']),
           'D2S': G.jac_of(Xs['D2']), 'D2T': G.jac_of(Xt['D2']),
           'E08': G.jac_of(Ft['0'] * Ft['8'], 't'), 'ELU': G.jac_of(Ft['L'] * Ft['U'], 't'),
           'D1a': G.jac_of(Fx['0'] * Fx['8'] * Fx['LU']), 'D1b': G.jac_of(Fxp['0'] * Fxp['8'] * Fxp['LU']),
           'D1c': G.jac_of((m * m * n * n * x ** 2 + S * S) * (S * S * x ** 2 + 4 * S * S - 16 * m * m * n * n))}
    return out


def row(r, s, effort=1, only=None):
    out = {'r': r, 's': s}
    for nm, a in curves(r, s).items():
        if only and nm not in only:
            continue
        Em = G.minimal(a)[0]
        w = int(pari.ellrootno(Em))
        pari.setrand(1)
        rk = pari.ellrank(Em, effort)
        out[nm] = [w, int(rk[1])]                         # root number, proved upper bound (the lower bound is not stored)
        if int(rk[1]) == 0:
            out[nm].append(int(pari.elltors(Em)[0]))      # the order of the torsion group, recorded when the rank is 0
    return out


if __name__ == '__main__':
    print('Written by an AI model, not read by a person.')
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    rmin, rmax = int(args[0]), int(args[1])
    part, nparts = (int(args[2]), int(args[3])) if len(args) > 3 else (0, 1)
    plist = G.pairs(rmax, rmin)
    tag = '%d_%d_%d' % (rmin, rmax, part)
    only = None
    for a in sys.argv[1:]:
        if a.startswith('--step='):
            plist = plist[::int(a[7:])]
        if a.startswith('--list='):
            plist = [tuple(int(v) for v in q.split(',')) for q in a[7:].split(';')]
            tag = 'list'
        if a.startswith('--only='):
            only = a[7:].split(',')
    for a in sys.argv[1:]:
        if a.startswith('--tag='):
            tag = a[6:]
    d = HERE / 'G2B_ranks_data'
    d.mkdir(exist_ok=True)
    f = d / ('ranks_%s.jsonl' % tag)
    done = set()
    if f.exists():
        for line in f.read_text().splitlines():
            j = json.loads(line); done.add((j['r'], j['s']))
    with open(f, 'a') as fh:
        for i, (r, s) in enumerate(plist):
            if i % nparts != part or (r, s) in done:
                continue
            fh.write(json.dumps(row(r, s, only=only), sort_keys=True) + '\n'); fh.flush()
print('# matches')
