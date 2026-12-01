"""Written by an AI model (x9k), not read by a person.
E_a of Theorem M2-U (MOONSHOT_M2.md section 11; curve() and the K formula copied from M2c_uniform.py) at given ratios:
PARI rank bounds, root number, K, divisibility of G (resp. R) by small primes.  Exploration only (PARI)."""
import sys, json
from math import gcd, isqrt, log
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)

def rs_of(m, n):
    """(typ, r, s) with the square-type ratio (r^2 - s^2, 2rs) of the pair of (m, n)"""
    S = m*m + n*n
    if isqrt(S)**2 == S:
        for a, b in ((m, n), (n, m)):
            # a = r^2 - s^2, b = 2rs
            for s in range(1, isqrt(b) + 2):
                if b % (2*s) == 0:
                    r = b // (2*s)
                    if r > s and r*r - s*s == a: return 'sq', r, s
        raise ValueError
    assert S % 2 == 0 and isqrt(S//2)**2 == S//2
    a, b = m + n, abs(m - n)
    g = gcd(a, b); a //= g; b //= g
    t, r, s = rs_of(max(a, b), min(a, b))
    return 'tw', r, s

def curve(mm, nn, typ):
    S = mm*mm + nn*nn; c = 2*S*mm*mm*nn*nn
    e = [-c, -2*S*mm**4, -2*S*nn**4]
    a2, a4, a6 = -(e[0]+e[1]+e[2]), e[0]*e[1]+e[0]*e[2]+e[1]*e[2], -e[0]*e[1]*e[2]
    E = pari.ellinit([0, a2, 0, a4, a6])
    if typ == 'sq': k = pari.sqrtint(S); P = [c, 2*c*k**3]
    else: k = pari.sqrtint(S//2); P = [0, 2*c*mm*nn*k]
    D = int(E.disc()); c4 = int(E[9]); b2 = 4*a2
    j = Fr(c4**3, D); jsize = max(abs(j.numerator), j.denominator)
    lg = lambda x: float(pari.log(pari(x)*pari('1.')))
    common = lg(abs(D))/6 + (lg(abs(j.numerator)) - lg(j.denominator) if abs(j) > 1 else 0.0)/6 + max(0.0, lg(abs(b2)) - log(12)) + log(2)
    Bd = 2*common + lg(jsize)/12 + 1.946 + 2.14 + 2*lg(c)
    return [0, a2, 0, a4, a6], P, Bd

def analyse(m, n, effort=1):
    typ, r, s = rs_of(m, n)
    if typ == 'sq': mm, nn = r*r - s*s, 2*r*s
    else: mm, nn = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
    a, P, Bd = curve(mm, nn, typ)
    E = pari.ellinit(a)
    red = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    Em = pari.ellinit(red[0]); Pm = pari.ellchangepoint(P, red[1])
    rk = pari.ellrank(Em, effort)
    out = dict(pair=[m, n], typ=typ, r=r, s=s, mn=[mm, nn], ainv=a, rank=[int(rk[0]), int(rk[1])], sha2_s=int(rk[2]),
               root=int(pari.ellrootno(Em)), tors=[int(x) for x in pari.elltors(Em)[1]])
    hG = float(pari.ellheight(Em, Pm))
    if typ == 'tw':
        R = pari('(E,P)->my(Q);if(ellisdivisible(E,P,2,&Q),Q,0)')(Em, Pm)
        out['R_exists'] = R != 0
        hG = hG / 4 if R != 0 else hG
    out['h'] = hG; out['Bd'] = Bd; out['K'] = Bd / (hG if typ == 'sq' else 4*hG) if hG else None
    return out

if __name__ == '__main__':
    for a in sys.argv[1:]:
        m, n = map(int, a.split(','))
        print(json.dumps(analyse(m, n)), flush=True)
