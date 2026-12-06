#!/usr/bin/env python3
"""Written by an AI model (ft), not read by a person.

Kill test for the recount (does PARI really leave these curves at 3?): PARI 2.17.4's ellrank on the closing curves
whose upper rank bound 1 the census takes from Magma (and Fisher's Theta_4), and on every curve of their rational
isogeny class (ellisomat), in the pinned environment. Controls: closing curves where the census records PARI [1, 1]
(must give 1 on the curve). If any curve of the five classes gets an upper bound 1 from PARI, the recount's
"Magma + Theta_4 only" is wrong for it.

    SYMPY_GROUND_TYPES=gmpy python3 pari_bounds.py      (in ft/, with ft/venv active; needs cypari2)
"""
import os, sys, json, time
import cypari2

pari = cypari2.Pari()
pari.allocatemem(10 ** 9)
pari.default('nbthreads', 1)
FT = os.path.dirname(os.path.abspath(__file__))
G = os.path.abspath(os.path.join(FT, '..'))  # scripts/census/g1_full (this file: scripts/census/g1_full/rerun_0_8_4/)
if '--root' in sys.argv:  # a checkout of the repository
    G = os.path.join(os.path.abspath(sys.argv[sys.argv.index('--root') + 1]), 'scripts', 'census', 'g1_full')

cl = {}
for l in open(os.path.join(G, 'closing_curves_192.tsv'), encoding='utf-8'):
    if l.startswith('#') or l.startswith('row\t') or not l.strip():
        continue
    w = l.rstrip('\n').split('\t')
    cl[(w[4], w[5])] = json.loads(w[6])

targets = [('72,65', 'E+'), ('760,39', 'E+'), ('920,129', 'E+'), ('945,248', 'E+'), ('631,71', 'D1')]
controls = [('91,60', 'E+'), ('209,120', 'E-'), ('15,8', 'E04'), ('119,79', 'D1')]


def bounds(model, seed=1):
    pari.setrand(seed)
    E = pari.ellinit(model)
    r = pari.ellrank(E)
    return int(r[0]), int(r[1])


for label, keys in (('TARGET', targets), ('CONTROL', controls)):
    for key in keys:
        model = cl[key]
        t0 = time.time()
        E = pari.ellinit(model)
        Em = pari.ellminimalmodel(E)
        iso = pari.ellisomat(Em)
        curves = iso[0]
        out = []
        for i in range(len(curves)):
            c = curves[i][0]   # [a4, a6] of a short model (ellisomat: [L, M], L[i] = [[a4, a6], phi, phihat])
            try:
                lo, hi = bounds(pari.ellinit(c))
                out.append('%d:[%d,%d]' % (i, lo, hi))
            except cypari2.PariError as e:
                out.append('%d:error' % i)
        own = bounds(model)
        print('%s %s %s: on the closing curve [%d, %d]; isogeny class (%d curves, ellisomat): %s; min upper bound %s (%.1f s)' % (
            label, key[1], key[0], own[0], own[1], len(curves), ' '.join(out),
            min([int(x.split(',')[1].rstrip(']')) for x in out if 'error' not in x] + [own[1]]), time.time() - t0), flush=True)
