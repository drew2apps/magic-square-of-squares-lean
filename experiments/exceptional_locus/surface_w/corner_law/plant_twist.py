# Written with Claude (an AI model). push4_twist: positive control of the class bookkeeping and global pruning of
# twist_sel.selmer_staged on TWISTED forms. On subsystems {C_j, W^k} (genus one) and {C_i, C_j, W^k} of a twisted
# fibre, find rational points by search (t1 + i t2 = pi (p + i q)^2 makes W^k a square), and check that each point's
# class tuple lies in the subsystem's Selmer set computed by the same code that empties the full fibres.
# Release 0.9.2 (R092): control: planted points of W_k are found by the class bookkeeping and the global pruning
# (plant_twist_out.txt). Supports the LEDGER row "The corner law, the twisted surfaces W_k and Lemma P" (section "The
# surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math, random, itertools
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, selmer_staged, gmul
from sel_review import point_classes
random.seed(11)
NT = int(sys.argv[1]) if len(sys.argv) > 1 else 6
B = int(sys.argv[2]) if len(sys.argv) > 2 else 60

def isq(n): return n >= 0 and math.isqrt(n)**2 == n
def search_points(fl_sub, pi, B):
    pts = set()
    for p in range(0, B+1):
        for q in range(-B, B+1):
            if math.gcd(p, q) != 1: continue
            t = gmul(pi, gmul((p, q), (p, q)))
            g = math.gcd(t[0], t[1]); t1, t2 = t[0]//g, t[1]//g
            ok = True
            for (a, b), (c, d) in fl_sub:
                X = a*t1 + b*t2; Y = c*t1 + d*t2
                if X*X + Y*Y == 0 or not isq(X*X + Y*Y): ok = False; break
            if ok: pts.add((t1, t2))
    return pts

tested = inside = outside = 0; subs_with_pts = 0
for k in [5233, 2753, 3761, 12377]:
    pi = pi_of_k(k)
    taus = [(r, s) for r in range(1, 15) for s in range(-r+1, r) if math.gcd(r, s) == 1 and (r-s) % 2]
    random.shuffle(taus)
    for (r, s) in taus[:NT]:
        s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        for sub in [(0, 4), (1, 4), (2, 4), (3, 4)]:
            fls = [fl[j] for j in sub]
            pts = search_points(fls, pi, B)
            if not pts: continue
            subs_with_pts += 1
            sel, ncand, used, dropped, insol = selmer_staged(fls, s1, s2, k, 200)
            # selmer_staged stops early only when the set is EMPTY; with points it must be non-empty
            S = set(map(tuple, sel))
            for (t1, t2) in pts:
                cl = point_classes(fls, t1, t2)
                tested += 1
                if cl in S: inside += 1
                else: outside += 1; print('OUTSIDE', k, (r, s), sub, (t1, t2), cl, 'sel', sorted(S)[:5], insol, dropped)
            print(k, (r, s), 'sub', sub, 'points', len(pts), 'nsel', len(S), 'insol', insol, 'dropped', dropped, flush=True)
print('planted points tested', tested, 'inside Selmer set', inside, 'outside', outside, '; subsystems with points', subs_with_pts)
