#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

The second programs of the census closures that rest on computations only, re-checked against the curves without
running Magma, PARI or Sage (pure Python, exact arithmetic; about ten seconds):

 1. Magma's transcripts (magma_h18_raw.txt, every request to the public calculator and its response, verbatim, as
    ask.py, the owner's client for the public calculator, appended them): the text of every request used is rebuilt from the template it was
    made from (curve, point, rank-bound call, saturation bound) and compared; every curve sent is rebuilt from its pair (w*f0*f8, w*K,
    the Velu image iso(w*K) of w*K, E04, D1, E0L) and compared with the coefficients in the request; the minimal model
    Magma printed is checked to be Q-isomorphic to it, and every point Magma printed to lie on it; the answers are
    parsed:
      - rank 0 (the 60 closures by PARI ellrank alone): a descent answer of Magma is required for every pair:
        MordellWeilShaInformation ending with [ 0, 0 ] after "After using Cassels-Tate: 0 <= Rank(E) <= 0", or else
        TwoPowerIsogenyDescentRankBound = 0 (MWSI's "Analytic rank = 0 ==> Rank(E) = 0" is a numerical L-value with no
        value or error bound printed, and is not used), on one of its closing curves or on a curve joined to one by an
        exact chain of rational 2-isogenies (Velu, computed here);
      - Demjanenko-Manin on three curves (the 46 curves without a verbatim Magma answer before run 18):
        TwoPowerIsogenyDescentRankBound = 1; the census generator G of dm_evidence.txt is the point sent; Magma's
        Saturation at the primes <= 50 returns a point of the same canonical height as G (so the index of G + torsion
        has no prime factor <= 50); MordellWeilGroup where it finished within the calculator's 60 s;
      - four points (425,168), (593,257): TwoPowerIsogenyDescentRankBound = 3, Magma's height pairing matrix of the
        three points of dm4_log.jsonl against dm4's Gram matrix, the regulator, saturation at the primes <= 50;
 2. descent2.py (own exact 2-descent on the classes of the 60) and rank0_lvalue.py --check (L(E,1) > 0 without PARI);
    rank0_torsion.txt (the torsion step without PARI; rank0_torsion.py reruns it, a separate CI command) is read;
 3. writes (--write) or compares second_program.tsv: one line per computation-only pair with the second programs that
    scripts/tools/census_table.py puts in docs/CENSUS_TABLE.md.
usage: python3 -I -B experiments/census/second_programs/check_second_program.py [--write | --negative]
       (--negative: forged copies of the transcript, each must be refused: a curve, a reason, a printed model, a
       generator, a point, a height, a rank bound, a proof flag, a Gram entry changed; review refh18's
       forgeries of the request text: a smaller saturation bound, Degree(psi) -> 1, a rank-bound call replaced by a constant)
"""
import html
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
G1 = os.path.join(ROOT, 'scripts', 'census', 'g1_full')
sys.path.insert(0, HERE)
RAW = os.path.join(HERE, 'magma_h18_raw.txt')
SUMMARY = os.path.join(HERE, 'second_program.tsv')

FAIL = []


def fail(msg):
    FAIL.append(msg)


# ------------------------------------------------------------------------------------------------ curves
def c46(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1 * a1 + 4 * a2; b4 = a1 * a3 + 2 * a4; b6 = a3 * a3 + 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6


def isomorphic(a, b):
    (c4, c6), (d4, d6) = c46(a), c46(b)
    if not (c4 and c6 and d4 and d6):
        return False
    s = Fr(d6 * c4, c6 * d4)
    if s <= 0:
        return False
    r = (math.isqrt(s.numerator), math.isqrt(s.denominator))
    return r[0] ** 2 == s.numerator and r[1] ** 2 == s.denominator and d4 == s * s * c4 and d6 == s ** 3 * c6


def on_curve(a, x, y):
    a1, a2, a3, a4, a6 = a
    return y * y + a1 * x * y + a3 * y == x ** 3 + a2 * x * x + a4 * x + a6


def model(m, n, name):
    S = m * m + n * n
    if name == 'w*f0*f8':
        return [0, m ** 4 + n ** 4, 0, m ** 4 * n ** 4, 0]
    if name == 'w*K':
        return [0, 2 * S * S - 16 * m * m * n * n, 0, S ** 4, 0]
    if name == 'iso(w*K)':          # Velu, kernel (0,0) of y^2 = x(x^2 + a x + b): y^2 = x(x^2 - 2a x + a^2 - 4b)
        a, b = 2 * S * S - 16 * m * m * n * n, S ** 4
        return [0, -2 * a, 0, a * a - 4 * b, 0]
    if name == 'E04':
        return [0, 2 * S * S, 0, 4 * S * S * m * m * n * n, 0]
    if name == 'D1':
        D2 = (m * m - n * n) ** 2; c3 = 4 * S * S * m * m * n * n; c2 = -16 * S * m ** 3 * n ** 3
        c1 = 4 * S * S * D2; c0 = -16 * S * m * n * D2
        return [0, c1, 0, c0 * c2, c0 * c0 * c3]
    raise ValueError(name)


def parse_magma_curve(s):
    """'y^2 + x*y + y = x^3 - x^2 + 7*x - 3' -> [a1, a2, a3, a4, a6]"""
    s = s.replace(' ', '').replace('\n', '')
    lhs, rhs = s.split('=')
    a = [0] * 5
    for sgn, coef, mono in re.findall(r'([+-]?)(\d*)\*?(x\*y|x\^3|x\^2|x|y\^2|y|)', lhs):
        if not (coef or mono):
            continue
        c = int(coef or 1) * (-1 if sgn == '-' else 1)
        if mono == 'x*y': a[0] = c
        elif mono == 'y': a[2] = c
        elif mono == 'y^2': assert c == 1
    for sgn, coef, mono in re.findall(r'([+-]?)(\d*)\*?(x\^3|x\^2|x|)', rhs):
        if not (coef or mono):
            continue
        c = int(coef or 1) * (-1 if sgn == '-' else 1)
        if mono == 'x^3': assert c == 1
        elif mono == 'x^2': a[1] = c
        elif mono == 'x': a[3] = c
        else: a[4] = c
    return a


def points(s):
    """'(x : y : z)' triples of a Magma point list -> [(x, y)] (affine) or None for the origin"""
    out = []
    for x, y, z in re.findall(r'\(\s*([-0-9/]+)\s*:\s*([-0-9/]+)\s*:\s*([-0-9/]+)\s*\)', s.replace('\n', '')):
        out.append(None if Fr(z) == 0 else (Fr(x), Fr(y)))
    return out


# exact 2-isogeny classes of y^2 = x^3 + a x^2 + b x
def roots(a, b):
    D = a * a - 4 * b; rs = [0]
    if D >= 0 and math.isqrt(D) ** 2 == D:
        d = math.isqrt(D); rs += [(-a + d) // 2, (-a - d) // 2]
    return sorted(set(rs))


def two_isogenous(E):
    a, b = E; out = []
    for r in roots(a, b):
        a1 = 3 * r + a; b1 = 3 * r * r + 2 * a * r + b
        out.append((-2 * a1, a1 * a1 - 4 * b1))
    return out


def joined(E1, E2, depth=4):
    """an exact chain of rational 2-isogenies from E1 to a curve Q-isomorphic to E2 (both [0, a, 0, b, 0]); its length or None"""
    fr = [(E1[1], E1[3])]
    tgt = list(E2)
    for k in range(depth + 1):
        nxt = []
        for E in fr:
            if isomorphic([0, E[0], 0, E[1], 0], tgt):
                return k
            nxt += two_isogenous(E)
        fr = nxt
    return None


# ------------------------------------------------------------------------------------------------ the transcripts
def blocks(t=None):
    if t is None:
        t = open(RAW).read()
    out = []
    for b in t.split('=== ')[1:]:
        stamp = b.split('\n', 1)[0]
        inp = b.split('--- input\n', 1)[1].split('--- response\n', 1)[0]
        resp = b.split('--- response\n', 1)[1]
        lines = [html.unescape(x) for x in re.findall(r'<line>(.*?)</line>', resp, re.S)]
        out.append(dict(stamp=stamp, input=inp, resp=resp, text='\n'.join(lines).replace('\\\n', ''),   # Magma's line continuation
                        error=resp.startswith('ERROR'), timeout='exceeded the time limit' in resp))
    return out


def tsv_rows():
    rows = []
    for l in open(os.path.join(G1, 'closing_curves_192.tsv')):
        f = l.rstrip('\n').split('\t')
        if l.startswith('#') or f[0] == 'row':
            continue
        rows.append(dict(row=int(f[0]), pair=(int(f[1]), int(f[2])), method=f[3], run=tuple(map(int, f[4].split(','))),
                         curve=f[5], model=[int(x) for x in f[6].strip('[]').split(',')]))
    return rows


# ------------------------------------------------------------------------------------------------ the requests
# The request text of every answer used is rebuilt from the values it names and compared with the transcript, so
# that an answer cannot come from a different call (a smaller saturation bound, a constant rank bound, ...).
def t_rank0(a, i, m, n, c, what):
    s = 'E:=EllipticCurve(%s); ' % str(a).replace(' ', '')
    if 'mwsi' in what:
        s += 't:=Cputime(); x:=MordellWeilShaInformation(E); print "MWSI", %d, %d, %d, "%s", x, Cputime(t); ' % (i, m, n, c)
    if 'tp' in what:
        s += ('t:=Cputime(); M:=MinimalModel(E); G,mp:=TorsionSubgroup(M); T:=mp((Order(G.1) div 2)*G.1); '
              'hi:=TwoPowerIsogenyDescentRankBound(M,T); print "TPID", %d, %d, %d, "%s", hi, Cputime(t); ' % (i, m, n, c))
    if 'sel' in what:
        s += 't:=Cputime(); print "SEL2", %d, %d, %d, "%s", #TwoSelmerGroup(E), Cputime(t); ' % (i, m, n, c)
    return s.rstrip()


def t_dm(a, x, y, i, kind, m, n, mw):
    tag = '%d, "%s", %d, %d' % (i, kind, m, n)
    s = 'E:=EllipticCurve(%s); P:=E![%s,%s]; M,iso:=MinimalModel(E); print "CURVE", %s, M;\n' % (str(a).replace(' ', ''), x, y, tag)
    s += ('t:=Cputime(); G,tm:=TorsionSubgroup(M); T:=tm((Order(G.1) div 2)*G.1); tg:=[tm(G.j) : j in [1..Ngens(G)]]; '
          'hi:=TwoPowerIsogenyDescentRankBound(M,T); print "BOUND", %s, hi, "torsion", [Order(Q) : Q in tg], Cputime(t);\n' % tag)
    s += 'print "HEIGHT", %s, Height(P);\n' % tag
    s += 't:=Cputime(); S:=Saturation([iso(P)] cat tg, 50); print "SAT50", %s, S, [Height(Q) : Q in S], Cputime(t);\n' % tag
    if mw:
        s += ('t:=Cputime(); A,mp,b1,b2:=MordellWeilGroup(M); g:=[mp(A.j) : j in [1..Ngens(A)]]; '
              'print "MW", %s, A, g, [Order(Q) : Q in g], [Height(Q) : Q in g], b1, b2, Cputime(t);\n' % tag)
    return s


def t_isomw(a, x, y, i, kind, m, n):
    tag = '%d, "%s", %d, %d' % (i, kind, m, n)
    return ('E:=EllipticCurve(%s); P:=E![%s,%s]; M:=MinimalModel(E); I:=IsogenousCurves(M); ' % (str(a).replace(' ', ''), x, y) +
            'sb:=[SiksekBound(MinimalModel(Z)) : Z in I]; j:=Index(sb, Min(sb)); X:=MinimalModel(I[j]); '
            't:=Cputime(); A,mp,b1,b2:=MordellWeilGroup(X); ok,psi:=IsIsogenous(X,M); '
            'G,tm:=TorsionSubgroup(M); pts:=[psi(mp(A.k)) : k in [1..Ngens(A)]] cat [tm(G.k) : k in [1..Ngens(G)]]; '
            'S:=Saturation(pts, Degree(psi)); '
            'print "ISOMW", %s, "X", aInvariants(X), "SB", sb[j], "group", A, "proved", b1, b2, "deg", Degree(psi), '
            '"M", aInvariants(M), "S", S, [Height(Q) : Q in S], "hP", Height(P), Cputime(t);' % tag)


def t_four(a, pts, R0, i, m, n):
    tag = '%d, "E0L", %d, %d' % (i, m, n)
    s = 'E:=EllipticCurve(%s); M,iso:=MinimalModel(E); print "CURVE", %s, M;\n' % (str(a).replace(' ', ''), tag)
    s += 'Q:=[E![%s,%s], E![%s,%s], E![%s,%s]]; R0:=E![%s,%s];\n' % tuple(sum(([P[0], P[1]] for P in pts), []) + list(R0))
    s += ('t:=Cputime(); G,tm:=TorsionSubgroup(M); T:=tm((Order(G.1) div 2)*G.1); tg:=[tm(G.j) : j in [1..Ngens(G)]]; '
          'hi:=TwoPowerIsogenyDescentRankBound(M,T); print "BOUND", %s, hi, "torsion", [Order(X) : X in tg], Cputime(t);\n' % tag)
    s += 'print "GRAM", %s, HeightPairingMatrix(Q), "REG", Regulator(Q), "INDEP", IsLinearlyIndependent(Q);\n' % tag
    s += ('t:=Cputime(); S:=Saturation([iso(X) : X in Q] cat tg, 50); print "SAT50", %s, S, "REGSAT", '
          'Regulator([X : X in S | Order(X) eq 0]), Cputime(t);\n' % tag)
    s += ('t:=Cputime(); A,mp,b1,b2:=MordellWeilGroup(M); g:=[mp(A.j) : j in [1..Ngens(A)]]; print "MW", %s, A, g, '
          '[Order(X) : X in g], "REGMW", Regulator([X : X in g | Order(X) eq 0]), b1, b2, Cputime(t);\n' % tag)
    return s


def rank0(B):
    """(m, n, curve) -> dict(result, why, stamp) for every MordellWeilShaInformation answer"""
    res = {}
    for b in B:
        for mt in re.finditer(r'E:=EllipticCurve\((\[[-0-9,]+\])\); t:=Cputime\(\); x:=MordellWeilShaInformation\(E\); '
                              r'print "MWSI", (\d+), (\d+), (\d+), "([^"]+)"', b['input']):
            a = json.loads(mt.group(1)); i, m, n, name = int(mt.group(2)), int(mt.group(3)), int(mt.group(4)), mt.group(5)
            if a != model(m, n, name):
                fail('MWSI %d,%d %s: the curve sent is not the curve of the pair' % (m, n, name))
                continue
            line = b['input'][mt.start():].split('\n', 1)[0].rstrip()
            if line not in [t_rank0(a, i, m, n, name, w) for w in ('mwsi', 'mwsi,tp', 'mwsi,tp,sel')]:
                fail('MWSI %d,%d %s: the request is not the template' % (m, n, name)); continue
            r = re.search(r'MWSI %d %d %d %s \[ (\d+), (\d+) \]' % (i, m, n, re.escape(name)), b['text'])
            if not r:
                continue                                                       # not reached (time limit)
            seg = b['text'][:r.start()]
            seg = seg[seg.rfind('Using model'):]
            um = re.match(r'Using model (\[[-0-9, ]+\])', seg)
            if not um or json.loads(um.group(1).replace(' ', '')) != a:
                fail('MWSI %d,%d %s: Magma\'s "Using model" is not the curve sent' % (m, n, name))
            lo, hi = int(r.group(1)), int(r.group(2))
            if 'Analytic rank = 0' in seg and '==> Rank(E) = 0' in seg:
                why = 'analytic rank 0'
            elif re.search(r'After using Cassels-Tate:\s*0 <= Rank\(E\) <= 0', seg):
                why = 'Cassels-Tate pairing on Sel(2,E)/E[2]'
            else:
                why = 'other'
            sel = re.search(r'The 2-Selmer group has rank (\d+)', seg)
            rec = dict(result=(lo, hi), why=why, stamp=b['stamp'], sel=int(sel.group(1)) if sel else None, model=a)
            if (lo, hi) == (0, 0) and why == 'other':
                fail('MWSI %d,%d %s: [0, 0] without a reason' % (m, n, name))
            if (m, n, name) not in res or res[(m, n, name)]['result'] != (0, 0):
                res[(m, n, name)] = rec
    return res


def tpid(B):
    """(m, n, curve) -> Magma's TwoPowerIsogenyDescentRankBound (a 2-power isogeny descent: no L-function)"""
    res = {}
    for b in B:
        for line in b['input'].split('\n'):
            mt = re.search(r'print "TPID", (\d+), (\d+), (\d+), "([^"]+)", hi', line)
            if not mt:
                continue
            i, m, n, name = int(mt.group(1)), int(mt.group(2)), int(mt.group(3)), mt.group(4)
            a = model(m, n, name)
            if line.rstrip() not in [t_rank0(a, i, m, n, name, w) for w in ('mwsi,tp', 'mwsi,tp,sel')]:
                fail('TPID %d,%d %s: the request is not the template' % (m, n, name)); continue
            r = re.search(r'^TPID %d %d %d %s (\d+) ' % (i, m, n, re.escape(name)), b['text'], re.M)
            if r:
                res[(m, n, name)] = int(r.group(1))
    return res


iso_res = {}


def dm_curves(B):
    """(kind, m, n) of the run pair -> dict of Magma's answers on the curve (loop format of run 18); iso_res: the
    generators proved through a 2-power isogenous curve"""
    iso_res.clear()
    ev = {}; hg = {}
    for l in open(os.path.join(G1, 'dm_evidence.txt')):
        if l.startswith('#') or not l.strip():
            continue
        r = l.split()
        ev[(r[2],) + tuple(map(int, r[1].split(',')))] = Fr(r[3].split('=')[1])
        hg[(r[2],) + tuple(map(int, r[1].split(',')))] = float(r[4].split('=')[1])
    res = {}
    for b in B:                                   # run 18, second pass: MordellWeilGroup on a 2-power isogenous curve
        for mt in re.finditer(r'E:=EllipticCurve\((\[[-0-9,]+\])\); P:=E!\[([-0-9/]+),([-0-9/]+)\]; M:=MinimalModel\(E\); '
                              r'I:=IsogenousCurves\(M\);.*?print "ISOMW", (\d+), "(E04|D1)", (\d+), (\d+),', b['input']):
            a = json.loads(mt.group(1)); x, y = Fr(mt.group(2)), Fr(mt.group(3))
            i, kind, m, n = int(mt.group(4)), mt.group(5), int(mt.group(6)), int(mt.group(7))
            key = (kind, m, n)
            if a != model(m, n, kind) or ev.get(key) != x or not on_curve(a, x, y):
                fail('ISOMW %s %d,%d: the curve or the point sent is not the census\'s' % key); continue
            if b['input'][mt.start():].split('\n', 1)[0].rstrip() != t_isomw(a, x, y, i, kind, m, n):
                fail('ISOMW %s %d,%d: the request is not the template' % key); continue
            tag = '%d %s %d %d' % (i, kind, m, n)
            r = re.search(r'ISOMW %s X (\[[-0-9, ]+\])\s*SB ([0-9.]+) group\s*Abelian Group isomorphic to ([^\n]*)\n.*?'
                          r'proved (true|false) (true|false) deg (\d+) M (\[[-0-9, ]+\])\s*S \[(.*?)\]\s*\[(.*?)\]\s*hP ([0-9.]+)'
                          % tag, b['text'], re.S)
            if not r:
                continue                                                   # not reached within the 60 s
            M = json.loads(r.group(7).replace(' ', ''))
            if not isomorphic(M, a):
                fail('ISOMW %s %d,%d: Magma\'s M is not isomorphic to the curve' % key); continue
            pts = points(r.group(8)); hs = [h.strip() for h in r.group(9).replace('\n', ' ').split(',')]
            if not all(P is None or on_curve(M, *P) for P in pts):
                fail('ISOMW %s %d,%d: a point of the saturated image is not on M' % key); continue
            nz = [h for h in hs if Fr(h) != 0]
            iso_res[key] = dict(proved=(r.group(4) == 'true' and r.group(5) == 'true'), deg=int(r.group(6)),
                                group=r.group(3).strip(), same_height=(len(nz) == 1 and nz[0][:22] == r.group(10)[:22]),
                                stamp=b['stamp'])
    for b in B:
        mt = re.search(r'E:=EllipticCurve\((\[[-0-9,]+\])\); P:=E!\[([-0-9/]+),([-0-9/]+)\]; M,iso:=MinimalModel\(E\); '
                       r'print "CURVE", (\d+), "(E04|D1)", (\d+), (\d+), M;', b['input'])
        if not mt:
            continue
        a = json.loads(mt.group(1)); x, y = Fr(mt.group(2)), Fr(mt.group(3))
        i, kind, m, n = int(mt.group(4)), mt.group(5), int(mt.group(6)), int(mt.group(7))
        key = (kind, m, n)
        if a != model(m, n, kind):
            fail('DM %s %d,%d: the curve sent is not the curve of the run pair' % key); continue
        if key not in ev or ev[key] != x or not on_curve(a, x, y):
            fail('DM %s %d,%d: the point sent is not the generator G of dm_evidence.txt on the curve' % key); continue
        if b['input'] not in (t_dm(a, x, y, i, kind, m, n, True), t_dm(a, x, y, i, kind, m, n, False)):
            fail('DM %s %d,%d: the request is not the template' % key); continue
        T = b['text']; tag = '%d %s %d %d' % (i, kind, m, n)
        r = dict(stamp=b['stamp'])
        cm = re.search(r'CURVE %s Elliptic Curve defined by (.*?)\s+over\s+Rational\s+Field' % tag, T, re.S)
        if cm:
            M = parse_magma_curve(cm.group(1))
            if not isomorphic(M, a):
                fail('DM %s %d,%d: Magma\'s minimal model is not isomorphic to the curve' % key)
            r['M'] = M
        bm = re.search(r'BOUND %s (\d+) torsion \[([^\]]*)\]' % tag, T)
        if bm:
            r['bound'] = int(bm.group(1)); r['torsion'] = [int(z) for z in bm.group(2).replace(' ', '').split(',')]
        hm = re.search(r'HEIGHT %s ([0-9.]+)' % tag, T)
        if hm:
            r['height'] = hm.group(1)
            if abs(float(hm.group(1)) - hg[key]) > 6e-4:      # dm_evidence.txt records hG to 4 decimals (Sage)
                fail('DM %s %d,%d: Magma\'s height of G differs from dm_evidence.txt\'s hG' % key)
        sm = re.search(r'SAT50 %s \[(.*?)\]\s*\[(.*?)\]' % tag, T, re.S)
        if sm and 'M' in r:
            pts = points(sm.group(1)); hs = [h.strip() for h in sm.group(2).replace('\n', ' ').split(',')]
            if not all(P is None or on_curve(r['M'], *P) for P in pts):
                fail('DM %s %d,%d: a point of Magma\'s saturation is not on the minimal model' % key)
            nz = [h for h in hs if Fr(h) != 0]
            r['sat50'] = (len(nz) == 1 and 'height' in r and nz[0][:22] == r['height'][:22])
        mm = re.search(r'MW %s\s*Abelian Group isomorphic to ([^\n]*)\n.*?\[(.*?)\]\s*\[([^\]]*)\]\s*\[(.*?)\]\s*(true|false) (true|false)'
                       % tag, T, re.S)
        if mm and 'M' in r:
            gens = points(mm.group(2)); orders = [int(z) for z in mm.group(3).replace(' ', '').replace('\n', '').split(',')]
            hs = [h.strip() for h in mm.group(4).replace('\n', ' ').split(',')]
            if not all(P is None or on_curve(r['M'], *P) for P in gens):
                fail('DM %s %d,%d: a generator of MordellWeilGroup is not on the minimal model' % key)
            inf = [h for h, o in zip(hs, orders) if o == 0]
            r['mw'] = dict(group=mm.group(1).strip(), proved=(mm.group(5) == 'true' and mm.group(6) == 'true'),
                           same_height=(len(inf) == 1 and 'height' in r and inf[0][:22] == r['height'][:22]))
        old = res.get(key)
        score = lambda z: 0 if z is None else 1 + ('bound' in z) + bool(z.get('sat50')) + ('mw' in z)
        if score(r) >= score(old):
            res[key] = r
    for key, v in iso_res.items():
        if key in res:
            res[key]['mwiso'] = v
    return res


def four_points(B):
    recs = {tuple(json.loads(l)['pair']): json.loads(l) for l in open(os.path.join(G1, 'dm4_log.jsonl')) if l.strip()}
    res = {}
    for b in B:
        mt = re.search(r'E:=EllipticCurve\((\[[-0-9,]+\])\); M,iso:=MinimalModel\(E\); print "CURVE", (\d+), "E0L", (\d+), (\d+), M;\n'
                       r'Q:=\[E!\[([-0-9]+),([-0-9]+)\], E!\[([-0-9]+),([-0-9]+)\], E!\[([-0-9]+),([-0-9]+)\]\];', b['input'])
        if not mt:
            continue
        a = json.loads(mt.group(1)); i, m, n = int(mt.group(2)), int(mt.group(3)), int(mt.group(4))
        rec = recs[(m, n)]
        Q = [(int(mt.group(5 + 2 * k)), int(mt.group(6 + 2 * k))) for k in range(3)]
        if a != [int(z) for z in rec['model']] or Q != [tuple(int(z) for z in P) for P in rec['G_T']]:
            fail('four points %d,%d: the curve or the points sent are not those of dm4_log.jsonl' % (m, n)); continue
        if b['input'] != t_four(a, rec['G_T'], rec['R0_T'], i, m, n):
            fail('four points %d,%d: the request is not the template' % (m, n)); continue
        T = b['text']; tag = '%d E0L %d %d' % (i, m, n); r = dict(stamp=b['stamp'])
        cm = re.search(r'CURVE %s Elliptic Curve defined by (.*?)\s+over\s+Rational\s+Field' % tag, T, re.S)
        Mfp = parse_magma_curve(cm.group(1)) if cm else None
        if Mfp is None or not isomorphic(Mfp, a) or Mfp != [int(z) for z in rec['min_model']]:
            fail('four points %d,%d: Magma\'s minimal model is not dm4\'s minimal model of the curve' % (m, n)); continue
        bm = re.search(r'BOUND %s (\d+) torsion' % tag, T)
        if bm:
            r['bound'] = int(bm.group(1))
        gm = re.search(r'GRAM %s\s*(\[.*?\])\s*REG ([0-9.]+) INDEP (true|false)' % tag, T, re.S)
        if gm:
            vals = [float(z) for z in re.findall(r'-?[0-9]+\.[0-9]+', gm.group(1))]
            dev = max(abs(v - w) for v, w in zip(vals, sum(rec['gram'], [])))
            r['gram_dev'] = dev; r['reg'] = gm.group(2); r['indep'] = gm.group(3) == 'true'
            r['reg_dev'] = abs(float(gm.group(2)) - rec['reg'])
        sm = re.search(r'SAT50 %s (\[.*?\])\s+REGSAT ([0-9.]+)' % tag, T, re.S)
        if sm and 'reg' in r:
            if not all(P is None or on_curve(Mfp, *P) for P in points(sm.group(1))):
                fail('four points %d,%d: a point of Magma\'s saturation is not on its minimal model' % (m, n)); continue
            r['sat50'] = sm.group(2)[:22] == r['reg'][:22]
        res[(m, n)] = r
    return res


# ------------------------------------------------------------------------------------------------ the summary
def evaluate(raw_text=None):
    """the summary text and the counts from a transcript (FAIL collects every refusal)"""
    import descent2
    import rank0_lvalue
    if descent2.report() != open(descent2.OUT).read():
        fail('descent2.py: the output differs from rank0_selmer.txt')
    sel = {}
    for l in open(descent2.OUT):
        mt = re.match(r'(\d+),(\d+) (\S+) .*: class of (\d+) curves, (\d+) with full 2-torsion: (.*); certificate: (\S+)', l)
        if mt:
            dims = [int(z) for z in re.findall(r'dim (\d+)', mt.group(6))]
            sel.setdefault((int(mt.group(1)), int(mt.group(2))), []).append((mt.group(3), min(dims), mt.group(7)))
    lv = {}
    if os.path.exists(rank0_lvalue.TXT):
        rank0_lvalue.check(False)
        for l in open(rank0_lvalue.TXT):
            mt = re.match(r'(\d+),(\d+) (\S+) N = (\d+): (.*)$', l)
            if mt:
                lv[(int(mt.group(1)), int(mt.group(2)))] = (mt.group(5).endswith(('certified positive', 'certified by isogeny')),
                                                              'by isogeny' in mt.group(5))
    tors = set()                                      # rank0_torsion.txt: the pairs whose torsion step closes without PARI
    cur = None
    for l in open(os.path.join(HERE, 'rank0_torsion.txt')):
        mt = re.match(r'(\d+) (\d+)\s+\S+\s+B = ', l)
        if mt:
            cur = (int(mt.group(1)), int(mt.group(2)))
        if cur and l.rstrip().endswith('global.py analyse: closes'):
            tors.add(cur)
    B = blocks(raw_text)
    R0 = rank0(B); DM = dm_curves(B); FP = four_points(B)
    # Magma's TwoSelmerGroup against the own 2-descent, on the curves w*f0*f8 y^2 = x(x + m^4)(x + n^4) it was asked for
    nsel = 0
    for b in B:
        for mt in re.finditer(r'^SEL2 (\d+) (\d+) (\d+) w\*f0\*f8 (\d+) ', b['text'], re.M):
            m, n, size = int(mt.group(2)), int(mt.group(3)), int(mt.group(4))
            d, _ = descent2.selmer_dim(-m ** 4, -n ** 4)
            if 2 ** d != size:
                fail('TwoSelmerGroup of w*f0*f8 of (%d,%d): Magma %d, own descent 2^%d' % (m, n, size, d))
            nsel += 1
    for (m, n, name), v in R0.items():                  # "The 2-Selmer group has rank r" in MordellWeilShaInformation
        if v['sel'] is not None and name in ('w*f0*f8', 'iso(w*K)'):
            e2, e3 = (-m ** 4, -n ** 4) if name == 'w*f0*f8' else (4 * (m * m - n * n) ** 2, -16 * m * m * n * n)
            d, _ = descent2.selmer_dim(e2, e3)
            if d != v['sel']:
                fail('2-Selmer rank of %s of (%d,%d): Magma %d, own descent %d' % (name, m, n, v['sel'], d))
            nsel += 1
    rows = tsv_rows()
    bypair = {}
    for r in rows:
        bypair.setdefault(r['pair'], []).append(r)
    good0 = [(k, v) for k, v in R0.items() if v['result'] == (0, 0)]
    TP = tpid(B); mroute = {}
    lines = ['# Written by an AI model (h18, run 18), not read by a person. Written by check_second_program.py --write;',
             '# one line per computation-only census pair: pair, method, second programs (read by scripts/tools/census_table.py).']
    counts = {}
    for p in sorted(bypair):
        rs = bypair[p]; meth = rs[0]['method']; parts = []
        two = False
        if meth == 'rank 0 (ellrank)':
            # Magma's rank 0 by a descent: MWSI's Cassels-Tate route, else TwoPowerIsogenyDescentRankBound = 0 (its
            # "Analytic rank = 0" is a numerical L-value with no value or error bound printed, so it is not used)
            routes = [(k, 'ct') for k, v in good0 if v['why'].startswith('Cassels-Tate')] + \
                     [(k, 'tp') for k, v in TP.items() if v == 0]
            found = None
            for kind_ in ('ct', 'tp'):
                for k, how in routes:
                    if how != kind_:
                        continue
                    for r in rs:
                        L = 0 if model(*k) == r['model'] else joined(r['model'], model(*k))
                        if L is not None and (found is None or (found[2] > 0 and L == 0)):
                            found = (k, how, L)
                if found:
                    break
            if found:
                (km, kn, kname), how, L = found
                what = ('Magma: rank 0 by 2-descent and the Cassels-Tate pairing (`MordellWeilShaInformation`)' if how == 'ct'
                        else 'Magma: `TwoPowerIsogenyDescentRankBound` = 0 (its `MordellWeilShaInformation` answer rests on a '
                             'numerical analytic rank, not used)')
                where = ('on this curve' if L == 0 else 'on `%s` of (%d,%d), joined to this curve by %s (exact)' % (
                    kname, km, kn, 'one rational 2-isogeny' if L == 1 else '%d rational 2-isogenies' % L))
                parts.append(what + ' ' + where)
                two = True
                mroute[how] = mroute.get(how, 0) + 1
            else:
                fail('%d,%d: no Magma rank-0 answer by a descent on the curve or its class' % p)
                parts.append('Magma: no answer by a descent')
            if p in tors:
                parts.append('torsion step without PARI (`rank0_torsion.py`)')
            if p in lv and lv[p][0]:
                parts.append('`L(E,1) > 0` without PARI (`rank0_lvalue.py`%s; given modularity and Kolyvagin)%s' % (
                    ', through an exact isogeny chain' if lv[p][1] else '',
                    ', so its certificate uses PARI nowhere (PARI only found the curve)' if p in tors else ''))
            else:
                parts.append('`L(E,1)` without PARI: not reached')
            if p in sel:
                d = min(x[1] for x in sel[p])
                parts.append('own exact 2-descent: dim Sel² ≥ %d on each of the 3 curves with full rational 2-torsion of '
                             'the class (8 curves), so none has the input of K7\'s generator (`descent2.py`)' % d)
        elif meth == 'Demjanenko-Manin, three curves':
            r = rs[0]; key = (r['curve'],) + r['run']
            if key in DM and DM[key].get('bound') == 1:
                d = DM[key]
                s = 'Magma (h18, verbatim): rank ≤ 1'
                if d.get('sat50'):
                    s += ', the generator saturated at every prime ≤ 50'
                if d.get('mw', {}).get('proved') and d['mw']['same_height']:
                    s += (', `MordellWeilGroup` = %s with a generator of the same height (Magma\'s two proof flags true)'
                          % d['mw']['group'])
                elif d.get('mwiso', {}).get('proved') and d['mwiso']['same_height']:
                    s += (', generators from `MordellWeilGroup` on a %d-isogenous curve (Magma\'s two proof flags true), its '
                          'image saturated at the primes dividing %d, a generator of the same height' % (d['mwiso']['deg'], d['mwiso']['deg']))
                parts.append(s)
        elif meth == 'four points':
            f = FP.get(p, {})
            if f.get('bound') == 3 and f.get('indep') and f.get('gram_dev', 1) < 1e-6 and f.get('sat50'):
                parts.append('Magma (h18, verbatim): rank ≤ 3, the three points independent with dm4\'s height pairing '
                             'matrix (to 1e-6) and regulator %s, saturated at every prime ≤ 50' % f['reg'][:10])
                two = True
            else:
                parts.append('Magma: no complete answer')
        lines.append('%d,%d\t%s\t%s' % (p[0], p[1], meth, '; '.join(parts)))
        if meth in ('rank 0 (ellrank)', 'four points'):
            counts[meth] = counts.get(meth, 0) + two
    text = '\n'.join(lines) + '\n'
    nd = sum(1 for k, v in DM.items() if v.get('bound') == 1)
    ns = sum(1 for k, v in DM.items() if v.get('sat50'))
    nm = sum(1 for k, v in DM.items() if (v.get('mw', {}).get('proved') and v['mw']['same_height'])
             or (v.get('mwiso', {}).get('proved') and v['mwiso']['same_height']))
    msg = ('%d requests; Magma\'s 2-Selmer order = the own descent\'s on %d curves; rank 0: %d of 60 pairs with Magma rank 0 by a descent on the curve or its class (%d Cassels-Tate, %d TwoPowerIsogenyDescentRankBound); DM curves: %d with rank <= 1 '
           'verbatim, %d with the generator saturated at p <= 50, %d with the generators proved by MordellWeilGroup; four points: %d of 2' % (
               len(B), nsel, counts.get('rank 0 (ellrank)', 0), mroute.get('ct', 0), mroute.get('tp', 0), nd, ns, nm,
               counts.get('four points', 0)))
    return text, msg


NEGATIVE = [
    ('a coefficient of a curve sent to MordellWeilShaInformation changed',
     'E:=EllipticCurve([0,6688322,0,5323914784321,0]); t:=Cputime(); x:=MordellWeilShaInformation(E)',
     'E:=EllipticCurve([0,6688323,0,5323914784321,0]); t:=Cputime(); x:=MordellWeilShaInformation(E)'),
    ('the reason removed from a rank-0 answer', 'After using Cassels-Tate:</line><line>    0 &lt;= Rank(E) &lt;= 0',
     'After using nothing:</line><line>    0 &lt;= Rank(E) &lt;= 0'),
    ('Magma\'s printed model changed', 'y^2 = x^3 - x^2 - 53761*x + 3224065', 'y^2 = x^3 - x^2 - 53761*x + 3224066'),
    ('the generator sent for (15,8) E04 changed', 'P:=E![-83521,13446881]', 'P:=E![-83521,13446882]'),
    ('a point of a saturation moved off the curve', '(-96 : 2737 : 1)', '(-96 : 2738 : 1)'),
    ('a height of a saturation changed (in the 6th decimal)', '3.15761672378131825480146259558 ]</line><line>0.030',
     '3.15761772378131825480146259558 ]</line><line>0.030'),
    ('the rank bound of a four-point curve changed', 'BOUND 1 E0L 593 257 3', 'BOUND 1 E0L 593 257 4'),
    ('Magma\'s "proved" flag of a MordellWeilGroup on an isogenous curve changed',
     'proved true true deg 2 M [ 0, -1, 0, -632882817, -4259745444735 ]', 'proved false true deg 2 M [ 0, -1, 0, -632882817, -4259745444735 ]'),
    # review refh18's forgeries of the request text (M2) and of the descent answer used for rank 0 (M3)
    ('the saturation bound of one DM request lowered to 5', 'S:=Saturation([iso(P)] cat tg, 50)', 'S:=Saturation([iso(P)] cat tg, 5)'),
    ('the saturation bound of every DM and four-point request lowered to 2', 'cat tg, 50)', 'cat tg, 2)', -1),
    ('Saturation(pts, Degree(psi)) replaced by Saturation(pts, 1)', 'S:=Saturation(pts, Degree(psi));', 'S:=Saturation(pts, 1);'),
    ('the saturation bound of a four-point request lowered to 3', 'S:=Saturation([iso(X) : X in Q] cat tg, 50)',
     'S:=Saturation([iso(X) : X in Q] cat tg, 3)'),
    ('the rank-bound call of a DM request replaced by the constant 1', 'hi:=TwoPowerIsogenyDescentRankBound(M,T); print "BOUND"',
     'hi:=1; print "BOUND"'),
    ('the rank-bound call of a TPID request replaced by the constant 0',
     'hi:=TwoPowerIsogenyDescentRankBound(M,T); print "TPID", 0, 40, 9,', 'hi:=0; print "TPID", 0, 40, 9,'),
    ('a TwoPowerIsogenyDescentRankBound answer used for rank 0 changed (0 -> 2)', '<line>TPID 0 40 9 w*K 0 ', '<line>TPID 0 40 9 w*K 2 '),
    ('a Gram entry of a four-point curve changed', '[14.7349424037146530247984539835 -5.56124276546179264406729569184',
     '[14.7449424037146530247984539835 -5.56124276546179264406729569184'),
]


def negative():
    base = open(RAW).read(); ref, _ = evaluate(base); ok = 0
    if FAIL:
        sys.exit('check_second_program --negative: the committed transcript fails: %s' % FAIL)
    for item in NEGATIVE:
        label, old, new = item[:3]; count = item[3] if len(item) > 3 else 1
        if base.count(old) < 1:
            sys.exit('check_second_program --negative: the text to change is not in the transcript: ' + label)
        del FAIL[:]
        text, _ = evaluate(base.replace(old, new, count))
        refused = bool(FAIL) or text != ref
        print('  %-75s %s' % (label, 'refused' if refused else 'ACCEPTED'))
        ok += refused
    del FAIL[:]
    if ok != len(NEGATIVE):
        sys.exit('check_second_program --negative: a forged transcript was accepted')
    print('check_second_program --negative: OK (%d forged transcripts, all refused)' % len(NEGATIVE))


def main(argv):
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    if '--negative' in argv:
        return negative()
    text, msg = evaluate()
    if '--write' in argv:
        open(SUMMARY, 'w').write(text)
    elif open(SUMMARY).read() != text:
        fail('second_program.tsv differs from the transcripts')
    if FAIL:
        for f in FAIL:
            print('FAIL', f)
        sys.exit('check_second_program: %d failures' % len(FAIL))
    print('check_second_program: OK (' + msg + ')')


if __name__ == '__main__':
    main(sys.argv[1:])
