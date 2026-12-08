# Written with Claude (an AI model). rev010_B: for the Corollary F curves whose rank 0 rests on ellrank's
# Cassels-Tate step (Sel_2 dim 4 in my own descent), look for a Q-isogenous curve whose plain 2-Selmer bound is 0
# (ellrank s = 0, no pairing needed) -- rank is an isogeny invariant.
import json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
n_unconf = n_isog = n_fail = 0
for line in open('corF_check_out.jsonl'):
    x = json.loads(line)
    r, s = x['tau']; s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for c in x['curves']:
        if c['rank0'].startswith('UNCONF'):
            n_unconf += 1
            dd = c['d']
            E = pari.ellinit([0, dd*(a*a - b*b), 0, -dd*dd*a*a*b*b, 0])
            M = pari.ellisomat(E)
            curves = M[0]
            got = None
            for j in range(len(curves)):
                c0 = curves[j]
                while str(pari.type(c0[0])) == 't_VEC': c0 = c0[0]
                Ej = pari.ellinit([0, 0, 0, c0[0], c0[1]])
                rk = [int(t) for t in pari.ellrank(Ej)[:3]]
                if rk[1] == 0 and rk[2] == 0: got = (j, rk); break
            if got: n_isog += 1
            else: n_fail += 1
            print(x['tau'], dd, 'isogeny class size', len(curves), 'plain-2-descent rank 0 on isogenous curve:', got, flush=True)
print('unconfirmed curves', n_unconf, 'confirmed via isogenous curve with s=0:', n_isog, 'still unconfirmed:', n_fail)
