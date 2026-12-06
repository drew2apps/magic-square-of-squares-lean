# Separate AI review (Claude) r2: PARI 2.19.1 rerun on the repo's committed ratio sets:
# val2_pari.out (500), xchk/all560.txt (560 = those 500 + 60 more), and compare with val2's committed R, s and the rule.
import sys; sys.path.insert(0, '/home/claude/scratch_r2/mine')
import r2_pari as R
pari = R.pari
base = sys.argv[1]
def rd(f):
    out = []
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        t = l.split(); out.append(tuple(int(x) for x in t[:5]) if f.endswith('val2_pari.out') else (int(t[0]), int(t[1])))
    return out
val2 = rd(base + '/val2_pari.out'); a560 = rd(base + '/xchk/all560.txt')
vset = {(r[0], r[1]) for r in val2}
extra = [r for r in a560 if r not in vset]
bad_rule = bad_comm = 0
for (m, n, r0, R0, s0) in val2:
    r = pari.ellrank(pari(f'E08({m},{n})')); pd = 2 + int(r[1]) + int(r[2])
    if pd != R.sel_rule(m, n): bad_rule += 1; print('RULE', m, n)
    if pd != 2 + R0 + s0: bad_comm += 1; print('COMMITTED', m, n, list(map(int, r[:3])), (r0, R0, s0))
print(f'val2_pari.out: {len(val2)} ratios; PARI 2.19.1 2+R+s vs rule mismatches {bad_rule}; vs committed 2+R+s mismatches {bad_comm}')
bad = 0
for (m, n) in extra:
    r = pari.ellrank(pari(f'E08({m},{n})')); pd = 2 + int(r[1]) + int(r[2])
    if pd != R.sel_rule(m, n): bad += 1; print('RULE-extra', m, n)
print(f'all560.txt minus val2: {len(extra)} ratios (no committed PARI output); PARI 2.19.1 vs rule mismatches {bad}')
