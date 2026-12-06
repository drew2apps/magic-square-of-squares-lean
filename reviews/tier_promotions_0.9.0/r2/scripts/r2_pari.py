# Separate AI review (Claude) r2, 4 Dec 2026. Independent PARI check of w2's two items.
# Curves are built by PARI's ellfromeqn exactly as the repo's models.gp (not via the writer's identities).
# Usage: python3 -I r2_pari.py MODE ... ; see main().
import sys, random, math
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2*10**9)
for _d in [
    'ff0(m,n,t)=m^2+n^2*t^2', 'ff8(m,n,t)=n^2+m^2*t^2',
    'ffL(m,n,t)=(m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2', 'ffU(m,n,t)=(m-n)^2*(t-1)^2+(m+n)^2*(t+1)^2',
    'ff4(m,n,t)=2*(m^2+n^2)*(t^2+1)',
    'ev(f)=my(d=poldegree(f,t),g=0);for(k=0,d,my(c=polcoef(f,k,t));if(k%2,if(c,error("odd")),g+=c*X^(k/2)));g',
    'qell(q)=ellminimalmodel(ellinit(ellfromeqn(y^2-q)))',
    'E08(m,n)=qell(subst(ff0(m,n,t)*ff8(m,n,t),t,X))',
    'ELU(m,n)=qell(subst(ffL(m,n,t)*ffU(m,n,t),t,X))',
    'Ep(m,n)=qell(ev(ff0(m,n,t)*ff8(m,n,t)*ff4(m,n,t)))',
    'Lc(m,n)=my(a=m^2-n^2,b=m^2+n^2);ellminimalmodel(ellinit([0,-(a^2+b^2),0,a^2*b^2,0]))']:
    pari(_d)

def fac(x):
    x = abs(int(x)); f = pari.factor(x)
    return {int(f[0][i]): int(f[1][i]) for i in range(len(f[0]))}

def leg(r, p):
    return int(pari.kronecker(r, p))

def v2(x):
    x = abs(x); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

# ---------- Item 1: my own transcription of Theorem 1 (rule) ----------
def rank_f2(rows):
    rows = [r for r in rows if r]; rk = 0
    rows = list(rows)
    while rows:
        piv = rows.pop()
        if piv == 0: continue
        rk += 1
        low = piv & -piv
        rows = [r ^ piv if r & low else r for r in rows]
        rows = [r for r in rows if r]
    return rk

def sel_rule(m, n):
    a, b, mn = m*m - n*n, m*m + n*n, m*n
    eps = 1 if mn % 4 == 0 else 0
    P = [p for p in fac(mn) if p > 2]
    Q = list(fac(b))
    S1 = [p for p in fac(a) if p % 4 == 1]
    idx = {}; k = 0
    def new(key):
        nonlocal k; idx[key] = k; k += 1
    new('beta')
    if eps: new('g')
    for q in Q: new(('x', q))
    for p in P: new(('z', p))
    for s in S1: new(('y', s))
    N = k
    ad = lambda r, l: 0 if leg(r, l) == 1 else 1
    rows = []
    for p in P:
        r = 0
        for q in Q: r |= ad(q, p) << idx[('x', q)]
        for s in S1: r |= ad(s, p) << idx[('y', s)]
        rows.append(r)
    for q in Q:
        r = 0
        if eps: r |= ad(2, q) << idx['g']
        for p in P: r |= ad(p, q) << idx[('z', p)]
        for s in S1: r |= ad(s, q) << idx[('y', s)]
        rows.append(r)
    for s in S1:
        r = 0
        for q in Q: r |= ad(q, s) << idx[('x', q)]
        if eps: r |= ad(2, s) << idx['g']
        for p in P: r |= ad(p, s) << idx[('z', p)]
        rows.append(r)
    if eps:
        r = 0
        for q in Q:
            if q % 8 == 5: r |= 1 << idx[('x', q)]
        for s in S1:
            if s % 8 == 5: r |= 1 << idx[('y', s)]
        rows.append(r)
    return N - rank_f2(rows)

# ---------- Item 2: my own transcription of the local factors ----------
def local_claims(m, n):
    """dict curve -> dict p -> claimed local root number (only for E' when 4|mn)."""
    a, b, mn = m*m - n*n, m*m + n*n, m*n
    fa, fb, fmn = fac(a), fac(b), fac(mn)
    out = {}
    w = {2: (1 if v2(mn) == 1 else -1)}
    for p in fmn:
        if p > 2: w[p] = -1
    for p in fb: w[p] = -1
    for p in fa: w[p] = -leg(-1, p)
    out['E08'] = w
    w = {2: -1}
    for p in fa: w[p] = -1
    for p in fb: w[p] = -1
    for p in fmn:
        if p > 2: w[p] = -leg(-1, p)
    out['ELU'] = w
    if mn % 4 == 0:
        w = {2: 1}
        for p in fmn:
            if p > 2: w[p] = -leg(2, p)
        for p, v in fa.items(): w[p] = leg(-1, p) if v % 2 else 1
        for p, v in fb.items():
            bp = b // p**v
            w[p] = 1 if v % 2 else -leg(bp, p)
        out['Ep'] = w
    return out

def global_claim(w):
    s = -1
    for x in w.values(): s *= x
    return s

def ratios_exhaustive(M):
    for m in range(2, M + 1):
        for n in range(1, m):
            if math.gcd(m, n) == 1 and (m - n) % 2: yield (m, n)

def ratios_random(cnt, M, seed):
    rnd = random.Random(seed); seen = set()
    while len(seen) < cnt:
        m = rnd.randrange(2, M); n = rnd.randrange(1, m)
        if math.gcd(m, n) == 1 and (m - n) % 2 and (m, n) not in seen:
            seen.add((m, n)); yield (m, n)

def ratios_targeted(cnt, M, seed):
    """ratios with special features: 9|a or 27|a, p^2|b, 3|mn with 4|mn, p=3 mod 4 to even power in a, 8|mn ..."""
    rnd = random.Random(seed); seen = set(); feats = {}
    tests = [
        ('9|a', lambda m, n: (m*m - n*n) % 9 == 0),
        ('27|a', lambda m, n: (m*m - n*n) % 27 == 0),
        ('p^2|b', lambda m, n: any(v >= 2 for v in fac(m*m + n*n).values())),
        ('p3mod4^2|a', lambda m, n: any(v % 2 == 0 and p % 4 == 3 for p, v in fac(m*m - n*n).items())),
        ('3|mn,4|mn', lambda m, n: (m*n) % 12 == 0),
        ('9|mn', lambda m, n: (m*n) % 9 == 0),
        ('16|mn', lambda m, n: (m*n) % 16 == 0),
        ('v2(mn)=1,3|a', lambda m, n: v2(m*n) == 1 and (m*m - n*n) % 3 == 0),
    ]
    per = cnt // len(tests)
    for name, t in tests:
        got = 0
        while got < per:
            m = rnd.randrange(2, M); n = rnd.randrange(1, m)
            if math.gcd(m, n) == 1 and (m - n) % 2 and (m, n) not in seen and t(m, n):
                seen.add((m, n)); got += 1; yield (m, n)

def run_sel(ratios, tag):
    tot = bad = 0; ecnt = {0: 0, 1: 0}; dims = {}
    for (m, n) in ratios:
        E = pari(f'E08({m},{n})')
        r = pari.ellrank(E)
        R, s = int(r[1]), int(r[2])
        pd = 2 + R + s
        rd = sel_rule(m, n)
        tot += 1; ecnt[1 if (m*n) % 4 == 0 else 0] += 1
        dims[rd] = dims.get(rd, 0) + 1
        if pd != rd:
            bad += 1; print('SELMISMATCH', tag, m, n, 'pari', pd, list(map(int, r[:3])), 'rule', rd, flush=True)
    print(f'[{tag}] Selmer: ratios {tot} (v2(mn)=1: {ecnt[0]}, 4|mn: {ecnt[1]}), PARI 2+R+s == rule: {tot-bad}, mismatches {bad}; dims {sorted(dims.items())}', flush=True)

def run_rn(ratios, tag, local=True):
    tot = 0; badg = {'E08': 0, 'ELU': 0, 'Ep': 0}; cnt = {'E08': 0, 'ELU': 0, 'Ep': 0}
    badl = 0; nloc = 0
    for (m, n) in ratios:
        cl = local_claims(m, n); tot += 1
        for c, w in cl.items():
            E = pari(f'{c}({m},{n})')
            g = int(pari.ellrootno(E)); cnt[c] += 1
            if g != global_claim(w):
                badg[c] += 1; print('GLOBALMISMATCH', tag, c, m, n, g, global_claim(w), flush=True)
            if local:
                D = int(E[11])  # discriminant
                bad_primes = set(fac(D)) | {2}
                for p in bad_primes | set(w):
                    lw = int(pari.ellrootno(E, p)); nloc += 1
                    if lw != w.get(p, 1):
                        badl += 1; print('LOCALMISMATCH', tag, c, m, n, 'p', p, 'pari', lw, 'claim', w.get(p, 1), flush=True)
    print(f'[{tag}] root numbers: ratios {tot}; curves E08 {cnt["E08"]}, ELU {cnt["ELU"]}, Ep(4|mn) {cnt["Ep"]}; '
          f'global mismatches {badg}; local factors compared {nloc}, mismatches {badl}', flush=True)

def main():
    mode = sys.argv[1]
    if mode == 'sel':
        kind = sys.argv[2]
        if kind == 'exh': run_sel(ratios_exhaustive(int(sys.argv[3])), 'sel-exh-m<=' + sys.argv[3])
        if kind == 'rand': run_sel(ratios_random(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])), f'sel-rand-{sys.argv[3]}-m<{sys.argv[4]}-seed{sys.argv[5]}')
        if kind == 'targ': run_sel(ratios_targeted(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])), f'sel-targ-{sys.argv[3]}-m<{sys.argv[4]}-seed{sys.argv[5]}')
    if mode == 'rn':
        kind = sys.argv[2]
        if kind == 'exh': run_rn(ratios_exhaustive(int(sys.argv[3])), 'rn-exh-m<=' + sys.argv[3])
        if kind == 'rand': run_rn(ratios_random(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])), f'rn-rand-{sys.argv[3]}-m<{sys.argv[4]}-seed{sys.argv[5]}')
        if kind == 'targ': run_rn(ratios_targeted(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])), f'rn-targ-{sys.argv[3]}-m<{sys.argv[4]}-seed{sys.argv[5]}')

if __name__ == '__main__':
    main()
