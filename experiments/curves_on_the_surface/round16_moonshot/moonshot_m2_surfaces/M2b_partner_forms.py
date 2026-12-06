"""Written by an AI model, not read by a person.

M2b_partner_forms.py (follow-up, method (a)): the Gaussian forms of the partner in terms of those of the ratio,
and which pairs of quartics give two DIFFERENT maps to isomorphic curves.  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_partner_forms.py > .../M2b_partner_forms.txt

Part 1 (sympy, identities in m, n, u, v): with (m', n') = (m + n, m - n), (u', v') = (u + v, u - v) and the forms
alpha0 = m v + i n u, alpha8 = n v + i m u, gamma4 = u + i v, gammaL = (m + i n) u - i (m - i n) v,
gammaU = (m + i n) u + i (m - i n) v of SECOND_DESCENT.md:
    alpha0' = (1 + i) conj(gammaL),  alpha8' = (1 + i) gammaU,  gamma4' = (1 + i) conj(gamma4),
    (1 - i) gammaL' = 4 conj(alpha0),  (1 + i) gammaU' = 4 alpha8.
Part 2: each quartic of the family is a set of four of the ten linear forms {a0, a0b, a8, a8b, gL, gLb, gU, gUb,
g4, g4b} (b = conjugate): square type L1..L6, q+, q- = a0, a0b, a8b, a8, g4b, g4, {gL, gUb}, {gLb, gU};
twice-square type, by part 1, L1'..L6', q+', q-' = gLb, gL, gUb, gU, g4, g4b, {a0b, a8b}, {a0, a8}.
Two quartics give the same map up to sign and translation iff their sets are equal or conjugate; maps from
different sets (modulo conjugation) lie in different isotypic parts of the Jacobian of the (Z/2)^9-cover, so they
are independent.  A solution has one case (square type; twice-square type: t = 0 or t = infinity), so two
maps from one solution need two names of the same type and case in one isomorphism class: two different sets, or
one set with both signs (P + sigma P and P - sigma P into E and its twist by -1, when these are isomorphic).
Printed: the classes of M2_inventory.json with that property.
Needs sympy.  Deterministic.
"""
import json
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
m, n, u, v = sp.symbols('m n u v', real=True)
I = sp.I


def forms(m, n, u, v):
    return {'a0': m * v + I * n * u, 'a8': n * v + I * m * u, 'g4': u + I * v,
            'gL': (m + I * n) * u - I * (m - I * n) * v, 'gU': (m + I * n) * u + I * (m - I * n) * v}


F = forms(m, n, u, v); Fp = forms(m + n, m - n, u + v, u - v)
cj = lambda e: sp.conjugate(e)
ids = [Fp['a0'] - (1 + I) * cj(F['gL']), Fp['a8'] - (1 + I) * F['gU'], Fp['g4'] - (1 + I) * cj(F['g4']),
       (1 - I) * Fp['gL'] - 4 * cj(F['a0']), (1 + I) * Fp['gU'] - 4 * F['a8']]
ok = all(sp.expand(e) == 0 for e in ids)
print('# part 1: the five identities hold: %s' % ok)
SQ = {'1': ['a0'], '2': ['a0b'], '3': ['a8b'], '4': ['a8'], '5': ['g4b'], '6': ['g4'], '+': ['gL', 'gUb'], '-': ['gLb', 'gU']}
TW = {'1': ['gLb'], '2': ['gL'], '3': ['gUb'], '4': ['gU'], '5': ['g4'], '6': ['g4b'], '+': ['a0b', 'a8b'], '-': ['a0', 'a8']}


def conj_set(S):
    return frozenset(x[:-1] if x.endswith('b') else x + 'b' for x in S)


def key_set(typ, key):
    S = frozenset(sum([(SQ if typ == 'sq' else TW)[c] for c in key], []))
    return min(tuple(sorted(S)), tuple(sorted(conj_set(S))))


tab = json.loads((HERE / 'M2_inventory.json').read_text())
classes = {}
for name, row in tab.items():
    mt = row['meta']
    if mt.get('even') or mt['key'] in ('E+', 'E-', 'Frey', 'Frey(-1)'):
        continue
    classes.setdefault(row['iso'], []).append(name)
print('# part 2: classes over Q(T) that carry two independent maps from ONE solution (same type and same case):')
print('#   either two different sets of four forms (modulo conjugation), or one set with both signs (the maps')
print('#   P + sigma P and P - sigma P; possible only when the curve is its own twist by -1, j = 1728)')
two = []
for cid in sorted(classes):
    for case in ('sq', 'tw:0', 'tw:inf'):
        sets = {}
        for name in classes[cid]:
            parts = name.split(':')
            cs = 'sq' if parts[0] == 'sq' else 'tw:' + parts[2]
            if cs != case:
                continue
            sets.setdefault((key_set(parts[0], parts[1]), parts[-1]), []).append(name)
        if len(sets) >= 2:
            kind = 'two sets' if len({k[0] for k in sets}) >= 2 else 'one set, both signs'
            two.append(cid)
            print('class %2d, %-6s: %s  (%s)' % (cid, case, ' | '.join(','.join(v) for v in sets.values()), kind))
print('# classes with two independent maps from one solution: %s' % sorted(set(two)))
print('# the coincidences sq:+14 = tw:+14 and sq:+23 = tw:+23 (classes 12 to 15) are one set each: one map')
okc = all(len({key_set(x.split(':')[0], x.split(':')[1]) for x in classes[c]}) == 1 for c in (12, 13, 14, 15))
print('# matches' if (ok and okc) else '# DIFFERS')
