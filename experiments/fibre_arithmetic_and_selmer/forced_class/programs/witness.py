# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/witness.py`); copied into the repository by
# INT31 for release 0.9.1; it imports els_D2.py from ../local_law (it was ..). Not checked by a person.
"""Explicit local points of D (z0^2 = n^2X+m^2, z1^2 = m^2X+n^2, z2^2 = 2b(X+1)) with all three nonzero.
AI-written (Claude), unreviewed. Ball search as in ../els_D2.py, but returning a rational X.
Randomised by a seed (which residue is tried first), so two seeds give two (usually different) points."""
import random
from fractions import Fraction as Fr
import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'local_law'))
from els_D2 import vp, sqclass, sqclass_prec, mul, is_sq, all_classes, chi

def unit_of_class(p, cl):
    if p == 2: return cl
    if cl == 1: return 1
    for t in range(2, p):
        if pow(t, (p-1)//2, p) == p-1: return t

def wsearch(p, forms, c, r, depth, rng, maxdepth=50):
    det = []; rootf = []; refine = False
    for q in forms:
        cls = (0, 1); rf = []
        for al, be in q:
            val = al*c + be
            prec = vp(al, p) + r
            if val == 0 or vp(val, p) >= prec:
                rf.append((al, be)); continue
            cc = sqclass_prec(val, prec, p)
            if cc is None: refine = True
            else: cls = mul(cls, cc, p)
        det.append(cls); rootf.append(rf)
    if not refine:
        if any(not rf and not is_sq(cl) for cl, rf in zip(det, rootf)): return None
        rts = set(Fr(-be) / al for rf in rootf for al, be in rf)
        if not rts:
            return c if all(is_sq(cl) for cl in det) else None
        if len(rts) == 1:
            rho = next(iter(rts))
            cl_list = all_classes(p); rng.shuffle(cl_list)
            for s in cl_list:
                ok = True
                for cl, rf in zip(det, rootf):
                    if not rf: continue
                    cc = cl
                    for al, be in rf:
                        cc = mul(mul(cc, sqclass(al, p), p), s, p)
                    if not is_sq(cc): ok = False; break
                if ok:
                    e = r + ((s[0] - r) % 2) + 2*rng.randint(0, 3)
                    return rho + Fr(p)**e * unit_of_class(p, s[1])
            return None
    if depth > maxdepth: return None
    ds = list(range(p)) if p < 400 else rng.sample(range(p), 400) + [0, 1, p-1]
    rng.shuffle(ds)
    for d in ds:
        x = wsearch(p, forms, c + d * p**r, r+1, depth+1, rng, maxdepth)
        if x is not None: return x
    return None

def local_X(m, n, p, rng):
    """a rational X with n^2X+m^2, m^2X+n^2, 2b(X+1) nonzero squares in Q_p, or None"""
    b = m*m+n*n
    lin = [(n*n, m*m), (m*m, n*n), (2*b, 2*b)]
    order = ['A', 'B']; rng.shuffle(order)
    for ch in order:
        if ch == 'A':
            forms = [[(Fr(al), Fr(be))] for al, be in lin]
            X = wsearch(p, forms, Fr(0), 0, 0, rng)
            if X is not None: return X
        else:
            forms = [[(Fr(1), Fr(0)), (Fr(be), Fr(al))] for al, be in lin]
            Y = wsearch(p, forms, Fr(0), 1, 0, rng)
            if Y is not None and Y != 0: return 1/Y
    return None
