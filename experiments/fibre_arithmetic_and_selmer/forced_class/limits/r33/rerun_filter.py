# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/rerun_filter.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
import sys,json
done={json.loads(l)["p"] for l in open(sys.argv[2]) if "sigma4" in json.loads(l)}
mx=int(sys.argv[3])
for l in open(sys.argv[1]):
    d=json.loads(l)
    if d["p"] not in done and d["p"]<=mx: print(l,end="")
