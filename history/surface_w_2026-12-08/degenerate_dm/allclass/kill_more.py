# Written with Claude (an AI model). push4_allclass step 2, supplement 2: quadratic H-points from hpoints4 (residual
# quartic splitting 2+2), lifted to Y_d (degree-8 fields); new value-orbits beyond kill_run/kill_quad. Tier D.
import cypari2, json, time
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,60)')
pari('read("killtest.gp")')
FIB = {(2, 1): [2, 13], (4, 1): [11, 221], (8, 3): [574, 2881]}
KNOWN = {(2, 1): [(4.278363, 0.671165), (6.476213, 1.243553), (0.0, 0.704363)],
         (4, 1): [(7.501586, 0.670383), (11.309729, 1.186649), (0.0, 0.746324)],
         (8, 3): [(11.438092, 0.670682), (17.192026, 1.286767), (0.0, 0.695662)]}
res = []
for (r, s), ds in FIB.items():
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; e0 = int(pari(f'core({abs(ab)})'))
    t = time.time(); pari(f'P=hpoints4({r},{s},6)'); n = int(pari('#P'))
    print(f'== {r}+{s}i: {n} quadratic points from split residual quartics ({time.time()-t:.0f}s)', flush=True)
    seen = set(KNOWN[(r, s)]); newc = 0
    for k in range(1, n + 1):
        if newc >= 3: break
        v = pari(f'psid({r},{s},{e0},P[{k}][1],P[{k}][2])')
        if 'split' in str(v[2]): continue
        key = (round(abs(float(v[0])), 6), round(abs(float(v[1])), 6))
        if key in seen: continue
        seen.add(key); newc += 1
        vals = {e0: (float(v[0]), float(v[1]))}
        for d in sorted(set([ab] + ds) - {e0}):
            w = pari(f'psid({r},{s},{d},P[{k}][1],P[{k}][2])')
            if 'split' in str(w[2]): continue
            vals[d] = (float(w[0]), float(w[1]))
        spread = max(max(abs(a_[0]-b_[0]), abs(a_[1]-b_[1])) for a_ in vals.values() for b_ in vals.values())
        print(f'   NEW orbit, pt {k} (lam {pari(f"P[{k}][3]")}): ' + '; '.join(f'd={d}: ({x[0]:+.12f}, {x[1]:+.12f})' for d, x in vals.items())
              + f'  spread {spread:.1e}', flush=True)
        res.append({'tau': [r, s], 'k': k, 'Qt': str(pari(f'P[{k}][1]')), 'vals': {str(d): x for d, x in vals.items()}, 'spread': spread})
json.dump({'note': 'Written with Claude (an AI model).', 'points': res}, open('kill_more.json', 'w'), indent=1)
print('done')
