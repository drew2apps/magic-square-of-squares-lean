# Written with Claude (an AI model). The degenerate points x = 0, infinity of F_tau give, on each route curve, a point
# defined for every tau (a section of the family). For each closure: is that section, modulo torsion, k times the
# generator G?  k^2 = hhat(section) / hhat(G) (PARI ellheight, numerical; k = 0 means the section is torsion).
import os, sys, json, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import route, ainv, params
from routes2 import route2
P = cypari2.Pari(); P.allocatemem(2 * 10 ** 9, silent=True)
mw = json.load(open('mw.json')); w2 = json.load(open('wdm2.json')); w3 = json.load(open('wdm3.json'))
rows = []
def doit(name, r, s, ai, G, pts):
    E = P.ellinit([0, ai[0], 0, ai[1], ai[2]]); hG = P.ellheight(E, [G[0], G[1]])
    out = []
    for Q in pts:
        assert P.ellisoncurve(E, Q)
        out.append(round(float(P.ellheight(E, Q) / hG), 6))
    print(name, (r, s), 'hhat(section)/hhat(G) =', out, flush=True); rows.append((name, r, s, out))
for key, rec in mw.items():
    if rec.get('rank') != 1: continue
    name, rs = key.split(); r, s = map(int, rs.split(',')); s1, s2, A, B, N, M = params(r, s)
    ai = ainv(route(name, r, s)['es'])
    G = [P(rec['gens'][0][0]), P(rec['gens'][0][1])]
    if name == 'E1': pts = [[0, 0]]                                  # x = 0 -> X = 0 (2-torsion)
    if name == 'E3': pts = [[2 * s1 * s1, 4 * s1 * s1 * (r * r + s * s)]]   # x = 0 <-> z = 1 -> X = 2 s1^2
    if name == 'H12': pts = [[0, A ** 3 * B ** 3]]
    doit(name, r, s, ai, G, pts)
for rec in w2:
    name = rec['route']; r, s = rec['tau']; rt = route2(name, r, s); ai = rt['ainv']
    d, c1, b, a = rt['R']
    pt = [0, a * N_ if False else None]
    E = P.ellinit([0, ai[0], 0, ai[1], ai[2]])
    pts = [list(q) for q in P.ellordinate(E, 0)] if False else [[0, y] for y in P.ellordinate(E, 0)][:1]
    doit(name, r, s, ai, [P(rec['G'][0]), P(rec['G'][1])], pts)
for rec in w3:
    r, s = rec['tau']
    print(rec['route'], (r, s), 'G has X = k/2, the image of the degenerate points (u = +-1, x = 0, infinity)')
