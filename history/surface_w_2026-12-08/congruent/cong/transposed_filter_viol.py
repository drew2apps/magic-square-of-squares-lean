# (copy of transposed_filter.py with its own cache file, run on all 156 violations)
# Written with Claude (an AI model). Tier D. push3_cong: the transposed filter (Theorem T, see report) on survivor pairs.
# For a pair (tau, sigma) with classes g (= e_tau) and g' (= f_tau = e_sigma):
#  T_sigma: the curve in tau, Z1 Z2(tau, sigma) = g gamma^2, sigma fixed: Jac ~ F_sigma^{(g)} over Q(i),
#           F_x: y^2 = x (x - b_x^2)(x + a_x^2) with a_x = s1 + s2, b_x = s1 - s2 of x.
#  T_tau:   the curve in sigma, Z3 Z4(tau, sigma) = g' delta^2, tau fixed: Jac ~ F_tau^{(g')}.
# Kill on a side if g != 1, rank F^{(g)}(Q) = rank F^{(-g)}(Q) = 0 (ellrank upper bounds) and both have torsion of order 4.
import json, os, sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def ab_of(r, s):
    s1, s2 = r*r - s*s, 2*r*s; return s1 + s2, s1 - s2
cfn = 'transposed_cache_viol.jsonl'
cache = {}
if os.path.exists(cfn):
    for line in open(cfn):
        d = json.loads(line); cache[tuple(d['key'])] = d
def Fdata(x, g):
    key = (x[0], x[1], g)
    if key in cache: return cache[key]
    a, b = ab_of(*x)
    out = {'key': list(key)}
    for sgn, nm in ((1, 'p'), (-1, 'm')):
        G = sgn*g
        E = pari.ellinit([0, G*(a*a - b*b), 0, -G*G*a*a*b*b, 0])
        R = pari.ellrank(E)
        out[nm] = [int(R[0]), int(R[1]), int(R[2]), int(pari.elltors(E)[0]), int(pari.ellrootno(E))]
    cache[key] = out
    with open(cfn, 'a') as f: f.write(json.dumps(out) + '\n')
    return out
def killed(d, g):
    return g != 1 and d['p'][1] == 0 and d['m'][1] == 0 and d['p'][3] == 4 and d['m'][3] == 4
src = sys.argv[1]; dst = sys.argv[2]
S = json.load(open(src))
t0 = time.time(); res = []
for i, x in enumerate(S):
    tau, sig = tuple(x['tau']), tuple(x['sigma'])
    dS = Fdata(sig, x['g'])     # tau-curve, sigma fixed, class g
    dT = Fdata(tau, x['g2'])    # sigma-curve, tau fixed, class g'
    x['Tsig'] = dS; x['Ttau'] = dT
    x['killT'] = killed(dS, x['g']) or killed(dT, x['g2'])
    res.append(x)
    if i % 50 == 0: print(i, len(S), round(time.time() - t0, 1), flush=True)
json.dump(res, open(dst, 'w'))
k = sum(1 for x in res if x['killT'])
print('pairs', len(res), 'killed by the transposed filter', k, 'remaining', len(res) - k)
