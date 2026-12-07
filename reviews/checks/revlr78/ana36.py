# REV-LR78: analytic rank of the 36 census curves (and L(E,1) value), PARI ellanalyticrank.
import json, sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
cert = json.load(open(sys.argv[1]))
for k, v in sorted(cert.items(), key=lambda kv: int(pari.ellglobalred(pari.ellinit([0, kv[1]['m']**4 + kv[1]['n']**4, 0, kv[1]['m']**4 * kv[1]['n']**4, 0]))[0])):
    m, n = v['m'], v['n']
    t0 = time.time()
    E = pari.ellinit([0, m**4 + n**4, 0, m**4 * n**4, 0])
    a = pari.ellanalyticrank(E)
    print(k, int(a[0]), str(pari.precision(a[1], 10)), round(time.time() - t0, 1), flush=True)
print('DONE')
