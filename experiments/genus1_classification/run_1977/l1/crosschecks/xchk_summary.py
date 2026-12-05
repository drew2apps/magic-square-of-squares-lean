#!/usr/bin/env python3
"""RUN_1977 cross-checks: summary of the 20 slopes at p = 67108859 (seed 7) against certs_1977, and REF17's tables.
Written by an AI model, not read by a person.  usage: xchk_summary.py XCHK_DIR CERT_DIR"""
import sys, os, json
X, Cd = sys.argv[1:3]; slopes = open(os.path.join(X, 'slopes20.txt')).read().split(); eq = 0
for c in slopes:
    A = json.load(open(os.path.join(X, 'lc_p67108859_c%s.json' % c))); B = json.load(open(os.path.join(Cd, 'pencil_c%s.json' % c)))
    ok = A['verdict'] == 'CERTIFIED' and A['lower_bounds'] == B['lower_bounds'] and A['modp']['D_p'] == 27184 and A['modp'].get('nonspecial_degree_modp') == 0
    eq += ok
    print('slope %5s: p %d verdict %s D_p %d nonspecial %s; lower bounds equal to certs_1977: %s' % (c, A['p'], A['verdict'], A['modp']['D_p'], A['modp'].get('nonspecial_degree_modp'), A['lower_bounds'] == B['lower_bounds']))
print('%d of %d slopes: CERTIFIED at p = 67108859 with the same lower bounds as certs_1977 and no non-special root' % (eq, len(slopes)))
for c in slopes[:10]:
    t = open(os.path.join(X, 'ref17_c%s.txt' % c)).read().strip().splitlines()
    print('ref17 slope %5s: %s' % (c, t[-1][:160] if t else '(empty)'))
