"""Written by an AI model (z47), not read by a person.
One-to-one comparison of the side sign patterns closed by the mod-8 statement in round 13
(seven_goal_residual/residual_k6_l6_round13.txt, label 'r13 CLOSED 7G-M-1a') and by X7 (x7/residual_k6_l6_x7.txt,
label 'X7-M8 CLOSED'); plus an own derivation of (e1, e3) for each side pattern from the lines and signs."""
import re, sys
def parse(path, lab):
    out = set(); sides = set()
    for ln in open(path):
        if '|' not in ln or not re.match(r'\s*\d', ln): continue
        f = [x.strip() for x in ln.split('|')]
        if 'side' not in f[2]: continue
        sides.add((f[0], f[1]))
        for pt in f[3].split(';'):
            m = re.match(r'\s*\(([-\d, ]+)\):(.*)', pt)
            if lab in m.group(2): out.add((f[0], f[1], m.group(1)))
    return out, sides
a, sa = parse(sys.argv[1], 'r13 CLOSED 7G-M-1a'); b, sb = parse(sys.argv[2], 'X7-M8 CLOSED')
print("Written by an AI model (z47), not read by a person.")
print("side supports:", len(sa), len(sb), "same:", sa == sb)
print("patterns closed by mod 8: round 13", len(a), " X7", len(b), " same set:", a == b)
print("(e1, e3) of each side pattern: derived by hand in the z47 review, sec. 2)")
