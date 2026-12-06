"""L1 (round 15): a stress test of the strong form of the pairing conjecture on tier-A-passing ratios without a trivial
point, m from 3*10^4 to 10^5. Written by an AI model; not read by a person. Experiment (tier D), not counted; nothing
here changes the census.

It uses experiments/local_laws_and_pairings/five_form_pairing/ UNCHANGED (run5.run: the four- and five-form residual tuples
of z16_five.residual, the flags of the six old pair curves and of the four new ones). That folder is UNREVIEWED as a
whole beyond review z19 (tested, not proved: the root assignment has a written proof by z19; the Selmer groups and
pairing values are explore4's engine, sampled local images and a numerical Cassels pairing).

The ratios (deterministic, no randomness): for every m with M0 <= m <= M1 and m = M0 (mod STEP), every n, 0 < n < m,
gcd(m, n) = 1, outside the 484 residue classes, with no prime = 5 (mod 8) to an odd power in m^2 + n^2 (five.tierA_pass),
and not degenerate (m^2 + n^2 neither a square nor twice a square: five.degenerate). This part does the m whose index
in that list is = PART (mod K).

Per ratio with a residual tuple, one JSON line: the run5 record (t4: four-form tuples with the six old flags; t5:
five-form tuples with the four new flags for both signs of y; dims: dim Sel^2 per curve), and for every SURVIVOR:
  - a four-form tuple with no old flag 1 or "outside" (survives the six old pairings);
  - a five-form tuple whose four-form part survives the six old pairings and with no new flag 1 or "outside" for
    either sign (survives all ten pairings);
the good primes p <= 1000 (odd, not dividing 2mn(m^2-n^2)(m^2+n^2)(m^8+14m^4n^4+n^8)) at which the tuple's four-form
part is not in the allowed set (g1/exact_local.allowed_at): the list of killing good primes (empty: no good prime up
to 1000 kills it; the five-form cover itself has no local tables here). A five-form survivor with no killing good prime
is the stop-and-report result.
Per m, one JSON line with the counts.
usage (repository root): python3 -I experiments/local_laws_and_pairings/pairing_conjecture_strong_form/l1_run.py M0 M1 STEP PART K OUT"""
import sys, json, time
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'five_form_pairing'))
import run5 as R5
V = R5.V
Z = V.Z
X = Z.X
from sympy import primerange

GOOD = list(primerange(3, 1001))


def cheap484(m, n): return any(n % p and (m * pow(n, -1, p)) % p in V.CL[p] for p in V.CL)


def ratios_of(m):
    out = []
    for n in range(1, m):
        if gcd(m, n) != 1 or cheap484(m, n): continue
        if V.bad5(m, n) or V.degenerate(m, n): continue
        out.append(n)
    return out


def killed_flag(v): return v == 1 or v == 'outside'


def good_kills(m, n, t4s):
    forms = Z.TD.magic(m, n)[0]; bad = set(Z.bad_primes(m, n)); out = {t: [] for t in t4s}
    for p in GOOD:
        if p in bad: continue
        L, al = X.allowed_at(forms, p)
        for t in t4s:
            if tuple(L.dlabel(d) for d in t) not in al: out[t].append(p)
    return out


def main():
    M0, M1, STEP, PART, K = (int(x) for x in sys.argv[1:6]); OUT = sys.argv[6]
    ms = [m for m in range(M0, M1 + 1, STEP)][PART::K]
    with open(OUT, 'w') as fo:
        for m in ms:
            t0 = time.time(); ns = ratios_of(m); nres = 0
            for n in ns:
                rec = R5.run(m, n)
                if not rec['n4'] and not rec['n5']: continue
                nres += 1
                old_ok = {tuple(t): not any(killed_flag(v) for v in f.values()) for t, f in rec['t4']}
                s4 = [t for t, ok in old_ok.items() if ok]
                s5 = []
                for t, fp, fn in rec['t5']:
                    t4 = tuple(t[:4])
                    assert t4 in old_ok, ('five-form tuple without its four-form part', m, n, t)
                    if old_ok[t4] and not any(killed_flag(v) for v in list(fp.values()) + list(fn.values())): s5.append(tuple(t))
                surv = {}
                if s4 or s5:
                    gk = good_kills(m, n, sorted(set(s4) | {t[:4] for t in s5}))
                    surv = {'four': [[list(t), gk[t]] for t in s4], 'five': [[list(t), gk[t[:4]]] for t in s5]}
                rec['survivors'] = surv
                rec.pop('time', None)
                fo.write(json.dumps(rec) + '\n'); fo.flush()
            fo.write(json.dumps({'m': m, 'ratios': len(ns), 'with_residual': nres, 'seconds': round(time.time() - t0, 1)}) + '\n'); fo.flush()


if __name__ == '__main__':
    main()
