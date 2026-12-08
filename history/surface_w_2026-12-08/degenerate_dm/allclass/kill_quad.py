# Written with Claude (an AI model). push4_allclass step 2, supplement: quadratic points of H (degree-8 fields),
# Psi_c^(d) for d in {ab, e0, d1, d2}; must agree for all d. Distinct |values| = independent orbits. Tier D.
import cypari2, json
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,60)')
pari('read("killtest.gp")')
FIB = {(2, 1): [2, 13], (4, 1): [11, 221], (8, 3): [574, 2881]}
res = []
for (r, s), ds in FIB.items():
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; e0 = int(pari(f'core({abs(ab)})'))
    pari(f'P=hpoints2({r},{s})'); n = int(pari('#P')); seen = {}
    print(f'== {r}+{s}i: {n} quadratic points', flush=True)
    for k in range(1, n + 1):
        vals = {}
        for d in sorted(set([ab, e0] + ds)):
            v = pari(f'psid({r},{s},{d},P[{k}][1],P[{k}][2])')
            if 'split' in str(v[2]): continue
            vals[d] = (float(v[0]), float(v[1]))
        if not vals: continue
        key = (round(abs(list(vals.values())[0][0]), 8), round(abs(list(vals.values())[0][1]), 8))
        spread = max(max(abs(a[0]-b[0]), abs(a[1]-b[1])) for a in vals.values() for b in vals.values())
        new = key not in seen; seen.setdefault(key, []).append(k)
        if new:
            print(f'   pt {k}: ' + '; '.join(f'd={d}: ({v[0]:+.12f}, {v[1]:+.12f})' for d, v in vals.items()) +
                  f'  spread {spread:.1e}', flush=True)
        res.append({'tau': [r, s], 'k': k, 'Qt': str(pari(f'P[{k}][1]')), 'vals': {str(d): v for d, v in vals.items()},
                    'spread': spread})
    print('   distinct |(8Psi_1, 8Psi_i)| orbits:', list(seen.keys()), flush=True)
json.dump({'note': 'Written with Claude (an AI model).', 'points': res},
          open('kill_quad.json', 'w'), indent=1)
print('done')
