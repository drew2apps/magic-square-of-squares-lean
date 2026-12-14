#!/usr/bin/env python3
# Written with Claude (an AI model), the integrator INT010, release 0.10.0 (8 December 2026, UTC). Tier D checks of the
# surface W (LEDGER.md, section "The surface W"; docs/SURFACE_W.md). Not read by a person.
#
# Usage (from the repository root): python3 -I -B experiments/exceptional_locus/surface_w/check_surface_w.py NAME [--selftest]
#   NAME = identities | ap        plain Python, seconds (CI job `quick`, scripts/checks/quick.sh)
#        = twist_local            sympy, under a minute (research.yml job `surface-w`)
#        = fibre108               python-flint + cypari2, under a minute (research.yml job `surface-w`)
# Each check copies what it needs into a temporary directory and runs there (nothing is written in the tree), exits 0
# when everything holds and 1 otherwise, and prints a last line "... OK (...)" or "... FAILED (...)". With --selftest it
# plants a fault (a flipped sign, a wrong twist, a threshold below the sampled supremum) and must refuse it; a selftest
# exits 0 only when the planted fault is caught (and, for twist_local, when a planted point is found).
# Release 0.9.2 (R092): the checks C1-C4 of the surface W (identities, point counts, the twist census at k = 5233, the
# certified archimedean sup at tau = 2 + i), each with a selftest that plants a fault. Supports every row of LEDGER.md's
# section "The surface W" (tier D) that the README's rerun table names; C1, C2 run in CI quick, C3, C4 in research.yml's
# job surface-w. Run from the repository root.
import sys, os, math, random, shutil, tempfile, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'lib'))
from swlib import gmul  # noqa: E402


def gadd(a, b): return (a[0] + b[0], a[1] + b[1])
def conj(a): return (a[0], -a[1])
def N(a): return a[0]*a[0] + a[1]*a[1]
UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


# ---------------------------------------------------------------- C1 identities (rows: the surface W and its fibres; the corner law)
def square_from(alpha, beta, E):
    """Cells of the 3x3 magic square of squares with edge roots z2 + i z8 = alpha, z4 + i z6 = beta and centre E
    (the repository's parametrisation: A = E + U, ..., I = E - U); returns None if not integral."""
    b, h = alpha; d, f = beta
    U = h*h - b*b + f*f - d*d; V = h*h - b*b - f*f + d*d
    if U % 4 or V % 4: return None
    U //= 4; V //= 4
    return [E + U, b*b, E + V, d*d, E, f*f, E - V, h*h, E - U]


def is_magic(c):
    A, B, C, D, E, F, G, H, I = c; T = 3*E
    return all(x == T for x in (A+B+C, D+E+F, G+H+I, A+D+G, B+E+H, C+F+I, A+E+I, C+E+G))


def Zs(T, S):
    """Z1..Z4 of the surface W for tau^2 = T = s1 + i s2 and sigma^2 = S = t1 + i t2."""
    s1, s2 = T; t1, t2 = S
    return (gadd(gmul((s1, 0), S), gmul((s2, 0), conj(S))), gadd(gmul((s1, 0), S), gmul((-s2, 0), conj(S))),
            gadd(gmul((t1, 0), T), gmul((t2, 0), conj(T))), gadd(gmul((t1, 0), T), gmul((-t2, 0), conj(T))))


def forms_C(s1, s2, t1, t2, flip=False):
    """The fibre forms C1..C4 and Wt of F_tau (push_lawAB, NOTE2.md); flip=True plants a sign error in C3."""
    C1 = (s1+s2)**2*t1**2 + (s1-s2)**2*t2**2
    C2 = (s1-s2)**2*t1**2 + (s1+s2)**2*t2**2
    C3 = (s1**2+s2**2)*(t1**2+t2**2) + (-2 if flip else 2)*(s1**2-s2**2)*t1*t2
    C4 = (s1**2+s2**2)*(t1**2+t2**2) - 2*(s1**2-s2**2)*t1*t2
    return C1, C2, C3, C4, t1**2 + t2**2


def census_forms(m, n, u, v):
    """The census five-form system at the ratio m : n (FOUR_POINTS.md section 1, homogenised): F0, F8, G4, GL, GU."""
    S = m*m + n*n
    F0 = m*m*v*v + n*n*u*u; F8 = n*n*v*v + m*m*u*u; G4 = 2*S*(u*u + v*v)
    return F0, F8, G4, G4 - 8*m*n*u*v, G4 + 8*m*n*u*v


def sqtype(n):
    if n < 0: return False
    r = math.isqrt(n)
    if r*r == n: return True
    return n % 2 == 0 and math.isqrt(n//2)**2 == n//2


def ratio_law(A, B):
    if A == 0 or B == 0: return None
    g = math.gcd(A, B); m, n = abs(A)//g, abs(B)//g
    return sqtype(m*m + n*n)


def reps(e2):
    out = []
    for x in range(-math.isqrt(e2), math.isqrt(e2) + 1):
        y2 = e2 - x*x; y = math.isqrt(y2)
        if y*y == y2:
            out.append((x, y))
            if y: out.append((x, -y))
    return out


def check_identities(selftest=False):
    rng = random.Random(20261208)
    fails = []; n_sq = n_forms = n_law = n_tw = 0
    for _ in range(1500):
        tau = (rng.randint(-25, 25), rng.randint(-25, 25)); sig = (rng.randint(-25, 25), rng.randint(-25, 25))
        if N(tau) == 0 or N(sig) == 0: continue
        u, up = rng.choice(UNITS), rng.choice(UNITS)
        T, S = gmul(tau, tau), gmul(sig, sig)
        alpha = gmul((1, 1), gmul(u, gmul(gmul(tau, sig), gmul(tau, sig))))
        beta = gmul((1, 1), gmul(up, gmul(gmul(tau, conj(sig)), gmul(tau, conj(sig)))))
        e = N(tau)*N(sig)
        cells = square_from(alpha, beta, e*e)
        if cells is None or not is_magic(cells): fails.append(('magic', tau, sig)); continue
        Z = Zs(T, S)
        if sorted([cells[0], cells[2], cells[6], cells[8]]) != sorted(N(z) for z in Z): fails.append(('corners', tau, sig))
        # swap tau <-> sigma: Z1 <-> Z3, Z2 <-> Z4
        Zw = Zs(S, T)
        if not (Zw[2] == Z[0] and Zw[3] == Z[1] and Zw[0] == Z[2] and Zw[1] == Z[3]): fails.append(('swap', tau, sig))
        # forms of the fibre: N(Zj) = Cj
        s1, s2 = T; t1, t2 = S
        C = forms_C(s1, s2, t1, t2, flip=selftest)
        if [N(z) for z in Z] != list(C[:4]): fails.append(('forms', tau, sig))
        # one-condition identity of the corner law (push_corner Finding 1)
        z2, z8 = alpha; z4, z6 = beta
        if ((z2+z4)**2 + (z8+z6)**2)*((z2+z4)**2 + (z8-z6)**2) != 8*e*e*(z2+z4)**2: fails.append(('onecond', tau, sig))
        n_sq += 1
    for _ in range(1500):
        s1, s2, t1, t2 = (rng.randint(-60, 60) for _ in range(4))
        C1, C2, C3, C4, Wt = forms_C(s1, s2, t1, t2, flip=selftest)
        # tower: ratio s2 : s1, (u, v) = (t1 + t2, t1 - t2): C3 = F0, C4 = F8, 4C1 = GU, 4C2 = GL, G4 = 4 N(tau)^2 Wt
        F0, F8, G4, GL, GU = census_forms(s2, s1, t1 + t2, t1 - t2)
        if (C3, C4, 4*C1, 4*C2, G4) != (F0, F8, GU, GL, 4*(s1*s1 + s2*s2)*Wt): fails.append(('tower', s1, s2, t1, t2))
        # twice-square ratio (s1 - s2) : (s1 + s2), (u, v) = (t1, t2): C1 = F0, C2 = F8, 4C4 = GL, 4C3 = GU
        F0, F8, G4, GL, GU = census_forms(s1 - s2, s1 + s2, t1, t2)
        if (C1, C2, 4*C4, 4*C3, G4) != (F0, F8, GL, GU, 4*(s1*s1 + s2*s2)*Wt): fails.append(('dm', s1, s2, t1, t2))
        n_forms += 1
    # reduction: for edge roots (1+i)a', (1+i)b' with N(a') = N(b') = e^2 (all units), the laws at the two edge ratios
    # (z2+z4):(z8+z6) and (z2+z4):(z8-z6) agree (review_closure finding 4; Lean IsMSS.two_mul_norms_isSquare)
    for e in (5*13, 5*5*13, 5*13*17, 25*29, 13*13*5, 5*17*29):
        R = reps(e*e)
        for _ in range(120):
            a1, b1 = rng.choice(R), rng.choice(R)
            al, be = gmul((1, 1), a1), gmul((1, 1), b1)
            z2, z8 = al; z4, z6 = be
            L1, L2 = ratio_law(z2 + z4, z8 + z6), ratio_law(z2 + z4, z8 - z6)
            if L1 is None or L2 is None: continue
            if selftest: L2 = ratio_law(z2 + z4, z8 + 2*z6)
            if L1 != L2: fails.append(('law', e, a1, b1)); break
            n_law += 1
    # W_k: with T = pi tau^2, S = pi sigma^2 (N(pi) = k) the same construction gives a magic square of squares with
    # centre (k N(tau) N(sigma))^2 and corners N(Z_j(T, S)) (push4_twist Finding 1)
    for k in (5233, 2753, 1513, 17):
        pi = next((a, b) for a in range(1, math.isqrt(k) + 1) for b in (math.isqrt(k - a*a),) if a*a + b*b == k)
        for _ in range(60):
            tau = (rng.randint(-15, 15), rng.randint(-15, 15)); sig = (rng.randint(-15, 15), rng.randint(-15, 15))
            if N(tau) == 0 or N(sig) == 0: continue
            T, S = gmul(pi, gmul(tau, tau)), gmul(pi, gmul(sig, sig))
            alpha = gmul((1, 1), gmul(T, S)); beta = gmul((1, 1), gmul(T, conj(S)))
            e = k*N(tau)*N(sig)
            cells = square_from(alpha, beta, e*e)
            Z = Zs(T, S)
            if cells is None or not is_magic(cells) or \
               sorted([cells[0], cells[2], cells[6], cells[8]]) != sorted(N(z) for z in Z) or \
               [N(z) for z in Z] != list(forms_C(T[0], T[1], S[0], S[1], flip=selftest)[:4]):
                fails.append(('twist', k, tau, sig))
            n_tw += 1
    summary = f'{n_sq} W squares, {n_forms} form identities, {n_law} edge pairs, {n_tw} W_k squares'
    return fails, summary


# ---------------------------------------------------------------- C2 ap (row Theorem 1(d), its bookkeeping)
def chi(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1)//2, p) == 1 else -1


def core(n):
    n = abs(n); c = 1; q = 2
    while q*q <= n:
        while n % (q*q) == 0: n //= q*q
        if n % q == 0: c *= q; n //= q
        q += 1
    return c*n


def ap_cong(n, p):
    """a_p of E_n: y^2 = x^3 - n^2 x by counting."""
    return -sum(chi(x*x*x - n*n*x, p) for x in range(p))


def count_D(d, s1, s2, p):
    """#D_d(F_p), D_d: d y^2 = s1^2 U^4 - s2^2 V^4 (smooth model: two points over V = 0 when d is a square mod p)."""
    return sum(1 + chi(d*(s1*s1*U**4 - s2*s2), p) for U in range(p)) + 1 + chi(d, p)


def primes_upto(n):
    return [q for q in range(2, n) if all(q % r for r in range(2, math.isqrt(q) + 1))]


def check_ap(selftest=False):
    fails = []; n = 0; sep = 0
    for tau in ((2, 1), (4, 1), (12, 5), (55, 52)):
        s1, s2 = gmul(tau, tau); m = s1*s2
        for d in (1, 2, 5, 17):
            good = [p for p in primes_upto(200) if p >= 13 and p % 4 == 1 and (2*d*s1*s2) % p]
            right = core(d*m); wrong = core(2*d*m)
            differ = False
            for p in good:
                nD = count_D(d, s1, s2, p)
                twist = wrong if selftest else right
                if nD != p + 1 - ap_cong(twist, p):
                    if selftest: differ = True
                    else: fails.append((tau, d, p))
                n += 1
            if selftest:
                sep += differ
                if not differ: fails.append(('wrong twist not separated', tau, d))
    return fails, (f'{n} point counts' + (f', wrong twist separated on {sep} of 16 pairs' if selftest else ''))


# ---------------------------------------------------------------- C3 twist_local (row: the corner law, W_k and Lemma P)
def _tmp_copy(rel_files):
    tmp = tempfile.mkdtemp(prefix='surface_w_')
    for rel in rel_files:
        dst = os.path.join(tmp, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(HERE, rel), dst)
    return tmp


def check_twist_local(selftest=False, R=20):
    tmp = _tmp_copy(['corner_law/twist_sel.py', 'corner_law/sel_review.py', 'lib/swlib.py'])
    cwd = os.getcwd(); os.chdir(os.path.join(tmp, 'corner_law')); sys.path.insert(0, os.getcwd())
    try:
        ts = importlib.import_module('twist_sel'); sr = importlib.import_module('sel_review')
        from sympy import legendre_symbol, factorint
        fails = []
        if selftest:
            # a planted point of a twisted subsystem {C_j, W^k} must lie in that subsystem's Selmer set
            k = 5233; pi = ts.pi_of_k(k); tested = 0
            for (r, s) in ((3, -2), (11, 4), (2, 1), (4, 1), (5, 2)):
                s1, s2 = ts.fibre_T(pi, r, s); fl = ts.forms_twist(s1, s2, pi)
                for sub in ((0, 4), (1, 4), (2, 4), (3, 4)):
                    fls = [fl[j] for j in sub]; pts = set()
                    for p in range(0, 31):
                        for q in range(-30, 31):
                            if math.gcd(p, q) != 1: continue
                            t = ts.gmul(pi, ts.gmul((p, q), (p, q))); g = math.gcd(t[0], t[1]); t1, t2 = t[0]//g, t[1]//g
                            vals = [(a*t1 + b*t2)**2 + (c*t1 + d*t2)**2 for (a, b), (c, d) in fls]
                            if all(v > 0 and math.isqrt(v)**2 == v for v in vals): pts.add((t1, t2))
                    if not pts: continue
                    sel = set(map(tuple, ts.selmer_staged(fls, s1, s2, k, 200)[0]))
                    for (t1, t2) in pts:
                        tested += 1
                        if sr.point_classes(fls, t1, t2) not in sel: fails.append(('planted point missed', (r, s), sub, (t1, t2)))
                if tested >= 6: break
            if tested == 0: fails.append(('no planted point found',))
            return fails, f'{tested} planted points of twisted subsystems, all inside their Selmer sets'
        n = 0; insol_primes = set()
        k = 5233; pi = ts.pi_of_k(k)
        for (r, s) in ts.taus_upto(R):
            d = ts.run(k, pi, r, s, 200); n += 1
            if d['nsel'] != 0: fails.append(('non-empty Selmer set', k, (r, s), d['nsel']))
            for l in d['insol']:
                insol_primes.add(l)
                if not (k % l == 0 or (l % 8 in (1, 7) and legendre_symbol(k % l, l) == -1)):
                    fails.append(('Lemma P violated', k, (r, s), l))
        nc = 0
        for (r, s) in ((2, 1), (4, 1), (5, 2), (4, 3), (3, -2)):
            d = ts.run(1, (1, 0), r, s, 200)
            s1, s2 = d['s']; fl = ts.forms_twist(s1, s2, (1, 0))
            deg = sorted([sr.point_classes(fl, 1, 0), sr.point_classes(fl, 0, 1)])
            if sorted(map(tuple, d['sel'])) != deg: fails.append(('k = 1 control', (r, s)))
            nc += 1
        ni = 0
        for kk in (13, 85, 113):
            pik = ts.pi_of_k(kk)
            target = [l for l in (7, 31, 47) if legendre_symbol(kk % l, l) == -1] + [p for p in factorint(kk) if p % 8 == 5]
            for (r, s) in ts.taus_upto(4):
                s1, s2 = ts.fibre_T(pik, r, s); fl = ts.forms_twist(s1, s2, pik)
                if any(sr.local_image(fl, l)[0] for l in target): fails.append(('inadmissible k not killed', kk, (r, s)))
                ni += 1
        return fails, (f'k = 5233: {n} fibres r <= {R}, fake 2-Selmer set empty, killing primes {sorted(insol_primes)} '
                       f'as Lemma P allows; k = 1: {nc} fibres degenerate only; k = 13, 85, 113: {ni} fibres killed')
    finally:
        os.chdir(cwd); sys.path.remove(os.path.join(tmp, 'corner_law')); shutil.rmtree(tmp, ignore_errors=True)
        for m in ('twist_sel', 'sel_review'): sys.modules.pop(m, None)


# ---------------------------------------------------------------- C4 fibre108 (row Theorem 108, the archimedean input)
def check_fibre108(selftest=False, r=2, s=1, margin=3.0):
    tmp = _tmp_copy(['degenerate_dm/certify/cert.py', 'degenerate_dm/certify/fibre.py', 'degenerate_dm/certify/driver.py',
                     'degenerate_dm/heights/ghat.json'])
    cwd = os.getcwd(); os.chdir(os.path.join(tmp, 'degenerate_dm/certify')); sys.path.insert(0, os.getcwd())
    try:
        drv = importlib.import_module('driver')
        from flint import arb
        targets = drv.default_targets(r, s, margin)
        if selftest:
            # (a) a threshold below the sampled suprema (|4h(G) - 2 log c_h| at t^4 = 1, 2 log((s1+s2)/|s1-s2|) at
            # t = 0): the certified sup cannot be below it, so the acceptance test "sup <= threshold" must refuse
            low = {c: v - margin - 0.05 for c, v in targets.items()}
            C = drv.Certifier(r, s, low, hmin=1e-2)
            sup = C.run()
            refused = [c for c in low if not sup[c] <= low[c]]
            if not refused: return [('a threshold below the sampled supremum was certified',)], ''
            msg = ('thresholds ' + ', '.join(f'{c}: {low[c]:.4f}' for c in sorted(low)) + ' refused (certified sup ' +
                   ', '.join(f'{c}: {sup[c]:.4f}' for c in sorted(sup)) + ')')
            # (b) containment (REF010 S3; the idea of certify/containment_test.py): every enclosure the certifier
            # accepted must contain the point values at random points of its box (up to the sheet sign), so that an
            # evaluation at the midpoint only, or any other shrunken enclosure, is refused
            C2 = drv.Certifier(r, s, targets)
            rec = []
            orig = C2.record
            def recording(vals, tag, orig=orig):
                rec.append((vals, tag)); orig(vals, tag)
            C2.record = recording
            C2.run()
            rnd = random.Random(108)
            boxes = [x for x in rec if isinstance(x[1], tuple) and len(x[1]) == 3]
            tested = miss = 0
            for vals, (chart, c, h) in rnd.sample(boxes, min(200, len(boxes))):
                base, br = chart
                for _ in range(3):
                    q = complex(c.real + h*rnd.uniform(-1, 1), c.imag + h*rnd.uniform(-1, 1))
                    if br is None:
                        pt = q
                    else:
                        k = next(i for i, x in enumerate(C2.bs) if x is br[1]); pt = C2.bsf[k] + q*q
                    try:
                        w = C2.F.eval_box((base, None), pt, 0.0)
                    except drv.Fail:
                        continue
                    for cc in vals:
                        tested += 1
                        if not (vals[cc].overlaps(w[cc]) or vals[cc].overlaps(-w[cc])): miss += 1
            if tested == 0 or miss:
                return [('containment', f'{miss} of {tested} point values outside the accepted enclosures')], msg
            return [], msg + f'; containment: {tested} point values at random points of {min(200, len(boxes))} accepted boxes, all inside'
        C = drv.Certifier(r, s, targets)
        sup = C.run()
        fails = []
        if C.uncovered: fails.append(('uncovered boxes', len(C.uncovered)))
        for c in ('1', 'i'):
            if not sup[c] <= targets[c]: fails.append(('certified sup above the threshold', c, sup[c], targets[c]))
        s1, s2 = r*r - s*s, 2*r*s; ch = s1*s1 + s2*s2; ab = abs((s1 + s2)*(s1 - s2))
        # C0(1) = (X_1 + 2 log c_h)/8, C0(i) = (X_i + 2 log|ab|)/8 (Propositions NA-1..3 (surface W)); lower bound
        # h(G) >= (1/2) log(c_h/2) (Chan (2.3)); R3c needs C0* < (5/2) h(G)
        X1 = arb(str(sup['1'])) + arb('1e-6'); Xi = arb(str(sup['i'])) + arb('1e-6')
        C01 = (X1 + 2*arb(ch).log())/8; C0i = (Xi + 2*arb(ab).log())/8
        C0s = (C01*C01 + C0i*C0i).sqrt(); bound = arb(5)/2*(arb(ch)/2).log()/2
        if not (C0s < bound): fails.append(('C0* not below (5/2)(1/2)log(c_h/2)', str(C0s), str(bound)))
        return fails, (f'{r}+{s}i, thresholds "sampled + {margin:g}": sup|g^(1)| <= {sup["1"]:.4f}, sup|g^(i)| <= {sup["i"]:.4f}, '
                       f'{len(C.uncovered)} uncovered boxes; '
                       f'C0* <= {float(C0s.upper()):.4f} < {float(bound.lower()):.4f} = (5/2)(1/2)log(c_h/2)')
    finally:
        os.chdir(cwd); sys.path.remove(os.path.join(tmp, 'degenerate_dm/certify')); shutil.rmtree(tmp, ignore_errors=True)
        for m in ('driver', 'cert', 'fibre'): sys.modules.pop(m, None)


CHECKS = {'identities': check_identities, 'ap': check_ap, 'twist_local': check_twist_local, 'fibre108': check_fibre108}

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in CHECKS:
        print('usage: check_surface_w.py identities|ap|twist_local|fibre108 [--selftest]'); sys.exit(2)
    name = sys.argv[1]; st = '--selftest' in sys.argv[2:]
    fails, summary = CHECKS[name](selftest=st)
    if st:
        caught = bool(fails) if name == 'identities' else not fails
        if not caught and name != 'identities':
            for f in fails[:5]: print('FAIL', f)
        print(f'surface_w {name} selftest: ' + ('planted fault refused' if caught else 'PLANTED FAULT NOT CAUGHT') +
              (f' ({len(fails)} failures reported)' if name in ('identities',) else '') + (f'; {summary}' if summary else ''))
        print(f'surface_w {name} selftest ' + ('OK' if caught else 'FAILED'))
        sys.exit(0 if caught else 1)
    for f in fails[:10]: print('FAIL', f)
    print(f'surface_w {name} ' + ('OK' if not fails else f'FAILED ({len(fails)} failures)') + f' ({summary})')
    sys.exit(0 if not fails else 1)
