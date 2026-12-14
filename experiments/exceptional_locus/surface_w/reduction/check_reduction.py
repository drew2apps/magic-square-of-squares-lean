# Written with Claude (an AI model). Checks: for edges z2+i z8 = (1+i)a', z4+i z6 = (1+i)b' with N(a')=N(b'),
# the edge ratios (z2+z4):(z8+z6) and (z2+z4):(z8-z6) obey "m^2+n^2 is a square or twice a square" for both
# exactly when a' and b' are, up to units, (1+i)^k and a common integer, Gaussian squares.
# Release 0.9.2 (R092): random tests of the reduction: for edges (1+i)a', (1+i)b' with N(a') = N(b'), both edge ratios
# obey the corner law exactly when a', b' are Gaussian squares up to units (first test: any a', b'; second test, until
# 0.9.2 the program check2.py: with N(a') a square). Supports the LEDGER row "The surface W and its fibres" (section
# "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import random, math
from math import gcd, isqrt
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import gmul as mul
def conj(a): return (a[0],-a[1])
def sqtype(N):
    r=isqrt(N)
    if r*r==N: return True
    return N%2==0 and isqrt(N//2)**2==N//2
def ratio_ok(A,B):
    g=gcd(abs(A),abs(B))
    if A==0 or B==0: return None
    m,n=abs(A)//g,abs(B)//g
    return sqtype(m*m+n*n)
def gsq_upto(z):  # is z = unit*(1+i)^k*integer*square in Z[i]? brute force via factor of norm small
    x,y=z
    g=gcd(abs(x),abs(y)); x//=g; y//=g
    # strip (1+i)
    while (x+y)%2==0 and (x,y)!=(0,0):
        x,y=(x+y)//2,(y-x)//2
    N=x*x+y*y
    if isqrt(N)**2!=N: return False
    return True   # primitive odd: N square <=> z unit*square
random.seed(1); bad=0; tot=0
for _ in range(20000):
    g=(random.randint(-40,40),random.randint(-40,40)); rho=(random.randint(-40,40),random.randint(-40,40))
    if rho==(0,0) or g==(0,0): continue
    a=mul(g,rho); b=mul(g,conj(rho))
    al=mul((1,1),a); be=mul((1,1),b)
    z2,z8=al; z4,z6=be
    r1=ratio_ok(z2+z4,z8+z6); r2=ratio_ok(z2+z4,z8-z6)
    if r1 is None or r2 is None: continue
    pred=gsq_upto(a) and gsq_upto(b)
    tot+=1; bad+= (pred != (r1 and r2))
print("cases",tot,"mismatches",bad)

def gdivmod(a,b):
    N=b[0]**2+b[1]**2; num=mul(a,conj(b))
    q=( (2*num[0]+N)//(2*N), (2*num[1]+N)//(2*N) )
    r=(a[0]-mul(q,b)[0], a[1]-mul(q,b)[1]); return q,r
def ggcd(a,b):
    while b!=(0,0): a,b=b,gdivmod(a,b)[1]
    return a
def gdiv(a,b):
    q,r=gdivmod(a,b); assert r==(0,0); return q
random.seed(1); bad=[0,0]; tot=0
for _ in range(20000):
    g=(random.randint(-40,40),random.randint(-40,40)); rho=(random.randint(-40,40),random.randint(-40,40))
    if rho==(0,0) or g==(0,0): continue
    a=mul(g,rho); b=mul(g,conj(rho))
    z2,z8=mul((1,1),a); z4,z6=mul((1,1),b)
    r1=ratio_ok(z2+z4,z8+z6); r2=ratio_ok(z2+z4,z8-z6)
    if r1 is None or r2 is None: continue
    rho_c=gdiv(a,ggcd(a,b))            # canonical difference-angle element
    gp=gdiv(a,ggcd(a,conj(b)))         # canonical sum-angle element
    tot+=1
    bad[0]+= (gsq_upto(rho_c)!=r1); bad[1]+= (gsq_upto(gp)!=r2)
print("canonical: cases",tot,"mismatch diff-angle",bad[0],"sum-angle",bad[1])

# Second test (until 0.9.2 the separate program check2.py): the same, now with the constraint of a real square,
# N(a') = N(b') = e^2.
random.seed(7); tot=0; bad=[0,0,0]
while tot<20000:
    g=(random.randint(-60,60),random.randint(-60,60)); rho=(random.randint(-60,60),random.randint(-60,60))
    if rho==(0,0) or g==(0,0): continue
    a=mul(g,rho); b=mul(g,conj(rho)); Na=a[0]**2+a[1]**2
    if isqrt(Na)**2!=Na: continue
    z2,z8=mul((1,1),a); z4,z6=mul((1,1),b)
    r1=ratio_ok(z2+z4,z8+z6); r2=ratio_ok(z2+z4,z8-z6)
    if r1 is None or r2 is None: continue
    tot+=1
    rc=gdiv(a,ggcd(a,b)); gp=gdiv(a,ggcd(a,conj(b)))
    bad[0]+=(gsq_upto(rc)!=r1); bad[1]+=(gsq_upto(gp)!=r2)
    bad[2]+=((gsq_upto(a) and gsq_upto(b))!=(r1 and r2))
print("cases",tot,"mismatch: diff-angle",bad[0],"sum-angle",bad[1],"both <=> a',b' Gaussian squares",bad[2])
