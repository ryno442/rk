"""Scan every published post for prior-year federal figures.

Usage: python3 scan_old_figures.py posts.json
posts.json is the list returned by /wp-json/wp/v2/posts?context=edit (all pages merged).
Update P each year: the patterns are the figures that have just gone out of date.
"""
import json, re, html, sys, collections
P = {
 'PartB': r'\$202\.90|\$185(?:\.00)?(?! ?(?:million|billion|,))\b|\$174\.70',
 'PartAded': r'\$1,736|\$1,676|\$1,632',
 'afford': r'9\.96%|9\.02%|8\.39%|9\.78%',
 'ESRP': r'\$3,340|\$5,010|\$2,900|\$4,350|\$2,970|\$4,460',
 'HSA': r'\$4,400|\$8,750|\$4,300|\$8,550|\$4,150|\$8,300\b',
 'HDHP': r'\$1,700\b|\$1,650\b|\$1,600\b|\$8,500\b|\$17,000|\$8,050',
 'FPL': r'\$15,650|\$62,600|\$128,600|\$32,150|\$21,597|\$15,060|\$60,240|\$124,800|\$31,200|\$20,783',
 'FSA': r'\$3,400\b|\$3,300\b|\$3,200\b|\$680\b|\$660\b|\$640\b',
 'QSEHRA': r'\$6,350|\$12,800|\$6,150|\$12,450|\$6,450|\$13,100',
 'SSbase': r'\$184,500|\$176,100|\$168,600',
 'IRMAA': r'\$109,000|\$106,000|\$218,000|\$103,000|\$97,000',
 'MOOP': r'\$10,600|\$9,200\b|\$9,450|\$10,150',
 'PartD': r'\$2,100\b|\$615\b|\$590\b|\$36\.78|\$34\.70',
 'StdDed': r'\$15,750|\$16,100|\$14,600|\$29,200|\$31,500|\$32,200',
}
rows = []
for d in json.load(open(sys.argv[1])):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>|\[[^\]]*\]', ' ', re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', d['content']['raw']))))
    hit = collections.OrderedDict()
    for k, p in P.items():
        ms = list(re.finditer(p, t))
        if ms: hit[k] = [t[max(0, m.start() - 75):m.end() + 45] for m in ms]
    if hit: rows.append((d['id'], d['slug'], hit))
for i, s, h in sorted(rows, key=lambda r: -sum(len(v) for v in r[2].values())):
    print(f"\n## {i} {s} | " + ', '.join(f'{k}:{len(v)}' for k, v in h.items()))
    for k, v in h.items(): print('   ', k, '>', v[0][:150])
