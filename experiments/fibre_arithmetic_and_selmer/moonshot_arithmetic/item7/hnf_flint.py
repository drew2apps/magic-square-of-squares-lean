# Written by an AI model (ms), not read by a person.
# Z-basis of N = row space of the Gram matrix (symmetric), by python-flint's fmpz_mat.hnf(); saved for h1.py.
import sys, json, time
sys.path.insert(0, __import__('os').path.join(__import__('os').environ.get('MSS_WORKSPACE', '<workspace>'), 'flintenv/lib/python3.13/site-packages'))   # python-flint of the session's venv; not needed when it is installed
import flint
D = json.load(open("gram400.json")); M = D["M"]; n = len(M)
t = time.time()
Hm = flint.fmpz_mat(M).hnf()
rows = [[int(Hm[i, j]) for j in range(n)] for i in range(n)]
rows = [r for r in rows if any(r)]
print("rank", len(rows), "time %.1f s" % (time.time() - t), "max entry", max(abs(x) for r in rows for x in r))
json.dump(rows, open("N_basis.json", "w"))
