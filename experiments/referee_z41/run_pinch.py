"""Written by an AI model (z41), not read by a person.

Runs the z41 engine WITH the pinch step on the supports given on the command line as indices into the list of the
11 supports that round 12 closes by 7C-P (all their open sign patterns, with the file's own lines and signs).
Usage: python3 -I run_pinch.py RESIDUAL_FILE i1 i2 ...   (no indices: all 11)
"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
SUPP = [(2, 4, ((2, -4), (2, 4), (1, -3))), (2, 5, ((2, -5), (2, 5), (1, -4))), (3, 3, ((3, 3), (3, -2), (2, -3))),
        (3, 4, ((3, -4), (3, 4), (2, -3))), (3, 5, ((3, 5), (3, -3), (2, -5))), (4, 2, ((4, -2), (4, 2), (3, -1))),
        (4, 3, ((4, -3), (4, 3), (3, -2))), (4, 4, ((4, -4), (4, 4), (2, -3))), (4, 4, ((4, -4), (4, 4), (3, -2))),
        (5, 2, ((5, -2), (5, 2), (4, -1))), (5, 3, ((5, 3), (5, -2), (3, -3)))]
rows = {(k, l, tuple(v)): pats for k, l, v, fam, pats in E.parse(sys.argv[1])}
args = [x for x in sys.argv[2:] if x != '--adaptive']
if '--adaptive' in sys.argv: E.Z.ELIM['mode'] = 'adaptive'
idx = [int(x) for x in args] or list(range(len(SUPP)))
for i in idx:
    k, l, vecs = SUPP[i]
    pats = rows[(k, l, vecs)]
    out = []
    for eps, st in pats:
        if not st.startswith('OPEN'): out.append(f"{eps}:r10"); continue
        t0 = time.time()
        r, used = E.analyse(k, l, list(vecs), eps, True, cap=400)
        out.append(f"{eps}:{r}:{'+'.join(sorted(used))}")
        print(f"  [{i}] {k} {l} {vecs} {eps}: {r} {sorted(used)} {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    print(f"[{i}] {k} {l} | {vecs} | " + '; '.join(out), flush=True)
for x in sorted(E.PLOG): print(x)
print("near-ties:", len(E.NEAR))
