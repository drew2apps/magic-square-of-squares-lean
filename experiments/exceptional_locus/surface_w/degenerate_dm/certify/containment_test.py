# Written with Claude (an AI model). Tier D. Self-test of the centred-form enclosures (eval_cf) in every chart type:
# for random boxes (chart T, chart S, branch charts p = b + sig^2, boxes on circles around t0 = +-1, +-i) and random
# points inside, the point value (eval_box at the corresponding p, its own sheet) must lie in +-(box enclosure).
# Release 0.9.2 (R092): self-test of the centred-form enclosures in every chart: point values at random points lie in
# the enclosure. Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, random
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from driver import Certifier, default_targets
from cert import Fail, acb, arb
tot = 0; bad = 0; fails = 0
for (r, s) in [(2, 1), (12, 5), (5, 4), (39, 38)]:
    C = Certifier(r, s, default_targets(r, s, 1.0)); F = C.F
    rnd = random.Random(r*100 + s)
    def check(chart, pc, h, pt_of):
        global tot, bad, fails
        try:
            v = F.eval_cf(chart, pc, h)
        except Fail:
            fails += 1; return
        for k in range(3):
            q = complex(pc.real + h*rnd.uniform(-1, 1), pc.imag + h*rnd.uniform(-1, 1))
            base, p = pt_of(q)
            try:
                w = F.eval_box((base, None), p, 0.0)
            except Fail:
                continue
            for c in v:
                tot += 1
                if not (v[c].overlaps(w[c]) or v[c].overlaps(-w[c])):
                    bad += 1; print('MISS', r, s, chart, pc, h, q, c, v[c], w[c], flush=True)
    for base in ('T', 'S'):
        for k in range(40):
            pc = complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1)); h = rnd.choice([1/64, 1/128, 1/256])
            check((base, None), pc, h, lambda q, base=base: (base, q))
        a = C.aT if base == 'T' else C.aS
        for b, bf in zip(C.bs, C.bsf):
            rs = math.sqrt(C.rhoB)
            for k in range(8):
                pc = complex(rnd.uniform(-rs, rs), rnd.uniform(-rs, rs)); h = rs/rnd.choice([8, 16, 32])
                check((base, (a, b)), pc, h, lambda q, bf=bf, base=base: (base, bf + q*q))
    for t0 in C.t0s:
        for k in range(10):
            th = rnd.uniform(0, 2*math.pi); rho = C.rhoD*rnd.choice([1, 1e-3, 1e-6])
            pc = t0 + rho*complex(math.cos(th), math.sin(th)); h = rho*0.05
            check(('T', None), pc, h, lambda q: ('T', q))
    print(f'{r}+{s}i done: checks {tot}, misses {bad}, failed boxes {fails}', flush=True)
print('TOTAL checks', tot, 'misses', bad)
