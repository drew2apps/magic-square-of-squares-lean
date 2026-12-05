"""Written by an AI model (g2), not read by a person.
Collect Magma verdicts: parse every '<line>config k: [ ... ]  time t</line>' in the given answer files (verbatim
calculator XML), per degree; a configuration is settled iff every entry of its list is 'true' (unit ideal); any
'false' is a lead.  Prints settled / leads / missing for the configuration list of each degree.
usage: collect.py d configs.json answerfiles..."""
import sys, re, json
d = int(sys.argv[1]); n = len(json.load(open(sys.argv[2])))
res = {}
for fn in sys.argv[3:]:
    txt = open(fn).read()
    for m in re.finditer(r'config (\d+): \[([^\]]*)\]', txt):
        k = int(m.group(1)); vals = [v.strip() for v in m.group(2).split(',') if v.strip()]
        # an empty list: the chosen pair has |u| = d, (p : q) constant, so no curve of degree >= 2 (Lemma C (a))
        res.setdefault(k, set()).add(all(v == 'true' for v in vals))
settled = sorted(k for k, v in res.items() if v == {True})
leads = sorted(k for k, v in res.items() if False in v)
missing = [k for k in range(n) if k not in res]
print('d = %d: %d configurations; unit: %d; NOT unit (leads): %s; missing: %d %s' % (d, n, len(settled), leads, len(missing), missing))
