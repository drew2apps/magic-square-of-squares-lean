"""Written by an AI model (g1e), not read by a person.

collect_pencil.py -- check and collect the per-line certificates of run_pencil.py.

usage: python3 collect_pencil.py N OUTDIR [--expect-sha]
Checks for each of the first N good slopes of the pencil through O = (2, 5):
  the JSON exists; slope, line (c1, c0) = (c, 5 - 2c) and index match the list; general position recorded empty;
  verdict CERTIFIED; sum of lower bounds == D_p; the sha256 of the tensor file, line_cert.py and g1e_lib.py are the
  same in all certificates (and, with --expect-sha, equal to the files on disk now).
Prints the multiplicity table (how many lines show each pattern) and the list of failures.
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import line_cert as LC  # noqa: E402
import g1e_lib as L  # noqa: E402
import run_pencil as RP  # noqa: E402


def main():
    n, outdir = int(sys.argv[1]), sys.argv[2]
    expect = '--expect-sha' in sys.argv
    good, bad = RP.slopes(n)
    shas = set()
    fails = []
    patterns = collections.Counter()
    times = []
    for idx, c in enumerate(good):
        fn = os.path.join(outdir, 'pencil_c%d.json' % c)
        if not os.path.exists(fn):
            fails.append((c, 'missing'))
            continue
        d = json.load(open(fn))
        prob = []
        if d.get('slope') != c or d.get('index') != idx or d.get('line') != [c, RP.O[1] - c * RP.O[0]]:
            prob.append('line/index mismatch')
        if d.get('general_position_problems'):
            prob.append('general position')
        if d.get('verdict') != 'CERTIFIED':
            prob.append('verdict %s' % d.get('verdict'))
        if int(d.get('sum_lower_bounds', -1)) != int(d.get('modp', {}).get('D_p') or -2):
            prob.append('sum != D_p')
        shas.add((d.get('sha256_tensors'), d.get('sha256_line_cert'), d.get('sha256_g1e_lib')))
        if prob:
            fails.append((c, prob))
        else:
            patterns[tuple(sorted(min(int(x) for x in v) for v in d['lower_bounds'].values()))] += 1
            times.append(d.get('time_total', 0))
    print('lines in the list: %d; certified: %d; failures: %d' % (len(good), sum(patterns.values()), len(fails)))
    for f in fails[:30]:
        print('  FAIL', f)
    print('distinct (tensor, line_cert, g1e_lib) sha256 triples: %d' % len(shas))
    if expect:
        here = os.path.dirname(os.path.abspath(__file__))
        now = (LC.sha256(L.TENSORS), LC.sha256(os.path.join(here, 'line_cert.py')),
               LC.sha256(os.path.join(here, 'g1e_lib.py')))
        print('certificates made with the files on disk now: %s' % (shas == {now}))
    for pat, k in patterns.most_common():
        print('  %5d lines with special-point multiplicities %s (sum %d)' % (k, pat, sum(pat)))
    if times:
        print('time per line: min %.0f s, mean %.0f s, max %.0f s; total %.1f h' % (
            min(times), sum(times) / len(times), max(times), sum(times) / 3600))
    print('VERDICT: %s' % ('ALL %d LINES CERTIFIED' % n if not fails and len(shas) == 1 else 'NOT COMPLETE'))


if __name__ == '__main__':
    main()
