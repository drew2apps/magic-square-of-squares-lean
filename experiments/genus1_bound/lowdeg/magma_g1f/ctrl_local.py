"""Written by an AI model (g1f), not read by a person.
Local (Python, exact) replica of the equations that gen_magma_compact.py builds inside Magma, evaluated at the control
points of g1f_ctrl.m; expected: 0 nonzero at the positive control, > 0 at the two negative controls.
usage: python3 ctrl_local.py"""
from fractions import Fraction as Fr
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'g1f_ctrl.m')).read()
imgs = json.loads(re.search(r'imgs := (\[.*?\]);', src).group(1)); odds = json.loads(re.search(r'odds := (\[.*?\]);', src).group(1))
points = [[Fr(x) for x in m.split(', ')] for m in re.findall(r'P := \[Rationals\(\) \| (.*?)\];', src)]
def run(P):
    Ec, Ac, Bc = P[0:6], P[6:12], P[12:18]; lam, c2, c3, c4, yy = P[18:23]; cs = [1, c2, c3, c4]
    def valat(co, k):
        m = len(co) - 1
        if k == 1: return co[m]
        if k == 2: return co[0]
        mu = 1 if k == 3 else lam
        return sum(co[j] * mu ** (m - j) for j in range(m + 1))
    def syndiv(co, k):
        m = len(co) - 1
        if k == 1: return co[:m], co[m]
        if k == 2: return co[1:], co[0]
        mu = 1 if k == 3 else lam
        g = [co[0]]
        for j in range(1, m): g.append(co[j] + mu * g[-1])
        return g, co[m] + mu * g[-1]
    def sq(co):
        m = len(co) - 1
        if m == 4:
            g0, g1, g2, g3, g4 = co
            return [g1*(4*g0*g2 - g1**2) - 8*g0**2*g3, (4*g0*g2 - g1**2)**2 - 64*g0**3*g4, g3*(4*g4*g2 - g3**2) - 8*g4**2*g1, (4*g4*g2 - g3**2)**2 - 64*g4**3*g0]
        if m == 2: return [co[1]**2 - 4*co[0]*co[2]]
        return []
    eqs = []
    for k in range(4):
        v = [valat(Ec, k + 1), valat(Ac, k + 1), valat(Bc, k + 1)]
        eqs += [v[m] - cs[k] * imgs[k][m] for m in range(3)]
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            co = [Ec[n] + i * Ac[n] + j * Bc[n] for n in range(6)]
            for k in range(4):
                if [i, j] in odds[k]:
                    co, r = syndiv(co, k + 1); eqs.append(r)
            eqs += sq(co)
    eqs.append(yy * lam * (lam - 1) * c2 * c3 * c4 - 1)
    return len(eqs), sum(1 for e in eqs if e != 0)
print('Written by an AI model (g1f), not read by a person. Output of ctrl_local.py.')
for name, P in zip(('positive', 'negative (alpha + t^5)', 'negative (lam = 2)'), points):
    print('%-24s equations %d, nonzero %d' % (name, *run(P)))
