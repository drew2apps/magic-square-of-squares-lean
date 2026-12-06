# reviewer r3: per-character comparison of this review's exact counts with the writer's tables
import re, sys
def mine(path):
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"T=(\{[^}]*\}) unknowns=\d+ rows=\d+ h=(\d+)", open(path).read())}
def writer(path):
    d = {}
    for line in open(path):
        m = re.match(r"\s*T=(\{[^}]*\})\s+\|T\|=\d+ unknowns=\s*\d+ rows=\s*\d+ h(?:<=|=)\s*(\d+)", line)
        if m: d[m.group(1)] = int(m.group(2))
    return d
for a, b in [("out_m2_exact.txt", "count_m2_exact.txt"), ("out_m3_exact.txt", "count_m3_modp.txt"), ("out_m4_exact.txt", "count_m4_modp.txt"), ("out_m4_exact.txt", "count_m4_modp_p2.txt")]:
    A = mine(a); B = writer("/home/claude/scratch_r3/w3copy/thm96/" + b)
    print(a, "vs", b, ": characters", len(A), len(B), "; identical per character:", A == B)
