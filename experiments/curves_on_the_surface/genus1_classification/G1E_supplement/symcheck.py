"""Check the two symmetries of the nine tensors on A_k = W_k Q_k:
   x<->y:        A_{24-k}(x,y) = A_k(y,x)
   (x,y)->(-x,-y): A_k(-x,-y) = A_k(x,y)"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minors as M
names,T=M.load_tensors(sys.argv[1])
def pmul(a,b):
    r={}
    for (i,j),c in a.items():
        for (k,l),d in b.items():
            r[(i+k,j+l)]=r.get((i+k,j+l),0)+c*d
    return {k:v for k,v in r.items() if v}
def ppow(a,n):
    r={(0,0):1}
    for _ in range(n): r=pmul(r,a)
    return r
X={(3,0):1,(1,0):-1}; Y={(0,3):1,(0,1):-1}
Wk=[pmul(ppow(X,12-k//2), ppow(Y,12-(24-k)//2)) for k in range(25)]
for n,qk in zip(names,T):
    A=[pmul(Wk[k],qk[k]) for k in range(25)]
    s1=all({(j,i):c for (i,j),c in A[k].items()}==A[24-k] for k in range(25))
    s2=all(all(((-1)**(i+j))*c==c for (i,j),c in A[k].items()) for k in range(25))
    print(n,'swap',s1,'neg',s2)
