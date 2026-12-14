# Variant (Written with Claude (an AI model)): for p = 9 mod 16, q with (q/p) = -1.
# Variant of cand_search2.py (Written with Claude (an AI model)): q may be 1, and (q/p) must equal the class kappa of Finding 1.
# Written with Claude (an AI model). Tier D. Global step for T = (p,1,1,1), shape u = (q*r, 1, q, q), q, r primes = 1 mod 8:
# q with (q/p) = -1 (Finding 1 needs u_d u_b, u_e u_b non-residues at p, p = 1 mod 16 and (2/p)_8 = -1); for every found
# image I_l (l <= B) the allowed classes of u_a given (1, q, q); then r with (q r) in every allowed set; finally the targets
# at q and r are searched by l-adic sampling (img_l.full_image). Prints candidates that pass 2, p, q, r and all l <= B.
import sys, json
sys.path.insert(0, '.')
from sympy import primerange, legendre_symbol as Lg
from img_l import full_image
p = int(sys.argv[1]); B = int(sys.argv[2]); QMAX = int(sys.argv[3]); RMAX = int(sys.argv[4]); NC = int(sys.argv[5])
imgs = {int(k): set(v) for k, v in json.load(open(f'images_{p}_{B}.json')).items() if k[0].isdigit()}
def gcls(u, l):
    if l == 2: return str(u % 8)
    v = 0; w = u
    while w % l == 0: w //= l; v += 1
    if l % 8 in (3, 5) and l != p: return 'p' if v % 2 else '1'
    chi = Lg(w % l, l)
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'
places = sorted(l for l in imgs if l != 2)
KAP = -1  # p = 9 mod 16: the image at p imposes nothing, so (q/p) = -1 is allowed (Finding 1)
Q = ([1] if KAP == 1 else []) + [q for q in primerange(B + 1, QMAX) if q % 8 == 1 and Lg(q % p, p) == KAP and (len(sys.argv) < 7 or pow(2, (q-1)//4, q) != 1)]
R = [r for r in primerange(B + 1, RMAX) if r % 8 == 1]
good = 0; tested = 0
for q in Q:
    allowed = {}
    ok = True
    for l in places:
        cq = gcls(q, l)
        S = set(x for x in ('1', 'e') if ','.join((x, '1', cq, cq)) in imgs[l])
        if l % 8 in (3, 5): S = set(x for x in ('1',) if ','.join((x, '1', cq, cq)) in imgs[l])
        if not S: ok = False; break
        allowed[l] = S
    if not ok: continue
    for r in R:
        if r == q or (q == 1 and r == 1): continue
        if all(gcls(q*r, l) in allowed[l] for l in places):
            tested += 1
            u = (q*r, 1, q, q)
            tq = tuple(gcls(x, q) for x in u) if q > 1 else None; tr = tuple(gcls(x, r) for x in u)
            iq = {tq: 1} if q == 1 else full_image(q, p, 1200, seed=q, samplers="SL", stop_at=tq)[0]
            if tq not in iq:
                print('  q', q, 'r', r, 'fails at q (target', tq, 'not found)', flush=True); break
            ir, _ = full_image(r, p, 1200, seed=r, samplers='SL', stop_at=tr)
            okr = tr in ir
            print('  q', q, 'r', r, 'u =', u, 'target at q', tq, 'found; at r', tr, 'found' if okr else 'NOT found', flush=True)
            if okr:
                good += 1
                print('CANDIDATE', u, flush=True)
            if good >= NC: break
    if good >= NC: break
print('q candidates scanned up to', QMAX, '; (q, r) pairs tested at q and r:', tested, '; candidates:', good)
