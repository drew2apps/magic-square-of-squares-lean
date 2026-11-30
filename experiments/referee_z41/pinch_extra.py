"""Written by an AI model (z41), not read by a person.
The two supports with k + l = 8 that round 12 leaves open only because a cofactor bound exceeds its cap of 40
(pinch.cof_bound returns None and pinch.analyse falls through to 'open' without a log line): the 2a interior
supports (3,-5),(3,5),(2,-4) and (5,-3),(5,3),(4,-2).  z41's elimination (file's own signs; adaptive variable).
Usage: python3 -I pinch_extra.py RESIDUAL_FILE"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
E.Z.ELIM['mode'] = 'adaptive'
SUPP = [(3, 5, ((3, -5), (3, 5), (2, -4))), (5, 3, ((5, -3), (5, 3), (4, -2)))]
rows = {(k, l, tuple(v)): pats for k, l, v, fam, pats in E.parse(sys.argv[1])}
for k, l, vecs in SUPP:
    out = []
    for eps, st in rows[(k, l, vecs)]:
        if not st.startswith('OPEN'): out.append(f"{eps}:r10 {st}"); continue
        t0 = time.time()
        r, used = E.analyse(k, l, list(vecs), eps, True, cap=1000)
        out.append(f"{eps}:{r}:{'+'.join(sorted(used))}")
        print(f"  {k} {l} {vecs} {eps}: {r} {sorted(used)} {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    print(f"{k} {l} | {vecs} | " + '; '.join(out), flush=True)
for x in sorted(E.PLOG): print(x)
print("near-ties:", len(E.NEAR))
