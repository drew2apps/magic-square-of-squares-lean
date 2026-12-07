# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/beyond/analyze_E.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r28 (AI-written, unreviewed): analyse bF_E.txt. Tests (1) own = Q * (-1)^(sum e/2 over p = 5 mod 8) == G-twist;
(2) which simple symbol decides s0 in Sel. Usage: python3 -I analyze_E.py bF_E.txt"""
import sys, ast
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
rows = []
for line in open(sys.argv[1]):
    if not line[0].isdigit(): continue
    r, s, rest = line.split(' ', 2); D = ast.literal_eval(rest[:rest.rindex('}')+1]); rows.append((int(r), int(s), D))
tw_ok = tw_n = 0; feat = {}
for r, s, D in rows:
    fN = {int(a): int(b) for a, b in (x.split('^') for x in D['N'].split('*'))}
    five = {p: e for p, e in fN.items() if p % 8 == 5}; d = D['d']
    if D.get('s0_in'):
        G = -1 if s % 8 == 4 else 1; tw = (-1) ** sum(e // 2 for e in five.values())
        tw_n += 1; tw_ok += D['own'] == G * tw
    # candidate decider for s0 in Sel: product over p = 5 mod 8 of (d/p)? all (d/p) = 1?
    k1 = all(leg(d, p) == 1 for p in five); k2 = 1
    for p in five: k2 *= leg(d, p)
    k3 = all(leg(p, q) == 1 for p in five for q in fN if q % 8 == 1 and fN[q] % 2)
    key = (D['s0_in'], 'all (d/p)=1', k1, 'prod (d/p)', k2, 'all (p/q)=1 for q|d', k3)
    feat[key] = feat.get(key, 0) + 1
print('own == (-1)^(s/4) * (-1)^(sum e_p/2, p = 5 mod 8):', tw_ok, 'of', tw_n)
for k, v in sorted(feat.items(), key=str): print(k, v)
