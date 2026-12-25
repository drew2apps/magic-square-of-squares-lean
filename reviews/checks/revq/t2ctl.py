# Written with Claude (an AI model) for this project. REVQ task 2 controls (imports t2 functions by exec of its head).
import random
src=open('t2.py').read().split('Ks=[')[0]
exec(src)
random.seed(5); bad=0; n=0
for _ in range(3000):
    x=(random.randint(-500,500),random.randint(-500,500)); y=(random.randint(-50,50),random.randint(-50,50))
    if x==(0,0) or y==(0,0): continue
    for v in (2,3,7,5,13,29):
        a=cls(x,v); b=cls(gmul(x,gmul(y,y)),v)
        if a is None or b is None: continue
        n+=1; bad+= (a!=b)
# and a non-square must differ: x vs x*nonsquare unit
print('square-invariance tests',n,'mismatches',bad)
# distinguish: count distinct classes of K_v*/K_v*^2 found among random elements (expect 16 at 2? |K2*/K2*^2| = 2^(2+2)=16; inert q: 4; split: 16)
for v in (2,3,13):
    s=set()
    for _ in range(4000):
        x=(random.randint(-500,500),random.randint(-500,500))
        if x!=(0,0):
            c=cls(x,v)
            if c is not None: s.add(c)
    print('place',v,'classes seen',len(s))
