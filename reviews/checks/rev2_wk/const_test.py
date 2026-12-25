# Stress test of local constancy (the only quoted property the chain needs besides Hilbert reciprocity):
# for C4_d curves, 6 random local points of C_A per place; product over i of (H_i(P), b_i)_v must not vary.
import sys; sys.path.insert(0,"<workspace>/conductor/next/rev2_wk")
import json, random
from cas import *
random.seed(9)
L=[json.loads(x) for x in open('c4d_neg.jsonl') if x.startswith('{')]
random.shuffle(L); nonconst=0; npl=0; ok=0
for r in L[:40]:
    m=r['m']; k=r['k']; e=[0,m,-m]
    val,info=pairing(e,(1,k,k),(k,k,1),reps=6)
    if val is None and info[0]=='nonconst': nonconst+=1; print('NONCONST',r,info)
    elif val is not None: ok+=1; npl+=len(info); assert val==r['pred']
print('curves',ok+nonconst,'constant on all places',ok,'places',npl,'nonconst',nonconst)
