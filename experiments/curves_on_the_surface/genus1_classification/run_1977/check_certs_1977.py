"""Written by an AI model (I25, the integrator of release 0.8.5), not read by a person.

check_certs_1977.py -- a plain-Python tally of the 1977 certificates in l1/certs_1977.tar.xz, read from the archive
without extracting it (no G1E code is imported; standard library only).

Checks: the archive holds exactly the files of l1/certs_1977.sha256, with those sha256; one certificate per line of
../lines_1977.txt (slope, index, line (c, 5 - 2c), the pencil point (2, 5)); verdict CERTIFIED; no general-position
problem; the two lower bounds at each of the 13 special points equal, their sum = the mod-p homogeneous gcd degree
D_p = 27184, the mod-p gcd order at each point = the lower bound there, non-special degree 0; one multiplicity
pattern; one sha256 triple (tensors, line_cert.py, g1e_lib.py), equal to the repository's files; the prime and the
seed of G1E's defaults. A certificate made by G1E's own code is checked here only for consistency: this script does
not recompute anything (that is what line_cert.py, L3 and REF17's program do).

    python3 -I -B check_certs_1977.py              # ... ALL CHECKS PASS (a few seconds)
    python3 -I -B check_certs_1977.py --negative   # five corrupted copies in memory: each must be caught
"""
import copy, hashlib, io, json, os, sys, tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
G1E = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(G1E)))
ARCHIVE = os.path.join(HERE, 'l1', 'certs_1977.tar.xz')
SHALIST = os.path.join(HERE, 'l1', 'certs_1977.sha256')
TENSORS = os.path.join(ROOT, 'experiments', 'curves_on_the_surface', 'round17', 'round17_tensor_scan', 'new24_exact.json')
PATTERN = (5, 5, 295, 2539, 2539, 2539, 2539, 2565, 2809, 2809, 2809, 2809, 2922)
POINTS = {'x=0', 'y=0', 'x=1', 'y=1', 'x=-1', 'y=-1', 'x+y=0', 'x+y=2', 'x+y=-2', 'alpha=0', 'alpha=beta',
          'alpha=-beta', 'inf'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load():
    raw = {}
    with tarfile.open(ARCHIVE, 'r:xz') as tf:
        for m in tf.getmembers():
            if m.isfile():
                raw[os.path.basename(m.name)] = tf.extractfile(m).read()
    return raw


def lines_list():
    out = {}
    for ln in open(os.path.join(G1E, 'lines_1977.txt'), encoding='utf-8'):
        if ln[0].isdigit():
            i, c, c1, c0 = (int(v) for v in ln.split())
            out[c] = (i, c1, c0)
    return out


def check(raw, shalist, lines, repo_shas):
    errs = []
    if set(raw) != set(shalist):
        errs.append('file names differ from the sha256 list: %d vs %d' % (len(raw), len(shalist)))
    for fn, b in raw.items():
        if fn in shalist and sha(b) != shalist[fn]:
            errs.append('%s: sha256 differs from the list' % fn)
    if len(raw) != len(lines):
        errs.append('%d certificates for %d lines' % (len(raw), len(lines)))
    seen, triples, patterns = set(), set(), {}
    for fn, b in sorted(raw.items()):
        j = json.loads(b)
        c = j['slope']
        if fn != 'pencil_c%d.json' % c:
            errs.append('%s: name and slope %s differ' % (fn, c))
        if c not in lines:
            errs.append('%s: slope %s not in lines_1977.txt' % (fn, c)); continue
        i, c1, c0 = lines[c]
        if j['index'] != i or list(j['line']) != [c1, c0] or c1 != c or c0 != 5 - 2 * c or list(j['pencil_O']) != [2, 5]:
            errs.append('%s: index / line / pencil point differ from lines_1977.txt' % fn)
        seen.add(c)
        if j['verdict'] != 'CERTIFIED' or j['general_position_problems']:
            errs.append('%s: verdict %s, general position %s' % (fn, j['verdict'], j['general_position_problems']))
        if j['p'] != 67108763 or j['seed'] != 20261202:
            errs.append('%s: prime or seed not G1E\'s defaults' % fn)
        lb, mp = j['lower_bounds'], j['modp']
        if set(lb) != POINTS:
            errs.append('%s: special points %s' % (fn, sorted(lb)))
        vals = []
        for nm in sorted(lb):
            a, b2 = (int(v) for v in lb[nm])
            if a != b2:
                errs.append('%s: lower bounds of R01, R02 differ at %s' % (fn, nm))
            vals.append(min(a, b2))
            o = mp['ord_inf'] if nm == 'inf' else mp['ord_gcd_modp'].get(nm)
            if o is None or int(o) != min(a, b2):
                errs.append('%s: mod-p gcd order %s at %s, lower bound %d' % (fn, o, nm, min(a, b2)))
        s = sum(vals)
        if s != int(j['sum_lower_bounds']) or s != int(mp['D_p']) or s != 27184:
            errs.append('%s: sum %d, stated sum %s, D_p %s' % (fn, s, j['sum_lower_bounds'], mp['D_p']))
        if int(mp.get('nonspecial_degree_modp', -1)) != 0:
            errs.append('%s: non-special degree of the mod-p gcd %s' % (fn, mp.get('nonspecial_degree_modp')))
        patterns[tuple(sorted(vals))] = patterns.get(tuple(sorted(vals)), 0) + 1
        triples.add((j['sha256_tensors'], j['sha256_line_cert'], j['sha256_g1e_lib']))
    if seen != set(lines):
        errs.append('lines without a certificate: %s' % sorted(set(lines) - seen)[:10])
    if patterns != {PATTERN: len(lines)}:
        errs.append('multiplicity patterns: %s' % patterns)
    if triples != {repo_shas}:
        errs.append('sha256 triples %s, repository files %s' % (sorted(triples), repo_shas))
    return errs, patterns, triples


def main():
    raw = load()
    shalist = {}
    for ln in open(SHALIST, encoding='utf-8'):
        h, fn = ln.split()
        shalist[fn] = h
    lines = lines_list()
    repo = (sha(open(TENSORS, 'rb').read()), sha(open(os.path.join(G1E, 'line_cert.py'), 'rb').read()),
            sha(open(os.path.join(G1E, 'g1e_lib.py'), 'rb').read()))
    if '--negative' in sys.argv:
        caught = 0
        some = sorted(raw)[17]
        def mutate(f):
            r = dict(raw); j = json.loads(r[some]); f(j); r[some] = json.dumps(j).encode(); return r
        cases = [
            ('a lower bound lowered by 1', lambda j: j['lower_bounds'].__setitem__('alpha=0', [294, 294])),
            ('verdict changed', lambda j: j.__setitem__('verdict', 'FAIL')),
            ('a non-special factor', lambda j: j['modp'].__setitem__('nonspecial_degree_modp', 2)),
            ('another line_cert.py', lambda j: j.__setitem__('sha256_line_cert', '0' * 64)),
        ]
        for name, f in cases:
            r = mutate(f)
            errs, _, _ = check(r, {k: (sha(v) if k == some else shalist[k]) for k, v in r.items()}, lines, repo)
            print('  control %-28s caught: %s' % (name, bool(errs))); caught += bool(errs)
        r = dict(raw); del r[some]
        errs, _, _ = check(r, shalist, lines, repo)
        print('  control %-28s caught: %s' % ('a certificate missing', bool(errs))); caught += bool(errs)
        print('%d of 5 controls caught' % caught)
        sys.exit(0 if caught == 5 else 1)
    errs, patterns, triples = check(raw, shalist, lines, repo)
    print('archive %s: %d files; sha256 list %d entries; lines_1977.txt %d lines' % (
        os.path.relpath(ARCHIVE, HERE), len(raw), len(shalist), len(lines)))
    print('multiplicity patterns: %s' % {k: v for k, v in patterns.items()})
    print('sha256 triples (tensors, line_cert.py, g1e_lib.py): %s; equal to the repository files: %s' % (
        [tuple(t[:8] for t in tr) for tr in triples], triples == {repo}))
    for e in errs[:20]:
        print('  ERROR', e)
    print('ALL CHECKS PASS' if not errs else 'FAILED (%d errors)' % len(errs))
    sys.exit(0 if not errs else 1)


if __name__ == '__main__':
    main()
