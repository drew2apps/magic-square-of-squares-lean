"""L2: exc_search.c against the independent brute force exc_brute.py. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

Compiles exc_search.c (gcc -O2) in a temporary directory, runs it on the box X = Y = 6000 three ways (filtered;
--exact, no filter; filtered in 4 parts, summed) and on the annulus --lo=3000,2000 plus the box 3000 x 2000, and
compares the hits and the counts of pairs by which of the four forms are squares with exc_brute.py on the same box.
Positive controls: every degenerate pair (the trivial (1, 0) and (1, 1)) is a hit and passes the filter (exc_search.c
exits with an error otherwise), so each run checks its filter on ratios + t - 1 planted solutions.
usage: exc_compare.py [--write]   (without --write: prints and compares with exc_compare.txt, '# matches' / '# DIFFERS')"""
import sys, os, re, subprocess, tempfile, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exc_brute

def pat_counts(text):
    """{pattern: count} for patterns with 1 to 3 squares, the count of 0 and of 4 (nondegenerate), the hit lines."""
    line = [l for l in text.splitlines() if l.startswith('nondegenerate pairs by')][0]
    d = {p: int(c) for p, c in re.findall(r' ([01]{4}):(\d+)', line)}
    tot = {int(k): int(v) for k, v in re.findall(r'\| (\d): (\d+)', line)}
    hits = sorted(l for l in text.splitlines() if l.startswith('HIT'))
    h = re.search(r'hits=(\d+) degenerate=(\d+)', text)
    return d, tot, hits, (int(h.group(1)), int(h.group(2)))

def brute_counts(X, Y):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): exc_brute.main(X, Y)
    t = buf.getvalue()
    d = {}; tot = {}
    for l in t.splitlines():
        m = re.match(r'pairs with (\d) of .*: (\d+)(.*)', l)
        if m:
            tot[int(m.group(1))] = int(m.group(2))
            for p, c in re.findall(r'([01]{4}):(\d+)', m.group(3)): d[p] = int(c)
    h = re.search(r'hits=(\d+) degenerate=(\d+)', t)
    hits = sorted(l for l in t.splitlines() if l.startswith('HIT'))
    return d, tot, hits, (int(h.group(1)), int(h.group(2)))

def main():
    src = os.path.join(HERE, 'exc_search.c')
    out = ['L2 comparison: exc_search.c against exc_brute.py. Written by an AI model; not read by a person. Experiment, not counted.',
           'exc_search.c sha256 %s' % hashlib.sha256(open(src, 'rb').read()).hexdigest()]
    with tempfile.TemporaryDirectory() as td:
        exe = os.path.join(td, 'exc_search')
        subprocess.run(['gcc', '-O2', '-o', exe, src, '-lm'], check=True)
        run = lambda *a: subprocess.run([exe] + [str(x) for x in a], check=True, capture_output=True, text=True).stdout
        X = Y = 6000
        b = brute_counts(X, Y)
        bd, bt, bh, bhit = b
        bt0 = bt[0]; bt[4] = bt[4] - bhit[1]                     # the brute force counts the degenerate pairs as 1111
        def same(name, c):
            d, tot, hits, hh = c
            ok = hits == bh and hh == bhit and all(d.get(p, 0) == bd.get(p, 0) for p in set(d) | set(bd) if p not in ('0000', '1111')) \
                and all(tot.get(k, 0) == bt.get(k, 0) for k in (1, 2, 3, 4)) and tot[0] == bt0
            out.append('%s: hits=%d (degenerate %d), nondegenerate pairs with 0/1/2/3/4 squares %s: %s' % (
                name, hh[0], hh[1], '/'.join(str(tot.get(k, 0)) for k in range(5)), 'same as the brute force' if ok else 'DIFFERENT'))
            return ok
        out.append('brute force (exc_brute.py), box 6000 x 6000: hits=%d (degenerate %d), nondegenerate pairs with 0/1/2/3/4 squares %s; patterns %s' % (
            bhit[0], bhit[1], '/'.join(str(bt.get(k, 0)) for k in range(5)), ' '.join('%s:%d' % kv for kv in sorted(bd.items()) if kv[0] not in ('0000', '1111'))))
        ok = same('exc_search 6000 6000 (filtered)', pat_counts(run(X, Y, 0, 1)))
        ok &= same('exc_search 6000 6000 --exact (no filter)', pat_counts(run(X, Y, 0, 1, '--exact')))
        parts = [pat_counts(run(X, Y, k, 4)) for k in range(4)]
        summed = ({p: sum(c[0].get(p, 0) for c in parts) for p in parts[0][0]}, {k: sum(c[1].get(k, 0) for c in parts) for k in range(5)},
                  sorted(sum((c[2] for c in parts), [])), (sum(c[3][0] for c in parts), sum(c[3][1] for c in parts)))
        ok &= same('exc_search 6000 6000 in 4 parts, summed', summed)
        a1, a2 = pat_counts(run(X, Y, 0, 1, '--lo=3000,2000')), pat_counts(run(3000, 2000, 0, 1))
        summed = ({p: a1[0].get(p, 0) + a2[0].get(p, 0) for p in a1[0]}, {k: a1[1].get(k, 0) + a2[1].get(k, 0) for k in range(5)},
                  sorted(a1[2] + a2[2]), (a1[3][0] + a2[3][0], a1[3][1] + a2[3][1]))
        ok &= same('exc_search --lo=3000,2000 plus the box 3000 x 2000', summed)
        m2 = pat_counts(run(X, Y, 0, 1, '--min2'))
        ok2 = m2[2] == bh and m2[3] == bhit and all(m2[1].get(k, 0) == bt.get(k, 0) for k in (2, 3, 4))
        out.append('exc_search 6000 6000 --min2: hits=%d (degenerate %d), pairs with 2/3/4 squares %s: %s' % (
            m2[3][0], m2[3][1], '/'.join(str(m2[1].get(k, 0)) for k in (2, 3, 4)), 'same as the brute force' if ok2 else 'DIFFERENT'))
        ok &= ok2
    out.append('all runs agree with the brute force' if ok else 'A RUN DIFFERS FROM THE BRUTE FORCE')
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    s = main(); f = os.path.join(HERE, 'exc_compare.txt')
    if '--write' in sys.argv: open(f, 'w').write(s)
    else:
        sys.stdout.write(s)
        if os.path.exists(f): print('# exc_compare.txt %s' % ('matches' if open(f).read() == s else 'DIFFERS'))
