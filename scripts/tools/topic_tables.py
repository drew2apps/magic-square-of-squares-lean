#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (POL, release 0.9.1).

The "Results" tables of the topic READMEs, generated from LEDGER.md (the tier authority), so that a topic's front
door says what is established there, at which tier, without a second hand-kept list that could drift.

Every LEDGER table row whose first cell starts with a bold label (sections "Tier A" to "The forced Cassels–Tate
class"; not the tier definitions, tier E (quoted) or tier W (withdrawn)) is given one topic folder of experiments/:
  1. a row of scripts/tools/topic_map.tsv whose label prefix starts the row's label (first match; topic "-" keeps
     the row out of every topic table);
  2. otherwise the topic named most often in the row as `experiments/<topic>/` (ties: the first named);
  3. otherwise the default of the row's LEDGER section (kind "section" in topic_map.tsv: the sections of one topic);
  4. otherwise the first keyword rule of topic_map.tsv (kind "kw") whose regex matches the label (the sections by
     tier, "Tier A" to "Tier D", which mix topics);
  5. otherwise no topic (listed by --unassigned; such rows are in LEDGER.md and, for Lean, docs/LEAN_RESULTS.md).
The tier of a row is LEDGER's: its "Tier" column where the table has one (its first tier letter, as check_tiers.py
reads it, then every other bold tier letter of the cell, in order), else the letter of its section ("Tier A: ...", "Tier B: ...", ...). The label is shown up to its first
sentence end or 150 characters, its relative links rebased to the topic folder.

Usage (from anywhere):
  python3 -I -B scripts/tools/topic_tables.py --write        rewrite the blocks between the markers
  python3 -I -B scripts/tools/topic_tables.py --check        exit 1 if a block differs from what LEDGER.md gives (quick.sh)
  python3 -I -B scripts/tools/topic_tables.py --selftest     a planted tier change in LEDGER (in memory) must be seen
  python3 -I -B scripts/tools/topic_tables.py --unassigned   the LEDGER rows that no topic takes
The blocks: in experiments/<topic>/README.md between `<!-- results:begin -->` and `<!-- results:end -->`, and the
summary table of experiments/README.md between `<!-- topics:begin -->` and `<!-- topics:end -->`.
Since 0.9.2 (R092) also the block of experiments/exceptional_locus/surface_w/README.md, which gets every row of the
LEDGER section "The surface W" (SECTION_FOLDERS).
Plain Python 3, no packages.
"""
import collections, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TOPICS = ['census', 'census_extended', 'local_laws_and_pairings', 'exceptional_locus', 'curves_on_the_surface',
          'fibre_arithmetic_and_selmer', 'centre_primes', 'seven_squares', 'cuboid_and_related']
SKIP_SECTIONS = ('Tiers', 'Tier E', 'Tier W', 'What would raise a tier')
BEGIN, END = '<!-- results:begin -->', '<!-- results:end -->'
TBEGIN, TEND = '<!-- topics:begin -->', '<!-- topics:end -->'
SECTION_FOLDERS = {'experiments/exceptional_locus/surface_w/README.md': ('The surface W', '../../../')}


def rd(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def read_map():
    over, kw, sec = [], [], []
    for line in rd('scripts/tools/topic_map.tsv').split('\n'):
        if not line.strip() or line.startswith('#') or line.startswith('kind\t'):
            continue
        kind, key, topic = line.split('\t')[:3]
        if topic != '-' and topic not in TOPICS:
            raise SystemExit(f'topic_map.tsv: unknown topic {topic!r}')
        {'label': over, 'kw': kw, 'section': sec}[kind].append((key, topic))
    return over, kw, sec


def cells_of(line):
    return [c.strip() for c in re.split(r'(?<!\\)\|', line.strip())[1:-1]]


def rows(led):
    """(line number, section heading, label, tiers, line text) for every result row of LEDGER.md."""
    out, sec, header = [], '', None
    for i, line in enumerate(led.split('\n'), 1):
        if line.startswith('## '):
            sec, header = line[3:], None
            continue
        if not line.startswith('|'):
            header = None
            continue
        c = cells_of(line)
        if header is None:
            header = [h.lower() for h in c]
            continue
        if all(re.fullmatch(r':?-+:?', x) for x in c if x) or sec.startswith(SKIP_SECTIONS):
            continue
        m = re.match(r'\*\*(.+?)\*\*', c[0])
        if not m:
            continue
        if 'tier' in header and len(c) == len(header):
            cell = c[header.index('tier')]
            first = re.search(r'(?<![\w-])\**([ABCDEW])\**(?![\w-])', cell.replace('—', ' '))   # as check_tiers.py
            tiers = list(dict.fromkeys(([first.group(1)] if first else []) + re.findall(r'\*\*([ABCDEW])\b', cell)))
        else:
            hm = re.match(r'Tier ([ABCDEW])\b', sec)
            tiers = [hm.group(1)] if hm else []
        out.append((i, sec, m.group(1).strip(), tiers, line))
    return out


def topic_of(row, M):
    over, kw, secd = M
    i, sec, label, tiers, line = row
    for key, t in over:
        if label.startswith(key):
            return None if t == '-' else t
    cnt = collections.Counter()
    first = {}
    for mm in re.finditer(r'experiments/([a-z_]+)/', line):
        t = mm.group(1)
        if t in TOPICS:
            cnt[t] += 1
            first.setdefault(t, mm.start())
    if cnt:
        best = max(cnt.values())
        return min((t for t in cnt if cnt[t] == best), key=lambda t: first[t])
    for key, t in secd:
        if sec.startswith(key):
            return t
    for rx, t in kw:
        if re.search(rx, label):
            return t
    return None


def short(label, up='../../'):
    s = re.sub(r'\s+', ' ', label).strip().rstrip('.:')
    m = re.search(r'(?<=[a-z0-9)`])\. ', s)
    if m and m.start() < 150:
        s = s[:m.start()]
    if len(s) > 150:
        cut = s[:150].rsplit(' ', 1)[0]
        if cut.count('`') % 2:
            cut = cut.rsplit('`', 1)[0].rstrip()
        s = cut + ' …'
    # LEDGER's relative links are from the root; the tables sit two folders down
    s = re.sub(r'\]\((?![a-z][a-z0-9+.-]*:|#)([^)\s]+)\)', lambda m: '](' + up + m.group(1) + ')', s)
    return s.replace('|', '\\|') if '\\|' not in s else s


def section_name(sec):
    s = re.sub(r'\s*\(.*$', '', sec).strip()
    return s.split(':')[0].strip() if s.startswith('Tier ') else s


def assign(led, M):
    by = collections.defaultdict(list)
    none = []
    for r in rows(led):
        t = topic_of(r, M)
        (by[t] if t else none).append(r)
    return by, none


def block(topic, rs, up='../../', what='topic'):
    L = [BEGIN, '', '## Results', '',
         f'Generated by `scripts/tools/topic_tables.py` from [LEDGER.md]({up}LEDGER.md), the tier authority, with the map '
         f'`scripts/tools/topic_map.tsv`; do not edit by hand (`quick.sh` compares it). One row per LEDGER row of this '
         f'{what}, its label shortened; LEDGER gives the full statement, where the proof or computation is, and what it '
         'rests on. Tiers: A Lean kernel; B census closure by computation; C written proof checked by separate AI '
         'reviews, not yet peer-reviewed; D computed or experimental (or an AI-written proof resting on quoted theorems).',
         '']
    if not rs:
        L += ['No row of `LEDGER.md` is given to this topic.', '', END]
        return '\n'.join(L)
    L += ['| Result (LEDGER label) | Tier | LEDGER section |', '|---|---|---|']
    order = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'W': 5}
    for i, sec, label, tiers, line in sorted(rs, key=lambda r: (order.get((r[3] or ['Z'])[0], 9), r[0])):
        L.append(f'| {short(label, up)} | {", ".join(tiers) or "—"} | {section_name(sec)} |')
    L += ['', END]
    return '\n'.join(L)


def summary(by):
    L = [TBEGIN, '', '| Topic | LEDGER rows by tier (a row with several tiers counted at its first; generated from LEDGER.md by `scripts/tools/topic_tables.py`) |', '|---|---|']
    for t in TOPICS:
        c = collections.Counter(x for r in by.get(t, []) for x in (r[3][:1] or ['?']))
        tiers = ' · '.join(f'{k} {c[k]}' for k in 'ABCDEW' if c[k]) or 'none'
        L.append(f'| [{t}/]({t}/README.md) | {tiers} |')
    L += ['', TEND]
    return '\n'.join(L)


def replace(text, begin, end, new, path):
    if text.count(begin) != 1 or text.count(end) != 1:
        raise SystemExit(f'{path}: the markers {begin} / {end} must each occur once')
    a, b = text.index(begin), text.index(end) + len(end)
    return text[:a] + new + text[b:]


def targets(led):
    M = read_map()
    by, none = assign(led, M)
    out = {}
    for t in TOPICS:
        p = f'experiments/{t}/README.md'
        out[p] = (BEGIN, END, block(t, by.get(t, [])))
    out['experiments/README.md'] = (TBEGIN, TEND, summary(by))
    # 0.9.2 (R092): a folder README that gets the rows of one LEDGER section (the folder holds that section's programs)
    for p, (sec, up) in SECTION_FOLDERS.items():
        rs = [r for r in rows(led) if section_name(r[1]).startswith(sec)]
        out[p] = (BEGIN, END, block(None, rs, up, f'section ("{sec}")'))
    return out, none


def check(led=None):
    led = rd('LEDGER.md') if led is None else led
    want, _ = targets(led)
    bad = []
    for p, (b, e, new) in want.items():
        t = rd(p)
        if replace(t, b, e, new, p) != t:
            bad.append(p)
    return bad


def main(argv):
    led = rd('LEDGER.md')
    if '--write' in argv:
        want, none = targets(led)
        for p, (b, e, new) in want.items():
            t = rd(p)
            n = replace(t, b, e, new, p)
            if n != t:
                open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(n)
                print('written:', p)
        print(f'topic_tables: {sum(1 for _ in rows(led)) - len(none)} LEDGER rows in {len(TOPICS)} topic tables; '
              f'{len(none)} rows given no topic (--unassigned)')
        return 0
    if '--unassigned' in argv:
        _, none = targets(led)
        for i, sec, label, tiers, line in none:
            print(f'LEDGER.md:{i}\t{",".join(tiers)}\t{section_name(sec)}\t{short(label)}')
        return 0
    if '--selftest' in argv:
        rs = rows(led)
        want, _ = targets(led)
        # plant: flip the tier of the first tier-C row that some topic table shows
        M = read_map()
        tgt = next(r for r in rs if r[3][:1] == ['C'] and topic_of(r, M) and '**C**' in r[4])
        planted = led.replace(tgt[4], tgt[4].replace('**C**', '**D**', 1), 1)
        seen = bool(check(planted))
        # plant: drop a row
        dropped = bool(check(led.replace(tgt[4] + '\n', '', 1)))
        ok = not check(led) and seen and dropped
        print(f'selftest: tier flip at LEDGER.md:{tgt[0]} {"seen" if seen else "MISSED"}; a dropped row '
              f'{"seen" if dropped else "MISSED"}: {"OK" if ok else "FAIL"}')
        return 0 if ok else 1
    bad = check(led)
    if bad:
        for p in bad:
            print('topic_tables: out of date:', p)
        print('topic_tables: FAIL (run scripts/tools/topic_tables.py --write after a LEDGER change)')
        return 1
    print(f'topic_tables: OK (the Results tables of {len(TOPICS)} topic READMEs, of {len(SECTION_FOLDERS)} section folder and the summary of experiments/README.md '
          'are what LEDGER.md gives)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
