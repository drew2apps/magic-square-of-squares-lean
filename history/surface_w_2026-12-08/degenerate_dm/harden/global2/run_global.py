# Written with Claude (an AI model). Wrapper (push4_harden, step A(iii)): find a cubic point of H with the
# reviewer's recipe (copied: cubicpts.py), then the global test 8 Psi_c = avg g_oo + sum_p (rational) log p
# (copied: global2.py, PARI stack lowered to 1.4 GB). Read-only use of next/push3/review_r3c/*.gp.
import subprocess, sys, re
r, s = sys.argv[1], sys.argv[2]
out = subprocess.run(['python3','-I','cubicpts.py',r,s],capture_output=True,text=True,timeout=1200).stdout
print(out, flush=True)
line = [l for l in out.splitlines() if 'Qt=' in l][0]
Qt = line.split('Qt=')[1].split('|')[0].strip(); p = line.split('p=')[1].split('|')[0].strip()
import cypari2; P = cypari2.Pari(); P.allocatemem(10**8)
Ql = P(f'lift({Qt})'); d = P(f'my(q={Ql}); lcm(vector(poldegree(q,x)+1,k,denominator(content(polcoef(q,k-1,x)))))'); Qt = str(P(f'({Ql})*({d})')); print('Qt (integral):', Qt, flush=True)
res = subprocess.run(['python3','-I','global2.py',r,s,Qt,p],capture_output=True,text=True,timeout=2400)
print(res.stdout, res.stderr[-2000:], flush=True)
