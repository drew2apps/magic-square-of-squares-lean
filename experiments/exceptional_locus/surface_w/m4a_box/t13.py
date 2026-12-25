# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
import sys, re, ast; sys.path.insert(0, '.')
from b3lib import *
res = {}
for l in open('eset.log'):
    m = re.match(r'(\d+) (\d+) T (\d+) deg (\d+) K-roots (\d+) with N\(X\)=1: (\[.*\]) ', l)
    if not m: continue
    R, S = int(m.group(1)), int(m.group(2))
    for k, X in ast.literal_eval(m.group(6)): res.setdefault((R, S), []).append((k, X))
for (R, S), lst in res.items():
    setup(R, S)
    out = []
    for k, Xs in lst:
        X = gp(f'Mod({Xs}, w^2+1)')
        dA = issq(gp(f'prod(j=1,4, Lv({PIECES["A"]}[j], {X})/Lv({PIECES["A"]}[j], 1))'))
        dB = issq(gp(f'prod(j=1,4, Lv({PIECES["B"]}[j], {X})/Lv({PIECES["B"]}[j], 1))'))
        out.append((Xs[:18], 'C_A(K)' if dA else '-', 'B' if dB else '-'))
    print(R, S, out)
