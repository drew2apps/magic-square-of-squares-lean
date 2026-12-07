import sys; sys.path.insert(0, '/home/claude/conductor/revlr78/py')
from emu import *
f, fld, spn = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(f).read(); ctx = parse_ctx(s); F = parse_field(s, fld); sp = parse_sp(s, spn)
ks = classesOf(F['S']); assert len(ks) == len(sp), (len(ks), len(sp))
alt = sys.argv[4:]  # indices to probe with alternative primes
ok = 0
for i, (k, T) in enumerate(zip(ks, sp)):
    C = qfCond(F['D'], F['A'], F['B'], F['C'], F['eta'], k)
    if T[0] == 'none': continue
    r = run(ctx, [C], T); ok += r
    if not r: print('EMULATOR DISAGREES at', i, k, T)
print('checked', sum(T[0] != 'none' for T in sp), 'tests; emulator passes', ok)
for a in alt:
    i = int(a); k = ks[i]; C = qfCond(F['D'], F['A'], F['B'], F['C'], F['eta'], k)
    print('index', i, 'class', k, 'given', sp[i])
    for p in ctx['primes']:
        for T in ([('tree', p, 4)] if p != 2 else [('tabP', 2, j) for j in range(3, 7)]):
            print('   ', T, run(ctx, [C], T))
