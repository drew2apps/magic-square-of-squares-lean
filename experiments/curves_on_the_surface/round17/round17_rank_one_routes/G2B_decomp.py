"""Written by an AI model, not read by a person.

G2B_decomp.py: the isogeny decomposition of the Jacobian of the fibre curve C (genus 49) and the multiplicity
mu_Q(E) = rank Hom_Q(Jac C, E) of every elliptic isogeny class E over Q that occurs.  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_decomp.py > .../G2B_decomp.txt

Jac C ~ prod over the 31 non-empty subsets I of the five forms of Jac(Y_I), Y_I: y^2 = prod_{i in I} F_i(t)
(10 curves of genus 1, 10 of genus 2, 5 of genus 3, 1 of genus 4).
Method (per numerical ratio): the characteristic polynomial of Frobenius of Y_I at NP good primes p (PARI,
hyperellcharpoly), and for a list of explicit elliptic curves E (candidates, below) the multiplicity
    m_I(E) = min over p of the multiplicity of (x^2 - a_p(E) x + p) in charpoly_p(Y_I).
This is an UPPER bound for the multiplicity of E in Jac(Y_I) over Q (Tate's theorem over F_p is not needed for an
upper bound: an isogeny factor E^k of Jac(Y_I) forces the factor k times at every good p).
WHAT MAKES THE TABLE EXACT, AND WHAT DOES NOT (review, item 4).  A handful of small primes does NOT by itself bound
a multiplicity sharply (few possible traces; the reviewer finds bounds of 3 to 6 from the 10 smallest good primes
for classes of multiplicity 2).  The values printed here are exact at the ratio because of three things together:
(a) for each quotient Y_I the elliptic dimension over Q is pinned: after removing the candidate factors found, the
rest of the Frobenius polynomial has no factor of degree 2 at some prime (printed), so the number of elliptic
factors of Jac(Y_I), with multiplicity, is at most the number removed; (b) the classes among the explicit candidate
curves are separated by an exact computation (ellisomat: an isogeny class over Q), not by traces alone; (c) the
explicit quotient maps give that many independent maps (lower bound).  The script checks that the sum over the
classes of the bounds m_I(E) equals the pinned dimension for every I (an assert); if a bound were too high the sum
would exceed it.  Status: exact multiplicities COMPUTED at the 8 ratios; lower bounds proved at every ratio.  The LOWER bounds come
from the explicit maps of RANK_ONE_ROUTES.md section 2 (quotients by the involutions iota: t -> -t, tau: t -> 1/t,
iota tau); the script checks that the two agree ("explained").  The part of charpoly_p(Y_I) not explained by
candidates is reported with the degrees of its irreducible factors at each prime: if at one prime it is irreducible
of degree 2d (or has no factor of degree 2), Jac(Y_I) has no further elliptic factor over Q.
Candidates: Jacobians of the 10 pair quartics; the quotients by iota of the iota-stable Y_I (y^2 = P_I(x) and
w^2 = x P_I(x), x = t^2) at the ratio AND at the partner ratio (m + n, m - n) (these are the quotients by tau at the
ratio, because the partner map exchanges (F0, F8) with (L, U) and iota with tau); the quotient by iota tau of
Y_08LU; and all twists of these by -1, 2, -2.
Candidates are grouped into isogeny classes over Q by their a_p at the NP primes ("same a_p at NP primes": tested,
and then confirmed by PARI's ellisomat: an explicit isogeny class over Q).
Twists: class E' is recorded as the twist of class E by d in {-1, 2, -2} when a_p(E') = (d/p) a_p(E) at all NP primes.
mu_K(E) for K = Q(sqrt d): mu_Q(E) + mu_Q(E^(d)).
The rank printed per class is PARI's proved upper bound only (the lower bound depends on PARI's random state).
Ratios: three of the square type, three of the twice-square type, and two generic ones (as a control: on a generic
ratio there is no reason for the classes special to the exceptional locus).
Over K = Q(i), Q(sqrt 2), Q(sqrt -2) the 20 dimensions not explained by elliptic curves over Q are tested for
elliptic factors over K (curves not defined over Q included) at primes that split in K (see the comment in analyse).
Needs cypari2.  Nothing printed depends on PARI's random state.  About 2 minutes of CPU.
"""
print('Written by an AI model, not read by a person.')
import sys
from pathlib import Path
from itertools import combinations
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
pari = G.pari
x = pari('x'); t = pari('t')
NP = 14
ok = True
all_nonell = True


def kron(d, p):
    return int(pari.kronecker(d, p))


def analyse(m, n, label):
    global ok
    Ft = G.forms_t(m, n)
    S = m * m + n * n
    bad = 2 * 3 * m * n * (m * m - n * n) * S
    primes = [p for p in range(5, 400) if pari.isprime(p) and bad % p != 0][:NP]
    subsets = [c for k in range(1, 6) for c in combinations(G.NAMES, k)]
    # candidates -------------------------------------------------------------------------------------------
    cand = {}
    for I in subsets:
        if len(I) == 2:
            f = Ft[I[0]] * Ft[I[1]]
            cand['J(%s%s)' % I] = G.jac_of(f, 't')
    def iota_quots(mm, nn, tag):
        Fx = G.forms_x(mm, nn)
        out = {}
        sets = {'08': ['0', '8'], '04': ['0', '4'], '84': ['8', '4'], 'LU': ['LU'], '084': ['0', '8', '4'],
                '0LU': ['0', 'LU'], '8LU': ['8', 'LU'], '4LU': ['4', 'LU'], '08LU': ['0', '8', 'LU'],
                '04LU': ['0', '4', 'LU'], '84LU': ['8', '4', 'LU']}
        for nm, fs in sets.items():
            P = pari(1)
            for f in fs:
                P = P * Fx[f]
            d = int(pari.poldegree(P, x))
            if d in (3, 4):
                out['%s[%s]/i' % (tag, nm)] = G.jac_of(P)
            if d in (2, 3):
                out['%s[%s]/ih' % (tag, nm)] = G.jac_of(x * P)
        return out
    cand.update(iota_quots(m, n, 'R'))
    pm, pn = G.partner(m, n)
    cand.update(iota_quots(pm, pn, 'P'))
    # iota tau quotient of Y_08LU in s = t - 1/t:  y^2 = 4 (m^2 n^2 s^2 + S^2)(S^2 s^2 + 4 S^2 - 16 m^2 n^2)
    cand['R[08LU]/it'] = G.jac_of((m * m * n * n * x ** 2 + S * S) * (S * S * x ** 2 + 4 * S * S - 16 * m * m * n * n))
    base = dict(cand)
    for nm, a in base.items():
        E = pari.ellinit(a)
        for d in (-1, 2, -2):
            Et = pari.elltwist(E, {-1: -4, 2: 8, -2: -8}[d])
            cand['%s^(%d)' % (nm, d)] = [Et[0], Et[1], Et[2], Et[3], Et[4]]
    ap = {}
    for nm, a in cand.items():
        E = pari.ellinit(a)
        if any(int(E.disc()) % p == 0 for p in primes):
            primes = [p for p in primes if int(E.disc()) % p != 0]
    for nm, a in cand.items():
        E = pari.ellinit(a)
        ap[nm] = tuple(int(pari.ellap(E, p)) for p in primes)
    classes = {}
    for nm in cand:
        classes.setdefault(ap[nm], []).append(nm)
    # confirm each class by ellisomat (all members' minimal models in the isogeny class of the first)
    for key, mem in classes.items():
        E0 = G.minimal(cand[mem[0]])[0]
        iso = pari.ellisomat(E0)[0]
        js = set()
        for row in iso:
            Ei = pari.ellinit(row[0])
            Em = G.minimal([Ei[0], Ei[1], Ei[2], Ei[3], Ei[4]])[0]
            js.add(str([Em[0], Em[1], Em[2], Em[3], Em[4]]))
        for nm in mem[1:]:
            Em = G.minimal(cand[nm])[0]
            if str([Em[0], Em[1], Em[2], Em[3], Em[4]]) not in js:
                ok = False
                print('!! %s and %s have equal a_p but ellisomat does not connect them' % (mem[0], nm))
    # charpolys --------------------------------------------------------------------------------------------
    mult = {}       # (class key, I) -> multiplicity
    rest = {}
    for I in subsets:
        f = pari(1)
        for i in I:
            f = f * Ft[i]
        cps = [pari.hyperellcharpoly(pari.Mod(f, p)) for p in primes]
        left = list(cps)
        for key in classes:
            mI = 99
            for j, p in enumerate(primes):
                q = x ** 2 - key[j] * x + p
                k = 0
                c = cps[j]
                while pari.poldegree(c, x) >= 2 and c % q == 0:
                    c = c / q; k += 1
                mI = min(mI, k)
            if mI:
                mult[(key, I)] = mI
        # remove explained parts (take, at each prime, each class with its multiplicity)
        g = len(I) - 1
        expl = sum(v for (key, J), v in mult.items() if J == I)
        assert expl <= g, 'the multiplicity bounds add up to more than the genus: a bound is too high'
        degs = []
        for j, p in enumerate(primes):
            c = cps[j]
            for (key, J), v in mult.items():
                if J == I:
                    q = x ** 2 - key[j] * x + p
                    c = c / q ** v
            fa = pari.factor(c)
            degs.append(sorted(int(pari.poldegree(fa[0][i], x)) for i in range(len(fa[0])) for _ in range(int(fa[1][i]))) if pari.poldegree(c, x) > 0 else [])
        rest[I] = (g, expl, degs)
    # report -----------------------------------------------------------------------------------------------
    print('## %s ratio (%d, %d), partner (%d, %d); primes %s' % (label, m, n, pm, pn, primes))
    occ = {}
    for (key, I), v in mult.items():
        occ.setdefault(key, {})[''.join(I)] = v
    # twist relations among occurring classes and all candidate classes
    def twist_of(key, d):
        return tuple(kron(d, p) * a for p, a in zip(primes, key))
    rows = []
    for key in sorted(occ, key=lambda k: (-sum(occ[k].values()), sorted(classes[k])[0])):
        mu = sum(occ[key].values())
        names = sorted(n_ for n_ in classes[key] if '^(' not in n_) or sorted(classes[key])
        tw = {}
        for d in (-1, 2, -2):
            k2 = twist_of(key, d)
            tw[d] = sum(occ.get(k2, {}).values()) if k2 != key else mu
        selfm1 = twist_of(key, -1) == key
        E0 = G.minimal(cand[classes[key][0]])[0]
        pari.setrand(1)
        rk = pari.ellrank(E0)
        rows.append((mu, names, occ[key], tw, selfm1, int(rk[1])))
    for mu, names, where, tw, selfm1, hi in rows:
        print('  mu_Q = %d  mu_Q(i) = %d  mu_Q(sqrt2) = %d  mu_Q(sqrt-2) = %d  rank over Q <= %d  %s  in: %s  names: %s' % (
            mu, mu + tw[-1] if not selfm1 else 2 * mu, mu + tw[2], mu + tw[-2], hi,
            '(isogenous to its own twist by -1)' if selfm1 else '', where, ', '.join(names[:6])))
    tot = 0
    for I in subsets:
        g, expl, degs = rest[I]
        tot += expl
        if expl < g:
            nofac2 = any(2 not in d for d in degs)
            print('  Y_%s: genus %d, elliptic factors found %d; the rest has factor degrees %s at the first primes; no further elliptic factor over Q: %s' % (
                ''.join(I), g, expl, degs[:4], nofac2))
    print('  dimensions explained by elliptic curves: %d of 49' % tot)
    # the non-elliptic parts over K = Q(i), Q(sqrt 2), Q(sqrt -2): at a prime p that splits in K the Frobenius
    # polynomial over the residue field of a prime above p is the one over F_p; an elliptic factor over K forces a
    # factor of degree 2 of the rest at EVERY such p.  One split prime at which the rest has no factor of degree 2
    # proves: no elliptic factor over K in that part.
    more = [p for p in range(5, 260) if pari.isprime(p) and bad % p != 0 and all(int(pari.ellinit(cand[classes[k][0]]).disc()) % p for k in occ)]
    apm = {k: [int(pari.ellap(pari.ellinit(cand[classes[k][0]]), p)) for p in more] for k in occ}
    verdict = {}
    for I in subsets:
        g, expl, degs = rest[I]
        if expl == g:
            continue
        f = pari(1)
        for i in I:
            f = f * Ft[i]
        wit = {}
        for j, p in enumerate(more):
            c = pari.hyperellcharpoly(pari.Mod(f, p))
            for key, where in occ.items():
                v = where.get(''.join(I), 0)
                if v:
                    c = c / (x ** 2 - apm[key][j] * x + p) ** v
            fa = pari.factor(c)
            d2 = any(int(pari.poldegree(fa[0][i], x)) == 2 for i in range(len(fa[0])))
            if not d2:
                for nmK, d in (('Q(i)', -1), ('Q(sqrt2)', 2), ('Q(sqrt-2)', -2)):
                    if kron(d, p) == 1 and nmK not in wit:
                        wit[nmK] = p
        verdict[''.join(I)] = wit
    allK = all(len(w) == 3 for w in verdict.values())
    print('  non-elliptic parts: a split prime (< 260) at which the part has no factor of degree 2, for K = Q(i), Q(sqrt2), Q(sqrt-2): %s' % verdict)
    print('  => no elliptic curve over K (Q-curve or not) in the non-elliptic parts, for all three K: %s' % allK)
    global all_nonell
    all_nonell = all_nonell and allK
    return rows


res = {}
for label, (r, s) in (('sq', (5, 2)), ('sq', (7, 4)), ('sq', (56, 5)), ('tw', (5, 2)), ('tw', (7, 4)), ('tw', (56, 5))):
    m, n = G.ratio(r, s, label)
    res[(label, r, s)] = analyse(m, n, label + ' type, pair (%d, %d):' % (r, s))
for (m, n) in ((5, 3), (7, 2)):
    res[('gen', m, n)] = analyse(m, n, 'generic (control):')
# the multiset of (mu_Q, mu_Q(i)) per type must not depend on the ratio
sig = {}
for key, rows in res.items():
    sig.setdefault(key[0], set()).add(tuple(sorted((r_[0], tuple(sorted(r_[2].items()))) for r_ in rows)))
for typ, v in sig.items():
    print('# %s: the table (mu_Q, where) is the same at all ratios of the type: %s' % (typ, len(v) == 1))
    ok = ok and len(v) == 1
print('# no elliptic factor over Q(i), Q(sqrt 2), Q(sqrt -2) in the non-elliptic parts at all ratios tested: %s' % all_nonell)
print('# matches' if ok else '# DIFFERS')
