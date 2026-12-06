"""L3: the smallest good prime that empties the four-class residual set, against the height of the ratio.
Written by an AI model; not read by a person. Experiment, not counted; nothing here changes the census.

Input: experiments/census_extended/designed_survivor_hunt/i2/i2_residual.jsonl and i2_needgood_list.txt (I2): every ratio of H2's exhaustive
range (15000 < m <= 30000), G2's (m <= 15000) and H2's hunts (m up to about 2 * 10^8 among those that need a good
prime) whose bad primes leave a nonempty four-class set S. For each record, kill[j] is the first good prime <= 5000 at
which tuple j of S is not allowed, so the smallest P such that the good primes <= P empty S is max_j kill[j]; the
script checks that this equals the record's killing_prime and that every tuple has a kill. (The smallest single good
prime that empties S by itself is a different number and is not in the file.)
The five-form residual sets (round 6's five_form_pairing) are not available here, so this covers the four-class sets.
Output: a table by dyadic range of m (2^k <= m < 2^(k+1), m the larger entry of the ratio), the largest P and where,
and an SVG plot (l3_plot.svg) of P against log2 m.
usage: l3_table.py [--write]   (without --write: prints and compares with l3_table.txt and l3_plot.svg)"""
import sys, os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
I2 = os.path.join(HERE, '..', '..', 'census_extended', 'designed_survivor_hunt', 'i2')

def load():
    recs = [json.loads(l) for l in open(os.path.join(I2, 'i2_residual.jsonl'))]
    src = []
    for l in open(os.path.join(I2, 'i2_needgood_list.txt')):
        mn, s = l.split(); m, n = map(int, mn.split(',')); src.append(((m, n), s))
    assert len(src) == len(recs)
    out = []
    for r, ((m, n), s) in zip(recs, src):
        assert (r['m'], r['n']) == (m, n) and len(r['kill']) == len(r['residual']) > 0
        P = max(r['kill'])
        assert P == r['killing_prime']
        out.append((max(m, n), m, n, s, P, len(r['residual'])))
    return out

def median(v):
    v = sorted(v); k = len(v)
    return v[k // 2] if k % 2 else (v[k // 2 - 1] + v[k // 2]) / 2

def table(rows):
    out = ['L3: the smallest good prime P that empties the four-class residual set (good primes <= P with the bad primes), '
           'for the %d ratios that need a good prime. Written by an AI model; not read by a person. Experiment, not counted.' % len(rows),
           'source: experiments/census_extended/designed_survivor_hunt/i2/i2_residual.jsonl. Its ratios: G2 (m <= 15000, labels g2-*), H2 exhaustive (15000 < m <= 30000), H2 hunts (sampled, m >= 10^4; "sampled" below)',
           '',
           ' k  2^k <= m <   ratios  (exhaustive / sampled)  median P  largest P  at (m, n)            P values (count)']
    by = collections.defaultdict(list)
    for r in rows: by[r[0].bit_length() - 1].append(r)
    for k in sorted(by):
        g = by[k]; Ps = [r[4] for r in g]
        ex = sum(r[3] != 'h2-hunt' for r in g)
        top = max(g, key=lambda r: (r[4], -r[0]))
        cnt = ' '.join('%d:%d' % kv for kv in sorted(collections.Counter(Ps).items()))
        out.append('%2d  %-11d %6d  (%5d / %4d)  %8s  %9d  (%d, %d)%s  %s' % (
            k, 2 ** (k + 1), len(g), ex, len(g) - ex, ('%g' % median(Ps)), max(Ps), top[1], top[2],
            ' ' * max(0, 18 - len('(%d, %d)' % (top[1], top[2]))), cnt))
    top = max(rows, key=lambda r: (r[4], -r[0]))
    out.append('')
    out.append('largest P: %d, at (%d, %d) (%s, |S| = %d); P <= 229 for all %d ratios. Distinct P values: %s' % (
        top[4], top[1], top[2], top[3], top[5], len(rows), ' '.join(str(p) for p in sorted({r[4] for r in rows}))))
    big = sorted((r for r in rows if r[4] >= 150), key=lambda r: (-r[4], r[0]))
    out.append('ratios with P >= 150: ' + ', '.join('(%d, %d) P=%d' % (r[1], r[2], r[4]) for r in big))
    hunt = [r for r in rows if r[3] == 'h2-hunt']
    out.append('sampled ratios above m = 30000: %d, largest P %d at (%d, %d)' % (
        sum(r[0] > 30000 for r in hunt), max(r[4] for r in hunt if r[0] > 30000),
        *[(r[1], r[2]) for r in sorted(hunt, key=lambda r: (-r[4], r[0])) if r[0] > 30000][0]))
    return '\n'.join(out) + '\n'

def svg(rows):
    W, H, L, B, T, R = 760, 420, 60, 50, 20, 20
    xs = [r[0].bit_length() - 1 + (r[0] / 2 ** (r[0].bit_length() - 1) - 1) for r in rows]   # log2 m, piecewise linear
    x0, x1 = 8, 28; y0, y1 = 0, 240
    X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - R)
    Y = lambda y: H - B - (y - y0) / (y1 - y0) * (H - B - T)
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12">' % (W, H, W, H),
         '<!-- L3: P against log2 m. Written by an AI model; not read by a person. Experiment, not counted. -->',
         '<rect width="%d" height="%d" fill="white"/>' % (W, H)]
    for y in range(0, 241, 40):
        s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ddd"/><text x="%d" y="%.1f" text-anchor="end">%d</text>' % (L, Y(y), W - R, Y(y), L - 6, Y(y) + 4, y))
    for x in range(x0, x1 + 1, 2):
        s.append('<text x="%.1f" y="%d" text-anchor="middle">2^%d</text>' % (X(x), H - B + 18, x))
    s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#999" stroke-dasharray="4 3"/>' % (X(14.873), T, X(14.873), H - B))
    s.append('<text x="%.1f" y="%d" fill="#666">m = 30000: exhaustive below, sampled above</text>' % (X(14.873) + 6, T + 12))
    for x, r in sorted(zip(xs, rows)):
        s.append('<circle cx="%.1f" cy="%.1f" r="2" fill="%s" fill-opacity="0.45"/>' % (X(x), Y(r[4]), '#2a6fb0' if r[3] != 'h2-hunt' else '#c0582b'))
    by = collections.defaultdict(list)
    for r in rows: by[r[0].bit_length() - 1].append(r[4])
    pts = ' '.join('%.1f,%.1f' % (X(k + 0.5), Y(max(v))) for k, v in sorted(by.items()))
    s.append('<polyline points="%s" fill="none" stroke="#222" stroke-width="1.5"/>' % pts)
    s.append('<text x="%d" y="%d" text-anchor="middle">m (larger entry of the ratio), log scale</text>' % ((L + W - R) // 2, H - 12))
    s.append('<text x="16" y="%d" transform="rotate(-90 16 %d)" text-anchor="middle">P, smallest emptying good prime</text>' % ((T + H - B) // 2, (T + H - B) // 2))
    s.append('<text x="%d" y="%d">blue: exhaustive ranges; orange: sampled; line: largest P per dyadic range</text>' % (L + 10, H - B - 8))
    s.append('</svg>')
    return '\n'.join(s) + '\n'

if __name__ == '__main__':
    rows = load()
    t, g = table(rows), svg(rows)
    ft, fg = os.path.join(HERE, 'l3_table.txt'), os.path.join(HERE, 'l3_plot.svg')
    if '--write' in sys.argv:
        open(ft, 'w').write(t); open(fg, 'w').write(g)
    else:
        sys.stdout.write(t)
        for f, s in ((ft, t), (fg, g)):
            if os.path.exists(f): print('# %s %s' % (os.path.basename(f), 'matches' if open(f).read() == s else 'DIFFERS'))
