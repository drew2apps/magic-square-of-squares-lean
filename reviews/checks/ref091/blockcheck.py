# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: are the blockquoted replacement texts of a review present (up to whitespace and markdown quote marks) in a tree?
import sys, os, re
rev, root = sys.argv[1], sys.argv[2]
lines = open(rev, encoding='utf-8').read().split('\n')
blocks, cur, start = [], [], None
for i, l in enumerate(lines, 1):
    if l.startswith('> ') and not l.startswith('> Integrator'):
        if not cur: start = i
        cur.append(l[2:])
    else:
        if cur: blocks.append((start, ' '.join(cur))); cur = []
if cur: blocks.append((start, ' '.join(cur)))
norm = lambda s: re.sub(r'\s+', ' ', s.replace('> ', ' ')).strip()
texts = {}
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('.md'):
            p = os.path.join(dp, f); texts[p] = norm(open(p, encoding='utf-8').read())
for start, b in blocks:
    nb = norm(b)
    # split into sentences / bullet items, report each separately
    parts = [x.strip() for x in re.split(r'(?<=[.;:])\s+(?=[A-Z*(-])', nb) if len(x.strip()) > 25]
    for x in parts:
        hits = [p for p, t in texts.items() if x in t]
        print(f'{start}\t{"OK" if hits else "MISSING"}\t{os.path.relpath(hits[0], root) if hits else ""}\t{x[:110]}')
