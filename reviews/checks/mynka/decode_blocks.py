# Written with Claude (an AI model). Decode Mynka's Wave3H block0..block24 tensor data (text parse only, nothing executed)
# and compare with new24_exact.json (pp_1..pp_9). Usage: python3 -I decode_blocks.py WAVE3H.lean new24_exact.json
import sys, re, json
src = open(sys.argv[1], encoding='utf-8').read()
prime = 67108763
BIAS = prime << 42
def ax(k): return 12 - k//2
def ay(k): return 12 - (24-k)//2
def xLimit(k, j): return min(min(64, (144-3*k)//2), 78-3*ay(k)-j) - 3*ax(k)
def yLimit(k): return min(64, (72+3*k)//2) - 3*ay(k)
blocks = {}
for k in range(25):
    m = re.search(r'^def block%d : List \(List Nat\) := \[\n(.*?)\]\]\n' % k, src, re.S | re.M)
    body = m.group(1) + ']'
    inner = re.findall(r'\[(.*?)\]', body, re.S)
    rows = [[int(h, 16) for h in re.findall(r'0x[0-9a-fA-F]+', t)] for t in inner]
    blocks[k] = rows
    assert len(rows) == 9, (k, len(rows))
f = open(sys.argv[2]); f.readline(); d = json.load(f)
T = d['tensors']
def decode(k, rows):
    Q = {}
    assert len(rows) == yLimit(k) + 1, (k, len(rows), yLimit(k))
    for j, v in enumerate(rows):
        r = (j + k) % 2
        ln = (xLimit(k, j) + 2 - r) // 2
        assert v < (1 << (80 * ln)), ('overflow', k, j)
        for h in range(ln):
            c = ((v >> (80 * h)) & ((1 << 80) - 1)) - BIAS
            if c: Q[(r + 2*h, j)] = c
    return Q
nonzero = 0; ok = {}
for i in range(9):
    for orient in ('xy', 'yx'):
        good = True
        for k in range(25):
            Q = decode(k, blocks[k][i])
            J = {}
            for key, c in T['pp_%d' % (i+1)][str(k)].items():
                a, b = map(int, key.split(','))
                if c: J[(a, b) if orient == 'xy' else (b, a)] = c
            if Q != J: good = False; break
        if good: ok[i] = orient
    nonzero += sum(len(decode(k, blocks[k][i])) for k in range(25))
print('tensor index -> matches pp_(i+1) in orientation:', ok)
print('total nonzero coefficients in Lean blocks:', nonzero)
print('json keys:', sorted(T.keys()))
print('max |coeff| bits:', max(abs(c).bit_length() for i in range(9) for k in range(25) for c in decode(k, blocks[k][i]).values()))
