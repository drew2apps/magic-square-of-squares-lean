# REV-LR78: extract per-class certificate shape from the class files (data only).
import re, sys, glob, json, os
D = sys.argv[1]
out = {}
for f in sorted(glob.glob(D + '/C*.lean')):
    b = os.path.basename(f)
    m = re.fullmatch(r'C(\d+)_(\d+)\.lean', b)
    if not m: continue
    s = open(f).read()
    c = s[s.index('def c : RCert'):]
    c = c[:c.index('\n\n')]
    e2 = int(re.search(r'e₂ := (-?\d+)', c).group(1)); e3 = int(re.search(r'e₃ := (-?\d+)', c).group(1))
    good = re.search(r'good := \[(.*?)\]\n', c).group(1)
    ng = len(re.findall(r'\((-?\d+), (-?\d+)\)', good))
    tor = re.search(r'def tor : List \(ℤ × ℤ\) := \[(.*?)\]', s).group(1)
    reps = re.search(r'def reps : List \(ℤ × ℤ\) := \[(.*?)\]', s).group(1)
    fin = re.search(r'theorem finrank_\d+_\d+ : Module\.finrank ℤ \(curve \((-?\d+)\) \((-?\d+)\)\)\.Point = 0', s)
    out[f'{m.group(1)}_{m.group(2)}'] = dict(m=int(m.group(1)), n=int(m.group(2)), e2=e2, e3=e3, ngood=ng,
        ntor=len(re.findall(r'\((-?\d+), (-?\d+)\)', tor)), nreps=len(re.findall(r'\((-?\d+), (-?\d+)\)', reps)),
        fin=(int(fin.group(1)), int(fin.group(2))))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k, v in out.items(): print(k, v)
