# Written with Claude (an AI model). push4_allclass step 2: kill test of (H-a) and check of (H-b). Tier D.
# For fibres 2+i, 4+i, 8+3i: 5 cubic points of H (different interpolation patterns), lifted to Y_d for
# d in {ab (the review's ab-model), e0, d1, d2} (d1, d2 classes with D_d(Q(i)) non-empty, classes_small.log),
# 8 Psi_c^(d) by the base-point-free formula (killtest.gp). They must agree for all d (H-a) and lie inside the
# estimated / certified C0. Then (H-b) at the 8 degenerate real points: |Psi_1 + i Psi_i| = hhat(phi(P))/2.
import cypari2, json, math, time, sys
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,60)')
pari('read("killtest.gp")')

def core(n):
    return int(pari(f'core({abs(n)})'))

FIB = {(2, 1): [2, 13], (4, 1): [11, 221], (8, 3): [574, 2881]}
CERT = {(2, 1): (0.9556, 1.0974), (4, 1): (1.5824, 1.6928), (8, 3): (2.2840, 2.4411)}  # push3_certify table
out = {'note': 'Written with Claude (an AI model). push4_allclass kill test output.', 'fibres': []}
for (r, s), ds in FIB.items():
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; m = s1*s2; ch = s1*s1 + s2*s2; e0 = core(ab); n = m*ab
    hG = float(pari(f'ellheight(ellinit([0,0,0,-({n})^2,0]),[{ch}^2/4,{ch}*(({ab})^2-4*({m})^2)/8])/4'))
    est = (hG/2, 0.5*math.log(s1 + s2))
    print(f'== tau = {r}+{s}i  s1 s2 = {s1} {s2}  ab = {ab}  e0 = {e0}  classes {ds}  h(G) = {hG:.6f}', flush=True)
    print(f'   8 C0 estimate (4h(G), 4log(s1+s2)) = ({8*est[0]:.4f}, {8*est[1]:.4f}); certified-arch 8 C0 = '
          f'({8*CERT[(r,s)][0]:.4f}, {8*CERT[(r,s)][1]:.4f})', flush=True)
    pari(f'P=hpoints({r},{s})')
    npts = int(pari('#P'))
    # pick 5 points with different (drop, sign) patterns, spread over the list
    idx = []
    drops_used = set()
    for k in range(1, npts + 1):
        dr = int(pari(f'P[{k}][3]'))
        if dr not in drops_used:
            idx.append(k); drops_used.add(dr)
        if len(idx) == 5: break
    k = 1
    while len(idx) < 5 and k <= npts:
        if k not in idx: idx.append(k)
        k += 2
    fib = {'tau': [r, s], 'ab': ab, 'e0': e0, 'classes': ds, 'hG': hG, 'C0_est': est, 'C0_cert': CERT[(r, s)],
           'points': []}
    for k in idx:
        Qt = str(pari(f'P[{k}][1]')); pp = str(pari(f'P[{k}][2]'))
        rows = {}
        for d in [ab, e0] + ds:
            t0 = time.time()
            v = pari(f'psid({r},{s},{d},P[{k}][1],P[{k}][2])')
            if str(v[2]) == '"split"' or str(v[2]) == 'split':
                rows[d] = None; print(f'   pt {k} d={d}: lift splits (skipped)'); continue
            rows[d] = [float(v[0]), float(v[1]), int(v[2]), float(v[3]), float(v[4]), time.time() - t0]
        vals = [rw for rw in rows.values() if rw]
        spread1 = max(x[0] for x in vals) - min(x[0] for x in vals)
        spreadi = max(x[1] for x in vals) - min(x[1] for x in vals)
        print(f'   pt {k} (drop {int(pari(f"P[{k}][3]"))}): ' + '; '.join(
            f'd={d}: 8Psi_1={rw[0]:+.12f} 8Psi_i={rw[1]:+.12f} [L:Q]={rw[2]}' for d, rw in rows.items() if rw) +
            f'  | spread {spread1:.1e} {spreadi:.1e} | inside est: {abs(vals[0][0]) <= 8*est[0] + 1e-9} '
            f'{abs(vals[0][1]) <= 8*est[1] + 1e-9}', flush=True)
        fib['points'].append({'k': k, 'Qt': Qt, 'p': pp, 'rows': {str(d): rw for d, rw in rows.items()},
                              'spread': [spread1, spreadi]})
    # (H-b) at the 8 degenerate real points, e0-model, over Q(i)
    pari('K=nfinit(a^2+1)')
    pari(f'E0=ellinit([0,0,0,-({e0}*{m})^2,0],K)')
    deg = []
    for (V, lab) in [('1', '1'), ('-1', '-1'), ('a', 'i'), ('-a', '-i')]:
        yy2 = ab // e0                                           # V^4 = 1: (s1^2 - s2^2)/e0 = ab/e0 = +-k^2
        y0 = pari(f'if(issquare({yy2}), sqrtint({yy2}), a*sqrtint(-({yy2})))')
        for sg in (1, -1):
            pari(f'yv={sg}*({y0}); Vv=Mod({V},a^2+1); Q=[{e0}*{s1}^2/Vv^2, {e0}^2*{s1}^2*yv/Vv^3]')
            ok = int(pari('ellisoncurve(E0,Q)'))
            pari('cQ=[Mod(subst(lift(Q[1]),a,-a),a^2+1), Mod(subst(lift(Q[2]),a,-a),a^2+1)]; icQ=[-cQ[1], Mod(a,a^2+1)*cQ[2]]')
            hQ = float(pari('ellheight(E0,Q)/2'))
            ps1 = float(pari('(ellheight(E0,elladd(E0,Q,cQ))/2 - 2*ellheight(E0,Q)/2)/4'))
            psi = float(pari('(ellheight(E0,elladd(E0,Q,icQ))/2 - 2*ellheight(E0,Q)/2)/4'))
            mod = math.hypot(ps1, psi)
            deg.append({'V': lab, 'sign': sg, 'on_curve': ok, 'hhat_phi': hQ, 'Psi_1': ps1, 'Psi_i': psi,
                        'abs': mod, 'hhat/2': hQ/2, 'h(G)/2': hG/2})
            print(f'   degenerate (1:{lab}) y-sign {sg:+d}: on E {ok}  hhat(phi P) = {hQ:.10f}  (Psi_1, Psi_i) = '
                  f'({ps1:+.10f}, {psi:+.10f})  |.| = {mod:.10f}  hhat/2 = {hQ/2:.10f}  h(G)/2 = {hG/2:.10f}', flush=True)
    fib['degenerate'] = deg
    out['fibres'].append(fib)
json.dump(out, open('kill_run.json', 'w'), indent=1)
print('done')
