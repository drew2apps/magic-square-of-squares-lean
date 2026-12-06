# Written by an AI model (ref20a), not read by a person. Map v3 indices to: in g1c's v2 (39) or REFG1B's 9, by my D4 key.
import json, importlib.util, io, contextlib, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))  # i21
spec = importlib.util.spec_from_file_location('b_enum', os.path.join(HERE, 'b_enum.py'))  # i21
with contextlib.redirect_stdout(io.StringIO()):
    be = importlib.util.module_from_spec(spec); spec.loader.exec_module(be)
base = os.path.join(HERE, '..', 'lowdeg', '')  # i21: the repository's lowdeg/ (was g1f's)
v3 = json.load(open(base + 'configs_d5all_v3.json'))['configs']
v2 = json.load(open(base + 'configs_d5all_v2.json'))['configs']  # i21: g1c's file byte for byte
m9 = json.load(open(base + 'refg1b_m9/orig_configs_d5_missing9.json'))['configs']
k2 = {be.canon(be.from_json(c)): i for i, c in enumerate(v2)}
k9 = {be.canon(be.from_json(c)): i for i, c in enumerate(m9)}
out = {}
for i, c in enumerate(v3):
    k = be.canon(be.from_json(c))
    out[i] = ('v2', k2[k]) if k in k2 else ('m9', k9[k])
json.dump(out, open(os.path.join(HERE, 'v3map.json'), 'w'))  # i21: beside this script
print({i: v for i, v in out.items()})
