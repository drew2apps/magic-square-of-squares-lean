# Written by an AI model (ref20a), not read by a person.
# My own encoding of the quintic odd-point systems (G1-Q5), independent of g1c's and g1f's generators, for a
# non-Magma check (Singular) of g1c's 39 classes.  Model as in G1C 3.4 (g): Gamma~ = P^1, odd points p1 = 0, p2 = oo,
# p3 = 1, p4 = lam (S points last), (E, alpha, beta) binary quintics, coefficient vectors [c_5, ..., c_0] (c_5 = coeff
# of t^5).  Conditions (all necessary for a genuine curve of the configuration, over Qbar):
#  - derived orders (my type rule: T (1,1,1); T2 odd 1, even 2; T1 odd 3, even 2; D (1,1); D1 odd 1, even 2; S: 1 on
#    its line; proof in the report): ord_{p_k} f_c >= o_c(k) for every line c through the image of p_k;
#  - the image of p_k is the special point P_k: implied by two lines through P_k vanishing at p_k, plus
#    non-degeneracy f(p_k) != 0, i.e. a line not through P_k is nonzero at p_k (Rabinowitsch);  for an S point on c:
#    another line nonzero there;
#  - the quotient q_c = f_c / prod_k (t - p_k)^{o_c(k)} (degree 5 - sum o, even) is a constant times a square: for
#    degree 4 the four two-ended identities, degree 2 the discriminant (both vanish on kappa*square);
#  - scaling: the value at p1 of a fixed line not through P_1 equals 1;  lam (lam - 1) != 0.
# The conditions at 0, oo, 1 and the scaling are linear with rational coefficients: solved exactly first (sympy
# linsolve over Q), which removes most coefficient unknowns; the conditions at lam are kept as polynomial equations
# (remainders of synthetic division by t - lam).  Unknowns left: the free coefficients, lam, yy.
# Controls: (1) g1f's control configuration with the explicit degenerate solution (q/3)^2 (0, t, 1) must satisfy all
# equations after substitution (positive); (2) a perturbed point must not (negative).
# usage: python3 -I b_myenc.py CAP indices|all
import json, sys, os, time, subprocess, signal, resource
import sympy as sp
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lowdeg', '')  # i21: the repository's lowdeg/ (was g1f's)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
t, lam, yy = sp.symbols('t lam yy')
E = sp.symbols('e5:0:-1') if False else sp.symbols('e0:6')   # e0 = coeff t^5 ... e5 = coeff t^0
A = sp.symbols('a0:6'); B = sp.symbols('b0:6')
COEF = list(E) + list(A) + list(B)
def form(c):                       # coefficient vector of f_c = E + i alpha + j beta
    return [E[n] + c[0] * A[n] + c[1] * B[n] for n in range(6)]
def poly_of(vec):                  # affine polynomial in t from [c5..c0]
    return sum(vec[n] * t ** (5 - n) for n in range(len(vec))) if len(vec) == 6 else sum(vec[n] * t ** (len(vec) - 1 - n) for n in range(len(vec)))
def on_line(c, P): return P[0] + c[0] * P[1] + c[1] * P[2] == 0
def orders(cfg):
    cfg = sorted(cfg, key=lambda x: x[0] == 'S')
    o = {c: [0, 0, 0, 0] for c in CELLS}; imgs = []; odds = []
    for k, (lab, P, odd) in enumerate(cfg):
        odd = set(tuple(x) for x in odd); odds.append(odd)
        if lab == 'S':
            (c,) = tuple(odd); o[c][k] = 1; imgs.append(None); continue
        P = tuple(int(x) for x in P.strip('()').split(',')); imgs.append(P)
        L = [c for c in CELLS if on_line(c, P)]
        for c in L:
            if len(L) == 3 and len(odd) == 1:
                o[c][k] = 3 if c in odd else 2
            else:
                o[c][k] = 1 if c in odd else 2
    return cfg, imgs, odds, o
def divide(vec, k):
    """divide the coefficient vector [c_m..c_0] (degree-m binary form) by the linear form of p_k; return (quotient, remainder)"""
    m = len(vec) - 1
    if m < 0:
        return [], sp.Integer(0)
    if m == 0:
        return [], vec[0]
    if k == 0:   # t = 0: binary form divisible by t <=> constant term c_0 = 0
        return vec[:m], vec[m]
    if k == 1:   # oo: divisible by s <=> leading coefficient (t^m) = 0
        return vec[1:], vec[0]
    mu = 1 if k == 2 else lam
    g = [vec[0]]
    for j in range(1, m):
        g.append(sp.expand(vec[j] + mu * g[-1]))
    return g, sp.expand(vec[m] + mu * g[-1])
def sqcond(q):
    m = len(q) - 1
    if m == 4:
        g0, g1, g2, g3, g4 = q
        return [g1*(4*g0*g2 - g1**2) - 8*g0**2*g3, (4*g0*g2 - g1**2)**2 - 64*g0**3*g4,
                g3*(4*g4*g2 - g3**2) - 8*g4**2*g1, (4*g4*g2 - g3**2)**2 - 64*g4**3*g0]
    if m == 2:
        return [q[1]**2 - 4*q[0]*q[2]]
    return []
def value(vec, k):
    m = len(vec) - 1
    if k == 0: return vec[m]
    if k == 1: return vec[0]
    mu = 1 if k == 2 else lam
    return sp.expand(sum(vec[n] * mu ** (m - n) for n in range(m + 1)))
def system(cfg_json, force=False):
    cfg, imgs, odds, o = orders(cfg_json)
    if any(sum(o[c]) > 5 for c in CELLS) and not force:
        return None
    lin, nonlin = [], []
    for c in CELLS:
        vec = form(c)
        for k in range(4):
            for _ in range(o[c][k]):
                vec, r = divide(vec, k)
                (lin if k < 3 else nonlin).append(r)
        nonlin += sqcond(vec)
    nz = []
    for k in range(4):
        if imgs[k] is None:
            (c,) = tuple(odds[k]); other = next(d for d in CELLS if d != c)
        else:
            other = next(d for d in CELLS if not on_line(d, imgs[k]))
        nz.append(value(form(other), k))
    lin.append(nz[0] - 1)                         # scaling
    rab = yy * lam * (lam - 1) * nz[1] * nz[2] * nz[3] - 1
    return lin, nonlin, rab
def reduce_linear(lin, nonlin, rab):
    sol = sp.linsolve([sp.expand(x) for x in lin], COEF)
    if sol == sp.EmptySet:
        return None
    (s,) = tuple(sol)
    sub = {v: val for v, val in zip(COEF, s) if val != v}
    eqs = [sp.expand(x.subs(sub)) for x in nonlin] + [sp.expand(rab.subs(sub))]
    eqs = [x for x in eqs if x != 0]
    free = sorted(set().union(*[x.free_symbols for x in eqs]) , key=str)
    return eqs, free, sub
S = os.environ.get('SINGULAR') or __import__('shutil').which('Singular') or '/usr/local/lib/python3.13/dist-packages/sage_wheels/bin/Singular'  # i21: $SINGULAR, PATH, then passagemath's path
OUT = os.environ.get('SING_OUT') or os.path.join(__import__('tempfile').gettempdir(), 'ref20a_myenc')  # i21: Singular inputs outside the tree
os.makedirs(OUT, exist_ok=True)
def singular_script(eqs, free):
    num = [sp.numer(sp.together(x)) for x in eqs]
    return '\n'.join(['ring r = 0, (%s), dp;' % ','.join(map(str, free)),
                      'ideal I = %s;' % ',\n'.join(str(sp.expand(x)).replace('**', '^') for x in num),
                      'ideal G = std(I);', 'print("unit ideal: " + string(reduce(1, G) == 0)); quit;']) + '\n'
def limits():
    resource.setrlimit(resource.RLIMIT_AS, (2_500_000_000, 2_500_000_000)); os.setsid()
def run_sing(script, path, cap):
    open(path, 'w').write(script); t0 = time.time()
    p = subprocess.Popen([S, '-q', path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, preexec_fn=limits, text=True)
    try:
        out, _ = p.communicate(timeout=cap)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL); p.communicate(); return 'TIMEOUT', time.time() - t0
    if 'unit ideal: 1' in out: return 'UNIT', time.time() - t0
    if 'unit ideal: 0' in out: return 'PROPER', time.time() - t0
    return 'ERROR ' + out[-200:].replace('\n', ' '), time.time() - t0
if __name__ == '__main__':
    cap = int(sys.argv[1])
    cfgs = json.load(open(base + 'configs_d5all_v3.json'))['configs']
    print('Written by an AI model (ref20a), not read by a person. Output of b_myenc.py, cap %d s.' % cap, flush=True)
    # controls at g1f's explicit degenerate solution of the control configuration
    ctrl = json.load(open(base + 'magma_g1f/ctrl_config.json'))['configs'][0]
    lin, nonlin, rab = system(ctrl, force=True)
    import re
    from fractions import Fraction as Fr
    src = open(base + 'magma_g1f/g1f_ctrl.m').read()
    pts = [[Fr(x) for x in m.split(', ')] for m in re.findall(r'P := \[Rationals\(\) \| (.*?)\];', src)]
    gens = list(E) + list(A) + list(B) + [lam, sp.Symbol('c2'), sp.Symbol('c3'), sp.Symbol('c4'), yy]
    for name, P in zip(('positive', 'negative alpha + t^5', 'negative lam = 2'), pts):
        sub = {g: sp.Rational(x.numerator, x.denominator) for g, x in zip(gens, P)}
        # my scaling equation fixes nz[0] = 1: rescale the control point accordingly (it is homogeneous)
        k0 = value(form(next(d for d in CELLS if not on_line(d, (0, 0, 1)))), 0).subs(sub)
        vals = [sp.expand(x.subs(sub)) for x in lin[:-1] + nonlin]
        print('control %-22s: linear+nonlinear equations %d, nonzero %d (scaling value at p1 = %s)'
              % (name, len(vals), sum(1 for v in vals if v != 0), k0), flush=True)
    idx = range(len(cfgs)) if sys.argv[2] == 'all' else [int(x) for x in sys.argv[2].split(',')]
    for k in idx:
        s = system(cfgs[k])
        if s is None:
            print('v3 #%d: derived orders > 5: impossible' % k, flush=True); continue
        red = reduce_linear(*s)
        if red is None:
            print('v3 #%d: linear part inconsistent: UNIT (no solution)' % k, flush=True); continue
        eqs, free, sub = red
        v, tm = run_sing(singular_script(eqs, free), os.path.join(OUT, 'v3_%d.sing' % k), cap)
        print('v3 #%d: %d unknowns (%s), %d equations: %s (%.1f s)' % (k, len(free), ' '.join(map(str, free)), len(eqs), v, tm), flush=True)
