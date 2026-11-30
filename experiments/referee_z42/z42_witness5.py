"""z42: the explicit witnesses of the hand proof of LL-5, case D (25 | m^2 + n^2), including the two cases whose point
depends on the ratio (D1: c = 2, chi(w) = -chi(n); D2: c = 2, chi(w) = chi(n), the case the proof only sketches; the
point used for D2 is z42's completion: v = 25 v', v' = w/(2n) + 50 mod 125).  Written by an AI model (z42), not read
by a person.  Experiment.  Also: every coprime ratio with 5 || m^2 + n^2 in the range has no witness among (u, v) mod
5^5 (by z42_enum_odd it has none at all)."""
import sys
from math import gcd
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_local as Z

K = 14; M = 5**K

def iota_for(m, n):
    r = m * pow(n, -1, 5) % 5
    for _ in range(2 * K): r = (r - (r * r + 1) * pow(2 * r, -1, M)) % M
    assert (r * r + 1) % M == 0
    return r

def comps(m, n, u, v, iota):
    out = []
    for re, im in Z.forms(m, n, u, v):
        for s in (1, -1): out.append(re + s * iota * im)
    return out

def is_witness(m, n, u, v, iota):
    """All eight components (computed modulo 5^K) of valuation even and < 6, characters s*(-,-,+,+,+,+,-,-)."""
    cs = [c % M for c in comps(m, n, u, v, iota)]
    pat = []
    for c in cs:
        v5 = Z.vp(c, 5)
        if v5 is None or v5 >= 6 or v5 % 2: return False
        pat.append(Z.chi(c // 5**v5, 5))
    t = [-1, -1, 1, 1, 1, 1, -1, -1]
    return pat == t or pat == [-x for x in t]

def point(m, n):
    iota = iota_for(m, n)
    c = Z.vp((m - iota * n) % M, 5); assert c == Z.vp(m * m + n * n, 5)
    w = ((m - iota * n) % M) // 5**c
    eta = Z.chi(1 + iota, 5); chw = Z.chi(w, 5); chn = Z.chi(n, 5)
    if eta == 1:                                  # D1, (u, v) = (1 - delta, 1)
        if c >= 3: case, (u, v) = 'D1 c>=3', (-49, 1)
        elif chw == chn: case, (u, v) = 'D1 c=2 chi(w)=chi(n)', (-124, 1)
        else:
            dp = (iota * w * pow(n, -1, M) + 50) % 125; case, (u, v) = 'D1 c=2 chi(w)=-chi(n)', (1 - 25 * dp, 1)
    else:                                         # D2, (u, v) = (1, v)
        if c >= 3: case, (u, v) = 'D2 c>=3', (1, 25)
        elif chw == -chn: case, (u, v) = 'D2 c=2 chi(w)=-chi(n)', (1, 125)
        else:
            vp_ = (w * pow(2 * n, -1, M) + 50) % 125; case, (u, v) = 'D2 c=2 chi(w)=chi(n) [completed]', (1, 25 * vp_)
    return case, (u, v), iota

if __name__ == '__main__':
    H = 700; stats = {}; bad = []
    for m in range(1, H + 1):
        for n in list(range(-H, 0)) + list(range(1, H + 1)):
            if gcd(m, n) != 1 or (m * m + n * n) % 25: continue
            case, (u, v), iota = point(m, n)
            ok = is_witness(m, n, u, v, iota)
            stats.setdefault(case, [0, 0])[0] += 1; stats[case][1] += ok
            if not ok: bad.append((m, n, case))
    for k in sorted(stats): print('%-36s ratios %5d   witness holds %5d' % (k, *stats[k]))
    print('failures:', bad[:10], len(bad))
    # the alternative completion t = -iota w^2/(4 n^2) (v' = w/(2n) + 25 t) for the sketched case
    cnt = ok = 0
    for m in range(1, H + 1):
        for n in range(1, H + 1):
            if gcd(m, n) != 1 or (m * m + n * n) % 25: continue
            iota = iota_for(m, n); c = Z.vp(m * m + n * n, 5)
            w = ((m - iota * n) % M) // 5**c
            if Z.chi(1 + iota, 5) == -1 and c == 2 and Z.chi(w, 5) == Z.chi(n, 5):
                t = (-iota * w * w * pow(4 * n * n, -1, M)) % M
                vprime = (w * pow(2 * n, -1, M) + 25 * t) % M
                cnt += 1; ok += is_witness(m, n, 1, 25 * vprime, iota)
    print('alternative completion (t = -iota w^2/(4n^2)): %d of %d' % (ok, cnt))
    good = not bad and ok == cnt and len(stats) == 6
    print('# matches' if good else '# DIFFERS'); sys.exit(0 if good else 1)
