# reviewer r3: driver, all 256 characters, exact ranks over Q (flint fmpz_mat), 3 worker processes
import sys
sys.path.insert(0, '/home/claude/scratch_r3/r3')
from multiprocessing import Pool
from indep_hT import build, rank, even_sets, label
def job(a):
    m, T = a
    n, rows, _ = build(m, T)
    return label(T), n, len(rows), n - rank(n, rows, "exact")
if __name__ == "__main__":
    m = int(sys.argv[1])
    Ts = sorted(even_sets(), key=lambda T: (len(T), sorted(T)))
    with Pool(3) as P:
        res = P.map(job, [(m, T) for T in Ts], chunksize=1)
    nz = [(l, h) for l, n, r, h in res if h]
    for l, n, r, h in res: print("T=%s unknowns=%d rows=%d h=%d" % (l, n, r, h))
    print("m=%d exact over Q: %d characters with h = 0, total %d; nonzero: %s" % (m, sum(1 for x in res if x[3] == 0), sum(x[3] for x in res), nz))
