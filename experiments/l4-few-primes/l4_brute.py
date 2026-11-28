"""L4: an independent brute force for l4_search.c. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

1. For every centre root e <= N (every e, not only those with few primes = 1 mod 4), the deviations are found by
   enumerating s directly: x = e^2 - s^2 for 0 <= s <= sqrt(2) e, s != e, with 2 e^2 - s^2 a square. Every exact
   relation x1 + x2 = x3 among them is counted, nondegenerate (three distinct |x|) and degenerate apart.
2. For each such e whose primes = 1 (mod 4) are one p^a or two p^a q^b, the enumerated set is compared with
   g^2 D, where D is the parametrised set of l4_exact.py for p^a (q^b) and g = e / (p^a q^b) (the factors 2 and
   = 3 mod 4: the deviation set scales by g^2, NOTES_L4.md).
3. l4_search.c is compiled (gcc -O2) in a temporary directory and run on small ranges; the checksum it prints (the
   sum of x^2 over the deviation sets, mod 2^61 - 1) is recomputed here by enumerating s for every centre of the
   range, and its candidate counts are compared (none expected; the plant and twopplant modes are positive controls). The pruned
   mode twop is compared with the unpruned mode two on the same centres, and its CASE3 flags are decided exactly.
usage: l4_brute.py [--write]   (without --write: prints and compares with l4_brute.txt, '# matches' / '# DIFFERS')"""
import sys, os, math, re, subprocess, tempfile, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l4_exact

M = (1 << 61) - 1
N = 20000

def devs_brute(e):
    out = []
    E2 = 2 * e * e
    for s in range(math.isqrt(E2) + 1):
        if s == e: continue
        t2 = E2 - s * s
        t = math.isqrt(t2)
        if t * t == t2: out.append(e * e - s * s)
    return out

def count_rel(xs):
    S = set(xs); nd = dg = 0
    for x in xs:
        for y in xs:
            if x + y in S:
                if len({abs(x), abs(y), abs(x + y)}) == 3: nd += 1
                else: dg += 1
    return nd, dg

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def primes1(P):
    return [p for p in range(5, P, 4) if all(p % d for d in range(2, math.isqrt(p) + 1))]

def checksum(centres):
    c = 0
    for e in centres:
        for x in devs_brute(e): c = (c + x * x) % M
    return c

def main():
    out = ['L4 brute force (l4_brute.py). Written by an AI model; not read by a person. Experiment, not counted.']
    # 1 and 2
    tot_nd = tot_dg = 0; few = cmp_ok = 0; nonempty = 0
    for e in range(1, N + 1):
        xs = devs_brute(e)
        if xs: nonempty += 1
        nd, dg = count_rel(xs); tot_nd += nd; tot_dg += dg
        f = factor(e); ones = [(p, a) for p, a in sorted(f.items()) if p % 4 == 1]
        if 1 <= len(ones) <= 2:
            few += 1
            core, Dp = l4_exact.dev_set(ones)
            g = e // core
            if sorted(xs) == sorted(g * g * x for x in Dp.values()): cmp_ok += 1
    out.append('every centre root e <= %d: %d have a nonzero deviation; exact relations x1 + x2 = x3: nondegenerate %d, degenerate %d'
               % (N, nonempty, tot_nd, tot_dg))
    out.append('e <= %d with one or two primes = 1 (mod 4): %d; enumerated deviation set = g^2 D(p^a q^b) for %d of them'
               % (N, few, cmp_ok))
    ok = cmp_ok == few
    # 3
    src = os.path.join(HERE, 'l4_search.c')
    out.append('l4_search.c sha256 %s' % hashlib.sha256(open(src, 'rb').read()).hexdigest())
    with tempfile.TemporaryDirectory() as td:
        exe = os.path.join(td, 'l4_search')
        subprocess.run(['gcc', '-O2', '-o', exe, src, '-lm'], check=True)
        run = lambda *a: subprocess.run([exe] + [str(x) for x in a], check=True, capture_output=True, text=True).stdout
        summ = lambda t: dict((k, int(v)) for k, v in re.findall(r'(\w+)=(\d+)', [l for l in t.splitlines() if l.startswith('SUMMARY')][0]))
        for P, A in ((1000, 1), (150, 2), (60, 3), (20, 4)):
            s = summ(run('one', P, A))
            cents = [p ** a for p in primes1(P) for a in range(1, A + 1)]
            c = checksum(cents)
            good = s['checksum'] == c and s['centres'] == len(cents) and s['cand'] == s['deg'] == s['coll'] == 0
            ok &= good
            out.append('one %d %d: centres %d, checksum %d, candidates %d/%d/%d; enumerating s: centres %d, checksum %d: %s'
                       % (P, A, s['centres'], s['checksum'], s['cand'], s['deg'], s['coll'], len(cents), c, 'same' if good else 'DIFFERENT'))
        for Q, A, B in ((60, 1, 1), (30, 2, 2), (40, 1, 2)):
            s = summ(run('two', Q, A, B, 0, 1))
            pr = primes1(Q)
            cents = [p ** a * q ** b for j, q in enumerate(pr) for p in pr[:j] for a in range(1, A + 1) for b in range(1, B + 1)]
            c = checksum(cents)
            good = s['checksum'] == c and s['centres'] == len(cents) and s['cand'] == s['deg'] == s['coll'] == 0
            ok &= good
            out.append('two %d %d %d: centres %d, checksum %d, candidates %d/%d/%d; enumerating s: centres %d, checksum %d: %s'
                       % (Q, A, B, s['centres'], s['checksum'], s['cand'], s['deg'], s['coll'], len(cents), c, 'same' if good else 'DIFFERENT'))
        s = summ(run('plant', 200, 8))
        good = s['cand'] == 21 * 7 and s['deg'] == 0
        ok &= good
        out.append('plant 200 8 (positive control, one planted sum per centre with a >= 2): candidates %d of %d: %s'
                   % (s['cand'], 21 * 7, 'all found' if good else 'NOT ALL FOUND'))
        s = summ(run('twopplant', 100, 6, 6, 0, 1))
        good = s['cand'] == s['centres'] == 1980 and s['deg'] == 0
        ok &= good
        out.append('twopplant 100 6 6 (positive control of the pruned mode, one planted sum per centre): candidates %d of %d: %s'
                   % (s['cand'], s['centres'], 'all found' if good else 'NOT ALL FOUND'))
        t2, tp = run('two', 100, 6, 6, 0, 1), run('twop', 100, 6, 6, 0, 1)
        s2, sp = summ(t2), summ(tp)
        flags = [l for l in tp.splitlines() if l.startswith('CASE3')]
        exact = 0
        for l in flags:
            d = dict(re.findall(r'(\w)=(\d+)', l)); fac = [(int(d['p']), int(d['a'])), (int(d['q']), int(d['b']))]
            _, D = l4_exact.dev_set(fac); vals = set(D.values()); a, b = fac[0][1], fac[1][1]
            Bo = [i for i in D if i[0] in (0, 2 * a) and i[1] in (0, 2 * b)]
            exact += sum(D[i] + D[j] in vals for i in Bo for j in Bo if j != l4_exact.mirror(fac, i))
        good = s2['centres'] == sp['centres'] and s2['cand'] == sp['cand'] == 0 and s2['deg'] == sp['deg'] == 0 and exact == 0
        ok &= good
        out.append('two and twop 100 6 6: centres %d and %d, candidates %d and %d; twop CASE3 flags %d, exact relations among them %d: %s'
                   % (s2['centres'], sp['centres'], s2['cand'], sp['cand'], len(flags), exact, 'consistent' if good else 'INCONSISTENT'))
    out.append('all checks agree' if ok else 'A CHECK DISAGREES')
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    s = main(); f = os.path.join(HERE, 'l4_brute.txt')
    if '--write' in sys.argv: open(f, 'w').write(s)
    else:
        sys.stdout.write(s)
        if os.path.exists(f): print('# l4_brute.txt %s' % ('matches' if open(f).read() == s else 'DIFFERS'))
