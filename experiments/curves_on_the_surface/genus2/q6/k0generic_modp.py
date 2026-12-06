"""Written by an AI model (g2), not read by a person. Local mod-p run of k0generic.build (EVIDENCE).
usage: k0generic_modp.py p "K0" """
import sys, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from k0generic import build, cases
from sage.all__sagemath_singular import GF
p = int(sys.argv[1]); K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[2].split(';')]
for case, _, _, _ in cases():
    R, eqs = build(K0, case, GF(p))
    t0 = time.time(); I = R.ideal(eqs); one = I.is_one()
    print(case, 'UNIT' if one else 'dim %d' % (I.dimension() - 2), round(time.time() - t0, 1)); sys.stdout.flush()
