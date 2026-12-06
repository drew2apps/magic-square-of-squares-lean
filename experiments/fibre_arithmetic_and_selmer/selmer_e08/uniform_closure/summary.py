# Written by an AI model (Claude); not read by a person.
# Share of admissible ratios closed by 2-descent (ellrank upper bound 0) on at least one of E08, ELU, E', E''.
# Run: python3 -I -B summary.py   (from this folder)
import ast
redo={}
for l in open('redo.out'):
    p=l.split()
    if len(p)==4 and p[3].isdigit() and int(p[3])<98: redo[(int(p[0]),int(p[1]),int(p[2]))]=int(p[3])
def load(f):
    rows=[]
    for l in open(f):
        if not l[0].isdigit(): continue
        p=l.split(None,2); m,n=int(p[0]),int(p[1]); r=list(ast.literal_eval(p[2]))
        for i in range(4):
            if r[i]==99 and (m,n,i+1) in redo: r[i]=redo[(m,n,i+1)]
        rows.append(r)
    return rows
print("source, ratios, closed (some bound 0), undecided (a run failed, no bound 0 known), not closed, share range")
for f,lab in [('selscan.out','all admissible m<60'),('selsamp3.out','random m in [1e3,2e3)'),('selsamp4.out','random m in [1e4,2e4)'),('selsamp5.out','random m in [1e5,2e5)')]:
    R=load(f); N=len(R)
    c=sum(0 in r for r in R); u=sum((0 not in r) and (99 in r) for r in R)
    print(lab,N,c,u,N-c-u,"%.2f-%.2f"%(c/N,(c+u)/N))
