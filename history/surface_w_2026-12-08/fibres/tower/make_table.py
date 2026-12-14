# Written with Claude (an AI model). Markdown table per tau from sel_R13_G200.json and killers.txt.
import json, re
d = json.load(open('sel_R13_G200.json'))
kill = {}
for line in open('killers.txt'):
    m = re.match(r'\((\d+), (\d+)\) \|Sel\| with p=2 only: (\d+) \| 2\+det primes \[[^\]]*\] : (\d+) \| all bad<=5000 \(\+ \[[^\]]*\] \): (\d+) \| \+good p=1\(4\)<200: (\d+)', line)
    kill[(int(m.group(1)), int(m.group(2)))] = m.groups()[2:]
print('| tau | N(tau) | s1, s2 | candidates | after p=2 | after 2+class primes | after all bad <=5000 | final (with good p=1(4)<200) | Sel = degenerate? | degenerate classes (d1,d2,d3,d4,dW) |')
print('|---|---|---|---|---|---|---|---|---|---|')
for k, v in d.items():
    r, s = map(int, k.split(','))
    a, b, c, f = kill[(r, s)]
    ok = 'yes' if not v['extra'] and not v['missing'] and len(v['sel']) == 2 else 'NO'
    print(f"| {r}+{s}i | {r*r+s*s} | {v['s1']}, {v['s2']} | {v['ncand']} | {a} | {b} | {c} | {f} | {ok} | {v['deg'][0]}, {v['deg'][1]} |")
