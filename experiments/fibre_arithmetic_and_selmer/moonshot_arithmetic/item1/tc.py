# Written by an AI model (ms), not read by a person.
# Simple Todd-Coxeter coset enumeration (HLT, with coincidence processing), for small indices.
def todd_coxeter(ngens, rels, subgens=(), max_cosets=200000):
    # generators 1..ngens and inverses; column index: g>0 -> 2(g-1), g<0 -> 2(-g-1)+1
    col = lambda g: 2*(g-1) if g > 0 else 2*(-g-1)+1
    ncol = 2*ngens
    table = [[None]*ncol]
    parent = [0]          # union-find for coincidences
    live = [True]
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    queue = []
    def define(c, g):
        if len(table) >= max_cosets: raise OverflowError("too many cosets")
        d = len(table); table.append([None]*ncol); parent.append(d); live.append(True)
        table[c][col(g)] = d; table[d][col(-g)] = c
        return d
    def coincidence(a, b):
        q = [(a, b)]
        while q:
            a, b = q.pop()
            a, b = find(a), find(b)
            if a == b: continue
            if a > b: a, b = b, a
            parent[b] = a; live[b] = False
            for j in range(ncol):
                d = table[b][j]
                if d is None: continue
                ginv = j ^ 1
                # remove back pointer
                if table[d][ginv] == b: table[d][ginv] = None
                d = find(d)
                e = table[a][j]
                if e is None:
                    table[a][j] = d
                    if table[d][ginv] is None: table[d][ginv] = a
                    else: q.append((table[d][ginv], a))
                else:
                    q.append((find(e), d))
                    if table[d][ginv] is None: table[d][ginv] = a
    def scan_and_fill(c, w):
        # HLT: trace relator w from coset c, defining new cosets as needed
        f = c; i = 0; b = c; j = len(w) - 1
        while True:
            # forward
            while i <= j and table[f][col(w[i])] is not None:
                f = table[f][col(w[i])]; i += 1
            if i > j:
                if f != b: coincidence(f, b)
                return
            while j >= i and table[b][col(-w[j])] is not None:
                b = table[b][col(-w[j])]; j -= 1
            if j < i:
                coincidence(f, b); return
            elif i == j:
                table[f][col(w[i])] = b; table[b][col(-w[i])] = f; return
            else:
                define(f, w[i])
    for h in subgens:
        scan_and_fill(0, h)
    c = 0
    while c < len(table):
        if live[c] and find(c) == c:
            for r in rels:
                if not live[c]: break
                scan_and_fill(c, r)
            if live[c]:
                for g in list(range(1, ngens+1)) + [-g for g in range(1, ngens+1)]:
                    if table[c][col(g)] is None: define(c, g)
        c += 1
    reps = [i for i in range(len(table)) if live[i] and find(i) == i]
    return len(reps)
