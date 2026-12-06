#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

A check, not used by any closure: PARI's conductor, root number and lfun(E,1) on each curve certified in
rank0_lvalue.jsonl, against the record (N, w = +1, and L(E,1) inside the certified interval to 1e-6).  Needs cypari2.
usage: python3 -I -B experiments/census/second_programs/rank0_lvalue_pari.py [--write]   (output rank0_lvalue_pari.txt)
"""
import json
import os
import sys
import time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'rank0_lvalue_pari.txt')


def main():
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(2 * 10 ** 9)
    L = ['# Written by an AI model (h18, run 18), not read by a person. rank0_lvalue_pari.py: PARI (a check, not used)',
         '# against each record of rank0_lvalue.jsonl.']
    ok = 0; n = 0
    for l in open(os.path.join(HERE, 'rank0_lvalue.jsonl')):
        r = json.loads(l); n += 1; t = time.time()
        E = pari.ellminimalmodel(pari.ellinit(r['model']))
        N = int(pari.ellglobalred(E)[0]); w = int(pari.ellrootno(E))
        Lv = float(pari.lfun(pari.lfuncreate(E), 1))
        lo, hi = float(Fr(r['L_y1'][0])), float(Fr(r['L_y1'][1]))
        agree = N == r['N'] and w == r['w_fricke'] and lo - 1e-6 <= Lv <= hi + 1e-6
        ok += agree
        L.append('%d,%d %s N = %d (PARI %s), w = %d, PARI lfun(E,1) = %.9f, record [%s, %s]: %s' % (
            r['pair'][0], r['pair'][1], r['curve'], r['N'], 'same' if N == r['N'] else 'DIFFERENT', w, Lv,
            r['L_y1'][0], r['L_y1'][1], 'agree' if agree else 'DISAGREE'))
        print(L[-1], '%.0f s' % (time.time() - t), flush=True)
    L.append('PARI agrees with %d of %d records' % (ok, n))
    text = '\n'.join(L) + '\n'
    if '--write' in sys.argv:
        open(OUT, 'w').write(text)
    print(L[-1])


if __name__ == '__main__':
    main()
