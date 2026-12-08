# Written with Claude (an AI model). Same test, now with the constraint of a real square: N(a') = N(b') = e^2.
exec(open('check_reduction.py').read().split("random.seed(1); bad=0")[0])
exec("def gdivmod"+open('check_reduction.py').read().split("def gdivmod")[1].split("random.seed")[0])
import random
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
