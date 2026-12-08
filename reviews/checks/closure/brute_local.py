# Written with Claude (an AI model). Independent lower bound of local images by random p-adic sampling with PARI
# p-adic square roots; every sampled class must lie in sel.local_image (else the disc code over-rejects).
import sys, random, json
sys.path.insert(0, '.')
import cypari2
pari = cypari2.Pari()
from sel import forms_tau, local_image
random.seed(7)
def cls_pari(u, p):
    vu = int(pari.valuation(u, p)); unit = u / pari(p)**vu
    sq = bool(pari.issquare(unit)) or bool(pari.issquare(-unit))
    return (vu % 2, 0 if sq else 1)
def sample_image(fl, p, n, K=40):
    PREC = 80; found = set(); hits = 0
    for _ in range(n):
        # random primitive pair; bias towards small p-adic distance to interesting points by mixing digit lengths
        k = random.choice([1, 2, 3, 5, 8, 12, 20])
        t1 = random.randrange(p**k); t2 = random.randrange(p**k)
        if random.random() < 0.3: t2 *= p**random.randint(1, 4)
        if t1 % p == 0 and t2 % p == 0: continue
        tup = []; ok = True
        for (a, b), (c, d) in fl:
            X = a*t1 + b*t2; Y = c*t1 + d*t2; C = X*X + Y*Y
            if C == 0: ok = False; break
            Cp = pari(C) + pari(f"O({p}^{PREC})")
            if not pari.issquare(Cp): ok = False; break
            w = pari.sqrt(Cp)
            u1 = w + X; u2 = -w + X
            u = u1 if pari.valuation(u1, p) <= pari.valuation(u2, p) else u2
            tup.append(cls_pari(u, p))
        if ok: found.add(tuple(tup)); hits += 1
    return found, hits
if __name__ == '__main__':
    cases = json.loads(sys.argv[1]); n = int(sys.argv[2])
    names = ['C1','C2','C3','C4','W']
    tot_missing = 0
    for r, s, p in cases:
        s1, s2 = r*r - s*s, 2*r*s
        F = forms_tau(s1, s2); fl = [F[k] for k in names]
        img, und = local_image(fl, p)
        smp, hits = sample_image(fl, p, n)
        # closure of the sample under common unit scaling is automatic (random primitive pairs)
        missing = smp - img
        tot_missing += len(missing)
        print(f"tau=({r},{s}) p={p}: disc image {len(img)} (undet {und}), sampled {len(smp)} classes from {hits} points, "
              f"sampled-not-in-disc {len(missing)}, disc-not-sampled {len(img - smp)}", flush=True)
    print("TOTAL sampled classes missing from disc images:", tot_missing)
