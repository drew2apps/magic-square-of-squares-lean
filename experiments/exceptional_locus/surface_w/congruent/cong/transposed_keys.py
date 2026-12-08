# Written with Claude (an AI model). Tier D. push3_cong: transposed filter (Theorem T) on the Theorem-1(d) survivors at
# r, p <= 1000 (surv_enum1000.json). Keys (x, g): x a fibre, g a class. A key is DEAD (the class g occurs at no
# tau with the other fibre x fixed) if rank F_x^{(g)}(Q) = rank F_x^{(-g)}(Q) = 0 (ellrank upper bounds) and
#   g != 1: both torsion groups over Q have order 4 (then E'(Q(i))_tors = E'[2], Lemma T2);
#   g == 1: E'(Q(i))_tors has order 8 (then the only torsion besides E'[2] are the trivial points x = +-2R).
# Resumable: transposed_cache.jsonl (shared with transposed_filter.py) + tors1_cache.jsonl.
import json, os, sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
nf = pari.nfinit('t^2+1')
def ab_of(r, s):
    s1, s2 = r*r - s*s, 2*r*s; return s1 + s2, s1 - s2
cfn = 'transposed_cache.jsonl'; tfn = 'tors1_cache.jsonl'
cache = {}; t1c = {}
if os.path.exists(cfn):
    for line in open(cfn):
        d = json.loads(line); cache[tuple(d['key'])] = d
if os.path.exists(tfn):
    for line in open(tfn):
        d = json.loads(line); t1c[tuple(d['x'])] = d['tors']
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
def tors1(x):
    if tuple(x) in t1c: return t1c[tuple(x)]
    a, b = ab_of(*x)
    E = pari.ellinit([0, (a*a - b*b), 0, -a*a*b*b, 0], nf)
    t = int(pari.elltors(E)[0]); t1c[tuple(x)] = t
    with open(tfn, 'a') as f: f.write(json.dumps({'x': list(x), 'tors': t}) + '\n')
    return t
def dead(x, g):
    d = Fdata(x, g)
    if d['p'][1] or d['m'][1]: return False
    if g != 1: return d['p'][3] == 4 and d['m'][3] == 4
    return tors1(x) == 8
if __name__ == '__main__':
    S = json.load(open(sys.argv[1]))
    import collections
    cnt = collections.Counter()
    for x in S:
        cnt[(x['sigma'][0], x['sigma'][1], x['g'])] += 1; cnt[(x['tau'][0], x['tau'][1], x['g2'])] += 1
    keys = sorted(cnt, key=lambda k: -cnt[k])
    print('pairs', len(S), 'keys', len(keys), 'cached', sum(1 for k in keys if k in cache), flush=True)
    t0 = time.time(); D = {}
    for i, k in enumerate(keys):
        D[k] = dead((k[0], k[1]), k[2])
        if i % 100 == 0:
            print(i, round(time.time() - t0, 1), 'dead so far', sum(D.values()), flush=True)
            json.dump([[list(kk), v] for kk, v in D.items()], open('transposed_keys_dead.json', 'w'))
    json.dump([[list(k), v] for k, v in D.items()], open('transposed_keys_dead.json', 'w'))
    kill = 0
    for x in S:
        x['killT'] = D[(x['sigma'][0], x['sigma'][1], x['g'])] or D[(x['tau'][0], x['tau'][1], x['g2'])]
        kill += x['killT']
    print('pairs', len(S), 'killed by Theorem T', kill)
