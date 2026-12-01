#!/bin/bash
# Written by an AI model (i18, run 18), not read by a person.
# Memory log of the Lean jobs of .github/workflows/ci.yml and lean-ci.yml. Run 18 measured why two lean-ci runs died
# with exit 143 inside `lake build` (46493701634, 46498357547) and why ci.yml's job `rank` on 44bf07b lost its runner: a
# build of lean_rank/ that compiles every module, with Lean's default of four parallel processes on GitHub's runner
# (4 cores, 15983 MB, 3071 MB swap), used 13218 MB and all of the swap (run 46524910618); with LEAN_NUM_THREADS=2,
# 10797 MB and at most 1560 MB of swap (run 46524912129). The jobs now set LEAN_NUM_THREADS=2 and keep this log.
#
#   ci_memlog.sh loop FILE      every 15 s until killed (or the job ends): a line appended to FILE (also printed when
#                               ECHO=1): the time (UTC); memory in use (MemTotal - MemAvailable), available, swap in use;
#                               the four `lean` processes with the largest resident memory, by source file (resident
#                               memory counts the mapped .olean files too, so it overstates what a process owns)
#   ci_memlog.sh summary FILE   one line: the peaks of memory in use and of swap, the runner's memory, the ten
#                               largest lean processes (their peaks)
set -u
case "${1:-}" in
  loop)
    f=$2
    while :; do
      m=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} /^SwapTotal:/{st=$2} /^SwapFree:/{sf=$2} END{printf "used %d MB, available %d MB, swap used %d MB", (t-a)/1024, a/1024, (st-sf)/1024}' /proc/meminfo)
      p=$(ps -eo rss=,args= --sort=-rss | awk '{for (i = 3; i <= NF; i++) if ($i ~ /\.lean$/) {f = $i; sub(/.*\//, "", f); sub(/\.lean$/, "", f); printf "; %s %d MB", f, $1/1024; if (++n == 4) exit; break}}' || true)
      l="$(date -u +%H:%M:%S) mem: $m$p"
      echo "$l" >> "$f"
      if [ "${ECHO:-0}" = 1 ]; then echo "$l"; fi
      sleep 15
    done ;;
  summary)
    python3 - "$2" <<'PY'
import re, sys
peak = swap = 0
mods = {}
try:
    lines = open(sys.argv[1]).read().splitlines()
except OSError:
    lines = []
for l in lines:
    m = re.search(r'used (\d+) MB, available (\d+) MB, swap used (\d+) MB', l)
    if m:
        peak, swap = max(peak, int(m.group(1))), max(swap, int(m.group(3)))
    for name, mb in re.findall(r'; (\S+) (\d+) MB', l):
        mods[name] = max(mods.get(name, 0), int(mb))
total = re.search(r'MemTotal:\s+(\d+)', open('/proc/meminfo').read())
print(f'memory: peak in use {peak} MB, peak swap {swap} MB ({len(lines)} samples every 15 s; runner '
      f'{int(total.group(1)) // 1024 if total else 0} MB); largest lean processes (resident):',
      ', '.join(f'{k} {v} MB' for k, v in sorted(mods.items(), key=lambda x: -x[1])[:10]) or 'none seen')
PY
    ;;
  *) echo "usage: ci_memlog.sh loop FILE | summary FILE" >&2; exit 2 ;;
esac
