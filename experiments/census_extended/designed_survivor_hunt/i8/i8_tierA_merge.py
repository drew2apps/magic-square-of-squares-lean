"""I8, round 12b: the final merge of the 387 tier-A lines (i8_tierA.txt), reading both tags (i8_* and i8r12_*).
EXPERIMENT, written by an AI model; not read by a person; tier D; nothing here changes the census.
No PARI, no recomputation: it selects the workers' records for the lines of i8_tierA.txt, in list order, and counts
them with i8_checkpoint.summary (the same verdicts, per-curve kill counts and "neither" lines), then lists the ratios of
neither/neither_log.txt (the ratios with a tuple left by the pairing, each with the curves that close it, conditional).
It refuses if any tier-A line is not done.
usage: i8_tierA_merge.py [--write]   (without --write: prints and compares with i8_tierA_done.jsonl and
                                      i8_tierA_summary.txt, '# matches' / '# DIFFERS')"""
import sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import i8_checkpoint as CK

def tier_a():
    out = []
    for l in open(os.path.join(HERE, 'i8_tierA.txt')):
        m = re.match(r'\s*(\d+) (\d+),(\d+) ', l)
        if m: out.append((int(m.group(2)), int(m.group(3))))
    return out

def main():
    keys = tier_a()
    assert len(keys) == 387 and len(set(keys)) == 387, 'i8_tierA.txt: expected 387 distinct lines'
    recs = CK.records(3)
    missing = [k for k in keys if k not in recs]
    if missing: sys.exit('not done yet: %d of the 387 tier-A lines, the first (%d,%d)' % (len(missing), *missing[0]))
    rows = [recs[k] for k in keys]
    s = CK.summary(rows, len(keys))
    s[0] = ('I8 tier-A merge: the Cassels-Tate pairing test of conductor-t10 on the 387 lines of i2_needgood_list.txt '
            'whose ratio and partner both pass tier A (i8_tierA.txt; records of both tags, i8_* and i8r12_*). Written by '
            'an AI model; not read by a person. Experiment, not counted; tier D.')
    nl = os.path.join(HERE, 'neither', 'neither_log.txt')
    kset = set(keys)
    lines = [l.rstrip('\n') for l in open(nl)] if os.path.exists(nl) else []
    ta = [l for l in lines if (lambda m: m and (int(m.group(1)), int(m.group(2))) in kset)(re.match(r'\((\d+),(\d+)\)', l))]
    s.append('ratios with a tuple left by the pairing (neither/neither_log.txt), all lines: %d; of them tier-A lines: %d' % (len(lines), len(ta)))
    s += ['  ' + l for l in ta]
    s1 = ''.join(json.dumps(o, separators=(', ', ': ')) + '\n' for o in rows)
    s2 = '\n'.join(s) + '\n'
    return s1, s2

if __name__ == '__main__':
    s1, s2 = main()
    f1, f2 = os.path.join(HERE, 'i8_tierA_done.jsonl'), os.path.join(HERE, 'i8_tierA_summary.txt')
    if '--write' in sys.argv:
        open(f1, 'w').write(s1); open(f2, 'w').write(s2)
    else:
        sys.stdout.write(s2)
        for f, s in ((f1, s1), (f2, s2)):
            if os.path.exists(f): print('# %s %s' % (os.path.basename(f), 'matches' if open(f).read() == s else 'DIFFERS'))
