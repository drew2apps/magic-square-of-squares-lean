# Written by an AI model (z51), not read by a person.
"""z51 task 4: reconcile X9's "31 of 45 closed, 14 left" (LEANABLE_ROUTES.md section 7) with round 14's
NR_beyond.txt (27 own + 9 PARI-only plain, 5 exact pairing, 4 need a pairing)."""
import re, sys, pathlib
_H = pathlib.Path(__file__).resolve().parent
R = str(_H.parents[2] / 'experiments') + '/' if _H.parent.name == 'checks' else __import__('os').environ.get('MSS_REPO', '<workspace>/pub16/repo') + '/experiments/'
x9_left = set(tuple(map(int, t)) for t in re.findall(r'\((\d+),(\d+)\)', """(1161,560), (1672,1575), (1721,601), (2077,1764), (2257,1176), (2303,96), (2337,784), (2399,2207), (2400,1679), (2583,1144), (2624,657), (2775,2128), (2805,212), (2993,1824)"""))
rows = {}
for ln in open(R + 'census/nine_ratios_routes/NR_beyond.txt'):
    m = re.match(r'^\((\d+),(\d+)\) member \((\d+),(\d+)\) .*\| (closed-plain-own|closed-plain-PARI-only|closed-with-pairing-exact|needs-pairing) \|', ln)
    if m:
        a, b, c, d = map(int, m.groups()[:4]); rows[(a, b)] = ((c, d), m.group(5))
left45 = set(tuple(map(int, t)) for t in re.findall(r'(\d+)[ ,]+(\d+)', open(R + 'census/plain_descent_routes/left45.txt').read()))
print("Written by an AI model (z51), not read by a person.")
print('ratios in NR_beyond:', len(rows), '; X9 left:', len(x9_left), '; left45.txt pairs:', len(left45), '; same set as NR_beyond:', set(rows) == left45)
plain = {r for r, (mem, st) in rows.items() if st.startswith('closed-plain')}
inside = {r for r, (mem, st) in rows.items() if mem in rows}           # member is itself one of the 45 (m <= 3000)
A = plain & inside
print('plain (own or PARI-only):', len(plain), '; member inside the list:', len(inside), '; plain with member inside:', len(A))
x9_closed = set(rows) - x9_left
print('X9 closed:', len(x9_closed), '; X9 closed minus (plain, member inside):', sorted(x9_closed - A), '; (plain, member inside) minus X9 closed:', sorted(A - x9_closed))
print('plain but member beyond the list (closed by round 14 only):', sorted((plain - inside) - x9_closed), [rows[r][0] for r in sorted((plain - inside) - x9_closed)])
print('X9 left and closed by round 14 with the exact pairing:', sorted(r for r in x9_left if rows[r][1] == 'closed-with-pairing-exact'))
print('need a pairing (round 14):', sorted(r for r in rows if rows[r][1] == 'needs-pairing'))
ok = (len(x9_closed) == 31 and x9_closed - A == {(2793, 424)} and not (A - x9_closed) and len(plain) == 36)
print('# matches' if ok else '# DIFFERS'); sys.exit(0 if ok else 1)
