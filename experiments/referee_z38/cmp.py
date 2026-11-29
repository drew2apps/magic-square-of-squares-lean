# Written by an AI model (z38), not read by a person. Compare residual support sets.
import sys, re, ast
def canon(abc):
    s1 = tuple(sorted(abc)); fl = []
    for a, b in abc:
        b = -b
        if a == 0 and b < 0: b = -b
        fl.append((a, b))
    return min(s1, tuple(sorted(fl)))
def theirs(fn):
    out = {}
    for line in open(fn):
        m = re.match(r"^(\d+) (\d+) \| (.*?) \| (.*?) \|(.*)$", line)
        if not m: continue
        k, l = int(m.group(1)), int(m.group(2))
        vecs = [ast.literal_eval(x) for x in re.findall(r"\(-?\d+, -?\d+\)", m.group(3))]
        opens = [ast.literal_eval(x.split(':')[0].strip()) for x in m.group(5).split(';') if 'OPEN' in x]
        out[(k, l, canon(vecs))] = (m.group(4).strip(), sorted(opens))
    return out
def mine(fn):
    out = {}
    for line in open(fn):
        m = re.match(r"^(\d+) (\d+) (\(\(.*?\)\)) (\S+) (\[.*\])$", line.strip())
        if not m: continue
        k, l = int(m.group(1)), int(m.group(2))
        abc = ast.literal_eval(m.group(3))
        pats = ast.literal_eval(m.group(5))
        out[(k, l, canon(abc))] = (m.group(4), pats)
    return out
T = theirs(sys.argv[1]); M = mine(sys.argv[2])
print("theirs", len(T), "mine", len(M), "common", len(set(T) & set(M)))
print("only theirs", sorted(set(T) - set(M))[:20]); print("only mine", sorted(set(M) - set(T))[:20])
