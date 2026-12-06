#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Read-off for LOCAL_STEP_SPEC.md: the size of the finite check of the local step (SECOND_DESCENT_CHAIN.md step 3) at
the four ratios whose sheets name it as the weakest link.  NO new mathematics: every number printed is either

  (a) copied from a committed output (the primes at which the count of tuples changes, the counts, the sizes |D_j|:
      experiments/census/local_step_exhaustion/local_bf_five.txt and local_bf_four.txt; the sizes |W_p| of the allowed sets for p <= 29:
      reviews/checks/z21/my_five.txt and my_four.txt), or
  (b) the exponent N that experiments/census/local_step_exhaustion/local_bf.py itself uses at a prime (its function `exponent`, called
      here unchanged), and the number of residues its enumeration then visits, which is arithmetic on (p, N):
      points of P^1(Z/p^N) = p^N + p^(N-1); unit classes 4 (p = 2) or 2 (p odd); primitive pairs
      p^(2N) - p^(2N-2); or
  (c) the size of the candidate lists candA, candB of MagicSquareOfSquares/CoverDescent.lean (products of the
      primes of 2mn, resp. 2(m+n)(m-n), that are 2 or = +-1 mod 8), re-computed from that definition.

Nothing here runs a descent.  "Evaluations" counts (point, unit class) pairs, each needing the 5 (or 4) forms; it is
a count of residues, not a kernel time.

Run from the repository root:  python3 -I experiments/census/nine_ratios_specs/local_step_sizes.py
(add --write to rewrite local_step_sizes.txt).  Deterministic; no PARI; needs numpy and sympy (through local_bf.py).
The last line is `# matches` or `# DIFFERS` (comparison with local_step_sizes.txt)."""
import sys, re, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'experiments' / 'census' / 'local_step_exhaustion'))
import local_bf as LB                                   # definitions only (its main is guarded)
from sympy import factorint, primerange

FOUR = [(195, 28), (223, 167), (440, 279), (719, 161)]
out = []
say = out.append


def parse_bf(mode):
    """(m, n) -> (|D_j| list, total, {p: N printed}, [(p, count) at the changes], last change)."""
    txt = (REPO / 'experiments' / 'census' / 'local_step_exhaustion' / ('local_bf_%s.txt' % mode)).read_text().splitlines()
    res = {}
    for i, line in enumerate(txt):
        mo = re.match(r'\((\d+),(\d+)\) %s: \|D_j\| = \[([0-9, ]+)\], (\d+) tuples; exponents (.*)$' % mode, line)
        if not mo: continue
        m, n = int(mo.group(1)), int(mo.group(2))
        sizes = [int(x) for x in mo.group(3).split(',')]
        exps = {int(a): int(b) for a, b in (t.split('^') for t in mo.group(5).split())}
        mo2 = re.match(r'  left after each prime where the count changed: (.*); last change at (\d+)$', txt[i + 1])
        ch = [(int(a), int(b)) for a, b in (t.split(':') for t in mo2.group(1).split())]
        res[(m, n)] = (sizes, int(mo.group(4)), exps, ch, int(mo2.group(2)))
    return res


def parse_w(mode):
    """(m, n) -> {p: |W_p|} from review z21's output (p <= 29 only)."""
    txt = (REPO / 'reviews' / 'checks' / 'z21' / ('my_%s.txt' % mode)).read_text().splitlines()
    res = {}
    for i, line in enumerate(txt):
        mo = re.match(r'\((\d+),(\d+)\) %s: start' % mode, line)
        if mo and i + 1 < len(txt) and '|W_p|' in txt[i + 1]:
            res[(int(mo.group(1)), int(mo.group(2)))] = {int(a): int(b) for a, b in
                                                         (t.split(':') for t in txt[i + 1].split('|W_p|:')[1].split())}
    return res


def kind(p): return 'ramified' if p == 2 else ('split' if p % 4 == 1 else 'inert')
def nclasses(p): return 16 if p == 2 or p % 4 == 1 else 4          # local classes of one form at the places above p


def sizes(p, N):
    pts = p ** N + p ** (N - 1); lam = 4 if p == 2 else 2
    return pts, lam, pts * lam, p ** (2 * N) - p ** (2 * N - 2)


def prods(ps):
    r = [1]
    for p in ps: r = r + [x * p for x in r]
    return sorted(r)


say('Written by an AI model, not read by a person.')
say('local_step_sizes.py: sizes of the finite check of the local step, read off existing files. No descent is run here.')
for mode in ('five', 'four'):
    bf = parse_bf(mode); W = parse_w(mode)
    nforms = 5 if mode == 'five' else 4
    say('')
    say('=== system "%s" (%d forms) ===' % (mode, nforms))
    for (m, n) in FOUR:
        szs, total, exps, ch, last = bf[(m, n)]
        F = LB.forms(m, n, mode)
        used = sorted(set(primerange(2, 201)) | set(LB.bad_primes(m, n)))
        for p, N in exps.items():                       # the committed exponents are those of the function
            assert LB.exponent(p, F) == N, (m, n, p)
        say('(%d,%d) %s: |D_j| = %s, %d tuples; primes used by local_bf.py: %d (all p <= 200 and the bad primes %s)'
            % (m, n, mode, szs, total, len(used), [q for q in LB.bad_primes(m, n) if q > 200]))
        say('  primes where the count changes (count after): %s; last change at %d'
            % (' '.join('%d:%d' % c for c in ch), last))
        tot_eval = 0; tot_lit = 0
        for p, cnt in ch:
            N = LB.exponent(p, F); pts, lam, ev, lit = sizes(p, N)
            tot_eval += ev; tot_lit += lit
            w = W.get((m, n), {}).get(p)
            say('    p = %-3d %-8s N = %d  p^N = %-6d points of P^1(Z/p^N) = %-6d unit classes = %d  evaluations = %-7d '
                'primitive pairs mod p^N = %-10d local class tuples = %d^%d  |W_p| = %s'
                % (p, kind(p), N, p ** N, pts, lam, ev, lit, nclasses(p), nforms,
                   w if w is not None else 'not available'))
        say('  total over the primes where the count changes: %d evaluations (%d primitive pairs if no normal form is used)'
            % (tot_eval, tot_lit))
        ev_all = sum(sizes(p, LB.exponent(p, F))[2] for p in used)
        big = max(used, key=lambda p: p ** LB.exponent(p, F))
        say('  total over all %d primes of the committed run: %d evaluations (largest modulus %d^%d, at a prime beyond the '
            'last change; local_bf.py uses a disc partition above 5*10^7)' % (len(used), ev_all, big, LB.exponent(big, F)))

say('')
say('=== candidate lists of the Lean checker (CoverDescent.lean: candA, candB; primes 2 or = +-1 mod 8) ===')
for (m, n) in FOUR:
    keep = lambda p: p == 2 or p % 8 in (1, 7)
    A = prods([p for p in sorted(factorint(2 * m * n)) if keep(p)])
    B = prods([p for p in sorted(factorint(2 * (m + n) * (m - n))) if keep(p)])
    say('(%d,%d): candA = %s (%d), candB = %s (%d); boxes start with %d tuples (d0, d8, dL, dU)'
        % (m, n, A, len(A), B, len(B), len(A) ** 2 * len(B) ** 2))
say('  moduli with masks in CoverDescentTable.lean (copied from its `masks`): '
    + ' '.join(re.findall(r'\((\d+), S\d+, G\d+\)',
                          (REPO / 'MagicSquareOfSquares' / 'CoverDescentTable.lean').read_text())))

s = '\n'.join(out) + '\n'
path = HERE / 'local_step_sizes.txt'
if '--write' in sys.argv:
    path.write_text(s)
sys.stdout.write(s)
print('# matches' if path.exists() and path.read_text() == s else '# DIFFERS')
