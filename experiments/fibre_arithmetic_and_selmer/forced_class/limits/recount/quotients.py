# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/recount/quotients.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): for partner classes, compare the elliptic quotients of both members.
Prints, for each curve (Ep, Epp, ELU, E08 of each member), its j-invariant and conductor, and which curves are
isomorphic over Q (same ellminimalmodel) or isogenous (same conductor and same a_p for p < 2000).
Usage: python3 -I quotients.py m:n ..."""
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**8)
exec(open(sys.argv[0].replace('quotients.py', 'recount.py')).read().split('def init')[0].split('repo, r27')[1].split('\n', 1)[1])
for s in DEFS: pari(s)
for arg in sys.argv[1:]:
    m, n = map(int, arg.split(':')); r, s = (m+n)//2, (m-n)//2
    if r < s: r, s = s, r
    cur = {}
    for tag, (a, b) in (('odd', (m, n)), ('op', (r, s))):
        for nm in ('Ep', 'Epp', 'ELU', 'E08'):
            E = pari('%s(%d,%d)' % (nm, a, b)); M = pari.ellminimalmodel(E)
            cur[tag + ':' + nm] = (M, [int(pari.ellap(E, p)) for p in pari.primes(303)] + [int(pari.ellglobalred(E)[0])])
    keys = list(cur); print(arg, 'partner', '%d:%d' % (r, s))
    for k in keys:
        iso = [k2 for k2 in keys if k2 != k and list(cur[k2][0][:5]) == list(cur[k][0][:5])]
        isog = [k2 for k2 in keys if k2 != k and cur[k2][1] == cur[k][1] and k2 not in iso]
        print('  %-8s N=%s iso=%s isog=%s' % (k, cur[k][1][-1], iso, isog))
