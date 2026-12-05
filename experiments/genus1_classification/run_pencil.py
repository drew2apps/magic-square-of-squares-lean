"""Written by an AI model (g1e), not read by a person.

run_pencil.py -- run line_cert.py on the lines of the pencil through O = (2, 5) (chart x, y), with integer slopes.

The pencil: L_c : y = c (x - 2) + 5, i.e. c1 = c, c0 = 5 - 2c.  O = (2, 5) lies on none of the 13 special lines
(x = 2, y = 5, x + y = 7, y - x = 3 are not special values).  The slopes are taken in the order
2, -2, 3, -3, 4, -4, ...; a slope is skipped if L_c is not in general position (line_cert.general_position:
slope 0, +-1, or L_c through a point common to two special lines); the first N good slopes form the list.

usage:
  python3 run_pencil.py list N                      print the first N good slopes (and the skipped ones)
  python3 run_pencil.py run N SHARD NSHARDS OUTDIR  certify every line of the list with index = SHARD mod NSHARDS,
                                                    one JSON per line (OUTDIR/pencil_c<c>.json); existing JSONs
                                                    with verdict CERTIFIED are skipped (restartable)
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1e_lib as L  # noqa: E402
import line_cert as LC  # noqa: E402

O = (2, 5)


def slopes(n):
    good, bad = [], []
    k = 2
    while len(good) < n:
        for c in (k, -k):
            if len(good) >= n:
                break
            c1, c0 = c, O[1] - c * O[0]
            if LC.general_position(c1, c0):
                bad.append(c)
            else:
                good.append(c)
        k += 1
    return good, bad


def main():
    if sys.argv[1] == 'list':
        good, bad = slopes(int(sys.argv[2]))
        print('first %d good slopes: %s ... %s' % (len(good), good[:10], good[-5:]))
        print('skipped slopes (not in general position): %s' % bad)
        print('max |c| = %d' % max(abs(c) for c in good))
        return
    assert sys.argv[1] == 'run'
    n, shard, nsh, outdir = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    os.makedirs(outdir, exist_ok=True)
    good, bad = slopes(n)
    T = L.Tensors('pp')
    Cs = LC.make_Cs(T.nt, LC.SEED_DEFAULT)
    shas = {'sha256_tensors': LC.sha256(L.TENSORS),
            'sha256_line_cert': LC.sha256(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'line_cert.py')),
            'sha256_g1e_lib': LC.sha256(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g1e_lib.py'))}
    for idx, c in enumerate(good):
        if idx % nsh != shard:
            continue
        fn = os.path.join(outdir, 'pencil_c%d.json' % c)
        if os.path.exists(fn):
            try:
                if json.load(open(fn)).get('verdict') == 'CERTIFIED':
                    continue
            except Exception:
                pass
        c1, c0 = c, O[1] - c * O[0]
        t0 = time.time()
        rows = L.rows_on_line(T, c1, c0)
        out = LC.certify_rows(rows, c1, c0, LC.P_DEFAULT, Cs)
        out.update({'note': 'Written by an AI model (g1e), not read by a person.', 'pencil_O': O, 'slope': c,
                    'index': idx, 'seed': LC.SEED_DEFAULT, 'tensors': T.names, **shas})
        with open(fn + '.tmp', 'w') as fh:
            json.dump(out, fh, indent=1, default=str)
        os.replace(fn + '.tmp', fn)
        print('%5d c = %6d  %s  (%.0f s)' % (idx, c, out['verdict'], time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
