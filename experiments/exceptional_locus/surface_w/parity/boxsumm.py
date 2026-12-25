# Summary of an exact-box log of b3box_qt.py. Written with Claude (an AI model). Tier D.
import ast, sys
for fn in sys.argv[1:]:
    t = open(fn).read()
    cases = [l for l in t.split('\n') if l.startswith('cases')]
    if not cases: print(fn, 'not finished'); continue
    ident = ast.literal_eval(cases[0].split('identically:', 1)[1].strip())
    line = [l for l in t.split('\n') if l.startswith('rational roots')][0]
    cand = ast.literal_eval(line.split(':', 1)[1].strip())
    bad = [c for c in cand if any(x not in ('0', '1', '-1') for x in c[4])]
    print(fn, cases[0].split('|')[0].strip(), '| identical:', sorted(set((m, n, k, X) for m, n, k, sg, X in ident)), '| cases with rational roots:', len(cand), '| roots outside {0,+-1}:', bad)
