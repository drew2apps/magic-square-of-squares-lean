# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/sigma4_lval.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""sigma_4 from L-values on minimal F+ classes (round 33; AI-written, unreviewed).
Usage: python3 -I sigma4_lval.py LAWHUNT.jsonl OUT.jsonl WORKERS [MAXCOND_DIGITS]
For prime N = p with 8 | s and Sel^2(E') of dimension 4 on the odd member: if L(E',1) != 0 then rank 0
(Kolyvagin, modularity) and, by BSD, |Sha| = L(E',1)/c with c from ellbsd. Sha[2] has dimension 2, so the 2-part of
Sha is (Z/2^a)^2 with a >= 2 on F+ (Theorem B), and sigma_4 = -1 iff a = 2 (2-part of order 16)."""
import sys, json, time
from multiprocessing import Pool

def job(args):
    try:
        return _job(args)
    except Exception as ex:
        return {"p": args[0], "err": str(ex)[:120]}

def _job(args):
    p, r, s = args
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(4*10**8, 6*10**9); pari.set_real_precision(19)
    t0 = time.time()
    m, n = r+s, abs(r-s); b = m*m+n*n
    e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    E = pari.ellinit([0, -sum(e), 0, e[0]*e[1]+e[0]*e[2]+e[1]*e[2], -e[0]*e[1]*e[2]])
    Em = pari.ellminimalmodel(E)
    cond = int(pari.ellglobalred(Em)[0])
    L1 = float(pari.lfun(pari.lfuncreate(Em), 1))
    c = float(pari.ellbsd(Em))
    rec = {"p": p, "r": r, "s": s, "cond_digits": len(str(cond)), "L1": L1, "sha_an": L1/c}
    if abs(L1) > 1e-6:
        sh = round(L1/c); v = 0
        while sh and sh % 2 == 0: sh //= 2; v += 1
        rec.update(sha=round(L1/c), v2=v, sigma4=(-1 if v == 4 else (1 if v >= 6 else None)))
    rec["secs"] = round(time.time()-t0, 1)
    return rec

if __name__ == "__main__":
    src, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
    maxd = int(sys.argv[4]) if len(sys.argv) > 4 else 99
    import cypari2; pari = cypari2.Pari()
    rows = []
    for l in open(src):
        d = json.loads(l); E = d["odd"]["Eprime"]
        if d["p"] % 8 == 1 and d["s"] % 8 == 0 and E["sel2"] == 4 and E["lo"] == 0:
            m, n = d["r"]+d["s"], abs(d["r"]-d["s"])
            rows.append((d["p"], d["r"], d["s"]))
    rows.sort()
    with open(out, "a") as f, Pool(w) as pool:
        for rec in pool.imap_unordered(job, rows):
            f.write(json.dumps(rec)+"\n"); f.flush(); print(rec, flush=True)
