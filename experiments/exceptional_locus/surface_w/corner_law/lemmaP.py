# Written with Claude (an AI model). push4_twist Lemma P: the four "degenerate" (t1:t2) = (1:0), (0:1), (1:1), (1:-1)
# give l-adic points of the twisted fibre F_T^k whenever k or 2k is a square in Q_l (values of the five forms below).
# Consequence: a fibre can fail to have an l-adic point only at l | k or at l = +-1 (mod 8) with (k/l) = -1 (and never
# at 2 or infinity, since k = 1 mod 8 > 0). The census (kill_primes.py) is checked against this.
# Release 0.9.2 (R092): Lemma P against the killing primes: the four degenerate (t1:t2) and the primes at which a
# fibre can lack a local point. Supports the LEDGER row "The corner law, the twisted surfaces W_k and Lemma P"
# (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, glob
sys.path.insert(0, '.')
import sympy as sp
from twist_sel import forms_twist
s1, s2, c, d = sp.symbols('s1 s2 c d')
fl = forms_twist(s1, s2, (c, d))
for pt in [(1, 0), (0, 1), (1, 1), (1, -1)]:
    vals = [sp.factor(sp.expand((a*pt[0] + b*pt[1])**2 + (e*pt[0] + f*pt[1])**2)) for (a, b), (e, f) in fl]
    print(pt, vals, '(c^2 + d^2 = k, s1^2 + s2^2 = k N(tau)^2/content^2)')
bad = 0; tot = 0
for f in glob.glob('census_k*.jsonl'):
    for x in open(f):
        r = json.loads(x)
        if r['insol']:
            l = r['insol'][0]; k = r['k']; tot += 1
            if k % l == 0: continue
            if not (l % 8 in (1, 7) and sp.legendre_symbol(k % l, l) == -1): bad += 1
print('census local kills checked against Lemma P:', tot, 'kills,', bad, 'at a prime not allowed by Lemma P')
