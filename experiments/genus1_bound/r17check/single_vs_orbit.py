# Written by an AI model (agent G1C; corrected by g1f for REFG1B finding M2, 2 Dec 2026), not read by a person.
#
# Round-17 reconciliation, quantitative part.  What survives of G1-B if Miyaoka's Remark G (reduced
# reducible curves) is NOT used, i.e. Theorem 1.3 is applied to one irreducible curve only, with the Hodge
# index theorem for C^2 (the reading of round 17, GENUS1_BOUND.md G1-9), but on the smooth double cover Z of
# V branched exactly at the 256 nodes (Lemma G1-Z), which round 17 did not have.
#
# One component C of genus 1 on V~, T = deg(C -> Gamma) in {1,2,4,...,256}, S1 = sum_P mult_P(Gamma).
# Its preimage in Z:
#   non-split: C_Z irreducible, K_Z.C_Z = 3 T d, g(C_Z) - 1 = rho/2 <= S1 T / 4 (rho = branches through nodes,
#              each a ramification point; per component sum_x n_x / N = 128 S1 T / 256);
#   split (C_Z = C' + C'', each mapping isomorphically to C): K_Z.C' = (3/2) T d, g = 1.
#   CORRECTION (REFG1B M2): the old version allowed the split case only for S1 = 0.  Wrong: C~_Z -> C~ is ramified
#   exactly at the branches of C through nodes with odd intersection with E_x (REFG1B). Branches of Gamma meeting
#   >= 2 of the three cell lines at P oddly always lift ramified, those meeting exactly one oddly (e.g. type T1)
#   never, those meeting none oddly either way (an ordinary cusp with non-cell tangent: ramified). So a split
#   preimage is possible for S1 >= 2.  [These four lines: review REF20A's M-1 text, applied by the integrator i20.]
#   For S1 = 1 the only branch through a triple point is smooth, hence transversal to at least two of the three
#   lines there, so it lifts ramified: no split.
#   So the split case is allowed for every S1 != 1.
# C_Z^2 <= min( (K.C)^2 / K_Z^2 (Hodge index, K_Z^2 = 1152),  D_Z^2 / #components = 512 d^2 / #comp ).
# Miyaoka 1.3 (i): M(al) = (al^2/2)(C^2 + 3 CK - 6(g-1)) - 2 al (CK - 3(g-1)) + 1152 >= 0 on [0,1]; M is
# non-decreasing in C^2 and in g - 1 for al in [0,1], so the worst cases above are used.
# Output: the largest surviving d for S1 = 0..12 (compare D(S1) of G1-B, which uses Remark G), the
# asymptotic threshold sigma* = 4 - 2 sqrt 2 (round 17's 0.586 d cuspidal passages, doubled), and B(sigma).
#
# Usage: python3 single_vs_orbit.py > single_vs_orbit.txt

from fractions import Fraction as Fr
import math

A_Z = 1152      # 3 c2(Z) - K_Z^2 = 2304 - 1152
K2Z = 1152

def contradiction(Cs, CK, G):
    """True iff min over al in [0,1] of M(al) < 0, exact."""
    A = Cs + 3 * CK - 6 * G
    B = 2 * (CK - 3 * G)
    c = A_Z
    # M = (A/2) al^2 - B al + c
    vals = [c, Fr(A, 2) - B + c]
    if A > 0:
        al = Fr(B, A)
        if 0 <= al <= 1:
            vals.append(c - Fr(B * B, 2 * A))
    return min(vals) < 0

def survives(d, S1):
    for r in range(0, 9):
        T = 2 ** r
        ncomp = 256 // T
        # non-split
        CK = 3 * T * d
        Cs = min(Fr(CK * CK, K2Z), Fr(512 * d * d, ncomp))
        G = Fr(S1 * T, 4)
        if not contradiction(Cs, CK, G):
            return True
        if S1 != 1:          # corrected (M2): split preimages are possible unless S1 = 1
            CK = Fr(3 * T * d, 2)
            Cs = min(Fr(CK * CK) / K2Z, Fr(512 * d * d, 2 * ncomp))
            if not contradiction(Cs, CK, 0):
                return True
    return False

print('Written by an AI model (agent G1C; corrected by g1f, REFG1B M2), not read by a person.')
print('single_vs_orbit.py: single irreducible curve on Z (no Remark G) + Hodge index; split preimages allowed for S1 != 1.')
print()
print('Largest surviving plane degree d for given S1 (search d <= 4000):')
for S1 in range(0, 13):
    last = None
    for d in range(1, 4001):
        if survives(d, S1):
            last = d
    print('  S1 = %2d : d <= %s' % (S1, last))
print()
s = 4 - 2 * math.sqrt(2)
print('Asymptotic threshold: for d -> infinity the non-split inequality is violated iff sigma = S1/d < 4 - 2 sqrt 2 = %.6f' % s)
print('  (round 17 G1-9 item 3: at least (2 - sqrt 2) d = %.4f d cuspidal passages, each m_P = 2: sigma >= %.6f; the same number)' % (2 - math.sqrt(2), 2 * (2 - math.sqrt(2))))
print('  check of the limit: 256 (3 - 3 sigma/4)^2 at sigma* = %.6f (must equal 1152)' % (256 * (3 - 0.75 * s) ** 2))
print()
print('Explicit bound for T = 1 (the worst case), d <= B(sigma) = 1152 (9 - 1.5 sigma) / (2 (3 - 0.75 sigma)^2 - 9):')
for sig in (0, 0.25, 0.5, 0.75, 1.0, 1.1, 1.15, 1.17):
    den = 2 * (3 - 0.75 * sig) ** 2 - 9
    print('  sigma = %.2f : B = %s' % (sig, '%.0f' % (1152 * (9 - 1.5 * sig) / den) if den > 0 else 'none'))
print()
print('For comparison, G1-B with Remark G (orbit version, g1_degree_bound.py): D(S1) = 4,5,6,7,7,8,9,10,11,12,12,13,14 for S1 = 0..12, and d <= 152 overall.')
print('Corrected G1-B0 (REFG1B M2): d <= 2304 if S1 = 0, d <= 1152 if S1 = 1, and d <= max(2304, B(sigma)) for every')
print('sigma = S1/d < 4 - 2 sqrt 2; the old entries 1153..1162 for S1 = 2..12 were not justified (they ignored split')
print('preimages) and are replaced by 2304.')

print()
print('Exact check (sampled: d = 2200, 2237, ..., S1 = 0, 23, 46, ...) of the corrected statement G1-B0: every survivor has')
print('d <= max(2304, B(S1/d)) when S1/d < 4 - 2 sqrt 2 (B rational in sigma; exact Fractions); and the split case')
print('alone is excluded exactly for d > 2304 (T = 1), the non-split case for d > B(sigma) when d > 2304.')
def Bfr(sig):
    den = 2 * (3 - Fr(3, 4) * sig) ** 2 - 9
    return None if den <= 0 else 1152 * (9 - Fr(3, 2) * sig) / den
bad = 0; checked = 0; maxd_large_sigma = None
for d in range(2200, 6001, 37):
    for S1 in range(0, 3 * d + 1, 23):
        if not survives(d, S1):
            continue
        checked += 1
        B = Bfr(Fr(S1, d))
        if B is None:
            maxd_large_sigma = d
            continue
        if d > max(2304, B):
            bad += 1
print('  sampled survivors checked: %d; violations: %d (must be 0)' % (checked, bad))
print('  survivors with sigma >= 4 - 2 sqrt 2 exist up to the end of the scan (d = %s): no bound there without Remark G' % maxd_large_sigma)
# negative control: the old rule (split only for S1 = 0) gives a smaller bound for S1 = 2 -> the correction matters
def survives_old(d, S1):
    for r in range(0, 9):
        T = 2 ** r; ncomp = 256 // T
        CK = 3 * T * d; Cs = min(Fr(CK * CK, K2Z), Fr(512 * d * d, ncomp)); G = Fr(S1 * T, 4)
        if not contradiction(Cs, CK, G): return True
        if S1 == 0:
            CK = Fr(3 * T * d, 2); Cs = min(Fr(CK * CK) / K2Z, Fr(512 * d * d, 2 * ncomp))
            if not contradiction(Cs, CK, 0): return True
    return False
print('  control: d = 2000, S1 = 2 survives with the corrected rule: %s; with the old rule: %s (expected True, False)' % (survives(2000, 2), survives_old(2000, 2)))
