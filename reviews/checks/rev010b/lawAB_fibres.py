# Written with Claude (an AI model). rev010_B: laws A and B on random W-fibres r <= 1000 with the own full
# five-form descent (mydesc.py, k = 1, pi = 1): every Selmer tuple must have d1 d2 = |ab| and d3 d4 = 1 mod Q*^2.
import sys, random, math, json, time
sys.path.insert(0, '.')
import mydesc
def core(n):
    f = mydesc.pari.factor(n); c = 1
    for p, e in zip(f[0], f[1]):
        if int(e) % 2: c *= int(p)
    return c
rng = random.Random(99)
n = 0
out = open('lawAB_fibres_out.jsonl', 'w')
while n < int(sys.argv[1]):
    r = rng.randint(300, 1000); s = rng.randint(1, r - 1)
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    n += 1
    s1, s2 = r*r - s*s, 2*r*s
    t0 = time.time()
    R = mydesc.selmer(s1, s2, 1, 0, good_bound=340, bad_bound=3000)
    ab = abs((s1 + s2)*(s1 - s2))
    lawA = all(core(t[0]*t[1]) == core(ab) for t in R['sel'])
    lawB = all(core(t[2]*t[3]) == 1 for t in R['sel'])
    rec = {'tau': [r, s], 'nsel': len(R['sel']), 'sel': R['sel'], 'lawA': lawA, 'lawB': lawB, 'undet': R['undet'],
           'secs': round(time.time() - t0, 1)}
    out.write(json.dumps(rec) + '\n'); out.flush(); print(json.dumps(rec), flush=True)
