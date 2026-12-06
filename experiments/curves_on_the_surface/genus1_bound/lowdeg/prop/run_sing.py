"""Written by an AI model (g1f), not read by a person.
Singular (passagemath's binary, a third computer-algebra program after Magma and SymPy) on the quintic systems:
  mode prop: gen_prop.py's strengthened system for every class of configs_d5all_v3.json (48) and for REFG1B's 9;
  mode raw:  G1C's plain system (no derived orders) for the given indices.
Each run: Singular -q, time limit, memory cap; verdict = 'unit ideal: 1' printed by the script.
usage: python3 run_sing.py prop|raw JSON TAG [indices]  > out.txt"""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get('SINGULAR') or __import__('shutil').which('Singular') or '/usr/local/lib/python3.13/dist-packages/sage_wheels/bin/Singular'  # i20
mode, fn, tag = sys.argv[1], sys.argv[2], sys.argv[3]
cfgs = json.load(open(fn))['configs']
idx = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(cfgs))
sys.path.insert(0, HERE)
import gen_prop
os.makedirs(os.path.join(HERE, 'sing'), exist_ok=True)  # i20: the folder is not in the repository
print('Written by an AI model (g1f), not read by a person. Output of run_sing.py %s %s.' % (mode, os.path.basename(fn)), flush=True)
for k in idx:
    _, imgs, odds, o = gen_prop.setup(cfgs[k])
    if mode == 'prop' and any(sum(o[c]) > 5 for c in gen_prop.CELLS):
        print('%s config %d: derived orders exceed 5 on line(s) %s: that form vanishes identically, the image lies in a line: '
              'IMPOSSIBLE for a quintic curve' % (tag, k, [c for c in gen_prop.CELLS if sum(o[c]) > 5]), flush=True)
        continue
    out = os.path.join(HERE, 'sing', '%s_%s_%d.sing' % (tag, mode, k))
    gen_prop.RAW = (mode == 'raw')
    open(out, 'w').write(gen_prop.singular(cfgs[k]))
    if os.environ.get('METHOD', 'std') != 'std':           # e.g. slimgb (exact, a different algorithm)
        txt = open(out).read().replace('ideal G = std(I);', 'ideal G = %s(I);' % os.environ['METHOD'])
        open(out, 'w').write(txt)
    t0 = time.time()
    def limits():
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (2500 * 2**20, 2500 * 2**20)); os.nice(10)
    p = subprocess.Popen([S, '-q', out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         preexec_fn=limits, start_new_session=True)
    try:
        so, _ = p.communicate(timeout=int(os.environ.get('TLIM', '600')))
        verdict = 'UNIT' if 'unit ideal: 1' in so else ('PROPER' if 'unit ideal: 0' in so else 'NO VERDICT: ' + so[-200:].replace('\n', ' '))
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, 9); p.wait(); verdict = 'TIMEOUT'
    print('%s config %d (%s, %s): %s (%.1f s)' % (tag, k, mode, os.environ.get('METHOD', 'std'), verdict, time.time() - t0), flush=True)
    os.remove(out)          # regenerable; keeps the folder small
