# Written with Claude (an AI model). Driver for r_boxK.gp: all alpha with |a|,|b| <= K, all T in E[2].
import cypari2, sys, json, time
pari = cypari2.Pari(); pari.allocatemem(8*10**9)
pari('read("r_boxK.gp")')
K = int(sys.argv[1]); out = []; t0 = time.time()
pari('G = fwdK(J, 1); iG = mulIK(G); TT = [[0],[0,0],[2*J*NN,0],[-2*J*NN,0]]')
pari(f'MA = vector({2*K+1}); MB = vector({2*K+1}); MA[{K+1}] = [0]; MB[{K+1}] = [0];')
pari(f'for(k=1,{K}, MA[{K+1}+k] = addK(MA[{K}+k], G); MA[{K+1}-k] = negK(MA[{K+1}+k]); MB[{K+1}+k] = addK(MB[{K}+k], iG); MB[{K+1}-k] = negK(MB[{K+1}+k]))')
log = open(f'boxK{K}.log', 'w')
for a in range(-K, K+1):
    for b in range(-K, K+1):
        pari(f'BP = addK(MA[{a+K+1}], MB[{b+K+1}])')
        for j in range(4):
            pari(f'PP = addK(BP, TT[{j+1}]); XR = xDK(PP); NC = normcheck(XR)')
            im_zero = bool(pari('NC[2] == 0'))
            if bool(pari('NC[1] == 0')) and im_zero:
                rec = dict(a=a, b=b, T=j, real_identically=True)
            else:
                deg = int(pari('poldegree(NC[1], tt)'))
                roots = [str(z) for z in pari('nfroots(, NC[1])')]
                gt1 = [z for z in roots if pari(f'{z} > 1')]
                rec = dict(a=a, b=b, T=j, real_identically=False, imag_part_zero=im_zero, deg=deg, rat_roots=roots, rat_roots_gt1=gt1)
            out.append(rec); log.write(json.dumps(rec) + '\n'); log.flush()
    print('a =', a, 'done', round(time.time()-t0,1), 's', flush=True)
ident = [(r['a'], r['b'], r['T']) for r in out if r['real_identically']]
bad = [(r['a'], r['b'], r['T'], r['rat_roots_gt1']) for r in out if not r['real_identically'] and r['rat_roots_gt1']]
imnz = [(r['a'], r['b'], r['T']) for r in out if not r['real_identically'] and not r['imag_part_zero']]
summary = dict(K=K, cases=len(out), identically_real=ident, with_rational_root_gt1=bad, imag_nonzero=imnz,
               maxdeg=max([r.get('deg',0) for r in out]), seconds=round(time.time()-t0,1))
print(summary); json.dump(summary, open(f'boxK{K}_summary.json','w'), indent=1)
