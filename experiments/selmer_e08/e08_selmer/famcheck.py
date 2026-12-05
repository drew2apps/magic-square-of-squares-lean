# Written by an AI model (Claude); not read by a person.
import sys; sys.path.insert(0,'.')
from sympy import isprime, factorint, primerange
fam=[]
for p in primerange(3,200000):
    q=p*p+4
    if not isprime(q): continue
    s1=[s for s in factorint(p*p-4) if s%4==1]
    if len(s1)==1 and s1[0]%8==5: fam.append(p)
print('family size p<2e5:',len(fam),' p<=1000:',sum(1 for p in fam if p<=1000),' first:',fam[:12])
open('fam_p.txt','w').write('\n'.join(map(str,fam)))
