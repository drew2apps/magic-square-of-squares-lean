# Written with Claude (an AI model). push4_allclass step 3(a,b): the all-class Demjanenko-Manin box on rank-one
# classes WITH a known generator. Tier D.
# For a class (tau, d) with n0 = core(d s1 s2), rank E_{n0}(Q) = 1 (ellrank [1,1]) and generator P0 (push3_search
# mw_results.jsonl, ellsaturation to 200; halves = 1 means E(Q(i))/tors = (1+i)^{-1} Z[i] P0, recomputed here):
# every real point of class d has Q = phi_d(P) in E_{n0}(Q(i)) with hhat(Q) <= 2 C0*(tau) (sharp form, report
# Lemma C) -- we test the larger box hhat(Q) <= B_brief = 3.72 hhat(G_e0(tau)) (brief's 4 C0* with the estimate
# C0* <= 0.93 hhat(G)), and the per-fibre estimate box 2 C0*(tau), C0(1) = hhat(G)/2 + max(0,-delta)/4,
# C0(i) = (1/2) log(s1+s2) (heights.md / review_r3c finding 5; ESTIMATES). Certified-archimedean C0 values are used
# for the 108 fibres of push3_certify where tau is one of them.
# Candidates: R = gamma * base + T, gamma in Z[i] \ {0}, N(gamma) hhat(base) <= B, T in E[2]; exact test over Q(i):
# N(X0(R)) == (n0 s1/s2)^2 (circle), then class (X0 s2/(n0 s1) a square in Q(i)).
# Heights: PARI normalisation over Q (ellheight over Q of P0); over Q(i) we never call ellheight (N(gamma) hhat).
# Release 0.9.2 (R092): the all-class Demjanenko-Manin box on rank-1 fibres (box_known.jsonl;
# reviews/checks/rev010a/allclass_U.py reads it for the 467 classes). Supports the LEDGER row "Theorem 108 and Theorem
# 108-rho" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this
# folder.
import cypari2, json, math, sys, time, re
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,38)')
pari('K=nfinit(a^2+1); I_=Mod(a,a^2+1)')
ROOT = '../../'

def load_cert():
    cert = {}
    for line in open(ROOT + 'degenerate_dm/certify/certified_table_m1.0.md'):
        mm = re.match(r'\| (\d+)\+(\d+)i \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|', line)
        if mm:
            r, s = int(mm.group(1)), int(mm.group(2))
            cert[(r, s)] = {'C0_1': float(mm.group(5)), 'C0_i': float(mm.group(6)), 'C0s': float(mm.group(7)),
                            'hG': float(mm.group(8))}
    return cert
CERT = load_cert()

_hG = {}
def fibre_consts(r, s):
    if (r, s) in _hG: return _hG[(r, s)]
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; m = s1*s2; ch = s1*s1 + s2*s2; n = m*ab
    hG = float(pari(f'ellheight(ellinit([0,0,0,-({n})^2,0]),[{ch}^2/4,{ch}*(({ab})^2-4*({m})^2)/8])/4'))
    delta = 4*hG - 2*math.log(ch)
    C01 = hG/2 + max(0.0, -delta)/4; C0i = 0.5*math.log(s1 + s2)
    C0s = math.hypot(C01, C0i)
    res = {'s1': s1, 's2': s2, 'hG': hG, 'C0_1': C01, 'C0_i': C0i, 'C0s': C0s, 'B_sharp': 2*C0s,
           'B_brief': 3.72*hG, 'cert': None}
    if (r, s) in CERT:
        c = CERT[(r, s)]; res['cert'] = c; res['B_sharp_cert'] = 2*c['C0s']; res['B_brief_cert'] = 4*c['C0s']
    _hG[(r, s)] = res
    return res

def run_class(r, s, d, n0, gen, halves):
    fc = fibre_consts(r, s); s1, s2 = fc['s1'], fc['s2']
    pari(f'E=ellinit([0,0,0,-({n0})^2,0],K); E0=ellinit([0,0,0,-({n0})^2,0]); P0={gen}')
    assert int(pari('ellisoncurve(E0,P0)'))
    h0 = float(pari('ellheight(E0,P0)'))
    lb = 0.25*math.log(n0) - 0.5*math.log(2)
    kmax = math.isqrt(int(h0/lb)) if lb > 0 else 10**9      # index bound (BST/Chan (2.9)), review_r3c finding 4
    base = 'P0'; hb = h0; index = 1
    if halves:
        found = False
        for T in ['[0]', '[0,0]', f'[{n0},0]', f'[-{n0},0]']:
            pari(f'Q=elladd(E,P0,{T}); Q1=elladd(E,Q,[-Q[1],-I_*Q[2]])')   # (1-i)Q = Q - [i]Q,  [i](x,y)=(-x,iy)
            if pari('Q1==[0]'): continue
            v = pari('ellisdivisible(E,Q1,2,&HH)')
            if int(v):
                found = True; break
        if not found: return {'error': 'halves flag but no (1+i)-division found'}
        base = 'HH'; hb = h0/2; index = 2
    # candidate gamma lists for both bounds
    B_list = [('sharp_est', fc['B_sharp']), ('brief_est', fc['B_brief'])]
    if fc['cert']: B_list += [('sharp_cert', fc['B_sharp_cert']), ('brief_cert', fc['B_brief_cert'])]
    Bmax = max(b for _, b in B_list)
    Nmax = Bmax/hb
    R = math.isqrt(int(Nmax)) + 1
    gammas = [(u, v) for u in range(-R, R+1) for v in range(-R, R+1) if 0 < u*u + v*v <= Nmax]
    target = pari(f'({n0}*{s1}/{s2})^2')
    pari(f'iB=[-{base}[1], I_*{base}[2]]')
    hits = []
    for (u, v) in gammas:
        pari(f'G1=elladd(E, ellmul(E,{base},{u}), ellmul(E,iB,{v}))')
        for T in ['[0]', '[0,0]', f'[{n0},0]', f'[-{n0},0]']:
            pari(f'RR=elladd(E,G1,{T})')
            if pari('RR==[0]'): continue
            if pari(f'my(X=Mod(RR[1],a^2+1)); norm(X)=={target}'):
                cls = int(pari(f'my(z=Mod(RR[1],a^2+1)*{s2}/({n0}*{s1})); #nfroots(K, x^2-lift(z))>0'))
                deg = int(pari(f'my(z=Mod(RR[1],a^2+1)*{s2}/({n0}*{s1})); z^2==1'))   # w = (sigma/conj sigma)^2 = +-1 <=> degenerate
                hits.append({'gamma': [u, v], 'T': T, 'class_ok': cls, 'degenerate': deg})
    counts = {nm: 4*sum(1 for (u, v) in gammas if (u*u + v*v)*hb <= b) for nm, b in B_list}
    return {'tau': [r, s], 'd': d, 'n0': n0, 'hhat_P0': h0, 'index_QI': index, 'hhat_min': hb,
            'kmax_index_bound': kmax, 'hG': fc['hG'], 'C0s_est': fc['C0s'],
            'bounds': {nm: b for nm, b in B_list}, 'Nmax_tested': Nmax, 'n_candidates': counts,
            'n_tested': 4*len(gammas), 'circle_hits': hits}

if __name__ == '__main__':
    pass
