"""Written by an AI model (g2), not read by a person.
Driver: for each configuration, try exact verifiers over Q in order (verify3 [pair-class parametrisation],
verify [q-unknowns], verify2 [phi unknowns]) each in a subprocess with a time limit; record the first verdict.
A verdict obtained by any of them is exact (each is a sound formulation; they share only configs.AV and g2lib).
usage: portfolio.py d configs.json timeout_s out.txt [first last] [methods]"""
import sys, json, subprocess, time
d = int(sys.argv[1]); fn = sys.argv[2]; T = int(sys.argv[3]); out = sys.argv[4]
data = json.load(open(fn))
first = int(sys.argv[5]) if len(sys.argv) > 5 else 0
last = int(sys.argv[6]) if len(sys.argv) > 6 else len(data) - 1
methods = sys.argv[7].split(',') if len(sys.argv) > 7 else ['verify3', 'verify', 'verify2']
done = set()
try:
    for line in open(out):
        if line.startswith('config '): done.add(int(line.split()[1]))
except FileNotFoundError:
    open(out, 'w').write('Written by an AI model (g2), not read by a person. portfolio.py d=%d %s T=%d\n' % (d, fn, T))
for k in range(first, last + 1):
    if k in done: continue
    res = None
    for m in methods:
        t0 = time.time()
        try:
            p = subprocess.run(['nice', '-n', '10', 'python3', m + '.py', str(d), fn, str(k)], capture_output=True,
                               text=True, timeout=T)
            lines = [l for l in p.stdout.splitlines() if l.startswith('config ')]
            if lines:
                res = '%s via %s [%.0f s]' % (lines[0].split(': ', 1)[1].split('  [')[0].strip(), m, time.time() - t0)
                break
        except subprocess.TimeoutExpired:
            continue
    with open(out, 'a') as f:
        f.write('config %d %s: %s\n' % (k, data[k][1], res or 'TIMEOUT (all methods)'))
