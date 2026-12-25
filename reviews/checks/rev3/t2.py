# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 2: enumeration of patterns from the definitions
from itertools import product, permutations
import json, sys
from fractions import Fraction
from math import gcd
def rows(lemma=True):
    R=[]
    for r in product((-1,0,1),repeat=4):
        if r==(0,0,0,0): continue
        if lemma and r.count(0)>1: continue
        R.append(r)
    return R
def cols(K): return [tuple(K[j][a] for j in range(3)) for a in range(4)]
def ok(K):
    C=cols(K); seen=set()
    for c in C:
        if c==(0,0,0): return False
        key=max(c,tuple(-x for x in c))
        if key in seen: return False
        seen.add(key)
    return True
def s_(K): return tuple((r[1],r[0],r[2],-r[3]) for r in K)
def t_(K): return tuple((r[0],-r[1],r[3],r[2]) for r in K)
def images(K):
    out=set()
    # column group <s,t>
    G=[K]; seen={K}
    while G:
        X=G.pop()
        for f in (s_,t_):
            Y=f(X)
            if Y not in seen: seen.add(Y); G.append(Y)
    for X in seen:
        for perm in permutations(range(3)):
            for sg in product((1,-1),repeat=3):
                out.add(tuple(tuple(sg[i]*x for x in X[perm[i]]) for i in range(3)))
    return out, len(seen)
def rank(K):
    import sympy
    return sympy.Matrix(K).rank()
def enum(lemma=True):
    R=rows(lemma); mats=[]
    for K in product(R,repeat=3):
        if ok(K): mats.append(tuple(K))
    return R,mats
def orbits(mats):
    S=set(mats); orbs=[]; 
    while S:
        K=min(S); O,_=images(K); O&=set(mats) if False else O
        orbs.append(min(O)); S-=O
    return orbs
if __name__=='__main__':
    R,mats=enum(True); print('rows',len(R),'matrices',len(mats))
    _,gs=images(mats[0]); print('|<s,t>|=',gs)
    orbs=orbits(mats); print('orbits',len(orbs))
    import sympy
    rk={}
    for K in orbs: rk.setdefault(sympy.Matrix(K).rank(),[]).append(K)
    print({k:len(v) for k,v in rk.items()})
    json.dump({'orbits':[list(map(list,K)) for K in orbs]},open('orbs.json','w'))
    # supports
    sup={}
    for K in mats:
        key=frozenset(max(c,tuple(-x for x in c)) for c in cols(K))
        sup[key]=K
    print('supports',len(sup),'rank2 supports',sum(1 for K in sup.values() if sympy.Matrix(K).rank()==2), '177*4!*2^4=',177*24*16)
    R2,m2=enum(False); print('without row lemma: rows',len(R2),'matrices',len(m2))
    print('orbits without lemma',len(orbits(m2)))
