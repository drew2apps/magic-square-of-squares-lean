# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 3: rank-2 orbits: K = B*C and the real-circle claim
import json, sympy
from itertools import permutations, product
orbs=[tuple(map(tuple,K)) for K in json.load(open('orbs.json'))['orbits']]
r2=[K for K in orbs if sympy.Matrix(K).rank()==2]
print('rank-2 orbits',len(r2))
V=[(1,1),(1,-1),(1,0),(0,1)]
arrs=set(); fac=0
for K in r2:
    found=[]
    for perm in permutations(range(4)):
        for sg in product((1,-1),repeat=4):
            C=[[sg[a]*V[perm[a]][i] for a in range(4)] for i in range(2)]
            Cm=sympy.Matrix(C); Km=sympy.Matrix(K)
            # solve B*C=K, B 3x2: use columns where C has (1,0),(0,1) up to sign
            a0=[a for a in range(4) if V[perm[a]]==(1,0)][0]; a1=[a for a in range(4) if V[perm[a]]==(0,1)][0]
            B=sympy.Matrix([[K[j][a0]*sg[a0],K[j][a1]*sg[a1]] for j in range(3)])
            if B*Cm==Km: found.append(tuple(map(tuple,C)))
    if found: fac+=1
    for C in found: arrs.add(C)
print('factorised',fac,'of',len(r2),'; distinct signed arrangements C',len(arrs))
json.dump([list(map(list,C)) for C in arrs],open('arr.json','w'))
