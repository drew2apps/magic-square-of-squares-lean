"""Written by an AI model (reviewer z20), not read by a person.

Negative tests for experiments/local_laws_and_pairings/note4/h2_check.py, run in this process with one forged function each
(the modules on disk are not changed):
  flip   : every 37th value of formula (2) (note2/closed_formula.closed) has its sign flipped
  oddcase: formula (2) with the odd-prime condition C = -A replaced by C = A (a plausible wrong derivation)
  sprime : S' (note2/isogeny_part.Sprime) loses one non-trivial element
  theta  : Theta (note2/isogeny_part.Theta) flips on every 5th call
Each must end with '# DIFFERS'.  Usage, from the repository root:  python3 -I <path>/z20_h2_negative.py   (about 10 s)"""
import sys, io, contextlib
from pathlib import Path
H2 = Path('experiments/local_laws_and_pairings/note4/h2_check.py').resolve()
SRC = H2.read_text()
ANCHOR = "IP = _load('isogeny_part', RP / 'note2' / 'isogeny_part.py')\n"
assert ANCHOR in SRC
HOOKS = {
 'flip': "_o=CF.closed;_c=[0]\ndef _f(*a):\n    _c[0]+=1; v=_o(*a)\n    return -v if (_c[0]%37==0 and v is not None) else v\nCF.closed=_f\n",
 'oddcase': ("def _f(A,C,dl,b_r,b_m):\n    b_s=CF.sqf(b_r*b_m); val=1\n    from sympy import factorint\n"
             "    for p in factorint(C*C-A*A):\n"
             "        if p==2:\n            if A%2==0: continue\n            if (C+A)%8==0: val*=CF.hil(dl,b_s,2)\n"
             "        elif (C-A)%p==0: val*=CF.hil(dl,b_s,p)\n"
             "    for p in set(factorint(abs(A*C)))|({2} if A%2==0 else set()):\n"
             "        if CF.issq(dl,p): val*=CF.hil(2*CF.psq(dl,p),b_r,p)\n"
             "        elif CF.issq(-dl,p): val*=CF.hil(-A,b_s,p)*CF.hil(-C,b_m,p)*CF.hil((A-C)*CF.psq(-dl,p),b_r,p)\n"
             "        else: return None\n    return val\nCF.closed=_f\n"),
 'sprime': "_o=IP.Sprime\ndef _f(A,C):\n    s=set(_o(A,C)); x=max(s, key=abs)\n    if len(s)>2: s.discard(x)\n    return s\nIP.Sprime=_f\n",
 'theta': "_o=IP.Theta;_c=[0]\ndef _f(*a):\n    _c[0]+=1; v=_o(*a)\n    return -v if _c[0]%5==0 else v\nIP.Theta=_f\n",
}
allok = True
for name, hook in HOOKS.items():
    g = {'__name__': '__main__', '__file__': str(H2)}
    buf = io.StringIO(); keep = list(sys.path)
    with contextlib.redirect_stdout(buf):
        exec(compile(SRC.replace(ANCHOR, ANCHOR + hook), str(H2), 'exec'), g)
    sys.path[:] = keep
    last = buf.getvalue().strip().splitlines()[-1]
    ok = last == '# DIFFERS'; allok &= ok
    print(name, '| refused' if ok else '| NOT REFUSED', '|', last)
print('# negative tests refused' if allok else '# NOT REFUSED')
