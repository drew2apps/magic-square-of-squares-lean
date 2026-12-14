# Written with Claude (an AI model). Tier D. Reclassify the sample: a rank-0 E_34 kills when every point of C_34(Q(i))
# is degenerate (x in {0, inf} or x^4 = 1, i.e. t1 t2 = 0) or has N(x) != 1 (x = sigma/conj(sigma) has norm 1).
import json, sys
sys.path.insert(0, '.')
import cypari2; pari = cypari2.Pari()
def cls(xs):
    out = []
    for x in xs:
        if x in ('0', 'inf'): out.append('deg'); continue
        z = pari(f'Mod({x}, y^2+1)')
        if z**4 == 1: out.append('deg'); continue
        out.append('nonreal' if pari.norm(z) != 1 else 'CANDIDATE')
    return out
L = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else 'step5_sample.jsonl')]
k34 = k1234 = kany = cand = 0
for d in L:
    a = False
    for x in d['E34']:
        if x[1] == 0:
            c = cls(x[2] or [])
            if 'CANDIDATE' in c: cand += 1
            else: a = True
    b = any(x[1] == 0 and x[2] == 4 for x in d['E1234'])
    k34 += a; k1234 += b; kany += (a or b)
print('sample survivors of Thm 1(d):', len(L), '| g=g\'=1:', sum(1 for d in L if d['g'] == 1 and d['g2'] == 1))
print('killed by E_34 (rank 0, all points degenerate/non-real):', k34, '| by E\'_1234:', k1234, '| by either:', kany, '| rank-0 sides with a candidate point:', cand)
