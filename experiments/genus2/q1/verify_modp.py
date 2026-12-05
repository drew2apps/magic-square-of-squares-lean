"""Written by an AI model (g2), not read by a person.
EVIDENCE ONLY (computations modulo a prime, no lifting lemma): verify2.py's system (phi unknowns, odd points with
|v_P| >= 2 first, auxiliary q for quartic quotients) reduced modulo p; UNIT mod p, or per-minor Rabinowitsch (image
not a line) UNIT mod p.  A NONUNIT verdict here is a lead to be lifted to Q, not a curve."""
import sys, json, itertools, time
sys.argv_saved = list(sys.argv)
import verify2
from configs import AV
from sage.all__sagemath_singular import GF, PolynomialRing

def run(d, vsets, p):
    verdicts = []; case = 0
    while True:
        R, eqs, M, nc = verify2.build(d, vsets, case)
        names = list(R.variable_names()) + ['ww']
        Rp = PolynomialRing(GF(p), names, order='degrevlex')
        E = [Rp(e) for e in eqs]
        if Rp.ideal(E).is_one():
            verdicts.append('UNIT')
        else:
            ww = Rp.gens_dict()['ww']; bad = None
            for cols in itertools.combinations(range(d + 1), 3):
                mnr = Rp(M.matrix_from_columns(list(cols)).det())
                if mnr == 0: continue
                if not Rp.ideal(E + [ww * mnr - 1]).is_one():
                    bad = 'NONUNIT(minor %s)' % (cols,); break
            verdicts.append(bad or 'UNIT-AFTER-RANK')
        case += 1
        if case >= nc: break
    return verdicts

if __name__ == '__main__':
    d = int(sys.argv[1]); fn = sys.argv[2]; p = int(sys.argv[3])
    data = json.load(open(fn))
    sel = range(len(data)) if len(sys.argv) < 5 else [int(x) for x in sys.argv[4].split(',')]
    print('Written by an AI model (g2), not read by a person. verify_modp.py d=%d %s p=%d (EVIDENCE ONLY)' % (d, fn, p)); sys.stdout.flush()
    for k in sel:
        key, inv = data[k]
        vsets = [AV[i] for i in key]
        t0 = time.time()
        v = run(d, vsets, p)
        print('config %d (b, r, g) = %s: %s  [%.1f s]  %s' % (k, inv, v, time.time() - t0, [sorted(vs) for vs in vsets])); sys.stdout.flush()
