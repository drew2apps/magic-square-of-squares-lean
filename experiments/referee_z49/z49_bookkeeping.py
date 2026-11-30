import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# Combine X7's residual list (round 12 + X7-M8 + X7-C54/C65) with round 13b's list, one-to-one by support.
import re, sys
B = str(_I16A_ROOT) + '/'
files = {'r12': B + 'experiments/research-pairing/seven_cyclotomic/residual_k6_l6_round12.txt',
         'x7': B + 'experiments/research-pairing/x7_side_chabauty/residual_k6_l6_x7.txt',
         'r13b': B + 'experiments/research-pairing/seven_goal_eliminations/residual_k6_l6_round13b.txt'}
def parse(fn):
    out = {}
    for line in open(fn):
        m = re.match(r'^(\d+) (\d+) \| (.*?) \| (.*?) \| (.*)$', line.strip())
        if not m: continue
        k, l, supp, fam, pats = m.groups()
        key = (int(k), int(l), supp.strip())
        pd = {}
        for part in pats.split(';'):
            part = part.strip()
            mm = re.match(r'^(\([^)]*\)):(.*)$', part)
            pd[mm.group(1)] = mm.group(2).strip()
        assert key not in out
        out[key] = (fam.strip(), pd)
    return out
D = {k: parse(v) for k, v in files.items()}
print("# Written by an AI model (z49), not read by a person.")
for k, v in D.items():
    print(k, ": supports listed", len(v), "; with an OPEN pattern:", sum(1 for s in v.values() if any(t.startswith('OPEN') for t in s[1].values())))
assert set(D['r12']) == set(D['x7']) and set(D['r13b']) <= set(D['r12'])
openp = lambda st: st.startswith('OPEN')
side = [key for key, (fam, pd) in D['r12'].items() if 'side' in fam and any(openp(t) for t in pd.values())]
print("round-12 open side supports:", len(side))
# X7: which round-12 open patterns did X7 close, and by what
x7closed = {}
for key in D['r12']:
    fam, pd12 = D['r12'][key]; _, pdx = D['x7'][key]
    for pat, st in pd12.items():
        if openp(st) and not openp(pdx[pat]):
            x7closed.setdefault(key, []).append((pat, pdx[pat]))
        if not openp(st): assert not openp(pdx[pat]), (key, pat)
print("X7 changed patterns on", len(x7closed), "supports, all side:", all('side' in D['r12'][k][0] for k in x7closed),
      "; equals the set of open side supports:", set(x7closed) == set(side))
x7open = [key for key, (fam, pd) in D['x7'].items() if any(openp(t) for t in pd.values())]
print("X7 residual: open supports", len(x7open), "; of which side:", sum('side' in D['x7'][k][0] for k in x7open),
      "; interior:", sum('interior' in D['x7'][k][0] for k in x7open), "; 2b:", sum(D['x7'][k][0] == '2b' for k in x7open))
# consistency of X7 vs 13b on the e3 = -1 patterns of side supports: X7-M8 vs 7G-M-1a
agree = True
for key in side:
    for pat, st in D['r13b'][key][1].items():
        sx = D['x7'][key][1][pat]
        if 'X7-M8' in sx and '7G-M-1a' not in st: agree = False; print("  mismatch", key, pat, sx, st)
        if '7G-M-1a' in st and 'X7-M8' not in sx: agree = False; print("  mismatch", key, pat, sx, st)
        if 'OPEN-side' in st and not ('X7-C54' in sx or 'X7-C65' in sx): agree = False; print("  mismatch", key, pat, sx, st)
print("side patterns: X7-M8 closures == 7G-M-1a closures, and 13b's OPEN-side(mu=+3) == X7-C54/C65 closures:", agree)
r13open = [key for key, (fam, pd) in D['r13b'].items() if any(openp(t) for t in pd.values())]
print("13b residual: supports listed", len(D['r13b']), "; open", len(r13open), "; side:", sum('side' in D['r13b'][k][0] for k in r13open))
missing = [k for k in D['r12'] if any(openp(t) for t in D['r12'][k][1].values()) and k not in D['r13b']]
print("round-12 open supports absent from 13b's list (closed by 13b):", len(missing), "; any side:", any('side' in D['r12'][k][0] for k in missing))
# combined: open in both
comb = []
for key in r13open:
    fam, pd = D['r13b'][key]
    pdx = D['x7'][key][1]
    pats = [pat for pat, st in pd.items() if openp(st) and openp(pdx[pat])]
    if pats: comb.append((key, fam, pats))
    elif 'side' not in fam: print("  support open in 13b but all its 13b-open patterns closed in X7:", key)
print("COMBINED (X7 and 13b both hold): open supports", len(comb), "; side", sum('side' in c[1] for c in comb),
      "; interior", sum('interior' in c[1] for c in comb), "; 2b", sum(c[1] == '2b' for c in comb))
print("  every combined-open support is open in X7's list:", all(c[0] in x7open for c in comb))
print("  by k + l:", sorted(set(c[0][0] + c[0][1] for c in comb)), "; with k + l <= 7:", [c[0] for c in comb if c[0][0] + c[0][1] <= 7])
print("  open sign patterns in the combined list:", sum(len(c[2]) for c in comb))
with open(__import__('os').environ.get('Z49_OUT', str(_I16A_HERE) + '/residual_k6_l6_combined_z49.txt'), 'w') as fh:
    fh.write("Written by an AI model (z49), not read by a person.\n")
    fh.write("Supports (k, l <= 6) open in BOTH x7/residual_k6_l6_x7.txt and seven_goal_eliminations/residual_k6_l6_round13b.txt,\n")
    fh.write("i.e. the residual if X7-M8, X7-C54, X7-C65 (tier D, reviewed z49) and round 13b (tier D, review z47) all hold.\n")
    fh.write("Columns: k l | support | family | sign patterns open in both lists\n")
    for key, fam, pats in sorted(comb):
        fh.write("%d %d | %s | %s | %s\n" % (key[0], key[1], key[2], fam, " ".join(pats)))
print("# end")
