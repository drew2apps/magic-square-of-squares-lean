# Written by an AI model (ref20a), not read by a person.
# Singular (passagemath's binary; a program other than Magma) on gen_prop's strengthened systems for the classes
# of configs_d5all_v3.json, with a short time cap per class, to see whether any of g1c's 39 classes (which rest on
# Magma alone) can be confirmed by a second program.  The encoding is g1f's gen_prop (verified sound by hand, see
# report); the driver, scratch files and verdict parsing are mine.  Control: g1f's control configuration, which has
# an explicit solution, must come out PROPER.
# usage: python3 -I b_singular48.py CAP_SECONDS [indices]
import json, os, sys, time, subprocess, signal, importlib.util, resource
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lowdeg', '')  # i21: the repository's lowdeg/ (was g1f's)
spec = importlib.util.spec_from_file_location('gen_prop', base + 'prop/gen_prop.py')
gp = importlib.util.module_from_spec(spec); spec.loader.exec_module(gp)
S = os.environ.get('SINGULAR') or __import__('shutil').which('Singular') or '/usr/local/lib/python3.13/dist-packages/sage_wheels/bin/Singular'  # i21: $SINGULAR, PATH, then passagemath's path
OUT = os.environ.get('SING_OUT') or os.path.join(__import__('tempfile').gettempdir(), 'ref20a_sing48')  # i21: Singular inputs outside the tree
os.makedirs(OUT, exist_ok=True)
cap = int(sys.argv[1])
cfgs = json.load(open(base + 'configs_d5all_v3.json'))['configs']
v2 = json.load(open(base + 'configs_d5all_v2.json'))['configs']  # i21: g1c's file byte for byte
idx = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(cfgs))
def limits():
    resource.setrlimit(resource.RLIMIT_AS, (2_500_000_000, 2_500_000_000))
    os.setsid()
def run(script, path):
    open(path, 'w').write(script)
    t0 = time.time()
    p = subprocess.Popen([S, '-q', path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, preexec_fn=limits, text=True)
    try:
        out, _ = p.communicate(timeout=cap)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL); p.communicate()
        return 'TIMEOUT', time.time() - t0
    if 'unit ideal: 1' in out: return 'UNIT', time.time() - t0
    if 'unit ideal: 0' in out: return 'PROPER', time.time() - t0
    return 'ERROR ' + out[-300:].replace('\n', ' '), time.time() - t0
print('Written by an AI model (ref20a), not read by a person. Output of b_singular48.py, cap %d s.' % cap, flush=True)
if len(sys.argv) <= 2:
    # control: g1f's control configuration has an explicit (degenerate) solution of the full prop system (checked in
    # b_prop_ctrl.py: 0 of 60 equations nonzero), so Singular must answer PROPER (not unit)
    ctrl = json.load(open(base + 'magma_g1f/ctrl_config.json'))['configs'][0]
    v, t = run(gp.singular(ctrl), os.path.join(OUT, 'ctrl.sing'))
    print('control (configuration with a known solution): %s (%.1f s) [expect PROPER]' % (v, t), flush=True)
for k in idx:
    cfg = cfgs[k]
    in_v2 = cfg in v2 or any(sorted(map(json.dumps, cfg)) == sorted(map(json.dumps, c)) for c in v2)
    _, imgs, odds, o = gp.setup(cfg)
    if any(sum(o[c]) > 5 for c in gp.CELLS):
        print('v3 #%d (v2: %s): derived orders > 5 on a line: impossible for a quintic' % (k, in_v2), flush=True)
        continue
    v, t = run(gp.singular(cfg), os.path.join(OUT, 'v3_%d.sing' % k))
    print('v3 #%d (in g1c v2 list: %s): %s (%.1f s)' % (k, in_v2, v, t), flush=True)
