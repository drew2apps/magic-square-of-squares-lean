# Written by an AI model (k12), not read by a person.  The 4 curves of triage.jsonl without an exact result.
import sys, time, json
import os  # i21
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
import selpari
selpari.pari.allocatemem(6 * 10**9)
for a, b in [(-15061369286402, 1), (-282541978463, 33208999153026396327936), (-412850482927, 46611844458747325321216),
             (1138789560572, 878943153267362859319296)]:
    t = time.time()
    try:
        r = selpari.sel_dim(a, b)
        print(json.dumps(dict(ab=[a, b], sel=r[0], t2=r[1], ngens=r[2], places=r[3], t=round(time.time() - t, 1))), flush=True)
    except BaseException as ex:
        print(json.dumps(dict(ab=[a, b], err=repr(ex), t=round(time.time() - t, 1))), flush=True)
