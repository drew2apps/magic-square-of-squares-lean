"""Written by an AI model, not read by a person.

G2_index.py: the KILL TEST of goal 2 -- the index of the degenerate section in E_a(Q) modulo torsion, certified,
at every exceptional ratio with r <= RMAX (default 120), both types.  Run from the repository root:

    python3 -I experiments/research-pairing/round17_m2u_families/G2_index.py            recompute all, compare with G2_index.jsonl
    python3 -I experiments/research-pairing/round17_m2u_families/G2_index.py --write    (re)compute with a checkpoint (appends)
    python3 -I experiments/research-pairing/round17_m2u_families/G2_index.py --summary  only read G2_index.jsonl and summarise
    optional: --rmax=N --rmin=N --step=N --out=NAME.jsonl --norank   (other ranges; every step-th pair; --norank skips ellrank)
    the stored sample: --rmin=121 --rmax=500 --step=40 --out=G2_index_sample500.jsonl  (1,196 pairs, 2,392 curves)

Per ratio (the section is G on the square type, R = Gd/2 on the twice-square type; see G2_lib.py):
 1. PARI's ellrank bounds (lo, hi) on the minimal model ("rank bound 1" means hi = 1; PARI's bound, not the
    repository's exact descent).
 2. hhat(section) (PARI's ellheight called from Python: 64-bit precision, about 19 digits, then a double).
 3. a PROVED lower bound lam for hhat on points of infinite order (G2_lib.lower_bound: e = lcm(2, component-group
    exponents); Q = eP lies in E0 at every prime and in the identity component of E(R), so
    hhat(Q) >= log e3 - Binf).  When log e3 <= Binf the closed form gives nothing: then a search (all x = a/d^2 with
    e3 <= x, |a|, d^2 <= exp(hb), hb = Binf + 2) and lam = min((hb - Binf)/e^2, min hhat(found)/e^2).
 4. N = floor(sqrt(hhat(section)/lam * (1 + 1e-9))): if section = j P + T with P rational, T torsion, then j <= N.
 5. saturation at every prime l <= N: l = 2 by the exact 2-descent classes (G2_lib.two_saturated), l odd by an
    auxiliary prime q (G2_lib.saturate_odd).  If a prime is not shown saturated, PARI's ellisdivisible is asked.
    If every l <= N is saturated, the section is indivisible modulo torsion: section = j P + T forces j = +-1
    (so the index is 1 when the rank is 1; where the rank bound is >= 2 "index" has no meaning).  Certified given
    the quoted theorems; floating point only in steps 2-4, with the margin N + 1 - sqrt(hhat/lam) reported.
    The field of the table is still called index_one_certified.
 6. redundancy (not needed for the certificate): saturation at every prime <= 47 as well.
Torsion: E_a(Q)_tors = E_a[2] is checked by gcd of #E(F_q) over 40 good primes = 4.
Needs cypari2.  Deterministic.  About 25 minutes for r <= 120 (5,860 curves) on one core.
"""
import sys
import json
import time
from math import gcd, log, sqrt, exp
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2_lib as L  # noqa: E402
pari = L.pari

ARGS = dict(a.lstrip('-').split('=') if '=' in a else (a.lstrip('-'), True) for a in sys.argv[1:])
RMAX = int(ARGS.get('rmax', 120))
RMIN = int(ARGS.get('rmin', 2))
STEP = int(ARGS.get('step', 1))
OUT = HERE / ARGS.get('out', 'G2_index.jsonl')
WRITE = 'write' in ARGS
SUMMARY = 'summary' in ARGS
NORANK = 'norank' in ARGS
EXTRA = L.primes_upto(47)

_search = pari('(E,e3,X)->my(L=List(),d,a,y,lo);for(d=1,sqrtint(X),lo=ceil(e3*d^2);for(a=lo,X,if(gcd(a,d)==1,y=ellordinate(E,a/d^2);if(#y,listput(L,[a/d^2,y[1]])))));Vec(L)')


def torsion_is_E2(Em):
    g, used, q = 0, 0, 16
    D = int(Em.disc())
    while used < 40:
        q = int(pari.nextprime(q + 1))
        if D % q == 0:
            continue
        g = gcd(g, q + 1 - int(pari.ellap(Em, q)))
        used += 1
    return g == 4


def analyse(r, s, typ):
    E, P, info = L.curve(r, s, typ)
    Em, Pm, v = L.minimal(E, P)
    rec = dict(r=r, s=s, typ=typ, m=info['m'], n=info['n'])
    if not NORANK:
        rk = pari.ellrank(Em)
        rec['rank_lo'], rec['rank_hi'] = int(rk[0]), int(rk[1])
    rec['tors_E2'] = torsion_is_E2(Em)
    h = float(pari.ellheight(Em, Pm))
    lb = L.lower_bound(Em)
    lam, method = lb['lam'], 'closed'
    if lam is None:
        method = 'search'
        hb = lb['Binf'] + 2.0
        X = int(exp(hb)) + 1
        pts = _search(Em, pari(max(lb['e3'], -X)), X)
        hs = [float(pari.ellheight(Em, Q)) for Q in pts]
        hs = [x for x in hs if x > 1e-9]
        lam = min([(hb - lb['Binf'])] + hs) / lb['e'] ** 2
        rec['search_X'] = X
        rec['search_found'] = len(hs)
    q = h / lam * (1 + 1e-9)
    N = int(sqrt(q))
    need = [p for p in L.primes_upto(N)]
    two = L.two_saturated(E, P, info)
    done, miss = L.saturate_odd(Em, Pm, sorted(set(need) | set(EXTRA)))
    div = []
    if not two:
        div.append(2)
    tors = [None] + [pari.ellchangepoint([ei, 0], v) for ei in info['e']]
    for l in miss:
        for T in tors:
            Q = Pm if T is None else pari.elladd(Em, Pm, T)
            if pari.ellisdivisible(Em, Q, l):
                div.append(l)
                break
        else:
            div.append(-l)          # not shown saturated and not shown divisible
    cert = all(p == 2 and two or p in done for p in need)
    rec.update(M=max(r, s), h=round(h, 6), e=lb['e'], log_e3=round(log(lb['e3']), 4) if lb['e3'] > 0 else None,
               Binf=round(lb['Binf'], 4), lam=round(lam, 6), method=method, N=N, margin=round(N + 1 - sqrt(q), 4),
               primes_needed=need, aux_max=max([done[p] for p in need if p in done] or [0]),
               two_saturated=two, divisible=div, index_one_certified=cert,
               kod=sorted(set((k, c) for (_, k, c, _) in lb['loc'])),
               big_e=[(p, k, c) for (p, k, c, ex) in lb['loc'] if ex > 4])
    return rec


def key(rec):
    return (rec['r'], rec['s'], rec['typ'])


def summarise(recs, say):
    ok = True
    say('curves: %d (pairs %d), r <= %d' % (len(recs), len({(x['r'], x['s']) for x in recs}), max(x['r'] for x in recs)))
    say('torsion E[2] (gcd of point counts = 4): %d of %d' % (sum(x['tors_E2'] for x in recs), len(recs)))
    for label, sel in (('ALL curves', recs), ('rank bound 1 (PARI hi = 1)', [x for x in recs if x.get('rank_hi') == 1])):
        if not sel:
            continue
        say('## ' + label)
        for typ in ('sq', 'tw'):
            st = [x for x in sel if x['typ'] == typ]
            if not st:
                continue
            cert = sum(x['index_one_certified'] for x in st)
            divs = [x for x in st if any(d > 0 for d in x['divisible'])]
            und = [x for x in st if any(d < 0 for d in x['divisible'])]
            say('%s: %d curves; section indivisible modulo torsion (index 1 if rank 1) certified at %d; section divisible (some prime) at %d %s; undecided primes at %d' % (
                typ, len(st), cert, len(divs), [(x['r'], x['s'], x['divisible']) for x in divs][:10], len(und)))
            say('    2-saturated at %d; bound N: min %d, max %d; histogram of N: %s' % (
                sum(x['two_saturated'] for x in st), min(x['N'] for x in st), max(x['N'] for x in st),
                sorted({n: sum(1 for x in st if x['N'] == n) for n in {x['N'] for x in st}}.items())))
            say('    largest prime that had to be tested: histogram %s' % sorted(
                {p: sum(1 for x in st if (max(x['primes_needed']) if x['primes_needed'] else 1) == p) for p in
                 {(max(x['primes_needed']) if x['primes_needed'] else 1) for x in st}}.items()))
            say('    exponent e: histogram %s; method: closed %d, search %d; smallest margin %.4f; largest auxiliary prime %d' % (
                sorted({e: sum(1 for x in st if x['e'] == e) for e in {x['e'] for x in st}}.items()),
                sum(x['method'] == 'closed' for x in st), sum(x['method'] == 'search' for x in st),
                min(x['margin'] for x in st), max(x['aux_max'] for x in st)))
            # growth with M: largest N and largest needed prime by ranges of M
            rows = []
            for lo_, hi_ in ((2, 10), (11, 30), (31, 60), (61, 90), (91, 120), (121, 250), (251, 500)):
                sub = [x for x in st if lo_ <= x['M'] <= hi_]
                if sub:
                    rows.append('M %d-%d: n=%d, max N=%d, max sqrt(hhat/lam)/e=%.3f, mean N=%.2f' % (
                        lo_, hi_, len(sub), max(x['N'] for x in sub), max(sqrt(x['h'] / x['lam']) / x['e'] for x in sub),
                        sum(x['N'] for x in sub) / len(sub)))
            say('    growth: ' + '; '.join(rows))
            ok = ok and cert == len(st) and not divs and not und
    r1 = [x for x in recs if x.get('rank_hi') == 1]
    if r1:
        say('pairs with rank bound 1 at one of the two ratios: %d; of these with the section certified a generator modulo torsion (given rank 1) at such a ratio: %d' % (
            len({(x['r'], x['s']) for x in r1}), len({(x['r'], x['s']) for x in r1 if x['index_one_certified']})))
    return ok


if __name__ == '__main__':
    def say(sx):
        print(sx, flush=True)
    say('Written by an AI model, not read by a person.')
    stored = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                stored[key(rec)] = rec
    if SUMMARY:
        ok = summarise(list(stored.values()), say)
        say('# matches' if ok else '# DIFFERS')
        sys.exit(0)
    todo = [(r, s, typ) for (r, s) in L.pairs(RMAX, RMIN)[::STEP] for typ in ('sq', 'tw')]
    recs, diff = [], 0
    fh = open(OUT, 'a') if WRITE else None
    t0 = time.time()
    for i, (r, s, typ) in enumerate(todo):
        if WRITE and (r, s, typ) in stored:
            recs.append(stored[(r, s, typ)])
            continue
        rec = analyse(r, s, typ)
        rec = json.loads(json.dumps(rec))
        recs.append(rec)
        if WRITE:
            fh.write(json.dumps(rec, sort_keys=True) + '\n')
            fh.flush()
        else:
            old = dict(stored.get((r, s, typ), {}))
            new = dict(rec)
            old.pop('rank_lo', None); new.pop('rank_lo', None)     # the points PARI finds are not compared
            diff += old != new
    if fh:
        fh.close()
    ok = summarise(recs, say)
    if not WRITE and stored:
        say('compared with %s: %d records differ' % (OUT.name, diff))
        ok = ok and diff == 0
    say('# matches' if ok else '# DIFFERS')
