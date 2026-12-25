# Written with Claude (an AI model) for this project. Candidate data for proposed forged variants (tests a reading, not Lean).
import itertools,sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from reading import col, step, acol, mul, pw, cj, sub, sc, V, twoI
P=[(2,1),(3,2),(4,1)]
Kdeg=[[-1,0,-1,-1],[-1,0,-1,-1],[1,0,1,1]]
n=[step(P,Kdeg,a) for a in range(4)]
print('Kdeg steps',n,'E1',n[0]+n[1]-n[2]==0,'E2',n[0]-n[1]-n[3]==0,'(n4-2n1)%25 =',(n[3]-2*n[0])%25)
# F-C: single relation n_d - 2 n_0 = -n_c with K 0 c = 0, K 0 0, K 0 d nonzero; does conj(pi_0)^2 divide a_d - 2 a_0 ?
vs=list(itertools.product([-1,0,1],repeat=3)); found=0
for c,d in ((2,3),(3,2)):
  for cols in itertools.product(vs,repeat=4):
    if cols[c][0]!=0 or cols[0][0]==0 or cols[d][0]==0: continue
    K=[[cols[a][i] for a in range(4)] for i in range(3)]
    N=[step(P,K,a) for a in range(4)]
    if N[d]-2*N[0]!=-N[c]: continue
    z=sub(acol(P,K,0,d),sc(2,acol(P,K,0,0)))
    zz=mul(z,pw(P[0],2))
    pi_ok = (mul(z,pw(cj(P[0]),2))[0]%625==0 and mul(z,pw(cj(P[0]),2))[1]%625==0)
    conj_ok = zz[0]%625==0 and zz[1]%625==0
    found+=1
    if found<=3 or not conj_ok: 
        print('c,d',c,d,'K',K,'steps',N,'pi^2|z',pi_ok,'conj(pi)^2|z',conj_ok); 
        if not conj_ok: break
  else: continue
  break
print('instances examined',found)
