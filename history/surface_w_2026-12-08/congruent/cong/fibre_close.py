# Written with Claude (an AI model). Tier D. push3_cong: fibre closures from Theorem T + Proposition L (law B).
# At a non-degenerate W-point on F_tau, f_tau = kappa(Z3 Z4) lies in K_B(tau) (push_lawAB, nolaw5 = proved lemmas only;
# basis bB in crit_2_150_nolaw5.json). Theorem T (fibre form): f = d is impossible at non-degenerate sigma if
# F_tau^{(d)}, F_tau^{(-d)} have rank 0 and (d != 1) torsion order 4 each / (d = 1) |F_tau^{(1)}(Q(i))_tors| = 8.
# A fibre is CLOSED (no non-degenerate W-point) if every d in K_B(tau) is killed. Resumable jsonl; args: rmax, part, nparts.
import json, os, sys, time, itertools, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
nf = pari.nfinit('t^2+1')
def core(n): return int(pari.core(abs(n)))
rmax, part, nparts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
crit = json.load(open('../../fibre_laws/crit_2_150_nolaw5.json'))
if rmax > 150: crit.update(json.load(open('../../fibre_laws/crit_151_300_nolaw5.json')))
fn = 'fibre_close_%d.jsonl' % part
done = set()
import glob
for g in glob.glob('fibre_close_*.jsonl'):
    done |= {tuple(json.loads(l)['tau']) for l in open(g)}
def killed(a, b, d):
    for G in (d, -d):
        E = pari.ellinit([0, G*(a*a - b*b), 0, -G*G*a*a*b*b, 0])
        if int(pari.ellrank(E)[1]) > 0: return False
        if d != 1 and int(pari.elltors(E)[0]) != 4: return False
    if d == 1:
        return int(pari.elltors(pari.ellinit([0, (a*a - b*b), 0, -a*a*b*b, 0], nf))[0]) == 8
    return True
keys = sorted((tuple(map(int, k.split(','))) for k in crit), key=lambda x: (x[0], x[1]))
keys = [k for k in keys if k[0] <= rmax and k[0] % nparts == part]
t0 = time.time()
with open(fn, 'a') as f:
    for (r, s) in keys:
        if (r, s) in done: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
        basis = [core(eval('*'.join(map(str, c)))) if c else 1 for c in crit['%d,%d' % (r, s)]['bB']]
        group = set()
        for bits in itertools.product((0, 1), repeat=len(basis)):
            v = 1
            for bb, c in zip(bits, basis):
                if bb: v = core(v*c)
            group.add(v)
        alive = None
        for d in sorted(group):
            if not killed(a, b, d): alive = d; break
        f.write(json.dumps({'tau': [r, s], 'kB': len(basis), 'closed': alive is None, 'first_alive_f': alive}) + '\n'); f.flush()
print('done', round(time.time() - t0, 1))
