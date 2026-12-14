# Written with Claude (an AI model). Rebuild each hit as a 3x3 array of integers, check it is a magic square of squares, classify.
# Release 0.9.2 (R092): rebuilds each hit of search_W.py as a 3x3 array of integers, checks it is a magic square of
# squares and classifies it (all degenerate). Supports the LEDGER row "The surface W and its fibres" (section "The
# surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json, sys
from math import isqrt
from collections import Counter
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import gmul as mul
def build(r,s,p,q):
    G=mul((r,s),(p,q)); G2=mul((r,s),(p,-q))
    z2,z8=mul((1,1),mul(G,G)); z4,z6=mul((1,1),mul(G2,G2))
    E=((r*r+s*s)*(p*p+q*q))**2
    A2,A8,A4,A6=z2*z2,z8*z8,z4*z4,z6*z6
    assert A2+A8==2*E and A4+A6==2*E
    a=(A8-A2+A6-A4); b=(A8-A2-A6+A4)            # times 4
    sq=[4*E+a,4*(E)-0,0]                          # placeholder
    # Lucas form with all entries times 4: [4E+a', 4E-a'-b', 4E+b'; ...] where a'=a/4*4=a
    a_,b_=a//1,b//1
    M=[[4*E+a_//1 if False else None]]
    # entries x4: corners 4E±a/1? a here is 4*a_true, so corner = 4E ± a (times 4)
    c1,c9,c3,c7=4*E+a,4*E-a,4*E+b,4*E-b
    e2,e8,e4,e6=4*A2,4*A8,4*A4,4*A6
    grid=[[c1,e2,c3],[e4,4*E,e6],[c7,e8,c9]]
    return grid
def classify(grid):
    flat=[v for row in grid for v in row]
    S=sum(grid[0])
    lines=[grid[0],grid[1],grid[2],[g[0] for g in grid],[g[1] for g in grid],[g[2] for g in grid],
           [grid[0][0],grid[1][1],grid[2][2]],[grid[0][2],grid[1][1],grid[2][0]]]
    magic=all(sum(l)==S for l in lines)
    squares=all(v>=0 and isqrt(v)**2==v for v in flat)
    return magic,squares,len(set(flat)),min(flat)==0
hits=json.load(open(sys.argv[1]))
cnt=Counter(); nondeg=[]
for h in hits:
    g=build(*h); m,sq,d,z=classify(g)
    cnt[(m,sq,d,z)]+=1
    if m and sq and d>=9: nondeg.append((h,g))
print(sorted(cnt.items(),key=lambda t:-t[1])[:12]); print("non-degenerate (9 distinct):",len(nondeg))
for h,g in nondeg[:5]: print(h,g)
