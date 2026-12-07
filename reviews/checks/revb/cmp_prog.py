# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Compare my pairing values (from my TSVs) with the repository's DFull and r27's cassels_own.
# Usage: python3 -I -B cmp_prog.py <repo> <r27_item2_dir> <mode fam|other> <in.tsv> <out.tsv> <part> <nparts>
import sys, random, ast, time
repo, item2, mode, fin, fout, part, nparts = sys.argv[1:8]
part = int(part); nparts = int(nparts)
sys.path.insert(0, repo + '/scripts/census/g1_full')
sys.path.insert(0, item2)
import rank_second as RS
import cassels_own as CO
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import sqf, Eprime
rows = [l.rstrip('\n').split('\t') for l in open(fin) if not l.startswith('#')][1:]
out = open(fout, 'w')
seen = set()
k = -1
for r in rows:
    if mode == 'fam':
        if 'NOT_ELS' in r[6]: continue
        m, n = int(r[2]), int(r[3]); N = int(r[4])
        d = sqf(N)
        tasks = [((d, 1), int(r[6]))]
    else:
        g, m, n = r[0], int(r[1]), int(r[2])
        if (m, n) in seen or r[4] != 'True': continue
        seen.add((m, n))
        # recompute my basis deterministically is not possible from the TSV; re-run my Selmer with a fixed seed
        from cas import selmer2, pairing
        th = Eprime(m, n)
        sel, S = selmer2(th, random.Random(5))
        b = m*m + n*n; c = (1, sqf(2*b), sqf(2*b))
        rng = random.Random(6)
        tasks = []
        for sb in sel:
            v, info = pairing(th, c, sb, rng)
            tasks.append(((sb[0], sb[1]), v))
    k += 1
    if k % nparts != part: continue
    es = list(Eprime(m, n)); b = m*m + n*n
    cls = (1, sqf(2*b))
    t0 = time.time()
    for s, mine in tasks:
        try:
            D = RS.DFull(es, cls); r1 = D.pairing(s, seed=1)[0]
        except AssertionError as e:
            r1 = 'FAIL:' + str(e)[:60]
        except Exception as e:
            r1 = 'ERR:' + type(e).__name__
        try:
            r2 = CO.pairing(m, n, s, seed=1)
        except Exception as e:
            r2 = 'ERR:' + type(e).__name__
        tag = 'AGREE' if (r1 == r2 == mine) else 'DIFF'
        out.write(f'{m}\t{n}\t{s}\t{mine}\t{r1}\t{r2}\t{tag}\t{round(time.time()-t0,1)}\n'); out.flush()
