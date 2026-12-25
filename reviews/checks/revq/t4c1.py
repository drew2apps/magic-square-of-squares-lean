# Written with Claude (an AI model) for this project. REVQ: run the cell exhaustion with larger caps.
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4cells import run
from t4pt import flag
pi=(int(sys.argv[1]),int(sys.argv[2])); D=int(sys.argv[3])
t0=time.time(); r=run(pi,D,maxcells=6*10**6)
print(pi,(pi[0]%8,pi[1]%8),'flag',flag(pi),'depth',D,r,'%.1fs'%(time.time()-t0),flush=True)
