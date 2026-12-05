"""Written by an AI model (REV25-A), not read by a person.
REV25-A's own tally of the 1977 certificates (independent of check_certs_1977.py and collect_pencil.py):
per file: slope/index/line as in lines_1977.txt; verdict CERTIFIED; no general-position problem; the 13 lower
bounds (min over j) sum to D_p; D_p = deg_gcd_affine + ord_inf; every mod-p gcd order equals the min lower bound
at that point; non-special degree 0; the sha256 triple equals the tree's files."""
import hashlib, json, os, sys
certdir, G = sys.argv[1], sys.argv[2]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
want = (sha(os.path.join(G, '../research-pairing/round17/round17_tensor_scan/new24_exact.json')),
        sha(os.path.join(G, 'line_cert.py')), sha(os.path.join(G, 'g1e_lib.py')))
L = [l.split() for l in open(os.path.join(G, 'lines_1977.txt')) if l.strip() and not l.startswith(('#', 'Written'))]
bad = []; patterns = {}
for i, c, c1, c0 in ([int(v) for v in r] for r in L):
    d = json.load(open(os.path.join(certdir, 'pencil_c%d.json' % c)))
    lb = {k: min(int(x) for x in v) for k, v in d['lower_bounds'].items()}
    mp = d['modp']; og = dict(mp['ord_gcd_modp']); og['inf'] = mp['ord_inf']
    ok = (d['slope'] == c and d['index'] == i and d['line'] == [c1, c0] and d['verdict'] == 'CERTIFIED'
          and d['general_position_problems'] == [] and d['p'] == 67108763 and d['seed'] == 20261202
          and sum(lb.values()) == d['sum_lower_bounds'] == mp['D_p'] == mp['deg_gcd_affine'] + mp['ord_inf']
          and all(og[k] == lb[k] for k in lb) and len(lb) == 13 and mp['nonspecial_degree_modp'] == 0
          and (d['sha256_tensors'], d['sha256_line_cert'], d['sha256_g1e_lib']) == want)
    if not ok:
        bad.append(c)
    patterns[tuple(sorted(lb.items()))] = patterns.get(tuple(sorted(lb.items())), 0) + 1
print('files:', len(L), ' failing:', len(bad), bad[:10])
for pat, n in patterns.items():
    print(n, 'x', dict(pat))
print('sha triple of the tree:', [w[:8] for w in want])
