# Written with Claude (an AI model). Tier D. H1 kill test: the Fermat-style descent of (*) alone lands on
# D: y^2 = s1^2 U^4 - s2^2 V^4 (U = sigma, V = conj(sigma) treated as independent). Find the first non-trivial
# rational points of D (U V != 0) for tau in T' with rank E_m > 0, by PARI hyperellratpoints on y^2 = s1^2 x^4 - s2^2.
import sys, json
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
x = pari('x')
Em = json.load(open('step4_Em_T300.json'))
done = 0
for k, v in Em.items():
    r, s = map(int, k.split(','))
    if v['rankEm'][0] == 0: continue
    s1, s2 = r*r - s*s, 2*r*s
    pts = pari.hyperellratpoints(s1**2 * x**4 - s2**2, 3000)
    nt = [(str(P[0]), str(P[1])) for P in pts if P[0] != 0]
    print((r, s), 'rank E_m', v['rankEm'], 'non-trivial points of D(Q) with |num|,|den| <= 3000:', nt[:4])
    done += 1
    if done >= 6: break
