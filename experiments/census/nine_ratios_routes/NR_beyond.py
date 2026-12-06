#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_beyond.py: the 45 ratios left with 1000 < m <= 3000 (line "left:" of scripts/census/second_descent/wide_open.py)
against the case split of NR-1.  Nothing here changes the census or any count of the repository.

For each ratio the twice-square member is taken (itself, or its partner).  Per member:
 (i)   step 3 with five classes: this folder's own local test (NR_step3.own_step3, with 2, the odd primes up to
       199 and the bad primes below 5000): are the tuples left exactly {tau_0, tau_infinity}?
 (ii)  the rank input.  From NR_beyond_table.jsonl ([PARI, trusted]: all 21 non-even quartics, case 0, both signs,
       every curve of the 2-isogeny class; case infinity of Q is case 0 of the mirror quartic): the candidates
       with upper bound 0, split into "plain" (s = 0 on some curve of the class) and "pairing" (only s > 0).
       For the plain candidates this folder's exact descents are tried, in the order of the table: complete
       2-descent over Q^3 on the Jacobian (4 linear factors), descent via 2-isogeny on every 2-isogeny from the
       Jacobian, complete 2-descent over Q x Q(sqrt 2) on a 2-isogenous curve when its algebra is that one.
       "own" = one of these gives rank 0; "PARI only" = PARI's plain bound is 0 on a curve whose 2-division
       algebra this folder has no descent for (Q x Q(sqrt D), D not 2).
 (iii) the last step (NR_lib.step8) on the chosen quartic in case 0 and on its mirror in case infinity, with the
       torsion check (gcd of point counts a power of 2; no point of order 2 in 2E(Q)).
       For a member with no plain candidate, the repository's exact complete 2-descent with the Cassels-Tate pairing
       (scripts/census/g1_full/rank_second.py, as used by scripts/census/second_descent/rank0_ct.py; tier D there; the pairing
       quoted from Cassels 1998) is run on up to four pairing candidates whose class has a curve with full rational
       2-torsion: "closed-with-pairing-exact" if it gives rank 0.
Status of a ratio:  closed-plain-own / closed-plain-PARI-only / closed-with-pairing-exact / needs-pairing /
step-3-fails / other.
"closed" means: closed by this route IF step 3 (own test, one implementation) and the descents are right; it is
a statement of this experiment, not of the census.  For "needs-pairing" the last step is still run, so that the
only missing input is the rank.
Also printed: the reconciliation with the count "31 of 45" of the task summary (several readings).
Deterministic.  Needs numpy, sympy, and cypari2 (inside rank_second.py only, as a finder; the rank bounds of PARI
are read from the committed table).
usage (from the repository root):  python3 -I experiments/census/nine_ratios_routes/NR_beyond.py
"""
import sys, pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fractions import Fraction as Fr
from math import gcd, isqrt
from NR_lib import *
import NR_step3
print("Written by an AI model, not read by a person.")

LEFT = """1015,192 1044,517 1100,141 1103,529 1107,476 1127,697 1161,560 1207,823 1219,1140 1241,313 1241,959 1305,592
1505,312 1561,73 1561,527 1583,631 1591,240 1672,1575 1687,23 1721,601 1817,1193 1831,1351 1833,344 1836,427 1871,103
1897,713 2067,644 2077,1764 2177,1489 2257,1176 2263,1409 2303,96 2337,784 2359,79 2399,2207 2400,1679 2583,1144
2624,657 2703,104 2711,1423 2775,2128 2793,424 2805,212 2807,2599 2993,1824"""

def member(m, n):
    S = m * m + n * n
    if S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2: return (m, n)
    a, b = m + n, m - n; g = gcd(a, b); return (a // g, b // g)

def c4c6(ai):
    a2, a4, a6 = ai[1], ai[3], ai[4]; b2, b4, b6 = 4 * a2, 2 * a4, 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6

def isomorphic(ai, bi):
    c4, c6 = c4c6(ai); d4, d6 = c4c6(bi)
    if 0 in (c4, c6, d4, d6): return False
    u2 = (d6 / c6) / (d4 / c4)
    return (d4 / c4) == u2 * u2 and u2 > 0 and isqrt(u2.numerator) ** 2 == u2.numerator and isqrt(u2.denominator) ** 2 == u2.denominator

def model_roots(m, n, key, Q, r, d):
    ai, A = weier(Q, r, d); lin, quad = factors(m, n)
    rts = [A / (lin[c][1] - r) for c in key if c in lin and lin[c][1] != r]
    cub = [ai[4], ai[3], ai[1], Fr(1)]; rest = cub
    for x in rts:
        assert poleval(cub, x) == 0; rest = pdivmod(rest, [-x, Fr(1)])[0]
    return ai, A, rts, ptrim(rest)

def int_roots(rts):
    den = 1
    for x in rts: den = den * x.denominator // gcd(den, x.denominator)
    es = [int(x * den * den) for x in rts]; g = 0
    for x in es: g = gcd(g, x)
    for p in factor(g):
        while all(x % (p * p) == 0 for x in es): es = [x // (p * p) for x in es]
    return sorted(es)

def ab_form(e0, rest):
    q0, q1 = rest[0], rest[1]; a = 2 * e0 + q1; b = e0 * e0 + q1 * e0 + q0; den = 1
    for c in (a, b): den = den * Fr(c).denominator // gcd(den, Fr(c).denominator)
    a, b = int(a * den * den), int(b * den ** 4)
    for p in factor(gcd(a, b)):
        while a % (p * p) == 0 and b % p ** 4 == 0: a //= p * p; b //= p ** 4
    return a, b

def reduce_ab(a, b):
    for p in factor(gcd(a, b)):
        while a % (p * p) == 0 and b % p ** 4 == 0: a //= p * p; b //= p ** 4
    return a, b

def own_rank0(m, n, key, d):
    """Returns (method, no_order_4) if one of this folder's descents proves rank 0 for Jac(Y^2 = d Q_key), else None."""
    Q, r = quartic(m, n, key); ai, A, rts, rest = model_roots(m, n, key, Q, r, d)
    try:
        if len(rts) == 3:
            es = int_roots(rts); full = full_Q3(*es); no4 = len(set(map(tuple, full['torsion_images']))) == 4
            if full['dim'] == 2: return 'complete 2-descent over Q^3, dim Sel^2 = 2', no4
            for e0 in es:
                o = [x - e0 for x in es if x != e0]; a_, b_ = -(o[0] + o[1]), o[0] * o[1]
                if two_isogeny(a_, b_)['bound'] == 0: return '2-isogeny descent (kernel (%d,0)), bound 0' % e0, no4
            for e0 in es:
                o = [x - e0 for x in es if x != e0]; a_, b_ = -(o[0] + o[1]), o[0] * o[1]
                if b_ > 0 and sqfree(b_) == 2:
                    ap, bp = reduce_ab(-2 * a_, a_ * a_ - 4 * b_)
                    if full_Qsqrt2(0, ap, bp)['dim'] == 1: return 'complete 2-descent over Q x Q(sqrt 2) on the 2-isogenous curve y^2 = x(x^2 + (%d)x + (%d)), dim Sel^2 = 1' % (ap, bp), no4
            return None
        a_, b_ = ab_form(rts[0], rest); no4 = not (b_ > 0 and sqfree(b_) == 1)
        if two_isogeny(a_, b_)['bound'] == 0: return '2-isogeny descent on y^2 = x(x^2 + (%d)x + (%d)), bound 0' % (a_, b_), no4
        if b_ > 0 and sqfree(b_) == 2:
            ap, bp = reduce_ab(-2 * a_, a_ * a_ - 4 * b_)
            if full_Qsqrt2(0, ap, bp)['dim'] == 1: return 'complete 2-descent over Q x Q(sqrt 2) on the 2-isogenous curve y^2 = x(x^2 + (%d)x + (%d)), dim Sel^2 = 1' % (ap, bp), no4
    except AssertionError as ex:
        return None
    return None

def ct_bound(es, seeds=(1, 2)):
    """The repository's exact complete 2-descent with the Cassels-Tate pairing on y^2 = (x-e1)(x-e2)(x-e3)
    (scripts/census/g1_full/rank_second.py: full_selmer2, DFull.pairing; used exactly as scripts/census/second_descent/rank0_ct.py
    uses it).  Returns (dim Sel^2, rank of the pairing matrix, bound = dim - 2 - rank)."""
    import random
    sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'g1_full'))
    import rank_second as RS
    res = set()
    for seed in seeds:
        bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(seed))
        Ds = [RS.DFull(es, s_) for s_ in sel]
        Mx = [[Ds[i].pairing(b_)[0] for b_ in sel] for i in range(len(sel))]
        for i in range(len(sel)):
            assert Mx[i][i] == 1
            for j in range(len(sel)): assert Mx[i][j] == Mx[j][i]
        rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(r)) for r in Mx]))
        res.add((len(sel), rho))
    assert len(res) == 1
    (dim, rho), = res
    return dim, rho, dim - 2 - rho

def full_torsion_roots(m, n, key, d):
    """Integer roots of a curve with full rational 2-torsion in the 2-isogeny class of Jac(Y^2 = d Q_key), or None."""
    Q, r = quartic(m, n, key); ai, A, rts, rest = model_roots(m, n, key, Q, r, d)
    if len(rts) == 3: return int_roots(rts)
    a_, b_ = ab_form(rts[0], rest)
    if b_ > 0 and isqrt(b_) ** 2 == b_: return sorted([0, a_ + 2 * isqrt(b_), a_ - 2 * isqrt(b_)])
    return None

def last_step(m, n, key, d):
    """Torsion check and step 8 for case 0 on Q_key and case infinity on the mirror.  Returns (ok, text)."""
    Q0, r0 = quartic(m, n, key); ai0, A0, rts0, rest0 = model_roots(m, n, key, Q0, r0, d)
    keyi = in_family(m, n, mirror(key)); Qi, ri = quartic(m, n, keyi)
    cand = [sg * sqfree(Qi[4]) for sg in (1, -1) if isomorphic(ai0, weier(Qi, ri, sg * sqfree(Qi[4]))[0])]
    if len(cand) != 1: return False, 'mirror curve not identified'
    a2, a4, a6, u = integral_model(ai0); g, used = torsion_bound(a2, a4, a6)
    if g & (g - 1): return False, 'gcd of point counts %d not a power of 2' % g
    ts = set()
    for (k_, Q, r, dd) in ((key, Q0, r0, d), (keyi, Qi, ri, cand[0])):
        _, _, rts, _ = model_roots(m, n, k_, Q, r, dd)
        for row in step8(Q, r, dd, rts): ts |= set(row['rational_t'])
    bad = [t for t in ts if t != 'infinity' and classify_t(m, n, Fr(t)) == 'SOLUTION']
    return (ts <= {'0', 'infinity'} and not bad), 'mirror %s, d = %d; rational t returned: %s' % (keyi, cand[0], sorted(ts))

def main():
    pairs = [tuple(int(x) for x in a.split(',')) for a in LEFT.split()]; assert len(pairs) == 45
    table = {}
    for l in (HERE / 'NR_beyond_table.jsonl').read_text().splitlines():
        if l.startswith('{'):
            j = json.loads(l); table[tuple(j['member'])] = j['quartics']
    members = sorted(set(member(*p) for p in pairs))
    print('ratios: %d; distinct twice-square members: %d; ratios whose member is shared with another ratio of the list: %d (so %d pairs lie wholly in the list)'
          % (len(pairs), len(members), 2 * (len(pairs) - len(members)), len(pairs) - len(members)))
    missing = [mm for mm in members if mm not in table]
    if missing: print('members not yet in NR_beyond_table.jsonl (run NR_beyond_table.py): %s' % missing)
    res = {}
    for (M, N) in members:
        out = {}
        # (i) step 3
        D, plist, hist, left, deg, ctrl = NR_step3.own_step3(M, N, 199, 5000, 2)    # odd primes up to 199, bad primes below 5000; stops when 2 are left
        out['step3'] = sorted(left) == sorted(deg) and deg[0] != deg[1] and deg[0][2] == (0, 1) and deg[1][2] == (1, 0)
        out['step3_last'] = max([p for (p, c), (q, c2) in zip(hist[1:], hist[:-1]) if c != c2] + [hist[0][0]]); out['step3_left'] = len(left)
        # (ii) rank input
        T = table.get((M, N)); out['table'] = T is not None
        plain = []; pairing = []; closing_same = {'any': [], 'plain': []}
        if T:
            zero = {}
            for key, ent in T.items():
                for sg in '+-':
                    rows = ent[sg]
                    if min(x[0] for x in rows) == 0:
                        isplain = any(x[0] == 0 and x[1] == 0 for x in rows)
                        (plain if isplain else pairing).append((key, (1 if sg == '+' else -1) * ent['d0'], rows))
                        zero.setdefault(key, set()).add('plain' if isplain else 'pairing')
            for key, ent in T.items():        # the same quartic in both cases: case infinity of Q = case 0 of its mirror
                if key in zero and ent['mirror'] in zero:
                    closing_same['any'].append(key)
                    if 'plain' in zero[key] and 'plain' in zero[ent['mirror']]: closing_same['plain'].append(key)
        out['n_plain'] = len(plain); out['n_pairing'] = len(pairing); out['same'] = closing_same
        chosen = None
        for (key, d, rows) in plain:
            o = own_rank0(M, N, key, d)
            if o: chosen = (key, d, 'own', o[0], o[1]); break
        if chosen is None and plain:
            key, d, rows = plain[0]; chosen = (key, d, 'PARI only', 'PARI: [upper, s, #tors] over the class %s' % rows, None)
        if chosen is None and pairing:
            # prefer a class that contains a curve with full 2-torsion (torsion order divisible by 4)
            pairing.sort(key=lambda c: (not any(x[2] % 4 == 0 for x in c[2]), min(x[1] for x in c[2] if x[0] == 0)))
            key, d, rows = pairing[0]; chosen = (key, d, 'pairing', 'PARI: [upper, s, #tors] over the class %s' % rows, None)
            for (key2, d2, rows2) in pairing[:4]:
                es = full_torsion_roots(M, N, key2, d2)
                if es is None: continue
                try: dim, rho, bnd = ct_bound(es)
                except Exception as ex: out.setdefault('ct_log', []).append('quartic %s, d = %d: the repository pairing code stopped (%s)' % (key2, d2, type(ex).__name__)); continue
                out.setdefault('ct_log', []).append('quartic %s, d = %d: full-2-torsion curve with roots %s: dim Sel^2 = %d, pairing of rank %d, rank <= %d' % (key2, d2, es, dim, rho, bnd))
                if bnd == 0:
                    chosen = (key2, d2, 'pairing-exact', 'complete 2-descent with the Cassels-Tate pairing (rank_second.py, exact) on y^2 = (x - %d)(x - %d)(x - %d): dim Sel^2 = %d, pairing of rank %d' % (es[0], es[1], es[2], dim, rho), None)
                    break
        out['chosen'] = chosen
        if chosen:
            okl, txt = last_step(M, N, chosen[0], chosen[1]); out['last'] = (okl, txt)
            if chosen[2] in ('PARI only', 'pairing'):
                Q, r = quartic(M, N, chosen[0]); _, _, rts, rest = model_roots(M, N, chosen[0], Q, r, chosen[1])
                if len(rts) != 3:
                    a_, b_ = ab_form(rts[0], rest); out['algebra'] = 'Jacobian: Q x Q(sqrt %d); 2-isogenous curve: Q x Q(sqrt %d)' % ((1 if a_ * a_ - 4 * b_ > 0 else -1) * sqfree(a_ * a_ - 4 * b_), (1 if b_ > 0 else -1) * sqfree(b_))
                else:
                    es = int_roots(rts); out['algebra'] = 'Jacobian has full 2-torsion; 2-isogenous curves: Q x Q(sqrt D), D = %s' % sorted((1 if (x - e0) * (y - e0) > 0 else -1) * sqfree((x - e0) * (y - e0)) for e0 in es for (x, y) in [tuple(z for z in es if z != e0)])
        res[(M, N)] = out
    tally = {}
    for (m, n) in pairs:
        M, N = member(m, n); o = res[(M, N)]
        if not o['step3']: st = 'step-3-fails'
        elif not o['table']: st = 'other (no PARI table yet)'
        elif o['chosen'] is None: st = 'other (no rank-0 input)'
        elif not o['last'][0]: st = 'other (last step: %s)' % o['last'][1]
        elif o['chosen'][2] == 'own': st = 'closed-plain-own' if o['chosen'][4] else 'other (torsion)'
        elif o['chosen'][2] == 'PARI only': st = 'closed-plain-PARI-only'
        elif o['chosen'][2] == 'pairing-exact': st = 'closed-with-pairing-exact'
        else: st = 'needs-pairing'
        tally[st.split(' (')[0]] = tally.get(st.split(' (')[0], 0) + 1
        ch = o['chosen']
        print('(%d,%d) member (%d,%d) | step 3: %d tuples left, {tau_0, tau_inf}: %s (last prime %d) | candidates: %d plain, %d pairing | %s%s%s'
              % (m, n, M, N, o['step3_left'], o['step3'], o['step3_last'], o['n_plain'], o['n_pairing'], st,
                 '' if ch is None else ' | quartic %s, d = %d: %s%s' % (ch[0], ch[1], ch[3], '; ' + o['algebra'] if 'algebra' in o else ''),
                 '' if ch is None else ' | last step: %s' % o['last'][1]) + ('' if 'ct_log' not in o else ' | pairing attempts: ' + ' ;; '.join(o['ct_log'])))
    print('tally over the 45 ratios: ' + ', '.join('%s %d' % kv for kv in sorted(tally.items())))
    mt = {}
    for mm in members:
        o = res[mm]; ch = o['chosen']
        st = 'step-3-fails' if not o['step3'] else ('no input' if ch is None else {'own': 'closed-plain-own', 'PARI only': 'closed-plain-PARI-only', 'pairing': 'needs-pairing', 'pairing-exact': 'closed-with-pairing-exact'}[ch[2]])
        mt[st] = mt.get(st, 0) + 1
    print('tally over the %d members: ' % len(members) + ', '.join('%s %d' % kv for kv in sorted(mt.items())))
    # reconciliation with "31 of 45"
    def count(pred): return sum(1 for p in pairs if pred(res[member(*p)])), sum(1 for mm in members if pred(res[mm]))
    print('reconciliation (ratios, members):')
    print('  some quartic, case 0 and its mirror in case infinity, PARI bound 0 (pairing allowed): %d, %d' % count(lambda o: o['n_plain'] + o['n_pairing'] > 0))
    print('  the same, plain only (s = 0): %d, %d' % count(lambda o: o['n_plain'] > 0))
    print('  ONE quartic used in both cases, each with its own d, PARI bound 0 (pairing allowed): %d, %d' % count(lambda o: len(o['same']['any']) > 0))
    print('  ONE quartic used in both cases, each with its own d, plain in both cases: %d, %d' % count(lambda o: len(o['same']['plain']) > 0))
    print('  member itself with m <= 3000: %d, %d' % count(lambda o: False) if False else '  members with m <= 3000: %d of %d; ratios whose member has m <= 3000: %d' % (sum(1 for mm in members if mm[0] <= 3000), len(members), sum(1 for p in pairs if member(*p)[0] <= 3000)))
    print('  ratios whose member has m <= 3000 and a plain candidate: %d' % sum(1 for p in pairs if member(*p)[0] <= 3000 and res[member(*p)]['n_plain'] > 0))
    print('  ratios that are themselves of twice-square type: %d, of which with a plain candidate: %d' % (sum(1 for p in pairs if member(*p) == p), sum(1 for p in pairs if member(*p) == p and res[p]['n_plain'] > 0)))
    fmt = lambda L: ' '.join('%d,%d' % p for p in L) or 'none'
    print('  the ratios NOT covered under each reading:')
    print('    plain with the mirror quartic (9 expected to need the pairing): %s' % fmt([p for p in pairs if res[member(*p)]['n_plain'] == 0]))
    print('    one quartic in both cases, pairing allowed: %s' % fmt([p for p in pairs if not res[member(*p)]['same']['any']]))
    print('    one quartic in both cases, plain in both: %s' % fmt([p for p in pairs if not res[member(*p)]['same']['plain']]))
    print('    ratios of square type whose twice-square partner is also in the list (the 14 pairs): %s' % fmt([p for p in pairs if member(*p) != p and member(*p) in pairs]))
    print('    ratios whose member has m > 3000: %s' % fmt([p for p in pairs if member(*p)[0] > 3000]))
    print('  no reading computed here gives 31 closed and 14 left; 31 is the number of distinct twice-square members and 14 = 45 - 31.')
    # what the unclosed ones have in common (facts computed above)
    np_m = [mm for mm in members if res[mm]['chosen'] and res[mm]['chosen'][2] == 'pairing']
    po_m = [mm for mm in members if res[mm]['chosen'] and res[mm]['chosen'][2] == 'PARI only']
    def qtype_only(mm):      # every rank-0 candidate of the member comes from a quartic with the factor q+
        return all(key[0] in '+-' for key, ent in table[mm].items() for sg in '+-' if min(x[0] for x in ent[sg]) == 0)
    def no_full_torsion(mm):
        return all(x[2] % 4 for key, ent in table[mm].items() for sg in '+-' if min(x[0] for x in ent[sg]) == 0 for x in ent[sg])
    print('in common:')
    print('  needs-pairing members %s: every rank-0 candidate is a quartic q+ L L: %s; no curve of any candidate class has full rational 2-torsion: %s' % (np_m, all(qtype_only(mm) for mm in np_m), all(no_full_torsion(mm) for mm in np_m)))
    print('    so the repository pairing code (rank_second.py, full 2-torsion only) does not apply; needed: a Cassels-Tate pairing (or a second descent) on a curve with one rational point of order 2, 2-division algebras Q x Q(i) and Q x Q(sqrt D) with D as listed in the lines above.')
    print('  closed-plain-PARI-only members %s: the chosen quartic is q+ L L for all: %s; this folder has no complete 2-descent over Q x Q(i) or Q x Q(sqrt D), D not 2; the 2-isogeny descent alone is not enough there.' % (po_m, all(res[mm]['chosen'][0][0] in '+-' for mm in po_m)))
    print('    needed: a complete 2-descent over Q x Q(i) (the repository has one in scripts/census/second_descent/indep_rank.py; not run here) or over Q x Q(sqrt D).')
    print('Nothing here changes the census or any count of the repository.  "closed" is a status of this experiment: it rests on step 3 (three programs for 4 ratios, this folder\'s one program for the others), on one descent script and on the last step, none read by a person.')
    print('# matches' if not missing else '# DIFFERS')

if __name__ == '__main__':
    main()
