# Written with Claude (an AI model), R092: lib consolidation and program headers for release 0.9.2.
# Release 0.9.2 (R092): kept as run, except that the machine paths are now arguments (sys.argv); a record, see README.md.
import os, re, sys
SW = sys.argv[1].rstrip('/') + '/experiments/exceptional_locus/surface_w/'   # the repository
SRC = sys.argv[2].rstrip('/') + '/'   # the candidate's surface_w/
def rd(p): return open(SW + p, encoding='utf-8').read()
def wr(p, t): open(SW + p, 'w', encoding='utf-8').write(t)
def libline(p):
    up = '..' if p.count('/') == 1 else "'..', '.."  # depth below surface_w
    rel = ", '..'" if p.count('/') == 1 else ", '..', '..'"
    return "import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__))" + rel + ", 'lib'))\n"
def sub1(p, old, new):
    t = rd(p); assert t.count(old) == 1, (p, old[:40], t.count(old)); wr(p, t.replace(old, new))
# --- consolidation
sub1('fibres/fibres2.py', "def issq(n): return n>=0 and math.isqrt(n)**2==n\n", libline('fibres/fibres2.py') + "from swlib import issq\n")
sub1('search/census/exact1.py', "def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])\n", libline('search/census/exact1.py') + "from swlib import gmul, issq\n")
sub1('search/census/exact1.py', "def issq(n): return n >= 0 and math.isqrt(n)**2 == n\n", "")
for p in ['search/search_W.py', 'search/search_W2.py']:
    sub1(p, "def issq(v):\n    w=np.sqrt(v.astype(np.float64)).astype(np.int64)\n    return (v>=0)&((w*w==v)|((w+1)*(w+1)==v)|((w-1)*(w-1)==v))\n",
         libline(p) + "from swlib import issq_np as issq\n")
EX = "def exact(rr,ss,p,q):\n    x,y=rr*p-ss*q, rr*q+ss*p; x2,y2=rr*p+ss*q, ss*p-rr*q\n    N=(rr*rr+ss*ss)*(p*p+q*q); I1=4*x*y*(x*x-y*y); I2=4*x2*y2*(x2*x2-y2*y2)\n    if I1==0 or I2==0 or I1==I2 or I1==-I2: return False\n    return all(v>=0 and isqrt(v)**2==v for v in (4*N*N+2*(I1+I2),4*N*N-2*(I1+I2),4*N*N+2*(I1-I2),4*N*N-2*(I1-I2)))\n"
for p in ['search/search_W3.py', 'search/search_W3ctl.py']:
    sub1(p, EX, libline(p) + "from swlib import w_exact as exact\n")
sub1('congruent/thm1d_verify.py', "def core(n): return int(pari.core(abs(n)))\n", libline('congruent/thm1d_verify.py') + "from swlib import core, gmul\n")
sub1('congruent/thm1d_verify.py', "def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])\n", "")
sub1('search/census/mwsearch.py', "def core(n): return int(pari.core(abs(int(n))))\n", libline('search/census/mwsearch.py') + "from swlib import core\n")
sub1('corner_law/twist_sel.py', "def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])\n", libline('corner_law/twist_sel.py') + "from swlib import gmul\n")
for p in ['reduction/check_reduction.py', 'reduction/verify.py']:
    sub1(p, "def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])\n", libline(p) + "from swlib import gmul as mul\n")
# check2.py merged into check_reduction.py (it exec()ed pieces of check_reduction.py; now one program, two tests)
c2 = open(SRC + 'reduction/check2.py', encoding='utf-8').read().split('\n')
body = '\n'.join(l for l in c2[1:] if not l.startswith('exec(open('))
t = rd('reduction/check_reduction.py').rstrip('\n')
wr('reduction/check_reduction.py', t + "\n\n# Second test (until 0.9.2 the separate program check2.py): the same, now with the constraint of a real square,\n# N(a') = N(b') = e^2.\n" + body.lstrip('\n'))
print('ok')
