"""Written by an AI model, not read by a person.

lg_report.py: reads lg_sieve_out/status.txt and the logs of the completed blocks of lg_sieve and prints, per block: the
number of lattice points visited, the counts kept after each of the first test primes with the kept fraction against the
exact density of the table, and the number of coprime survivors; then the bound reached and the expected number of
survivors, N(H) * prod f_p, with N(H) scaled from the exact count 337,125 at H = 20,000 (lg_search.txt).
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_report.py
The stage counts include the non-coprime lattice points (for instance the multiples of (4, 3)), which pass every table
with high probability; so the kept fraction is compared with the density only at the first two test primes.
Last line: # matches (every completed block has a 'done' line and the kept fractions at the first two test primes
agree with the densities within 2%) / # DIFFERS.
"""
import sys, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; O = HERE / 'lg_sieve_out'
sys.path.insert(0, str(HERE))
from lg_lib import table, primes_upto
dens = {}
def f(p):
    if p not in dens: T = table(p)[0]; dens[p] = float(T.sum())/(p + 1)
    return dens[p]
ok = True; bound = 0; total = 0
for line in (O / 'status.txt').read_text().split('\n'):
    mm = re.match(r'complete: config prod(.), (\d+) < m <= (\d+)', line)
    if not mm: continue
    S, X0, X1 = mm.group(1), int(mm.group(2)), int(mm.group(3))
    log = (O / ('log_%s_%d.txt' % (S, X1))).read_text().split('\n')
    done = [l for l in log if l.startswith('done:')]; st = [l for l in log if l.startswith('stages:')]
    if not done: ok = False; continue
    pts = int(re.search(r'points (\d+)', done[-1]).group(1)); wr = int(re.search(r'written (\d+)', done[-1]).group(1))
    lat = int(re.search(r'processed (\d+)', done[-1]).group(1))
    surv = [l for l in (O / ('surv_%s_%d.txt' % (S, X1))).read_text().split('\n') if l.strip()]
    print('block %d < m <= %d, config %s: %d lattices, %d points visited, %d coprime survivors of all table primes %s'
          % (X0, X1, S, lat, pts, wr, [tuple(map(int, l.split()[:2])) for l in surv]))
    prev = pts; out = []
    for j, item in enumerate(st[-1].split()[1:9]):
        p, c = map(int, item.split(':'))
        out.append('%d: %d (%.4f / %.4f)' % (p, c, c/prev if prev else 0, f(p)))
        if j < 2 and prev > 10**6: ok &= abs(c/prev/f(p) - 1) < 0.02
        prev = c
    print('   kept after each test prime (observed fraction / table density): ' + ', '.join(out))
    total += wr
    if S == 'B': bound = X1
prod = 1.0
for p in primes_upto(1153):
    if p >= 11: prod *= f(p)
N = 337125*(bound/20000)**2
print('bound reached (both configurations complete): m <= %d' % bound)
print('coprime survivors of all table primes up to the bound (degenerate ones included): %d' % total)
print('expected number of non-degenerate survivors: N(H) * product = %.3g * %.3e = %.2f' % (N, prod, N*prod))
print('# matches' if ok else '# DIFFERS')
