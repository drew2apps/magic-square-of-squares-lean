"""Written by an AI model, not read by a person.

M2_ranks.py: generic rank of the surfaces of M2_inventory.py: bounds from specialisations and from sections.
Run from the repository root (after M2_inventory.py, which writes M2_inventory.json):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_ranks.py > .../M2_ranks.txt

For each of the isomorphism classes over Q(T):
  * 30 specialisations T = r/s (the first 30 exceptional pairs: r > s > 0 coprime of opposite parity), PARI
    ellrank (effort 1): the bounds [lo, hi] (hi is proved; lo can be returned without a point and then assumes
    that Sha[2^inf] is finite, so it is printed for information and not used), the root number, the torsion;
  * the known sections: the point z = 0 (when d Q(0) is a square in Q(T)), the point z = infinity (when d lc(Q) is a
    square), on the square type the trace P + sigma(P) of the degenerate point z = -i (a point over Q(i)), and for
    E+, E- the points R, P, Q of UNIFORM_RANK.md; the rank of their height-pairing matrix at two specialisations
    (a lower bound for the rank of E(Q(T)): a relation between sections specialises to a relation between points).
Printed per class: min and max of hi, how many of the 30 have hi = 0, the number with root number +1, the
intersection of the torsion groups, the lower bound from sections.  Only facts independent of PARI's choice of
generators are printed (ranks bounds, root numbers, torsion structure, ranks of height matrices).

Reading: by Silverman's specialisation theorem the specialisation map is injective for all but finitely many T, so
rank E(Q(T)) <= rank E_T(Q) outside a finite set; "30 of 30 specialisations have rank >= generic rank" is not
guaranteed, but a class with many specialisations of rank 0 has generic rank 0 unless all of them lie in that finite
set.  M2_gusic_tadic.py makes this rigorous for the classes it covers.
Needs cypari2.  Deterministic.  About 2 to 4 minutes.
"""
import sys
import json
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

tab = json.loads((HERE / 'M2_inventory.json').read_text())
PAIRS = [(r, s) for r in range(2, 40) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1][:30]
HPAIRS = [(3, 2), (7, 4)]
ok = True


def model_at(name, t0):
    ai = [pari(c) for c in tab[name]['ai']]
    return pari.ellinit(numeric_model(ai, t0))


def to_min(E):
    v = pari.ellminimalmodel(E, 1) if False else None
    Em = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    return pari.ellinit(Em[0]), Em[1]


def sections(name):
    """Known sections of the curve `name`, as functions t0 -> list of points on the numerical model at t0."""
    mt = tab[name]['meta']; typ = mt['typ']; key = mt['key']
    m, n = mn(typ)
    out = []
    if key in ('E+', 'E-'):
        nn = n if key == 'E+' else -n
        S = m * m + nn * nn
        H = m ** 4 - 2 * m ** 3 * nn + 2 * m * m * nn * nn + 2 * m * nn ** 3 + nn ** 4
        R = [-4 * m * nn * S * (m * m - nn * nn), -8 * m * nn * (m + nn) * S * H]
        out.append(('R', R))
        if typ == 'tw':
            A = -4 * (m + nn) ** 2 * S * S
            k = 2 * (T * T + 1)              # 2S = (2 (T^2+1))^2
            assert k * k == 2 * S
            out.append(('Q', [pari(0), A * m * nn * k]))
        return out
    if key in ('Frey', 'Frey(-1)'):
        return out
    Q, r = quartic(m, n, key)
    d = pari(mt['d'])
    ai, A = weier(Q, r, d)
    q0 = d * pari.subst(Q, Z, 0)
    if pari.issquare(q0):
        Y = pari('(x)->my(y);issquare(x,&y);y')(q0)
        out.append(('z=0', [-A / r, A * Y / r ** 2]))
    qi = d * pari.polcoef(Q, 4, Z)
    if pari.issquare(qi):
        Y = pari('(x)->my(y);issquare(x,&y);y')(qi)
        out.append(('z=inf', [pari(0), A * Y]))
    if typ == 'sq':
        out.append(('trace', (Q, r, d, A)))
    return out


def gauss_sqrt(w):
    x = pari.real(w); y = pari.imag(w)
    N = x * x + y * y
    nn = pari.sqrtint(pari.numerator(N)) / pari.sqrtint(pari.denominator(N))
    assert nn * nn == N
    for sg in (1, -1):
        a2 = (sg * nn + x) / 2
        if a2 > 0 and pari.issquare(a2):
            a = pari.sqrtint(pari.numerator(a2)) / pari.sqrtint(pari.denominator(a2))
            b = y / (2 * a)
            assert (a + b * pari('I')) ** 2 == w
            return a + b * pari('I')
        if a2 == 0:
            b2 = (nn - x) / 2
            b = pari.sqrtint(pari.numerator(b2)) / pari.sqrtint(pari.denominator(b2))
            assert (b * pari('I')) ** 2 == w
            return b * pari('I')
    raise ValueError('not a square in Q(i)')


def points_at(name, secs, t0):
    E = model_at(name, t0)
    pts = []
    for label, P in secs:
        if label == 'trace':
            Q, r, d, A = P
            Qn = subsT(Q, t0); rn = subsT(r, t0); dn = subsT(d, t0); An = subsT(A, t0)
            z0 = pari('-I')
            Y = gauss_sqrt(dn * pari.subst(Qn, Z, z0))
            Pt = [An / (z0 - rn), An * Y / (z0 - rn) ** 2]
            assert pari.ellisoncurve(E, Pt)
            Pc = [pari.conj(Pt[0]), pari.conj(Pt[1])]
            S = pari.elladd(E, Pt, Pc)
            if len(S) == 2:
                assert pari.imag(S[0]) == 0 and pari.imag(S[1]) == 0
            pts.append((label, S))
        else:
            Pt = [subsT(P[0], t0), subsT(P[1], t0)]
            assert pari.ellisoncurve(E, Pt), (name, label)
            pts.append((label, Pt))
    return E, pts


classes = {}
for name, row in tab.items():
    classes.setdefault(row['iso'], []).append(name)

print('# class | names | N | Shioda-Tate bound | specialisations: min hi, max hi, #(hi = 0), #(lo = hi), min lo, #(w = +1) of 30 | torsion (intersection over 30) | sections: [name: label non-torsion?] | lower bound from height matrices')
summary = {}
for cid in sorted(classes):
    names = sorted(classes[cid], key=lambda x: list(tab).index(x))
    rep = names[0]
    his = []; los = []; ws = []; tors = set(); exact = 0
    for (r, s) in PAIRS:
        E = model_at(rep, '%d/%d' % (r, s))
        Em, v = to_min(E)
        rk = pari.ellrank(Em, 1)
        lo, hi = int(rk[0]), int(rk[1])
        his.append(hi); los.append(lo); exact += lo == hi
        ws.append(int(pari.ellrootno(Em)))
        tors.add(tuple(int(x) for x in pari.elltors(Em)[1]))
        # parity check (the 2-parity theorem): when lo = hi the rank parity must match the root number
        if lo == hi and (-1) ** lo != ws[-1]:
            ok = False; print('parity violated', rep, r, s)
    # sections
    sec_txt = []; lb = 0
    for name in names:
        secs = sections(name)
        if not secs:
            continue
        ranks_here = []
        for (r, s) in HPAIRS:
            E, pts = points_at(name, secs, '%d/%d' % (r, s))
            Em, v = to_min(E)
            good = []
            for label, P in pts:
                if len(P) != 2:
                    continue                      # the point O
                Pm = pari.ellchangepoint(P, v)
                if pari.ellorder(Em, Pm) == 0:
                    good.append((label, Pm))
            if good:
                M = pari.ellheightmatrix(Em, [P for _, P in good])
                rkm = int(pari.matrank(pari.round(M * pari(10) ** 8) / pari(10) ** 8 if False else M)) if len(good) == 1 else int(pari('(M)->my(d=matdet(M));if(abs(d)>1e-12,matsize(M)[1],matrank(round(M*10^6)))')(M))
            else:
                rkm = 0
            ranks_here.append((rkm, [l for l, _ in good]))
        rk_best = max(x[0] for x in ranks_here)
        lb = max(lb, rk_best)
        labels = [l for l, _ in secs]
        nont = sorted(set(sum([x[1] for x in ranks_here], [])))
        sec_txt.append('%s: %s non-torsion: %s' % (name, ','.join(labels), ','.join(nont) if nont else 'none'))
    tors_min = min(tors, key=lambda t: (len(t) and __import__('functools').reduce(lambda a, b: a * b, t, 1), t))
    N = tab[rep]['N']; st = min(tab[x]['st'] for x in names)
    print('class %2d | %s | N=%d | ST<=%d | min hi=%d max hi=%d #hi0=%d #exact=%d min lo=%d #w+=%d | torsion %s (seen: %s) | %s | sections rank>=%d' % (
        cid, ' '.join(names), N, st, min(his), max(his), his.count(0), exact, min(los), ws.count(1), list(tors_min), sorted(tors),
        ' ; '.join(sec_txt) if sec_txt else 'no section tested', lb))
    summary[cid] = {'names': names, 'N': N, 'st': st, 'min_hi': min(his), 'n_hi0': his.count(0), 'n_wplus': ws.count(1), 'lower': lb,
                    'torsion': list(tors_min), 'his': his, 'los': los, 'ws': ws}
    sys.stdout.flush()

print('# verdict per class: generic rank 0 candidates = classes with a specialisation of proved rank 0 and no non-torsion section')
zero = [c for c, v in summary.items() if v['min_hi'] == 0 and v['lower'] == 0]
pos = [c for c, v in summary.items() if v['lower'] >= 1]
und = [c for c, v in summary.items() if v['min_hi'] > 0 and v['lower'] == 0]
print('# classes with a rank-0 specialisation and no known section of infinite order: %s' % zero)
print('# classes with a section of infinite order (generic rank >= 1, proved by a height at one specialisation): %s' % pos)
print('# classes with neither (min hi > 0 at all 30, no section known): %s' % und)
for c in pos:
    if summary[c]['min_hi'] < summary[c]['lower']:
        ok = False; print('contradiction', c)
(HERE / 'M2_ranks.json').write_text(json.dumps(summary, sort_keys=True))
print('# matches' if ok else '# DIFFERS')
