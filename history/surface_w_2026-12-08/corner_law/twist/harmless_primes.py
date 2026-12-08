# Written with Claude (an AI model). push4_twist: the descent using ONLY primes l < G at which, by Lemma P, every fibre
# is locally soluble (l odd, l not dividing k, k or 2k a square mod l). No local kill is possible; any empty Selmer set
# is produced by the global pruning (reciprocity) alone.
import sys, json
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, taus_upto, build_cands
from sel_review import local_image
from sympy import primerange, legendre_symbol
k = int(sys.argv[1]); R = int(sys.argv[2]); G = int(sys.argv[3]); out = sys.argv[4]
pi = pi_of_k(k)
ls = [l for l in primerange(3, G) if k % l and (legendre_symbol(k % l, l) == 1 or legendre_symbol((2*k) % l, l) == 1)]
print('k', k, 'harmless primes used:', ls, flush=True)
with open(out, 'w') as fh:
    for r, s in taus_upto(R):
        s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        imgs = []; insol = []
        for l in ls:
            img, und = local_image(fl, l)
            if und: continue
            if not img: insol.append(l)
            imgs.append((l, img))
        cands, n0 = build_cands(fl, imgs)
        fh.write(json.dumps(dict(k=k, tau=[r, s], s=[s1, s2], nsel=len(cands), insol=insol, nprimes=len(imgs))) + '\n'); fh.flush()
