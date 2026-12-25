#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (DOCS, release 0.9.0).

The tiers check: LEDGER.md is the authority on tiers.  For each labelled result in the registry below, this script
reads its tier from LEDGER.md (the "Tier" column of its row, or the tier of the LEDGER section the row is in) and
fails if one of the other documents states a different tier for the same label:

    README.md, docs/RESULTS_INDEX.md, CITATION.cff, docs/MAP.md, docs/GLOSSARY.md, docs/reading/G1E_READER.md,
    experiments/curves_on_the_surface/genus1_classification/G1E.md and h1/H1.md, docs/LEAN_RESULTS.md (0.9.1), every topic README
    experiments/<topic>/README.md, and the README of each result's own folder.

What counts as "stating a tier" (anything else is not read):
  T  a table with a column headed "tier": a row whose first cell (or, in docs/RESULTS_INDEX.md, whose ID) names the
     label; the tier is read from that row's tier cell (if the cell gives several tiers, the one written next to the
     label, e.g. "C (M3-12), D (...)"; a cell with several tiers and none next to the label is not read);
  P  prose: the label followed, within 60 characters and before the end of the sentence, by "(tier X", ", tier X",
     ": tier X", "is tier X", "are tier X", "at tier X" or "(X:" / "(X, " / "(X)" (an opening parenthesis with the
     tier letter alone); or a bold run "**Tier X ...**" that names the label.
Tier letters are compared (A, B, C, D, E, W), with LEDGER's meanings: A checked by the Lean kernel; B a census
closure by computation; C a written proof checked by separate AI reviews, not yet peer-reviewed; D computed or
experimental, or an AI-written proof not yet reviewed into C (both kinds of D are D); E quoted; W withdrawn.  A statement is skipped when the
words between the label and the tier, or the 25 characters after the tier, date it ("until", "before", "was", "were",
"when written", "first written", "at the time", "form of 0.8.3", "0.8.3 form", "History", "had"): a sentence about
what a tier used to be is not a statement of the current tier.

Usage (from the repository root, or with --root):
    python3 -I -B scripts/checks/check_tiers.py            exit 0 and 'check_tiers: OK (...)' if no conflict
    python3 -I -B scripts/checks/check_tiers.py --list     the LEDGER tier of every label, and every statement read
    python3 -I -B scripts/checks/check_tiers.py --selftest planted flips (in copies held in memory) must be caught
Plain Python 3, no packages.
"""
import argparse, glob, os, re, sys

# ---------------------------------------------------------------- the registry
# label: (LEDGER section (a substring of its heading), regex matched against the row's first cell,
#         regexes that name the label in other documents, RESULTS_INDEX ids, the result's own folder)
G1C = 'experiments/curves_on_the_surface/genus1_classification'
FC = 'experiments/fibre_arithmetic_and_selmer/forced_class'
FCS = 'The forced Cassels–Tate class'
SWP = 'experiments/exceptional_locus/surface_w'
SWS = 'The surface W'
REG = {
    'G1E': ('Genus 1, the classification', r'^\*\*Theorem G1E\.',
            [r'(?<![\w-])(?:Theorem )?G1E(?![\w-])'], ['R-085-G1E'], G1C),
    'G1E-12': ('Genus 1, the classification', r'^\*\*G1E-12\*\*',
               [r'(?<![\w-])G1E-12(?![\w-])'], ['R-085-G1E12'], None),
    'the 1977-line run': ('Genus 1, the classification', r'^\*\*The 1977-line run\.',
                          [r'1977-line run', r'(?<![\w-])RUN_1977(?![\w-])'], ['R-085-RUN1977'], G1C + '/run_1977'),
    'the corollary of G1E': ('Genus 1, the classification', r'^\*\*No curve on `Ṽ` carries infinitely many',
                             [r'no curve on `?Ṽ`? carries infinitely many'], ['R-085-COR'], None),
    'C1 (0.8.5 form)': ('Genus 1, the classification', r'^\*\*C1, release 0\.8\.5 form',
                        [r"C1(?:'s)? (?:\(?release )?0\.8\.5(?:'s)? form", r'C1, release 0\.8\.5 form'], ['R-085-C1'], None),
    'H1 (written parts)': ('Genus 1, the classification', r'^\*\*H1: P1, P5 and the citations',
                           [r"H1's written parts"], ['R-085-H1'], None),
    'M3-12': ('Round 16', r'^\*\*M3-12:', [r'(?<![\w-])M3-12(?![\w-])'], ['R-M3-12'], None),
    'G1-B': ('Genus 1 (run 20)', r'^\*\*G1-B, given Miyaoka',
             [r'(?<![\w-])G1-B(?![\w-])'], ['R-G1-20-1'], 'experiments/curves_on_the_surface/genus1_bound'),
    'G1-Z': ('Genus 1 (run 20)', r'^\*\*G1-Z\.\*\*', [r'(?<![\w-])G1-Z(?![\w-])'], ['R-G1-20-2'], None),
    'C1 (0.8.3 form)': ('Genus 1 (run 20)', r'^\*\*C1 \(a formal implication',
                        [r"C1(?:'s)? (?:\(?release )?0\.8\.3(?:'s)? form"], ['R-G1-20-5'], None),
    'T2 (G1Z-5)': ('Round 17', r'^\*\*T2 \(G1Z-5', [r'(?<![\w-])G1Z-5(?![\w-])'], ['R-R17-3'], None),
    'Lemma F': ('Tier promotions of 0.9.0', r'^\*\*Lemma F \(R-085-LEMMAF\)',
                [r'(?<![\w-])Lemma F(?![\w-])'], ['R-090-LEMMAF'],
                'experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/lemma_f'),
    'Delta = 1/2': ('Tier promotions of 0.9.0', r'^\*\*Δ = 1/2 for the edge-ratio fibration',
                    [r'Δ = 1/2', r'`Δ = 1/2`', r'Delta = 1/2'], ['R-090-DELTA'],
                    'experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/delta_half'),
    'Theorem 9.6': ('Tier promotions of 0.9.0', r'^\*\*`H⁰\(Ṽ, S²Ω\) = 0`',
                    [r'(?<![\w.])Theorem 9\.6(?![\w.])'], ['R-090-THM96'],
                    'experiments/curves_on_the_surface/genus2/tierC/thm96'),
    'the low-degree exclusions (genus 2-4)': ('Tier promotions of 0.9.0', r'^\*\*Genus 2–4 not over plane curves of degree ≤ 3',
                                              [r'low-degree exclusions'], ['R-090-LOWDEG'],
                                              'experiments/curves_on_the_surface/genus2/tierC/low_degree'),
    "E_08's Selmer matrix rule": ('Tier promotions of 0.9.0', r"^\*\*(?:For coprime `m, n` with `m − n` odd, )?`E_08`'s 2-Selmer group is the kernel",
                                  [r"`?E_08`?'s (?:2-)?Selmer (?:matrix )?rule"], ['R-090-E08SEL'],
                                  'experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/tier_c_w2'),
    'the root-number closed forms': ('Tier promotions of 0.9.0', r'^\*\*Closed forms of the global root numbers',
                                     [r'closed forms of the (?:global )?root numbers', r'root-number closed forms'],
                                     ['R-090-ROOTNUM'],
                                     'experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/tier_c_w2'),
    # After the deep review DR26 (owner, 5 December 2026) the root-number closed forms, their prime-2 factors w2
    # included, are tier D (second kind); the entry above reads that from their LEDGER row.
    'the generic-rank lower bounds': ('Tier promotions of 0.9.0', r'^\*\*Generic ranks over ℚ\(m/n\) of the 16 Lemma-F',
                                      [r'generic-rank lower bounds'], ['R-090-GRL'],
                                      'experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/generic_rank/tier_c'),
    'the genus 2-4 work (g2)': ('Research of 1–4 December 2026', r'^\*\*Genus 2–4 \(agent g2[;)]',
                                [r'(?<![\w-])(?:genus|Genus) 2(?:–4)? (?:\(|work[ ,(]*)?(?:partial|in progress)', r'toward genus 2 \(partial'], ['R-085-G2'], None),
    # 0.9.1 (INT31): the forced Cassels-Tate class; tier D in the candidate, tiers C and D by the owner's decision of
    # 7 December 2026 (INT33): the labels below read their tier from LEDGER, so they need no change here
    'Theorem 1 (forced class)': (FCS, r'^\*\*Theorem 1 \(forced class\)', [r'Theorem 1 \(forced class\)'], ['R-091-FC-THM1'],
                                 FC + '/local_law'),
    'Part A (forced class)': (FCS, r'^\*\*Part A \(forced class\)', [r'Part A \(forced class\)'], ['R-091-FC-PARTA'], None),
    'Theorem B (forced class)': (FCS, r'^\*\*Theorem B \(forced class\), with', [r'Theorem B \(forced class\)'], ['R-091-FC-B'],
                                 FC + '/theorem_b'),
    'Corollary 4 (forced class)': (FCS, r'^\*\*Corollary 4 \(forced class\)', [r'Corollary 4 \(forced class\)'], ['R-091-FC-COR4'], None),
    "Theorem B′ (forced class)": (FCS, r"^\*\*Theorem B′ \(forced class\)", [r"Theorem B′ \(forced class\)"], ['R-091-FC-BPRIME'], None),
    'Theorem OP (forced class)': (FCS, r'^\*\*Theorem OP \(forced class\)', [r'Theorem OP \(forced class\)'], ['R-091-FC-OP'],
                                  FC + '/sign_laws'),
    'Theorems P, P′, P″ (forced class)': (FCS, r'^\*\*Theorems P, P′, P″ \(forced class\)', [r'Theorems P, P′, P″ \(forced class\)'],
                                          ['R-091-FC-P'], FC + '/positive_proportion'),
    'Lemma F1 (forced class)': (FCS, r'^\*\*Lemma F1 \(forced class\)', [r'Lemma F1 \(forced class\)'], ['R-091-FC-F1'], None),
    'Theorems R and S (forced class)': (FCS, r'^\*\*Theorems R and S \(forced class\)', [r'Theorems R and S \(forced class\)'],
                                        ['R-091-FC-RS'], None),
    'the partner swap': (FCS, r'^\*\*The partner swap\.', [r'partner swap'], ['R-091-FC-SWAP'], None),
    'the cuboid pilot': (FCS, r'^\*\*The cuboid pilot\.', [r'cuboid pilot'], ['R-091-FC-CUBOID'], None),
    # 0.9.2 (INT010 for the candidate first called 0.10.0; R092: six rows): the surface W; every row tier D (new claims
    # enter at D); the labels carry "(surface W)"; the folder is the one README of the released programs
    'The surface W and its fibres (surface W)': (SWS, r'^\*\*The surface W and its fibres \(surface W\)\.', [r'The surface W(?: and its fibres)? \(surface W\)', r'The fibres `?F_τ`? \(surface W\)'], ['R-092-SW-W'], SWP),
    'Theorem 1(d) and 1(d)^k (surface W)': (SWS, r'^\*\*Theorem 1\(d\) and 1\(d\)\^k \(surface W\)\.', [r'Theorem 1\(d\)(?: and 1\(d\)\^k)? \(surface W\)', r"Theorems A′-1, A′-2 \(surface W\)"], ['R-092-SW-1D'], None),
    'The corner law, W_k and Lemma P (surface W)': (SWS, r'^\*\*The corner law, the twisted surfaces `W_k` and Lemma P \(surface W\)\.', [r'Lemma P \(surface W\)', r'Lemmas L1 and L2 \(surface W\)', r'twisted surfaces `?W_k`? and Lemma P \(surface W\)'], ['R-092-SW-CORNER'], None),
    'Theorem 108 and Theorem 108-rho (surface W)': (SWS, r'^\*\*Theorem 108 and Theorem 108-ρ \(surface W\)\.', [r'Theorem 108-ρ \(surface W\)', r'R3c \(surface W\)', r'Propositions NA-1\.\.3 \(surface W\)', r'Lemmas AC-A\.\.AC-C \(surface W\)'], ['R-092-SW-108'], None),
    'Negative results (surface W)': (SWS, r'^\*\*Negative results \(surface W\)\*\*', [r'Negative results \(surface W\)', r'Fermat closure(?:, a remark)? \(surface W\)', r'Theorem E1234 \(surface W\)'], ['R-092-SW-NEG'], None),
    'Searches and censuses of W (surface W)': (SWS, r'^\*\*Searches and censuses of W \(surface W\)\.', [r'Searches(?: and censuses)? of W \(surface W\)', r'Rank two \(surface W\)'], ['R-092-SW-SEARCH'], None),
    # 23 December 2026 (INT094, after 0.9.2): the section "The surface W, continued"; every row tier D
    'Theorem 108-sym (surface W)': ('The surface W, continued', r'^\*\*Theorem 108-sym \(surface W\)\.', [r'Theorem 108-sym \(surface W\)'], ['R-SW-1223-SYM'], None),
    'Theorem 108-f and Theorem P2 (surface W)': ('The surface W, continued', r'^\*\*Theorem 108-f and Theorem P2 \(surface W\)\.', [r'Theorem 108-f and Theorem P2 \(surface W\)'], ['R-SW-1223-108F'], None),
    'The parity laws R6, R4, R5 (surface W)': ('The surface W, continued', r'^\*\*The parity laws R6, R4, R5, the M4a lower bound and the half-trace points \(surface W\)\.', [r'The parity laws R6, R4, R5, the M4a lower bound and the half-trace points \(surface W\)'], ['R-SW-1223-PAR'], None),
    'The M4a box (surface W)': ('The surface W, continued', r'^\*\*The M4a box \(surface W\)\*\*', [r'The M4a box \(surface W\)'], ['R-SW-1223-M4A'], None),
    'The swap and the Fermat closure (surface W)': ('The surface W, continued', r'^\*\*The swap τ ↔ σ and the Fermat closure \(surface W\)\.', [r'The swap τ ↔ σ and the Fermat closure \(surface W\)'], ['R-SW-1223-SWAP'], None),
    'Theorem C4 (surface W)': ('The surface W, continued', r'^\*\*Theorem C4 \(surface W\)\*\*', [r'Theorem C4 \(surface W\)'], ['R-SW-1223-C4'], None),
    'Theorem 108-f^k (surface W)': ('The surface W, continued', r'^\*\*Theorem 108-f\^k \(surface W\)\*\*', [r'Theorem 108-f\^k \(surface W\)'], ['R-SW-1223-108FK'], None),
    # 24 December 2026 (INT095, after 0.9.2): the class censuses (the section above) and three primes, squarefree (tier D)
    'The class censuses of W (surface W)': ('The surface W, continued', r'^\*\*The class censuses of W \(surface W\)\*\*', [r'The class censuses of W \(surface W\)'], ['R-SW-1224-CC'], SWP + '/class_census'),
    'The sign law for the twisted surfaces W_k (surface W)': ('The surface W, continued', r'^\*\*The sign law for the twisted surfaces `W_k` \(surface W\)\*\*', [r'The sign law for the twisted surfaces `?W_k`? \(surface W\)'], ['R-SW-1224-SIGN'], SWP + '/twists_sign'),
    'Three primes, squarefree': ('Tier D: experiments', r'^\*\*Three primes, squarefree \(wall rounds', [r'Three primes, squarefree'], ['R-TRI-03'], 'experiments/centre_primes/nine_three_primes_squarefree'),
}

FILES = ['README.md', 'docs/RESULTS_INDEX.md', 'CITATION.cff', 'docs/MAP.md', 'docs/GLOSSARY.md',
         'docs/reading/G1E_READER.md', G1C + '/G1E.md', G1C + '/h1/H1.md',
         'docs/LEAN_RESULTS.md']   # 0.9.1 (POL): the README's Lean table moved there
DATED = re.compile(r'\buntil\b|\bbefore\b|\bwas\b|\bwere\b|\bhad\b|when (?:H1 )?(?:written|wrote)|first written|'
                   r'at the time|form of 0\.8\.3|0\.8\.3(?:\'s)? form|History|\bformerly\b|\bthen\b', re.I)
TIER_WORD = re.compile(r'(?:\(\s*tier|,\s*tier|:\s*tier|\bis tier|\bare tier|\bat tier|\bin tier|\(tier)\s*\**([ABCDEW])\b'
                       r'|\(\s*\**([ABCDEW])\**\s*(?:[:,)]|since\b)')
LETTER = re.compile(r'(?<![\w-])\**([ABCDEW])\**(?![\w-])')


def first_tier(cell):
    m = LETTER.search(cell.replace('—', ' '))
    return m.group(1) if m else None


def table_rows(text):
    """Yield (line number, header cells, row cells) for every Markdown table row under a header row."""
    lines = text.split('\n')
    header = None
    for i, line in enumerate(lines, 1):
        if not line.startswith('|'):
            header = None
            continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip())[1:-1]]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if all(re.fullmatch(r':?-+:?', c) for c in cells if c):
            continue
        yield i, header, cells


def ledger_tiers(led):
    """label -> (tier letter, line) from LEDGER.md; a missing label is an error."""
    sections = []                           # (start line, heading)
    for i, line in enumerate(led.split('\n'), 1):
        if line.startswith('## '):
            sections.append((i, line[3:]))
    def section_of(n):
        h = ''
        for s, t in sections:
            if s <= n: h = t
        return h
    out, errors = {}, []
    for label, (sec, rowre, *_rest) in REG.items():
        found = None
        for i, header, cells in table_rows(led):
            if sec not in section_of(i) or not re.search(rowre, cells[0]):
                continue
            if 'tier' in header:
                t = first_tier(cells[header.index('tier')])
            else:
                hm = re.match(r'Tier ([ABCDEW])\b', section_of(i))
                t = hm.group(1) if hm else None
            found = (t, i)
            break
        if not found or not found[0]:
            errors.append(f'LEDGER.md: no row (or no tier) for {label!r} in section "{sec}"')
        else:
            out[label] = found
    return out, errors


def label_res(label):
    return [re.compile(r, re.I if label.startswith('the ') or label.startswith('C1') else 0) for r in REG[label][2]]


GENERATED = re.compile(r'<!-- results:begin -->.*?<!-- results:end -->', re.S)


def statements(path, text):
    """Every (label, tier, line, how, excerpt) that `text` states."""
    # 0.9.1 (POL): the Results tables of the topic READMEs are generated from LEDGER.md by scripts/tools/topic_tables.py
    # and compared with it by its --check; they are not read here (a row such as "The Lean check of M3-12's algebra",
    # tier A, would read as a statement about M3-12). Blanked, with their line breaks kept.
    text = GENERATED.sub(lambda m: '\n' * m.group(0).count('\n'), text)
    out = []
    allre = [(lab, rx) for lab in REG for rx in label_res(lab)]
    # T: tables with a tier column
    is_ri = path.endswith('RESULTS_INDEX.md')
    for i, header, cells in table_rows(text):
        if 'tier' not in header or len(cells) != len(header):
            continue
        tcell = cells[header.index('tier')]
        if DATED.search(tcell.split(';')[0][:40]):
            continue
        letters = set(LETTER.findall(tcell))
        for lab, rx in allre:
            if is_ri:
                if cells[0] not in REG[lab][3]:
                    continue
            elif not rx.search(cells[0]):
                continue
            t = None
            for mm in re.finditer(r'\**([ABCDEW])\**\s*\(([^)]*)\)', tcell):
                if rx.search(mm.group(2)):
                    t = mm.group(1)
            if t is None and len(letters) == 1:
                t = next(iter(letters))
            if t is None and len(letters) > 1:
                t = first_tier(tcell) if not any(rx2.search(tcell) for _, rx2 in allre) else None
            if t:
                out.append((lab, t, i, 'T', ' | '.join(c[:60] for c in cells[:1]) + ' | ' + tcell[:60]))
    # P: prose (table cells included, each cell read as prose)
    lines = text.split('\n')
    for n, line in enumerate(lines, 1):
        for lab, rx in allre:
            for m in rx.finditer(line):
                rest = line[m.end():m.end() + 60]
                cut = re.search(r'\. |; |\|', rest)
                if cut:
                    rest = rest[:cut.start() + 1]
                for olab, orx in allre:
                    if olab != lab:
                        om = orx.search(rest)
                        if om:
                            rest = rest[:om.start()]
                tm = TIER_WORD.search(rest)
                if not tm:
                    continue
                t = tm.group(1) or tm.group(2)
                between = rest[:tm.start()]
                after = line[m.end() + tm.end():m.end() + tm.end() + 25]
                if DATED.search(between) or DATED.search(after):
                    continue
                out.append((lab, t, n, 'P', line[max(0, m.start() - 20):m.end() + tm.end() + 5]))
        for bm in re.finditer(r'\*\*Tier ([ABCDEW])\b([^*]{0,200})\*\*', line):
            if DATED.search(bm.group(2)):
                continue
            for lab, rx in allre:
                lm = rx.search(bm.group(2))
                if lm and not re.search(r'\bnot\b', bm.group(2)[:lm.start()]):
                    out.append((lab, bm.group(1), n, 'P', bm.group(0)[:100]))
    return out


def targets(root):
    fs = list(FILES)
    fs += sorted(os.path.relpath(p, root) for p in glob.glob(os.path.join(root, 'experiments', '*', 'README.md')))
    for lab, (_s, _r, _a, _ids, folder) in REG.items():
        if folder and os.path.exists(os.path.join(root, folder, 'README.md')):
            fs.append(folder + '/README.md')
    seen, out = set(), []
    for f in fs:
        if f not in seen and os.path.exists(os.path.join(root, f)):
            seen.add(f); out.append(f)
    return out


def check(root, override=None):
    """Return (errors, statements read, ledger tiers). `override` maps a path to replacement text (selftest)."""
    override = override or {}
    read = lambda p: override.get(p) if p in override else open(os.path.join(root, p), encoding='utf-8').read()
    led, errors = ledger_tiers(read('LEDGER.md'))
    stm = []
    for f in targets(root):
        for lab, t, n, how, ex in statements(f, read(f)):
            if lab not in led:
                continue
            stm.append((f, n, lab, t, how, ex))
            if t != led[lab][0]:
                errors.append(f'{f}:{n}: states tier {t} for {lab!r}; LEDGER.md:{led[lab][1]} says {led[lab][0]}'
                              f'   [{how}] {ex.strip()[:140]}')
    return errors, stm, led


def selftest(root):
    errs, stm, led = check(root)
    if errs:
        print('selftest: the tree itself fails; the controls mean nothing'); return False
    ok = True
    cases = []
    # 1. flip G1E's tier in LEDGER.md: every document that states it must now conflict
    led_text = open(os.path.join(root, 'LEDGER.md'), encoding='utf-8').read()
    i = led_text.index('| **Theorem G1E.**')
    row_end = led_text.index('\n', i)
    row = led_text[i:row_end]
    cells = row.split(' | ')
    flipped = row.replace(' | C (written proof with exact computations)', ' | D (written proof with exact computations)', 1)
    cases.append(('LEDGER flip: G1E C -> D', {'LEDGER.md': led_text[:i] + flipped + led_text[row_end:]}, True))
    # 2. flip a tier in README's G1E heading
    rd = open(os.path.join(root, 'README.md'), encoding='utf-8').read()
    cases.append(('README flip: "G1E (tier C)" -> "(tier D)"',
                  {'README.md': rd + '\n\nThe classification G1E (tier D) is here.\n'}, True))
    # 3. flip the tier cell of RESULTS_INDEX's row R-085-G1E
    ri = open(os.path.join(root, 'docs/RESULTS_INDEX.md'), encoding='utf-8').read()
    j = ri.index('| R-085-G1E |'); je = ri.index('\n', j)
    rc = ri[j:je].split(' | ')
    k = [n for n, c in enumerate(rc) if c.strip().startswith('C')][-1]
    rc[k] = 'D' + rc[k].strip()[1:]
    cases.append(('RESULTS_INDEX flip: R-085-G1E C -> D', {'docs/RESULTS_INDEX.md': ri[:j] + ' | '.join(rc) + ri[je:]}, True))
    # 4. G1-B called tier C in a topic README
    tr = 'experiments/curves_on_the_surface/README.md'
    trt = open(os.path.join(root, tr), encoding='utf-8').read()
    cases.append(('topic README: G1-B (tier C)', {tr: trt + '\n\nG1-B (tier C) is the degree bound.\n'}, True))
    # 5. a dated statement is not a statement of the current tier
    cases.append(('dated: "G1E was tier D until REV25-A" accepted',
                  {'README.md': rd + '\n\nG1E was at tier D until the review REV25-A.\n'}, False))
    # 6. Theorem 9.6 called tier D in CITATION.cff
    cf = open(os.path.join(root, 'CITATION.cff'), encoding='utf-8').read()
    cases.append(('CITATION: Theorem 9.6 (tier D)', {'CITATION.cff': cf + '\n# Theorem 9.6 (tier D)\n'}, True))
    # 7. 0.9.2 (INT010, R092): Theorem 108-rho (surface W) called tier C in a topic README (LEDGER says D)
    tr2 = 'experiments/exceptional_locus/README.md'
    trt2 = open(os.path.join(root, tr2), encoding='utf-8').read()
    cases.append(('topic README: Theorem 108-ρ (surface W) (tier C)', {tr2: trt2 + '\n\nTheorem 108-ρ (surface W) (tier C) is here.\n'}, True))
    for name, ov, must_fail in cases:
        e = check(root, ov)[0]
        good = bool(e) == must_fail
        ok &= good
        print(f'selftest {name}: {"caught" if e else "accepted"} ({len(e)} conflicts) -> {"OK" if good else "FAIL"}')
    print('selftest:', 'OK' if ok else 'FAIL')
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest(a.root) else 1)
    errors, stm, led = check(a.root)
    if a.list:
        for lab, (t, n) in led.items():
            print(f'LEDGER.md:{n}\t{t}\t{lab}')
        for f, n, lab, t, how, ex in stm:
            print(f'{f}:{n}\t{t}\t{lab}\t[{how}] {ex.strip()[:120]}')
    for e in errors:
        print('check_tiers:', e)
    if errors:
        print(f'check_tiers: FAIL ({len(errors)} conflicts)'); sys.exit(1)
    print(f'check_tiers: OK ({len(led)} labels read from LEDGER.md; {len(stm)} tier statements in '
          f'{len(targets(a.root))} files agree with it)')


if __name__ == '__main__':
    main()
