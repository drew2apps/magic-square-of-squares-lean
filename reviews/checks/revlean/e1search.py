# Written with Claude (an AI model) for this project. Tests the reviewer's reading (Python), not Lean:
# all K in {-1,0,1}^{3x4} with E1 and E2, for a few prime triples; which Lean hypotheses they meet.
import itertools, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reading import col, step  # noqa (reading.py re-runs its checks; fine)
vs=list(itertools.product([-1,0,1],repeat=3))
for P in ([(2,1),(3,2),(4,1)], [(1,2),(2,3),(1,4)], [(2,1),(5,2),(6,5)]):
    n={v:col(P,[[v[0]],[v[1]],[v[2]]],0)[1] for v in vs}
    sols=[]; deg=0; nondeg=0; hyp={'R_a_E1':0,'R_a_E2':0,'half_gauss':0,"half_gauss'":0,'R_b_E1':0}
    for c in itertools.product(vs,repeat=4):
        N=[n[x] for x in c]
        if N[0]+N[1]-N[2]==0 and N[0]-N[1]-N[3]==0:
            steps=[abs(x) for x in N]
            good = all(steps) and len(set(steps))==4
            if good: nondeg+=1
            else: deg+=1
            for j in range(3):
                K=[c[a][j] for a in range(4)]
                nz=lambda a: K[a]!=0
                if nz(0) and nz(1) and nz(2): hyp['R_a_E1']+=1
                if nz(0) and nz(1) and nz(3): hyp['R_a_E2']+=1
                if K[2]==0 and nz(0) and nz(3): hyp['half_gauss']+=1
                if K[3]==0 and nz(0) and nz(2): hyp["half_gauss'"]+=1
                if sum(1 for a in (0,1,2) if K[a]==0)==1: hyp['R_b_E1']+=1
            if len(sols)<3 and not good: sols.append((c,N))
    print(P,'E1&E2 solutions: degenerate',deg,'non-degenerate',nondeg,'hypotheses met (row-instances):',hyp)
    for s in sols: print('  e.g. columns',s[0],'steps',s[1])
