# Written by an AI model (h1), not read by a person.
"""H1 item 1: regularity of the nine (+,+) degree-24 tensors (and the three (-,-) ones) on V~, by p1lib's method,
with controls.  Restartable: results are appended to p1_results.jsonl, one line per (tensor, chart seed); lines
already present are skipped.  Usage: flintenv python3 p1_run.py  (nice, ulimit -v 3 GB).
"""
import sys, json, hashlib, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p1lib import *
from flint import fmpz_mpoly_ctx

F = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))), 'experiments', 'curves_on_the_surface', 'round17', 'round17_tensor_scan', 'new24_exact.json')  # I25: was the absolute path of the conductor's machine
OUT = 'p1_results.jsonl'
T0 = time.time()


def log(*a):
    print('[%6.0fs]' % (time.time() - T0), *a, flush=True)


done = set()
if os.path.exists(OUT):
    for line in open(OUT):
        r = json.loads(line)
        done.add((r['tensor'], r['seed']))


def record(r):
    with open(OUT, 'a') as fh:
        fh.write(json.dumps(r) + '\n')


sha = hashlib.sha256(open(F, 'rb').read()).hexdigest()
log('tensor file sha256', sha)
assert sha == '5f7b4a7c29d571491b01251af45932cadddef6e846efffbf7fbd4de9ff0639f5'
TT = load_new24(F)
CELL12 = [(a, b, c, 12) for (a, b, c) in CELL]
tens = {nm: Tensor(nm, 24, TT[nm], CELL12) for nm in TT}
for nm in sorted(tens):
    T = tens[nm]
    ydeg = max(a.degrees()[1] for a in T.A if not a.is_zero())
    # N(x, x, 1) = sum_k A_k(x, x): the tensors vanish on the tangent lift of alpha = 0 (round 17 sec. 9)
    diag = sum((a.compose(x, x) for a in T.A), CXY.from_dict({}))
    log(nm, 'total degree', T.dA, 'y-degree', ydeg, 'vanishes on lift of x=y:', diag.is_zero())

# omegas
om = json.loads(open('omegas.json').read().split('\n', 1)[1])


def tensor_from_json(name, d):
    m = d['m']
    A = []
    for k in range(m + 1):
        q = {}
        for key, c in d['A'].get(str(k), {}).items():
            i, j = (int(v) for v in key.split(','))
            q[(i, j)] = int(c)
        A.append(CXY.from_dict(q) if q else CXY.from_dict({}))
    return Tensor(name, m, A, [tuple(v) for v in d['den']])


w4 = tensor_from_json('omega_4', om['omega_4'])
w3sq = tensor_from_json('omega_3^2', om['omega_3^2'])


def product(T1, T2, name):
    m = T1.m + T2.m
    C = [CXY.from_dict({}) for _ in range(m + 1)]
    for k, a in enumerate(T1.A):
        if a.is_zero():
            continue
        for l, b in enumerate(T2.A):
            if not b.is_zero():
                C[k + l] += a * b
    den = {}
    for (a, b, c, n) in T1.den + T2.den:
        den[(a, b, c)] = den.get((a, b, c), 0) + n
    return Tensor(name, m, C, [k + (v,) for k, v in den.items()])


# identity pp_1 = const * omega_4^6 (numerators as forms, common denominators)
w46 = w4
for _ in range(5):
    w46 = product(w46, w4, 'omega_4^6')
dw = dict(((a, b, c), n) for (a, b, c, n) in w46.den)
assert all(dw[(a, b, c)] == 6 for (a, b, c) in CELL)
# pp_1 has exponent 12 on every line: pp_1 numerator == const * w46 numerator * prod l^6
D6 = CXY.from_dict({(0, 0): 1})
for (a, b, c) in CELL:
    D6 *= (a * x + b * y + c) ** 6
lhs = [a for a in tens['pp_1'].A]
rhs = [a * D6 for a in w46.A]
k0 = next(k for k in range(25) if not rhs[k].is_zero())
c_l, c_r = lhs[k0].leading_coefficient(), rhs[k0].leading_coefficient()
ident = all(c_r * lhs[k] == c_l * rhs[k] for k in range(25))
log('identity pp_1 =', '%s/%s * omega_4^6 (as polynomial tensors):' % (c_l, c_r), ident)

charts = {1: make_charts(1), 2: make_charts(2)}
cache = {}


def run(T, seed, margin=8, expect=None):
    if T.name.startswith("ctl"):
        cache.clear()
    key = (T.name, seed)
    if key in done:
        log('skip', key)
        return
    t1 = time.time()
    res = {}
    for ch in charts[seed]:
        o, per = ord_tensor(T, ch, margin=margin, cache=cache)
        res[ch.name] = o
    r = {'tensor': T.name, 'seed': seed, 'm': T.m, 'ord': res,
         'regular': all((isinstance(v, str) or v >= 0) for v in res.values()), 'secs': round(time.time() - t1, 1)}
    if expect is not None:
        r['expected'] = expect
        r['matches_expected'] = all(str(res[k]) == str(v) for k, v in expect.items())
    record(r)
    log(T.name, 'seed', seed, 'regular:', r['regular'], res, r.get('matches_expected', ''))


# ---------------- controls first (fast) ----------------
zero, one = CXY.from_dict({}), CXY.from_dict({(0, 0): 1})


def mono(name, m, k, num, den):
    A = [zero] * (m + 1)
    A[k] = num
    return Tensor(name, m, A, den)


# hand-computed orders (H1.md sec. 1.4): only the entries listed are compared
run(mono('ctl dx^2/x', 2, 2, one, [(1, 0, 0, 1)]), 1, margin=6,
    expect={'line x=0': 0, 'line x=1': 2, 'line y=0': 0, 'line at infinity': -3, 'E(0,0)': 0, 'E(1,1)': 2,
            'E_P1 (0:1:0)': 0, 'E_P2 (1:0:0)': -4, 'E_P3 (1:-1:0)': -4})
run(mono('ctl dx/x', 1, 1, one, [(1, 0, 0, 1)]), 1, margin=6,
    expect={'line x=0': -1, 'line at infinity': -1, 'E(0,0)': -1, 'E_P1 (0:1:0)': 0, 'E_P2 (1:0:0)': -1})
run(mono('ctl dy^2/x', 2, 0, one, [(1, 0, 0, 1)]), 1, margin=6,
    expect={'line x=0': -2, 'line y=0': 2, 'line at infinity': -3, 'E(0,0)': 0, 'E_P1 (0:1:0)': -6,
            'E_P2 (1:0:0)': 2})
run(w4, 1, margin=8)
run(w4, 2, margin=8)
run(w3sq, 1, margin=8)
run(w3sq, 2, margin=8)
run(product(w3sq, product(w4, w4, 'w4^2'), 'omega_3^2*omega_4^2'), 1, margin=8)

# ---------------- the twelve tensors ----------------
for nm in ['pp_%d' % i for i in range(1, 10)] + ['mm_1', 'mm_2', 'mm_3']:
    run(tens[nm], 1)
for nm in ['pp_%d' % i for i in range(1, 10)]:
    run(tens[nm], 2)


# ---------------- f * eta controls with predicted orders (multiplied into numerator / denominator) ----------
def times(T, num_lines, den_lines, name):
    """T * prod(num_lines) / prod(den_lines); lines given as (a, b, c) affine forms a x + b y + c."""
    A = []
    f = one
    for (a, b, c) in num_lines:
        f = f * (a * x + b * y + c)
    A = [a * f for a in T.A]
    den = dict(((a, b, c), n) for (a, b, c, n) in T.den)
    for l in den_lines:
        den[l] = den.get(l, 0) + 1
    return Tensor(name, T.m, A, [k + (v,) for k, v in den.items()])


pp2 = tens['pp_2']
run(times(pp2, [], [(1, 0, 0)], 'ctl pp_2/x'), 1)
run(times(pp2, [(1, 1, 0), (0, 1, -1)], [(1, 0, -1), (1, 0, 1)], 'ctl pp_2*(x+y)(y-1)/((x-1)(x+1))'), 1)
run(times(pp2, [(1, 0, 0), (0, 1, 0)], [], 'ctl pp_2*x*y'), 1)
run(times(pp2, [(1, 2, 3)], [(1, 1, 0)], 'ctl pp_2*(x+2y+3)/(x+y)'), 1)

# ---------------- perturbations ----------------
A = list(pp2.A)
Xc, Yc = x ** 3 - x, y ** 3 - y
A[12] = A[12] + Xc ** (12 - 6) * Yc ** (12 - 6) * CXY.from_dict({(0, 12): 1})   # Q_12 += y^12 (one coefficient + 1)
run(Tensor('ctl pp_2 with Q_12 coefficient of y^12 + 1', 24, A, CELL12), 1)
A = list(pp2.A)
A[12] = A[12] + x ** 5 * y ** 6
run(Tensor('ctl pp_2 with x^5 y^6 added to A_12', 24, A, CELL12), 1)
A = list(tens['pp_9'].A)
A[3] = A[3] + Xc ** (12 - 1) * Yc ** (12 - 10) * CXY.from_dict({(1, 1): 1})
run(Tensor('ctl pp_9 with Q_3 coefficient of x y + 1', 24, A, CELL12), 1)
log('done')
