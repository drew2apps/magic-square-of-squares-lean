# Separate AI review (Claude) r2: for E' with v2(mn)=1, conductor exponent at 2 of E' and its twists by -1, 2, -2
# (a semistable twist would have exponent <= 1). Empirical only.
import sys; sys.path.insert(0, '/home/claude/scratch_r2/mine')
import r2_pari as R
pari = R.pari
cnt = 0; semi = 0; hist = {}
for (m, n) in list(R.ratios_exhaustive(80)) + list(R.ratios_random(400, 10**6, 21)):
    if R.v2(m*n) != 1: continue
    E = pari(f'Ep({m},{n})'); cnt += 1
    fs = []
    for D in (None, -4, 8, -8):   # quadratic fields Q(sqrt(-1)), Q(sqrt 2), Q(sqrt -2)
        Ed = E if D is None else pari.ellinit(pari.elltwist(E, D))
        fs.append(int(pari.valuation(pari.ellglobalred(Ed)[0], 2)))
    hist[tuple(fs)] = hist.get(tuple(fs), 0) + 1
    if min(fs) <= 1: semi += 1
print(f"E' with v2(mn)=1: {cnt} ratios; ratios with a twist by 1,-1,2,-2 of conductor exponent <= 1 at 2: {semi}; exponent tuples (d=1,-1,2,-2): {sorted(hist.items())}")
