# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1). Produce PARI's ECPP certificate of q_alpha and save it as JSON.
# Usage: python3 -I -B gen_cert.py <modp_classes.txt> <out.json>
import sys, json, math, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
Qp = sorted({int(l.split()[0]) for l in open(sys.argv[1])})
M = math.prod(Qp); A = 1 + 187 * 8 * M; B = 8 * M; q = A * A + B * B
t0 = time.time(); cert = pari.primecert(q); dt = time.time() - t0
rows = []
for c in cert:
    N, t, s, a4, P = c
    rows.append({'N': str(int(N)), 't': str(int(t)), 's': str(int(s)), 'a4': str(int(a4)),
                 'P': [str(int(P[0])), str(int(P[1]))]})
json.dump({'q': str(q), 'steps': rows, 'pari_version': str(pari.version()),
           'primecertisvalid': int(pari.primecertisvalid(cert)), 'seconds': round(dt, 1)}, open(sys.argv[2], 'w'), indent=1)
print('steps', len(rows), 'pari primecertisvalid', int(pari.primecertisvalid(cert)), 'time', round(dt, 1), 's', pari.version())
