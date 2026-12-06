"""Written by an AI model, not read by a person.

GOOD_PRIME.md, item 5: the 25 tier-A passers m <= 5000 that Theorems E and G do not cover and that keep a residual
four-form tuple (8 of them keep a five-form tuple); list of round 7 (pairing_conjecture/leftover.txt).
For each ratio:
  * |Cand| and the number of candidates in the radical of Theta on S'(E_08) (note2/isogeny_part.py), for the ratio
    and for its partner ("E nearly applies" when |Cand| = 1; "G nearly applies" when one candidate is in the radical);
  * the residual four-form tuples (reviews/checks/z16/z16_five.residual, recomputed here) and, for each, the
    good primes p = 1 (mod 4) below 200 that kill it (repository local code, exact_local.allowed_at);
  * from uncovered25_pairings.jsonl (produced by another sub-agent's five_form_pairing/run5.py on uncovered25.txt;
    stored, not recomputed here): on which of the ten pair curves the Cassels-Tate pairing kills each tuple.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/uncovered25.py"""
import sys, json, math, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; RP = HERE.parent; REPO = RP.parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(RP / 'note2')); sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import theorem_e as E
import z16_five as Z
from isogeny_part import Sprime, Theta
from closed_formula import triple
from sympy import primerange
X = Z.X

def radical_count(m, n):
    c = E.cand(m, n); A, C = triple(m, n, '08'); SP = Sprime(A, C); B = []; span = {1}
    for b in sorted(SP, key=lambda x: (abs(x), x)):
        if b in span: continue
        B.append(b); span |= {E.sqf(b*s) * (1 if b*s > 0 else -1) for s in span}
    assert span == set(SP) and all(d in SP for d in c)
    return len(c), sum(all(Theta(A, C, d, b) == 1 for b in B) for d in c)

PR = [p for p in primerange(17, 200) if p % 4 == 1]
recs = [json.loads(l) for l in open(HERE / 'uncovered25_pairings.jsonl')]
ok = len(recs) == 25; tot = collections.Counter(); firsts = collections.Counter()
print('ratio | Cand, in radical (ratio; partner) | 4-tuples, 5-tuples | per 4-tuple: pair curves that kill it; good primes < 200 that kill it')
for r in recs:
    m, n = r['m'], r['n']; M, N = E.partner(m, n)
    a = radical_count(m, n); b = radical_count(M, N)
    T = sorted(Z.residual(m, n, five=False)); ok &= [tuple(t) for t, _ in r['t4']] == [tuple(t) for t in T]
    forms = Z.TD.magic(m, n)[0]; bad = set(Z.bad_primes(m, n)); loc = {p: X.allowed_at(forms, p) for p in PR if p not in bad}
    print('(%d,%d) | %d, %d; %d, %d | %d, %d | bad primes of the ratio below 200 that are = 1 (4): %s' % (m, n, a[0], a[1], b[0], b[1], r['n4'], r['n5'], sorted(p for p in PR if p in bad)))
    ok &= a[1] > 0 and b[1] > 0 and r['tierA'] and not r['deg']
    for t, kill in r['t4']:
        ks = [cv for cv, v in kill.items() if v == 1]; out = [cv for cv, v in kill.items() if v == 'outside']
        gp = [p for p, (L, al) in loc.items() if tuple(L.dlabel(d) for d in t) not in al]
        tot['four-form tuples'] += 1; tot['killed on E_08 or E_LU'] += bool(set(ks) & {'08', 'LU'}); tot['killed on a mixed curve'] += bool(set(ks) - {'08', 'LU'})
        tot['killed by no pairing of the six'] += not ks; tot['killed by a good prime < 200'] += bool(gp); tot['outside a Selmer group'] += bool(out)
        if gp: firsts[gp[0]] += 1
        print('    %s: pairings %s; good primes %s' % (tuple(t), ','.join(ks) or 'none', gp))
    for t, k1, k2 in r['t5']:
        ks = sorted(cv for cv in k1 if k1[cv] == 1 or k2[cv] == 1)
        tot['five-form tuples'] += 1; tot['five-form tuples killed on a centre curve'] += bool(ks)
        t4 = next(k for tt, k in r['t4'] if tt == t[:4]); tot['five-form tuples killed on one of the ten'] += bool(ks) or any(v == 1 for v in t4.values())
print('totals: %s' % dict(tot))
print('first good prime that kills a four-form tuple: %s' % ' '.join('%d:%d' % kv for kv in sorted(firsts.items())))
ok &= tot['four-form tuples'] == 136 and tot['five-form tuples'] == 56 and tot['killed by a good prime < 200'] == 136
print('# matches' if ok else '# DIFFERS')
