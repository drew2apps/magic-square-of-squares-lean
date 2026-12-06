# Written by an AI model (X8), not read by a person.
import json, sys
from collections import defaultdict
from sympy import isprime
rows=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]
M=int(sys.argv[2]) if len(sys.argv)>2 else 16
def pr(x): return x==1 or isprime(x)
tab=defaultdict(set); cnt=0
for d in rows:
    if pr(d['a']) and pr(d['b']) and pr(d['k']):
        cnt+=1
        r,s=d['r'],d['s']
        tab[(r%M,s%M)].add((d['selE'],d['selT']))
print("a,b,k prime or 1:",cnt, "classes:",len(tab))
amb=[(k,v) for k,v in tab.items() if len(v)>1]
print("ambiguous classes:",len(amb), amb[:10])
for k,v in sorted(tab.items()): print(k,sorted(v))
