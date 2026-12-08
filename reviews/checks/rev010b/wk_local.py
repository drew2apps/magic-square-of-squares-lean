# Written with Claude (an AI model). rev010_B: is W_k locally soluble at the primes Lemma P leaves open
# (l | k, and l = +-1 mod 8 with (k/l) = -1)? A fibre over some tau with an l-adic point (own local_image) proves
# W_k(Q_l) != empty. Independent of push_corner's four-circle computation.
import sys, math, json
sys.path.insert(0, '.')
import mydesc
pari = mydesc.pari
def pis(k):
    q = pari.qfbsolve(pari.Qfb(1, 0, 1), k, 1)
    return [(int(v[0]), int(v[1])) for v in q]
B = int(sys.argv[1])
for k in [int(x) for x in sys.argv[2].split(',')]:
    p0, q0 = pis(k)[0]
    open_l = [l for l in mydesc.primes_of(k)] + [int(l) for l in pari.primes(int(pari.primepi(B))) if int(l) % 8 in (1, 7) and pari.kronecker(k, l) == -1]
    res = {}
    for l in open_l:
        sol = None; tried = 0
        for r in range(1, 60):
            for s in range(-r + 1, r):
                if math.gcd(r, abs(s)) != 1 or (r - s) % 2 == 0: continue
                tr, ti = r*r - s*s, 2*r*s
                s1, s2 = p0*tr - q0*ti, p0*ti + q0*tr
                im, u = mydesc.local_image(l, mydesc.fibre_forms(s1, s2, p0, q0))
                tried += 1
                if im: sol = (r, s); break
            if sol or tried > 400: break
        res[l] = (sol, tried)
    ins = [l for l, (sl, t) in res.items() if sl is None]
    print(json.dumps({'k': k, 'pi': [p0, q0], 'open primes tested': len(open_l), 'soluble witnessed': len(open_l) - len(ins),
                      'no soluble fibre found at': ins, 'examples': {str(l): res[l] for l in open_l[:6]}}), flush=True)
