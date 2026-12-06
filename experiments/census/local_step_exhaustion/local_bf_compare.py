#!/usr/bin/env python3
"""Round 12, task A: local_bf.py's survivors against the repository's two programs at the same bounds.
EXPERIMENT, written by an AI model (Claude); not read by a person; tier D; nothing here changes the census.

    python3 -I local_bf_compare.py           prints, and compares with local_bf_compare.txt ('# matches' / '# DIFFERS')
    python3 -I local_bf_compare.py --write   writes local_bf_compare.txt
Folder: MSS_REPO (default: two levels above this file, experiments/census/local_step_exhaustion in the repository).

What is compared (nine ratios of priority A, primes up to 200 and the bad primes):
  four  local_bf_four.txt (committed; local_bf.py four reproduces it) against scripts/census/cover_descent/tuple_descent.py
        magic m,n 200, run here.  The two programs write the forms differently; the map of classes is derived below
        from the coefficients and checked on them:
          F0 (theirs) = alpha0;  F8 = conj(alpha8);  GL = i conj((1+i) gammaL);  GU = (1+i) gammaU.
        Conjugation keeps a rational class d; i = (1+i)^2 / 2, so i conj(x) has class squarefree(2 d) when x has class d.
        tuple_descent tests the primes of 2, m, n (F0, F8) and of 2, m - n, m + n (GL, GU) and the primes <= 200;
        local_bf.py tests the primes <= 200 and the primes of 2 m n (m^2 - n^2)(m^2 + n^2).  Each is sound at any set of
        primes, so the two survivor sets must agree when both are the two degenerate tuples (what is compared).
  five  local_bf_five.txt against scripts/census/second_descent/indep_class.py --pmax=200 m,n, run here: the count after every
        prime where it changed (indep_class prints the count after every prime; the change points are read off) and
        the survivors, as square classes of Q(i) (two classes are equal iff their product is a square in Z[i]).
"""
import os, sys, re, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('MSS_REPO', os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
import local_bf as LB

TD = os.path.join(REPO, 'scripts', 'census', 'cover_descent', 'tuple_descent.py')
IC = os.path.join(REPO, 'scripts', 'census', 'second_descent', 'indep_class.py')
OUT = []
def say(s=''): OUT.append(s)

def sqf(x):
    x = abs(x); r = 1; p = 2
    while p * p <= x:
        while x % (p * p) == 0: x //= p * p
        if x % p == 0: r *= p; x //= p
        p += 1
    return r * x

def run(cmd):
    r = subprocess.run([sys.executable, '-I'] + cmd, capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if 'stack size' not in l], r.returncode

def parse_g(s):
    s = s.strip()
    m = re.fullmatch(r'([+-]?\d+)?([+-]\d*)?i', s)
    if not m: return (int(s), 0)
    a = int(m.group(1)) if m.group(1) else 0
    b = m.group(2)
    if b is None:   # 'i', '7i', '-i'
        t = s[:-1]; b = 1 if t in ('', '+') else (-1 if t == '-' else int(t)); a = 0
    else: b = 1 if b == '+' else (-1 if b == '-' else int(b))
    if m.group(1) and m.group(2) is None: a, b = 0, int(m.group(1))
    return (a, b)

def tuples(s):
    return [tuple(parse_g(x) for x in t.split(',')) for t in re.findall(r'\(([^()]*)\)', s)]

def mine(mode):
    blocks = {}; cur = None
    for l in open(os.path.join(HERE, 'local_bf_%s.txt' % mode)):
        h = re.match(r'\((\d+),(\d+)\) %s:' % mode, l)
        if h: cur = (int(h.group(1)), int(h.group(2))); blocks[cur] = {}; continue
        if cur is None: continue
        c = re.search(r'count changed: (.*); last change at (\d+)', l)
        if c: blocks[cur]['changes'] = c.group(1).split(); blocks[cur]['last'] = int(c.group(2))
        s = re.search(r'survivors \(\d+\): (.*)$', l)
        if s: blocks[cur]['surv'] = tuples(s.group(1))
    return blocks

def same_class(x, y): return LB.gsquare_exact(LB.gmul(x, y))

def same_tuples(A, B):
    if len(A) != len(B): return False
    used = set()
    for a in A:
        k = next((k for k, b in enumerate(B) if k not in used and all(same_class(x, y) for x, y in zip(a, b))), None)
        if k is None: return False
        used.add(k)
    return True

def check_map(m, n):
    """their forms (tuple_descent.magic) against local_bf.forms(m, n, 'four'), coefficient by coefficient."""
    sys.path.insert(0, os.path.dirname(TD))
    import tuple_descent as T
    theirs = T.magic(m, n)[0]
    F = LB.forms(m, n, 'four'); I = (0, 1)
    c = LB.gconj
    want = [(F[0][1], F[0][2]), (c(F[1][1]), c(F[1][2])),
            (LB.gmul(I, c(F[2][1])), LB.gmul(I, c(F[2][2]))), (F[3][1], F[3][2])]
    return [tuple(t) for t in theirs] == want

def main():
    say('local_bf_compare.py: local_bf.py (written from the prose) against tuple_descent.py and indep_class.py at primes up '
        'to 200 (and each program\'s own bad primes), on the nine ratios of priority A. Written by an AI model; not read by '
        'a person. Experiment, not counted; tier D.')
    four, five = mine('four'), mine('five'); allok = True
    for (m, n) in LB.NINE:
        ok_map = check_map(m, n)
        lines, rc = run([TD, 'magic', '%d,%d' % (m, n), '200'])
        tl = next(l for l in lines if l.startswith('tuples left'))
        theirs = [tuple(int(x) for x in t.split(',')) for t in re.findall(r'\(([^()]*)\)', tl.split(':', 1)[1])]
        exact = 'exactly the known points' in lines
        mapped = sorted((d0, d8, sqf(2 * dL), dU) for (d0, d8, dL, dU) in ((t[0][0], t[1][0], t[2][0], t[3][0]) for t in four[(m, n)]['surv']))
        ok4 = ok_map and rc == 0 and exact and sorted(theirs) == mapped
        say('(%d,%d) four: form map checked on the coefficients: %s; tuple_descent: %s, %d left, "exactly the known points": %s; '
            'local_bf (mapped): %s; same: %s' % (m, n, ok_map, theirs, len(theirs), exact, mapped, ok4))
        lines, rc = run([IC, '--pmax=200', '%d,%d' % (m, n)])
        la = next(l for l in lines if l.strip().startswith('left after:')).split(':', 1)[1].split()
        start = int(la[0].split(':')[1]); prev = start; ch = []
        for w in la[1:]:
            p, k = (int(x) for x in w.split(':'))
            if k != prev: ch.append('%d:%d' % (p, k)); prev = k
        i0 = next(k for k, l in enumerate(lines) if 'tuples left' in l)
        nl = int(lines[i0].split(':')[1])
        isurv = [tuples('(' + lines[i0 + 1 + j].strip().split(')')[0].lstrip('(') + ')')[0] for j in range(nl)]
        mb = five[(m, n)]
        ok5 = rc == 0 and ch == mb['changes'] and same_tuples(isurv, mb['surv'])
        say('(%d,%d) five: indep_class change points %s; local_bf %s; survivors the same square classes: %s; same: %s'
            % (m, n, ' '.join(ch), ' '.join(mb['changes']), same_tuples(isurv, mb['surv']), ok5))
        allok &= ok4 and ok5
    say('all nine ratios, both systems, both programs: the same survivors (and, five, the same counts): %s' % allok)
    # controls: the comparison must see a changed class and a changed count
    s0 = five[LB.NINE[0]]['surv']; bad = [tuple(LB.gmul(x, (3, 0)) if j == 3 else x for j, x in enumerate(t)) for t in s0]
    c1 = not same_tuples(s0, bad); c2 = not same_tuples(s0, s0[:1] * 2); c3 = same_tuples(s0, s0[::-1])
    say('controls: a survivor with one class times 3 is seen as different: %s; a repeated survivor: %s; the same set in '
        'another order is seen as the same: %s' % (c1, c2, c3))
    return allok and c1 and c2 and c3

if __name__ == '__main__':
    agree = main()
    s = '\n'.join(OUT) + '\n'; f = os.path.join(HERE, 'local_bf_compare.txt')
    sys.stdout.write(s)
    if '--write' in sys.argv: open(f, 'w').write(s)
    same = open(f).read() == s if os.path.exists(f) else True
    print('# matches' if agree and same else '# DIFFERS')
