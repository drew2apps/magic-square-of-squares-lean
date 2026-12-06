"""Written by an AI model (reviewer z20), not read by a person.

Negative tests for experiments/local_laws_and_pairings/explore_rev/rank0.py: the script is run four times in this process,
each time with one forged behaviour of the engine wrapped around the repository's explore3/cassels.py (the modules
themselves are not changed):
  none  : the 50th pairing call returns None (a failed evaluation)       -> must print 'undecided 1' and '# DIFFERS'
  zero  : the 50th pairing call returns 0 (not +-1)                       -> must print 'error 1' and '# DIFFERS'
  flip  : calls 50-60 return the opposite sign (a silent wrong value)     -> '# DIFFERS' only through the recorded counts
  pfact : one factorisation is truncated as in primes_of's timeout branch -> '# DIFFERS' (and STATS['partial_factor'] = 1)
Usage, from the repository root:  python3 -I <path>/z20_rank0_negative.py     (about 60 s)
Last line: '# negative tests refused' or '# NOT REFUSED'."""
import sys, io, contextlib
from pathlib import Path

RANK0 = Path('experiments/local_laws_and_pairings/explore_rev/rank0.py').resolve()
SRC = RANK0.read_text()
ANCHOR = "SL = _load('sel', RP / 'explore3' / 'sel.py')\n"
assert ANCHOR in SRC
HOOKS = {
    'none': "_o=CS.cassels;_c=[0]\ndef _f(*a,**k):\n    _c[0]+=1; v,i=_o(*a,**k)\n    return (None,{'fail':'forged'}) if _c[0]==50 else (v,i)\nCS.cassels=_f\n",
    'zero': "_o=CS.cassels;_c=[0]\ndef _f(*a,**k):\n    _c[0]+=1; v,i=_o(*a,**k)\n    return (0,{}) if _c[0]==50 else (v,i)\nCS.cassels=_f\n",
    'flip': "_o=CS.cassels;_c=[0]\ndef _f(*a,**k):\n    _c[0]+=1; v,i=_o(*a,**k)\n    return (-v,i) if 50<=_c[0]<=60 else (v,i)\nCS.cassels=_f\n",
    'pfact': ("_o=CS.primes_of;_d=[0]\ndef _f(n,tmo=20):\n    s=_o(n,tmo); n=abs(int(n))\n"
              "    if not _d[0] and n>10**6 and any(q>50 for q in s):\n"
              "        _d[0]=1; CS.STATS['partial_factor']+=1; s=set(q for q in s if q<50); CS._fcache[n]=s\n"
              "    return s\nCS.primes_of=_f\n"),
}
WANT = {'none': ['undecided 1 '], 'zero': ['error 1 '], 'flip': [], 'pfact': []}
allok = True
for name, hook in HOOKS.items():
    g = {'__name__': '__main__', '__file__': str(RANK0)}
    buf = io.StringIO()
    keep = list(sys.path)
    with contextlib.redirect_stdout(buf):
        exec(compile(SRC.replace(ANCHOR, ANCHOR + hook), str(RANK0), 'exec'), g)
    sys.path[:] = keep
    out = buf.getvalue()
    last = out.strip().splitlines()[-1]
    ok = (last == '# DIFFERS') and all(w in out for w in WANT[name])
    if name == 'pfact':
        ok = ok and g['CS'].STATS['partial_factor'] == 1
    allok &= ok
    nd = [l for l in out.splitlines() if l.startswith('nd ')][0]
    print(name, '| refused' if ok else '| NOT REFUSED', '|', nd[:80], '|', last)
print('# negative tests refused' if allok else '# NOT REFUSED')
