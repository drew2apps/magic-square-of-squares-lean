# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Driver for root_numbers/PROOF.md: compares (A) the closed forms, (B) the generic local
# computation and (C) PARITY_NOTE.md Result 1 (prose), and reads the committed PARI aggregates.
# Usage: python3 -I -B compare_rootnum.py <repo>/experiments/selmer_e08/parity_barrier MMAX NRANDOM PCLIMIT
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import time, random
from collections import Counter
from math import gcd
import rootnum
from rootnum import A_w08, A_wLU, A_wEp, B_root_number, models, C_forms
from arith import val, factor


def newstats():
    return {"types": Counter(), "types2": Counter(), "pointcounts": 0, "pointcount_disagree": []}


def run(pairs, st, tag):
    res = {"n": 0, "AvsC": Counter(), "AvsB": Counter(), "B_none": Counter(), "bad": []}
    for m, n in pairs:
        res["n"] += 1
        A = {"E08": A_w08(m, n), "ELU": A_wLU(m, n)}
        if (m * n) % 4 == 0:
            A["Ep"] = A_wEp(m, n)
        C = C_forms(m, n)
        mods = models(m, n)
        # factor-base hint for (B): primes of m, n, m - n, m + n, m^2 + n^2 (each re-checked prime
        # in primes_dividing, and the cofactor of D is factored generically, so no structure is assumed)
        hints = set()
        for z in (m, n, m - n, m + n, m * m + n * n):
            if abs(z) > 1:
                hints |= set(factor(z))
        for cv in ("E08", "ELU", "Ep"):
            wB, w2B = B_root_number(mods[cv], st, hints)
            if cv not in A:
                # E' with v2(mn) = 1: no theorem here; record whether B finds a semistable twist at 2
                res["B_none"]["Ep(v2(mn)=1) " + ("none" if wB is None else "found")] += 1
                continue
            res["AvsC"][(cv, A[cv] == C[cv])] += 1
            if wB is None:
                res["B_none"][cv] += 1
                res["bad"].append((cv, m, n, "B none"))
                continue
            ok = (wB == A[cv])
            res["AvsB"][(cv, ok)] += 1
            if not ok:
                res["bad"].append((cv, m, n, A[cv], wB))
    print(f"[{tag}] ratios {res['n']}")
    print("   A vs C (closed form vs PARITY_NOTE prose):", dict(sorted(res["AvsC"].items())))
    print("   A vs B (closed form vs generic local):  ", dict(sorted(res["AvsB"].items())))
    print("   B undetermined:", dict(res["B_none"]))
    print("   disagreements (first 10):", res["bad"][:10])
    return res


def main():
    folder, MMAX, NR, PCL = _sys.argv[1], int(_sys.argv[2]), int(_sys.argv[3]), int(_sys.argv[4])
    rootnum.PC_LIMIT = PCL
    print("# Written by an AI model (Claude), 4 Dec 2026; not read by a person. Output of compare_rootnum.py.")
    print(f"# parameters: MMAX={MMAX} NRANDOM={NR} point counting for p < {PCL}")
    for fn in ("chkf.out", "bigchk.out", "prime2/loc2.out"):
        print(f"# committed PARI output {fn}: " + open(_os.path.join(folder, fn)).read().splitlines()[0])
    st = newstats()
    t = time.time()
    pairs = [(m, n) for m in range(2, MMAX + 1) for n in range(1, m) if gcd(m, n) == 1 and (m - n) % 2]
    run(pairs, st, f"all 1 <= n < m <= {MMAX}, gcd 1, m - n odd (chkf.gp's ratio set)")
    print(f"   time {time.time() - t:.1f} s")
    # local factor at 2 against PRIME2's values (which loc2.out says PARI's local root number matches, m <= 150)
    t = time.time()
    cnt = Counter()
    for m in range(2, 151):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 2 == 0:
                continue
            mods = models(m, n)
            h = {"E08": 1 if val(m * n, 2) == 1 else -1, "ELU": -1}
            if (m * n) % 4 == 0:
                h["Ep"] = 1
            for cv, hv in h.items():
                w2 = rootnum.w_two([int(z) for z in mods[cv]], st)
                cnt[(cv, w2 == hv)] += 1
    print("[w_2 from (B) vs the values PARI's local root number matched in loc2.out, m <= 150]", dict(sorted(cnt.items())))
    print(f"   time {time.time() - t:.1f} s")
    # random large ratios
    t = time.time()
    rng = random.Random(20261204)
    rp = []
    while len(rp) < NR:
        m = rng.randrange(2, 10 ** 7)
        n = rng.randrange(1, m)
        if gcd(m, n) == 1 and (m - n) % 2:
            rp.append((m, n))
    run(rp, st, f"{NR} random ratios m < 10^7 (seed 20261204)")
    print(f"   time {time.time() - t:.1f} s")
    # negative control: (B) must reject wrong closed forms
    t = time.time()
    ctl = Counter()
    for m, n in pairs[:2000]:
        mods = models(m, n)
        w = B_root_number(mods["E08"], st)[0]
        a = m * m - n * n
        wrong1 = -A_w08(m, n) if (m * n) % 4 == 0 else A_w08(m, n)   # w_2 flipped when 4 | mn
        from rootnum import odd_primes
        from arith import legendre
        wrong2 = A_w08(m, n)
        for p in odd_primes(a):
            wrong2 *= legendre(-1, p)                                     # drops the (-1/p) at p | a
        ctl[("w2 flipped (4|mn)", w == wrong1)] += 1
        ctl[("(-1/p) at p|a dropped", w == wrong2)] += 1
    print("[negative control on E08, first 2000 ratios: (B) vs deliberately wrong forms; True = agrees]", dict(sorted(ctl.items())))
    print(f"   time {time.time() - t:.1f} s")
    print("local reduction types met by (B), odd p:", dict(st["types"]))
    print("local reduction types met by (B), p = 2 (type of the semistable twist G):", dict(st["types2"]))
    print(f"split/non-split also decided by point counts mod p: {st['pointcounts']} times, disagreements {len(st['pointcount_disagree'])}")


if __name__ == "__main__":
    main()
