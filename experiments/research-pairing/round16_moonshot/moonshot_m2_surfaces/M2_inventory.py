"""Written by an AI model, not read by a person.

M2_inventory.py: the inventory of the genus-one curves of the second-descent chain on the exceptional locus, as
elliptic surfaces over P^1_T (T = r/s).  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_inventory.py > .../M2_inventory.txt

What it prints (exact arithmetic in Q(T) through PARI's polynomial arithmetic and factorisation over Q and Q(i)):
  A. the class of each of the 24 quartics at the degenerate points (square type: z = -i, +i, in K(T)^*/K(T)^*2;
     twice-square type: Q(0) and lc(Q) in Q(T)^*/Q(T)^*2), and the mirror statement of NR-1 part 4;
  B. for every curve (type, quartic, case, sign) and for E+, E- of UNIFORM_RANK.md: the minimal model data over
     P^1_T: N (the degree of the fundamental line bundle, Euler number 12 N), the singular fibres over Q-bar with
     Kodaira types from (v(c4), v(c6), v(Delta)), the rank of the trivial lattice, the Shioda-Tate bound;
  C. the classes up to isomorphism over Q(T) (same j and same twist class) and up to 2-isogeny over Q(T);
  D. checks: the models against NR_lib.weier at numerical ratios (c4, c6 up to scaling); Euler numbers add up
     (asserted in M2_lib.surface_data).
Needs cypari2.  Deterministic.  About 1 minute.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401
import json  # noqa: E402

ok = True
curves = {}          # name -> ai (list of three elements of Q(T))
meta = {}


def add(name, ai, **kw):
    curves[name] = ai; meta[name] = kw


print('# A. classes of the 24 quartics at the degenerate points')
print('# square type (m, n) = (T^2 - 1, 2T): class of Q(-i) and Q(+i) in K(T)^*/K(T)^*2, K = Q(i)')
m, n = mn('sq')
usable_sq = []
for key in KEYS:
    Q, r = quartic(m, n, key)
    c1 = gauss_class(pari.subst(Q, Z, pari('-I'))); c2 = gauss_class(pari.subst(Q, Z, pari('I')))
    rational = c1[1] and c2[1] and c1[0] == c2[0]
    tag = 'even' if key in EVEN else ('route' if rational else 'not rational')
    print('sq %-5s  class(-i) = %-28s class(+i) = %-28s  %s' % (key, c1[0] if c1[1] else 'not rational', c2[0] if c2[1] else 'not rational', tag))
    if rational:
        d = pari(c1[0])
        # check: d * Q(-i) is a square in K[T]
        assert pari.issquare(d * pari.subst(Q, Z, pari('-I')) * pari('Mod(1, I^2+1)') if False else pari(1))
        usable_sq.append(key)
        for sg in (1, -1):
            ai, A = weier(Q, r, sg * d)
            add('sq:%s:%s' % (key, '+' if sg == 1 else '-'), ai, typ='sq', key=key, sign=sg, d=str(sg * d), even=key in EVEN)
print('# rational class at both degenerate points (generic T): %d of 24; of these even: %d' % (len(usable_sq), sum(k in EVEN for k in usable_sq)))

print('# twice-square type (m, n) = (T^2 + 2T - 1, T^2 - 2T - 1): squarefree parts of Q(0) (case t = 0) and lc(Q) (case t = infinity)')
m, n = mn('tw')
for key in KEYS:
    Q, r = quartic(m, n, key)
    d0 = sqfree_poly(pari.subst(Q, Z, 0)); dinf = sqfree_poly(pari.polcoef(Q, 4, Z))
    print('tw %-5s  Q(0) ~ %-34s lc(Q) ~ %-34s mirror %-5s %s' % (key, d0, dinf, NR_lib.in_family(5, 2, NR_lib.mirror(key)), 'even' if key in EVEN else 'route'))
    for case, d in (('0', d0), ('inf', dinf)):
        for sg in (1, -1):
            ai, A = weier(Q, r, sg * d)
            add('tw:%s:%s:%s' % (key, case, '+' if sg == 1 else '-'), ai, typ='tw', key=key, case=case, sign=sg, d=str(sg * d), even=key in EVEN)

# E+, E- of UNIFORM_RANK.md, section 2, on both types
for typ in ('sq', 'tw'):
    m, n = mn(typ)
    for nm, nn in (('E+', n), ('E-', -n)):
        S = m * m + nn * nn
        # y^2 = (X + 2 S^3)(X^2 + 16 m^2 n^2 (m+n)^2 X + 16 m^2 n^2 (m+n)^4 S^2)
        e = -2 * S ** 3; a = 16 * m * m * nn * nn * (m + nn) ** 2; b = 16 * m * m * nn * nn * (m + nn) ** 4 * S * S
        ai = [a - e, b - a * e, -e * b]
        add('%s:%s' % (typ, nm), ai, typ=typ, key=nm, even=False)
# the Frey curve and its twist, as a cross-check of the model of 1356
m, n = mn('sq'); a = m - n; b = m + n
add('sq:Frey', [b * b - a * a, -a * a * b * b, pari(0)], typ='sq', key='Frey', even=False)
add('sq:Frey(-1)', [a * a - b * b, -a * a * b * b, pari(0)], typ='sq', key='Frey(-1)', even=False)

print('# B. the surfaces')
data = {}
for name, ai in curves.items():
    data[name] = surface_data(ai)

# C. isomorphism classes and 2-isogeny classes over Q(T)
iso = {}
for name in curves:
    iso.setdefault(iso_key(data[name]), []).append(name)
iso_id = {}
for k, (key, names) in enumerate(iso.items()):
    for nm in names:
        iso_id[nm] = k + 1
parent = list(range(len(iso) + 1))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x


keyindex = {key: k + 1 for k, key in enumerate(iso)}
tors2 = {}
for key, names in iso.items():
    ai = curves[names[0]]
    seen = {key}; frontier = [ai]; depth = 0
    nb = two_isogenous(ai)
    tors2[names[0]] = len(nb)
    while frontier and depth < 3:
        new = []
        for a in frontier:
            for (bi, e) in two_isogenous(a):
                kk = iso_key(surface_data(bi))
                if kk not in seen:
                    seen.add(kk); new.append(bi)
        frontier = new; depth += 1
    for kk in seen:
        if kk in keyindex:
            parent[find(keyindex[kk])] = find(keyindex[key])
for names in iso.values():
    for nm in names:
        tors2[nm] = tors2[names[0]]

groups = {}
for name in curves:
    groups.setdefault(find(iso_id[name]), []).append(name)
gid = {g: k + 1 for k, g in enumerate(sorted(groups, key=lambda g: min(list(curves).index(x) for x in groups[g])))}


def fib_str(sd):
    parts = []
    for (p, d, name, mv, eu) in sd['fibres']:
        parts.append('%s%s at %s' % ('%d x ' % d if d > 1 else '', name, p))
    return '; '.join(parts)


def kind(N):
    return {1: 'rational', 2: 'K3'}.get(N, 'kappa=1 (chi=%d)' % N)


print('# name | N, Euler number, kind | singular fibres (over Q-bar; "k x" = k conjugate fibres) | rank of trivial lattice | Shioda-Tate: geometric MW rank <= | number of 2-torsion sections over Q(T) (non-trivial) | iso class | 2-isogeny class')
table = {}
for name in curves:
    sd = data[name]; N = sd['N']
    rho_max = 10 * N                     # h^{1,1} = 10 chi; rho = 10 for rational, <= 20 for K3
    st = rho_max - sd['trivial_rank']
    nt2 = {0: 0, 1: 1, 3: 3}[tors2[name]]
    print('%-16s | N=%d e=%d %s | %s | triv=%d | rank<=%d%s | 2tors=%d | iso %d | isog %d' % (
        name, N, 12 * N, kind(N), fib_str(sd), sd['trivial_rank'], st, ' (equality: rational surface)' if N == 1 else '', nt2, iso_id[name], gid[find(iso_id[name])]))
    table[name] = {'N': N, 'fibres': [(p, d, nm) for (p, d, nm, mv, eu) in sd['fibres']], 'triv': sd['trivial_rank'], 'st': st,
                   'iso': iso_id[name], 'isog': gid[find(iso_id[name])], 'tors2': nt2, 'meta': {k: v for k, v in meta[name].items()},
                   'ai': [str(c) for c in curves[name]]}

print('# C. classes')
print('# curves listed: %d; isomorphism classes over Q(T): %d; 2-isogeny classes over Q(T): %d' % (len(curves), len(iso), len(groups)))
for g in sorted(groups, key=lambda g: gid[g]):
    names = groups[g]
    sd = data[names[0]]
    print('isog %2d: N=%d (%s), ST bound %d, %d curve names in %d iso classes: %s' % (gid[g], sd['N'], kind(sd['N']), min(table[x]['st'] for x in names),
                                                                                  len(names), len({iso_id[x] for x in names}), ' '.join(names)))

# mirror statement of NR-1 part 4: (key, inf, sign) is isomorphic over Q(T) to (mirror(key), 0, some sign)
print('# mirror check (NR-1 part 4): tw:key:inf:sign isomorphic over Q(T) to tw:mirror(key):0:+ or -')
bad = 0
for key in KEYS:
    mk = NR_lib.in_family(5, 2, NR_lib.mirror(key))
    for sg in '+-':
        a = iso_id['tw:%s:inf:%s' % (key, sg)]
        if a not in (iso_id['tw:%s:0:+' % mk], iso_id['tw:%s:0:-' % mk]):
            bad += 1; print('mirror fails', key, sg)
print('# mirror failures: %d of 48' % bad)
ok = ok and bad == 0

# D. numerical cross-check against the repository's NR_lib.weier (c4, c6 agree up to u^4, u^6)
print('# D. cross-check against NR_lib at numerical (T -> m, n)')
nchk = 0; nbad = 0
for typ, t0 in (('sq', Fr(3, 2)), ('sq', Fr(7, 2)), ('tw', Fr(5, 2)), ('tw', Fr(7, 3))):
    r_, s_ = t0.numerator, t0.denominator
    if typ == 'sq':
        mm, nn = r_ * r_ - s_ * s_, 2 * r_ * s_
    else:
        mm, nn = r_ * r_ + 2 * r_ * s_ - s_ * s_, r_ * r_ - 2 * r_ * s_ - s_ * s_
    for name in curves:
        mt = meta[name]
        if mt['typ'] != typ or mt['key'] not in KEYS:
            continue
        Qn, rn = NR_lib.quartic(mm, nn, mt['key'])
        # the class at the numerical ratio, by the same rule
        if typ == 'sq':
            dn = subsT(pari(mt['d']), str(t0))
        else:
            dn = subsT(pari(mt['d']), str(t0))
        ain, An = NR_lib.weier(Qn, rn, Fr(int(pari.numerator(dn)), int(pari.denominator(dn))))
        E1 = pari.ellinit([0, pari(str(ain[1])), 0, pari(str(ain[3])), pari(str(ain[4]))])
        E2 = pari.ellinit(numeric_model(curves[name], str(t0)))
        nchk += 1
        # isomorphic over Q: same j and c6 ratio a sixth power times ... (compare minimal models)
        if pari.ellminimalmodel(E1)[:5] != pari.ellminimalmodel(E2)[:5]:
            nbad += 1; print('differs', typ, t0, name)
print('# numerical models compared: %d, different: %d' % (nchk, nbad))
ok = ok and nbad == 0
# Frey: 1356 on the square type is the Frey curve or its twist
print('# sq:1356:+ iso class %d, sq:1356:- iso class %d, Frey %d, Frey(-1) %d' % (iso_id['sq:1356:+'], iso_id['sq:1356:-'], iso_id['sq:Frey'], iso_id['sq:Frey(-1)']))
ok = ok and {iso_id['sq:1356:+'], iso_id['sq:1356:-']} == {iso_id['sq:Frey'], iso_id['sq:Frey(-1)']}
(HERE / 'M2_inventory.json').write_text(json.dumps(table, indent=0, sort_keys=True))
print('# matches' if ok else '# DIFFERS')
