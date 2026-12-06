# Copied from review r3 (reviews/r3/scripts/compare.py) by the writer w3, 5 December 2026; only the paths
# were changed (all files are read from this file's own folder; the review's out_m*_exact.txt are r3_m*_exact.txt here).
# reviewer r3: per-character comparison of this review's exact counts with the writer's tables
import re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def mine(path):
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"T=(\{[^}]*\}) unknowns=\d+ rows=\d+ h=(\d+)", open(path).read())}
def writer(path):
    d = {}
    for line in open(path):
        m = re.match(r"\s*T=(\{[^}]*\})\s+\|T\|=\d+ unknowns=\s*\d+ rows=\s*\d+ h(?:<=|=)\s*(\d+)", line)
        if m: d[m.group(1)] = int(m.group(2))
    return d
for a, b in [("r3_m2_exact.txt", "count_m2_exact.txt"), ("r3_m3_exact.txt", "count_m3_modp.txt"), ("r3_m4_exact.txt", "count_m4_modp.txt"), ("r3_m4_exact.txt", "count_m4_modp_p2.txt")]:
    A = mine(os.path.join(D, a)); B = writer(os.path.join(D, b))
    print(a, "vs", b, ": characters", len(A), len(B), "; identical per character:", A == B)
