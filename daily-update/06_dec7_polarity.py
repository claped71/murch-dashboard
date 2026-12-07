# Dec 7 (Jose ruling): polarity & continuity COMPLETE 419/419 - no polarity test pending. TVANT Nov 23 reads 406 (records lag).
import re
D='data.js'; H='index.html'
def rep(src,old,new):
    n=src.count(old); assert n==1,(n,old[:80]); return src.replace(old,new)
s=open(D,encoding='utf-8').read()
m=re.search(r'// CACHE BUSTER [^\n]*',s); assert m
s=s[:m.start()]+'// CACHE BUSTER 20261207e - polarity & continuity complete 419/419 (Jose ruling Dec 7); Area D harnesses functional; MC all four; PIS accepted Dec 3'+s[m.end():]
a=s.index(' "pvFieldTests": {'); b=s.index('\n  },',s.index('"headline": "Vdc 406 of 419',a))
P=s[a:b]
P=rep(P,'"scope": 419,\n        "done": 406,\n        "open": 13,\n        "pct": 96.9,','"scope": 419,\n        "done": 419,\n        "open": 0,\n        "pct": 100,')
P=rep(P,'"c": "12A",\n        "scope": 110,\n        "done": 109,\n        "open": 1,\n        "pct": 99.09','"c": "12A",\n        "scope": 110,\n        "done": 110,\n        "open": 0,\n        "pct": 100')
P=rep(P,'"c": "12B",\n        "scope": 107,\n        "done": 95,\n        "open": 12,\n        "pct": 88.79','"c": "12B",\n        "scope": 107,\n        "done": 107,\n        "open": 0,\n        "pct": 100')
P=rep(P,'"z": "G",\n        "scope": 35,\n        "done": 34','"z": "G",\n        "scope": 35,\n        "done": 35')
P=rep(P,'"z": "D",\n        "scope": 18,\n        "done": 6','"z": "D",\n        "scope": 18,\n        "done": 18')
P=rep(P,'"vdc": "109/110"','"vdc": "110/110"')
P=rep(P,'"vdc": "95/107"','"vdc": "107/107"')
P=rep(P,'"trend": "','"trend": "<strong>Dec 7 — POLARITY AND CONTINUITY COMPLETE, 419 of 419 (Construction ruling: no polarity test pending; the TVANT Nov 23 cut still reads 406 — record filing lags).</strong> ')
P=rep(P,'"headline": "Vdc 406 of 419, IV 316 of 479 (Nov 23 cut); OTDR and VLF 4 of 4 — what is open is 12B"','"headline": "Polarity complete 419 of 419; IV 316 of 479; OTDR and VLF 4 of 4"')
s=s[:a]+P+s[b:]
s=rep(s,'TVANT Nov 23 cut: Vdc 406 of 419,','Polarity and continuity COMPLETE 419 of 419 (TVANT Nov 23 reads 406, records lag); TVANT Nov 23:')
s=rep(s,'· Vdc 406/419 · IV 316/479','· polarity 419/419 · IV 316/479')
s=rep(s,'"headline": "12B holds every open test: 18 Vdc in zone D, 3 groundings, 5 continuity, 3 precommissioning",','"headline": "Open test records sit on 12B: 3 grounding resistance, 5 continuity, 3 precommissioning — polarity complete",')
open(D,'w',encoding='utf-8').write(s)
h=open(H,encoding='utf-8').read()
h=rep(h,'data.js?v=20261207d','data.js?v=20261207e')
open(H,'w',encoding='utf-8').write(h)
print('ok')
