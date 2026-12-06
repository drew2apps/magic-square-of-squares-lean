# Written by an AI model (Claude); not read by a person.
import pickle,itertools
rows=pickle.load(open('rows.pkl','rb'))
F=['p8','v','m','n','m-n','m+n','b']
def fmt(W):
    # elements as (d1,d2) symbolic: v bit -> 'p', u bit->'e' ; only nonzero
    out=[]
    for w in sorted(W):
        bits=format(w,'04b'); d1=('p' if bits[0]=='1' else '')+('e' if bits[1]=='1' else ''); d2=('p' if bits[2]=='1' else '')+('e' if bits[3]=='1' else '')
        out.append('(%s,%s)'%(d1 or '1',d2 or '1'))
    return ' '.join(out)
for where in ['m','n','m-n','m+n','b']:
    R=[(f,W) for w,f,W in rows if w==where]
    found=None
    for k in range(0,5):
        for sub in itertools.combinations([x for x in F],k):
            d={}
            ok=True
            for f,W in R:
                key=tuple(f[s] for s in sub)
                if d.setdefault(key,W)!=W: ok=False;break
            if ok: found=(sub,d);break
        if found: break
    print('==',where,len(R),found[0] if found else None)
    if found:
        for key,W in sorted(found[1].items()): print('  ',key,fmt(W))
