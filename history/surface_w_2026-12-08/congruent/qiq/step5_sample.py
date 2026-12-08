# Written with Claude (an AI model). Tier D. Step 4 of the brief (cheap part): random sample of joint survivors with
# r, p <= 1000 (enum_1000.json); keep those surviving Theorem 1(d) on both sides; apply the two new Q-reducible
# filters (E_34 and E'_1234, both fibres) with the point checks. Time-boxed; appends JSONL.
import sys, json, random, time
sys.path.insert(0, '.')
from qiq_lib import *
TMAX = float(sys.argv[1]) if len(sys.argv) > 1 else 1500
random.seed(2026)
V = json.load(open('../../search/joint/enum_1000.json'))
idx = random.sample(range(len(V)), 2000)
c12, c34, c1234 = {}, {}, {}
def r12(n):
    if n not in c12:
        R = pari.ellrank(pari.ellinit([0, 0, 0, -n*n, 0]), 1); c12[n] = (int(R[0]), int(R[1]))
    return c12[n]
def r34(base, f):
    key = (base, f)
    if key not in c34:
        lo, hi, _ = rank_E34(base, f)
        pts = None
        if hi == 0:
            (al, be, ga), _ = curve_jk(base, 3, 4, f)
            pts = C_points_from_torsion(al, be, ga)[2]
        c34[key] = (lo, hi, pts)
    return c34[key]
def r1234(base, c):
    key = (base, c)
    if key not in c1234:
        lo, hi, _ = rank_E1234(base, c)
        nt = None
        if hi == 0:
            E = jac_quartic_Q(quartic_Q_1234(base, c)); nt = int(pari.elltors(pari.ellinit(E[:5], nfK()))[0])
        c1234[key] = (lo, hi, nt)
    return c1234[key]
t0 = time.time(); out = open('step5_sample.jsonl', 'w')
n_seen = n_surv = n_kill34 = n_kill1234 = n_kill = 0
for i in idx:
    if time.time() - t0 > TMAX: break
    v = V[i]; tau = tuple(v['tau']); sig = tuple(v['sigma'])
    n_seen += 1
    mt = abs(fibre_data(*tau)['m']); ms = abs(fibre_data(*sig)['m'])
    n1 = core(v['g'] * mt); n2 = core(v['g2'] * ms)
    if r12(n1)[1] == 0 or r12(n2)[1] == 0: continue
    n_surv += 1
    kt = kappas_gcd(tau, sig); ks = kappas_gcd(sig, tau)
    A = r34(tau, core(kt[2]*kt[3])); B = r34(sig, core(ks[2]*ks[3]))
    C = r1234(tau, core(kt[0]*kt[1]*kt[2]*kt[3])); D = r1234(sig, core(ks[0]*ks[1]*ks[2]*ks[3]))
    k34 = any(x[1] == 0 and not x[2] for x in (A, B))
    k1234 = any(x[1] == 0 and x[2] == 4 for x in (C, D))
    n_kill34 += k34; n_kill1234 += k1234; n_kill += (k34 or k1234)
    out.write(json.dumps(dict(tau=tau, sigma=sig, g=v['g'], g2=v['g2'], E12=[r12(n1), r12(n2)], E34=[A, B], E1234=[C, D],
                              kill34=k34, kill1234=k1234)) + '\n'); out.flush()
print('sampled', n_seen, 'survive Thm 1(d) both sides', n_surv, 'killed by E_34', n_kill34, 'by E_1234', n_kill1234,
      'by either', n_kill, 'time', round(time.time() - t0))
