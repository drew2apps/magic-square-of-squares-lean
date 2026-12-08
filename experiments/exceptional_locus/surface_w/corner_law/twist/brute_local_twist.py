# Written with Claude (an AI model). push4_twist: independent check that the local images computed by
# sel_review.local_image are not too SMALL on twisted fibres (an under-approximated image would make the global pruning
# empty a Selmer set wrongly). For fibres emptied by the global pruning, sample random l-adic points (t1 : t2), keep
# those where all five forms are non-zero l-adic squares (PARI p-adic square roots), compute the class of w_j + X_j
# modulo +-squares with code written here, and check every sampled tuple lies in the computed image.
import sys, json, random
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist
from sel_review import local_image
import cypari2
pari = cypari2.Pari()
random.seed(99)
PREC = 30

def vval(n, p):
    if n == 0: return None
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def cls(n, p):           # class of a non-zero integer n (known exactly) in Q_p*/(+-Q_p*^2): (v mod 2, unit bit)
    v = vval(n, p); u = n // p**v
    if p == 2: return (v % 2, 1 if u % 8 in (3, 5) else 0)
    if p % 4 == 3: return (v % 2, 0)
    return (v % 2, 0 if pow(u % p, (p-1)//2, p) == 1 else 1)

def sample_tuple(fl, p, t1, t2):
    tup = []
    M = p**PREC
    for (a, b), (c, d) in fl:
        X = a*t1 + b*t2; Y = c*t1 + d*t2; C = X*X + Y*Y
        if C == 0: return None
        v = vval(C, p)
        if v % 2: return None
        if v > PREC//2: return None
        w = pari(f'sqrt({C} + O({p}^{PREC+v}))') if True else None
        try:
            w = int(pari.lift(pari.truncate(w)))
        except Exception:
            return None
        # w is an integer with w^2 = C mod p^(PREC+v/2) roughly; class of w + X needs w + X mod p^(v(w+X)+3)
        for sgn in (1, -1):
            u = sgn*w + X
            vu = vval(u % M if u % M else 0, p) if u % M else None
            if vu is not None and vu < PREC//2:
                tup.append(cls(u % M if p > 2 else u % M, p)); break
        else:
            return None
    return tuple(tup)

def is_sq_padic(C, p):
    v = vval(C, p)
    if v is None or v % 2: return False
    u = C // p**v
    return (u % 8 == 1) if p == 2 else pow(u % p, (p-1)//2, p) == 1

checked = missing = 0; per = []
for k in [5233, 2753]:
    pi = pi_of_k(k)
    R = [json.loads(x) for x in open(f'census_k{k}_r40.jsonl')]
    sol = [d for d in R if not d['insol'] and d['nsel'] == 0][:4]
    for d in sol:
        r, s = d['tau']; s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        for p in [2, 3, 5, 7, 11, 13, 19, 23, 29, 41, 73]:
            img = local_image(fl, p)[0]
            seen = set(); n_ok = 0
            for _ in range(1500):
                if random.random() < 0.85: t1, t2 = 1, random.randrange(p**12)
                else: t1, t2 = p*random.randrange(p**11), 1
                vals = []
                ok = True
                for (a, b), (c, dd) in fl:
                    X = a*t1 + b*t2; Y = c*t1 + dd*t2
                    if not is_sq_padic(X*X + Y*Y, p): ok = False; break
                if not ok: continue
                tup = sample_tuple(fl, p, t1, t2)
                if tup is None: continue
                n_ok += 1; seen.add(tup)
            miss = [t for t in seen if t not in img]
            checked += len(seen); missing += len(miss)
            per.append((k, (r, s), p, n_ok, len(seen), len(img), len(miss)))
            if miss: print('MISSING', k, (r, s), p, miss[:4], flush=True)
for x in per: print(x)
print('sampled local class tuples checked against the computed images:', checked, '; missing from the computed image:', missing)
