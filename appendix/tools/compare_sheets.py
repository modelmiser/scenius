#!/usr/bin/env python3
"""Lay every chapter's driver sheet side by side. Reads the highest chapter-vN.md
in each folder; a cell's grade is the grade word at its head, after any opening
*Scale:* markers. A cell that does not open that way is reported as '-' (no
grade word at the head of the cell), never guessed from words further in."""
import re, glob, os, json, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWS = ['Incumbent','Shelter','Slack','Rules','Tools','Density','Filter','Connectors','Stakes','Record','Place','Outside resources','Terms','Promotion','Own account']
G = {'absent':'a','weak':'w','present':'P','strong':'S'}
data = {}
for d in sorted(x for x in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT,x))):
    fs = sorted(glob.glob(os.path.join(ROOT,d,'chapter-v*.md')), key=lambda f:int(re.search(r'v(\d+)\.md',f).group(1)))
    if not fs: continue
    t = open(fs[-1]).read(); cells = {}
    for n, c in re.findall(r'^\| \*\*(.+?)\*\* \| (.*?) \|', t, re.M):
        m = re.match(r'(?:\*[^*]{1,60}\*\s*(?:and\s+)?)*(absent|weak|present|strong)\b', c, re.I)
        cells[n] = (m.group(1).lower() if m else None, re.match(r'\*([^*]{1,60}):\*', c).group(1) if re.match(r'\*([^*]{1,60}):\*', c) else None)
    data[d] = {'file': os.path.basename(fs[-1]), 'cells': cells}
if len(data) < 30:
    raise SystemExit('compare_sheets: found %d chapters with chapter-vN.md; this script expects the workshop layout and will not write empty tables' % len(data))
EG = json.load(open(os.path.join(ROOT,'compare','early-grades.json')))['grades'] if os.path.exists(os.path.join(ROOT,'compare','early-grades.json')) else {}
late = set()
for d, v in EG.items():
    for r, x in v.items():
        if data[d]['cells'].get(r, (None,None))[0] is None:
            data[d]['cells'][r] = (x['grade'], data[d]['cells'].get(r,(None,None))[1]); late.add((d, r))
# comparison groups nothing came of (compare/CONTROLS.md): kept out of the thirty's table and tallies
CONTROLS = {'edinburgh-1755': 'edinburgh-1802', 'fruitlands-1843': 'brookfarm-1841'}
order = sorted((d for d in data if d not in CONTROLS), key=lambda d:int(d.rsplit('-',1)[1]))
out = ['| Chapter | ' + ' | '.join(r[:5] for r in ROWS) + ' | S | P | w | a | - |', '|---|' + '---|'*(len(ROWS)+5)]
tally = {r: collections.Counter() for r in ROWS}
for d in order:
    gs = [data[d]['cells'].get(r,(None,None))[0] for r in ROWS]
    for r,g in zip(ROWS,gs): tally[r][g or '-'] += 1
    c = collections.Counter(g or '-' for g in gs)
    out.append('| %s (%s) | ' % (d, data[d]['file'][8:-3]) + ' | '.join(G.get(g,'-') + ('*' if (d,r) in late else '') for r,g in zip(ROWS,gs)) + ' | %d | %d | %d | %d | %d |' % (c['strong'],c['present'],c['weak'],c['absent'],c['-']))
out += ['', '`*` marks a comparison grade from `compare/early-grades.json` (%d cells): the chapter cell has no grade word at its head.' % len(late), '', '| Row | strong | present | weak | absent | no grade word |', '|---|---|---|---|---|---|']
for r in ROWS:
    c = tally[r]; out.append('| %s | %d | %d | %d | %d | %d |' % (r, c['strong'],c['present'],c['weak'],c['absent'],c['-']))
out += ['', '## Comparison groups, each beside its matched chapter', '', '| Chapter | ' + ' | '.join(r[:5] for r in ROWS) + ' |', '|---|' + '---|'*len(ROWS)]
for c_, m_ in CONTROLS.items():
    for d in (c_, m_):
        out.append('| %s (%s) | ' % (d + (' (nothing came of it)' if d == c_ else ''), data[d]['file'][8:-3]) + ' | '.join(G.get(data[d]['cells'].get(r,(None,None))[0],'-') for r in ROWS) + ' |')
open(os.path.join(ROOT,'compare','grades.md'),'w').write('\n'.join(out)+'\n')
json.dump({'order':order,'controls':CONTROLS,'rows':ROWS,'data':data}, open(os.path.join(ROOT,'compare','grades.json'),'w'), indent=1)
print('\n'.join(out))
