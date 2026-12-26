#!/usr/bin/env python3
"""Build CHECKED.md for each chapter: the fact-check rows judged faithful whose
wording still stands, word for word, in the current chapter. Mechanical; adds no
claims of its own. Usage: build_checked.py [ROOT] (ROOT defaults to the project)."""
import json, re, sys, os, glob
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# folder: (title, [(fact-check file, chapter version its line numbers refer to)])
CH = {
 'minton-1941':  ("Minton's 1941",  [('factcheck-v2.md', 2), ('factcheck-v3.md', 6)]),
 'seattle-1991': ('Seattle 1991',   [('factcheck-v2.md', 2), ('factcheck-v3.md', 5)]),
 'homebrew-1975':('Homebrew 1975',  [('factcheck-v2.md', 2), ('factcheck-v3.md', 4)]),
 'quantum-1927': ('Brussels 1927',  [('factcheck-v2.md', 2), ('factcheck-v3.md', 4)]),
 'townhall-1945':('Town Hall 1945', [('factcheck.md', 'draft-v1.md')]),
 'entry-1981':   ('7th St. Entry 1981', [('factcheck.md', 'draft-v1.md')]),
 'chateau-1929': ('Bar du Château 1929', [('factcheck.md', 'draft-v1.md')]),
 'dartmouth-1956': ('Hanover 1956', [('factcheck.md', 'draft-v1.md')]),
 'bronx-1978': ('Taft field 1978', [('factcheck.md', 'draft-v1.md')]),
 'impressionists-1874': ('Capucines 1874', [('factcheck.md', 'draft-v1.md')]),
 'engelbart-1968': ('San Francisco 1968', [('factcheck.md', 'draft-v1.md')]),
 'royalsociety-1660': ('Gresham College 1660', [('factcheck.md', 'draft-v1.md')]),
 'harlem-1924': ('Civic Club 1924', [('factcheck.md', 'draft-v1.md')]),
 'provincetown-1916': ('Provincetown 1916', [('factcheck.md', 'draft-v1.md')]),
 'vorticists-1914': ('Great Ormond Street 1914', [('factcheck.md', 'draft-v1.md')]),
 'prb-1849': ('Newman Street 1849', [('factcheck.md', 'draft-v1.md')]),
 'transcendental-1836': ("Ripley's house 1836", [('factcheck.md', 'draft-v1.md')]),
 'edinburgh-1802': ("Edinburgh Review 1802", [('factcheck-b.md', 'draft-b1.md')]),
 'liberal-1822': ("The Liberal 1822", [('factcheck.md', 'draft-v1.md')]),
 'anti-jacobin-1797': ("Anti-Jacobin 1797", [('factcheck.md', 'draft-v1.md')]),
 'brookfarm-1841': ("Brook Farm 1841", [('factcheck.md', 'draft-v1.md')]),
 'spacewar-1962': ("PDP-1 at MIT 1962", [('factcheck.md', 'draft-v1.md')]),
 'lunar-1781': ("Lunar Society 1781", [('factcheck.md', 'draft-v1.md')]),
 'secession-1898': ("Vienna Secession 1898", [('factcheck.md', 'draft-v1.md')]),
 'hullhouse-1889': ("Hull-House 1889", [('factcheck.md', 'draft-v1.md')]),
 'alpineclub-1857': ("Alpine Club 1857", [('factcheck.md', 'draft-v1.md')]),
 'menlopark-1879': ("Menlo Park 1879", [('factcheck.md', 'draft-v1.md')]),
 'congress-1885': ("Congress 1885", [('factcheck.md', 'draft-v1.md')]),
 'arts-1754': ("Society of Arts 1754", [('factcheck.md', 'draft-v1.md')]),
 'holyclub-1730': ("Oxford Holy Club 1732", [('factcheck.md', 'draft-v1.md')]),
 'edinburgh-1755': ("First Edinburgh Review 1755 (comparison group)", [('factcheck.md', 'draft-v1.md')]),
 'fruitlands-1843': ("Fruitlands 1843 (comparison group)", [('factcheck.md', 'draft-v1.md')]),
 'bluestockings-1784': ("The Veseys' house 1784", [('factcheck.md', 'draft-v1.md')]),
 'jena-1799': ('Jena 1799', [('factcheck.md', 'draft-v1.md')]),
 'santiniketan-1921': ('Santiniketan 1921', [('factcheck.md', 'draft-v1.md')]),
 'viennacircle-1929': ('Prague 1929', [('factcheck.md', 'draft-v1.md')]),
 'paris-1956': ('The Sorbonne 1956', [('factcheck.md', 'draft-v1.md')]),
}
GOOD = {'FAITHFUL', 'CONFIRMED'}
BAD = {'OVERSTATED', 'WRONG TAG', 'TAG-WRONG', 'MISREAD', 'NOT SUPPORTED', 'WRONG', 'UNVERIFIED'}
# Doubts raised after a row was judged faithful (source: TODO.md). Rows containing
# these words are left out and listed.
DOUBTED = {'minton-1941': ['night theaters were closed']}
def norm(t):
    t = re.sub(r'[\"\'“”‘’`*]', '', t)
    t = t.replace('–', '-').replace('—', '-')
    return re.sub(r'\s+', ' ', t).strip().lower()
def segs(claim):
    out = []
    for q in re.findall(r'"([^"]+)"', claim):
        for part in re.split(r'\s*(?:\.\.\.\.?|…|\[\.\.\.\])\s*', q):
            if len(norm(part)) >= 20: out.append(norm(part))
    return out
def lines_of(claim):
    m = re.search(r'\((?:lines? )?(\d+)(?:\s*[-–]\s*(\d+))?\)\s*$', claim.strip())
    return (int(m.group(1)), int(m.group(2) or m.group(1))) if m else None
for folder, (title, checks) in CH.items():
    d = os.path.join(ROOT, folder)
    vers = sorted(int(re.search(r'v(\d+)', f).group(1)) for f in glob.glob(os.path.join(d, 'chapter-v*.md')))
    cur = vers[-1]; curtext = norm(open(os.path.join(d, f'chapter-v{cur}.md')).read())
    kept, stats = [], []
    for fc, v in checks:
        vf = v if isinstance(v, str) else f'chapter-v{v}.md'
        old = open(os.path.join(d, vf)).read().split('\n')
        n_good = n_bad = n_keep = n_gone = n_nomatch = n_doubt = 0
        for line in open(os.path.join(d, fc)).read().split('\n'):
            if not line.startswith('|'): continue
            c = [x.strip() for x in line.strip().strip('|').split(' | ')]
            if len(c) < 4: continue
            vi = [i for i, x in enumerate(c) if x in GOOD | BAD]
            if not vi: continue
            vi = vi[0]
            if c[vi] in BAD: n_bad += 1; continue
            n_good += 1
            claim = c[1]; support = c[2] if vi == 3 else (c[4] if len(c) > 4 and fc == 'factcheck-v2.md' and folder == 'minton-1941' else c[3] if len(c) > 3 else '')
            if any(w in norm(claim) for w in map(norm, DOUBTED.get(folder, []))): n_doubt += 1; continue
            s = segs(claim); rng = lines_of(claim)
            if s: ok = all(x in curtext for x in s); how = 'quoted words'
            elif rng: ok = norm(' '.join(old[rng[0]-1:rng[1]])) in curtext; how = f'lines {rng[0]}-{rng[1]} of {vf}'
            else: n_nomatch += 1; continue
            if ok: n_keep += 1; kept.append((fc, c[0], claim, support, how))
            else: n_gone += 1
        stats.append((fc, v, n_good, n_bad, n_keep, n_gone, n_nomatch, n_doubt))
    o = [f'# Checked claims: {title}', '',
     f'Built by `tools/build_checked.py` from the fact-check files, against `chapter-v{cur}.md`.',
     'Do not edit by hand; run the script again after any change to the chapter.', '',
     'What is on this list: each row a fact-checker judged faithful, where the words the',
     'checker quoted (or, if it quoted none, the lines it cited) still stand word for word in',
     'the current chapter. "Faithful" means the checker found support for the claim. The',
     'Support column is the checker\'s own note of what that support was: sometimes a source',
     'it opened, sometimes only the research file. Read it before relying on a row.', '',
     'What is not on this list: any sentence changed since its last check, any row the',
     'script could not match, and everything a checker faulted. Absence from the list means',
     '"not shown to be checked", not "wrong".', '',
     '| Fact-check | Line numbers refer to | Judged faithful | Faulted | Still standing (listed) | Wording since changed | Could not be matched | Doubted later |',
     '|---|---|---|---|---|---|---|---|']
    for s in stats: o.append(f'| `{s[0]}` | `{s[1] if isinstance(s[1], str) else "chapter-v%d.md" % s[1]}` | {s[2]} | {s[3]} | {s[4]} | {s[5]} | {s[6]} | {s[7]} |')
    o += ['', '| Check | Row | Claim, as the checker put it | Support, as the checker noted it | Matched by |', '|---|---|---|---|---|']
    for k in kept: o.append(f'| {k[0][10:12] if k[0][9] == "-" else "v1"} | {k[1]} | {k[2]} | {k[3]} | {k[4]} |')
    # Wording put in after the last check: [old, new] pairs, as applied to the chapter.
    cjs = glob.glob(os.path.join(d, 'corrections-*.json')); n_un = n_un_gone = n_del = 0
    for cj in cjs:
        o += ['', '## Not checked: wording put in ' + ('on 2026-12-15' if '2026-12-15' in cj else 'after the fact-check'), '',
              'Each passage below replaced an earlier one after the last fact-check and still',
              'stands in the current chapter. No check covers it. Listed from',
              f'`{os.path.basename(cj)}`, the replacements as they were applied.', '']
        for ent in json.load(open(cj)):
            newt = ent['new'] if isinstance(ent, dict) else ent[1]
            if not norm(newt): n_del += 1
            elif norm(newt) in curtext: n_un += 1; o.append(f'{n_un}. ' + re.sub(r'\s+', ' ', newt).strip().replace('|', '\\|'))
            else: n_un_gone += 1
        o += ['', f'Listed: {n_un}. Replacements that only removed text: {n_del}. No longer in the chapter as applied: {n_un_gone}.']
    open(os.path.join(d, 'CHECKED.md'), 'w').write('\n'.join(o) + '\n')
    print(folder, f'v{cur}', stats, 'unchecked', n_un, 'gone', n_un_gone)
