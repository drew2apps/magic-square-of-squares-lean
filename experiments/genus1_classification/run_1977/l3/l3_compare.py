#!/usr/bin/env python3
"""L3: compare L3's 20 line certificates with G1E's certs_1977 (lower bounds, D_p, mod-p orders, verdicts).
Written by an AI model, not read by a person.  usage: l3_compare.py L3_OUT_DIR G1E_CERT_DIR"""
import sys, os, json
a_dir, b_dir = sys.argv[1:3]; n = same = 0
for f in sorted(os.listdir(a_dir), key=lambda s: (len(s), s)):
    if not (f.startswith('l3_c') and f.endswith('.json')): continue
    c = f[4:-5]; A = json.load(open(os.path.join(a_dir, f))); B = json.load(open(os.path.join(b_dir, 'pencil_c%s.json' % c)))
    ok = (A['lower_bounds'] == B['lower_bounds'] and A['sum_lower_bounds'] == B['sum_lower_bounds']
          and A['modp']['D_p'] == B['modp']['D_p'] and A['modp']['ord_gcd_modp'].get('x=0') == B['modp']['ord_gcd_modp'].get('x=0')
          and {k: v for k, v in A['modp']['ord_gcd_modp'].items() if k != 'inf'} == B['modp']['ord_gcd_modp']
          and A['modp']['ord_inf'] == B['modp']['ord_inf'] and A['verdict'] == B['verdict'] == 'CERTIFIED')
    n += 1; same += ok
    print('slope %5s: L3 %s sum %d D_p %d (p %d) | G1E %s sum %d D_p %d (p %d) | %s' % (c, A['verdict'], A['sum_lower_bounds'],
          A['modp']['D_p'], A['p'], B['verdict'], B['sum_lower_bounds'], B['modp']['D_p'], B['p'], 'EQUAL' if ok else 'DIFFERENT'))
print('%d lines compared, %d equal (all 13 lower bounds, sum, D_p, mod-p orders at the 12 points and infinity, verdict)' % (n, same))
