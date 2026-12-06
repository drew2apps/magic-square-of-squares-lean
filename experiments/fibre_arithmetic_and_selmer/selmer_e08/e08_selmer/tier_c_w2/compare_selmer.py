# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Compares, for E_08 : y^2 = x (x - a^2)(x - b^2):
#   (G) dim Sel_2 from the generic certified 2-descent (descent2.py),
#   (R) dim Sel_2 from the closed matrix rule of Theorem 1 (rule.py),
#   (L) every certified local image W_v from (G) with the image predicted by Lemmas 2-7,
#   (P) PARI's committed ellrank output (dim Sel_2 = 2 + R + s) where the repository has it,
#   (M) the repository's committed selm.py output (xchk/r560.out) for ratios without PARI data.
# Usage: python3 -I -B compare_selmer.py <repo>/experiments/selmer_e08/e08_selmer MMAX
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import sys, time
from math import gcd
from descent2 import selmer
from rule import rule_dim, predicted_W


def e08(m, n):
    a, b = m * m - n * n, m * m + n * n
    return (0, a * a, b * b)


def check_ratio(m, n, stats):
    dG, info = selmer(e08(m, n), seed=m * 100003 + n)
    if dG is None:
        stats["undetermined"] += 1
        return None
    dR, _ = rule_dim(m, n)
    if dG != dR:
        stats["G!=R"].append((m, n, dG, dR))
    for p, W in info["W"].items():
        stats["places"] += 1
        if W != predicted_W(m, n, p):
            stats["W mismatch"].append((m, n, p))
    return dG


def newstats():
    return {"undetermined": 0, "G!=R": [], "places": 0, "W mismatch": [], "n": 0,
            "P": 0, "P mismatch": [], "M": 0, "M mismatch": []}


def report(name, st, t):
    print(f"[{name}] ratios {st['n']}; undetermined {st['undetermined']}; "
          f"generic != rule: {len(st['G!=R'])} {st['G!=R'][:5]}; "
          f"local images compared {st['places']}, mismatches {len(st['W mismatch'])} {st['W mismatch'][:5]}; "
          f"vs PARI {st['P']} compared, mismatches {len(st['P mismatch'])} {st['P mismatch'][:5]}; "
          f"vs selm.py output {st['M']} compared, mismatches {len(st['M mismatch'])} {st['M mismatch'][:5]}; "
          f"{t:.1f} s")


def main():
    folder = sys.argv[1]
    MMAX = int(sys.argv[2])
    print("# Written by an AI model (Claude), 4 Dec 2026; not read by a person. Output of compare_selmer.py.")
    hist = {}
    # 1. the 500 ratios of val2_pari.out (columns m n r R s; dim Sel_2 = 2 + R + s)
    t = time.time(); st = newstats(); seen = set()
    for line in open(folder + "/val2_pari.out"):
        if line.startswith("#") or not line.strip():
            continue
        m, n, r, R, s = map(int, line.split())
        seen.add((m, n))
        st["n"] += 1
        d = check_ratio(m, n, st)
        if d is None:
            continue
        hist[d] = hist.get(d, 0) + 1
        st["P"] += 1
        if d != 2 + R + s:
            st["P mismatch"].append((m, n, d, R, s))
    report("val2_pari.out (PARI ellrank)", st, time.time() - t)
    # 2. the 60 ratios p:2 of fam_pari.out (columns p r R s torsion)
    t = time.time(); st = newstats()
    for line in open(folder + "/fam_pari.out"):
        if line.startswith("#") or not line.strip():
            continue
        f = line.split()
        p, r, R, s = map(int, f[:4])
        st["n"] += 1
        d = check_ratio(p, 2, st)
        if d is None:
            continue
        st["P"] += 1
        if d != 2 + R + s:
            st["P mismatch"].append((p, 2, d, R, s))
    report("fam_pari.out (PARI ellrank, family p:2)", st, time.time() - t)
    # 3. the ratios of xchk/all560.txt that have no PARI line: compare with selm.py's committed output
    t = time.time(); st = newstats()
    sel = {}
    for line in open(folder + "/xchk/r560.out"):
        if line.startswith("#") or "skipped" in line:
            continue
        parts = [x.strip() for x in line.split("|")]
        m, n = map(int, parts[0].split())
        sel[(m, n)] = int(parts[2].split()[0])
    for line in open(folder + "/xchk/all560.txt"):
        if not line.strip():
            continue
        m, n = map(int, line.split())
        if (m, n) in seen:
            continue
        st["n"] += 1
        d = check_ratio(m, n, st)
        if d is None or (m, n) not in sel:
            continue
        st["M"] += 1
        if d != sel[(m, n)]:
            st["M mismatch"].append((m, n, d, sel[(m, n)]))
    report("all560.txt minus val2 (selm.py committed output)", st, time.time() - t)
    # 4. every ratio 1 <= n < m <= MMAX, gcd 1, m - n odd: generic vs rule and local images
    t = time.time(); st = newstats(); h2 = {}
    for m in range(2, MMAX + 1):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 2 == 0:
                continue
            st["n"] += 1
            d = check_ratio(m, n, st)
            if d is not None:
                h2[d] = h2.get(d, 0) + 1
    report(f"all ratios m <= {MMAX}", st, time.time() - t)
    print("histogram of dim Sel_2 on val2 ratios:", dict(sorted(hist.items())))
    print(f"histogram of dim Sel_2 on all ratios m <= {MMAX}:", dict(sorted(h2.items())))


if __name__ == "__main__":
    main()
