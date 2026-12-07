# Dec 7 (Jose): MC granted on 12A and 12B -> all four circuits; COD / SC keep the original forecast dates.
import re
D='data.js'; H='index.html'
s=open(D,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:80]); s=s.replace(old,new)
m=re.search(r'// CACHE BUSTER [^\n]*',s); assert m
s=s[:m.start()]+'// CACHE BUSTER 20261207b - MC granted on all four circuits (12A + 12B confirmed Dec 7); PIS accepted Dec 3; COD / SC keep the original forecast dates'+s[m.end():]
rep('"forecast": "11A + 11B MC GRANTED · 12A submitted Nov 3 · 12B this week · plant-wide request next week · energization ~Nov 19–20",','"forecast": "MC GRANTED on all four circuits (11A, 11B, 12A, 12B) · SET Oct 20 · PIS accepted Dec 3",')
rep('"forecast": "Circuits 11A and 11B achieved · 12A submitted Nov 3 · 12B to follow · SET achieved Oct 20",\n  "status": "At Risk",\n  "note": "','"forecast": "ACHIEVED — all four circuits granted (12A + 12B confirmed Dec 7) · SET Oct 20",\n  "status": "Complete",\n  "note": "<strong>Dec 7: MC granted on all four circuits — 12A and 12B confirmed.</strong> PRIOR — ')
rep('"forecast": "Date to be re-issued — needs 100% output, as-builts and the capacity / availability tests",','"forecast": "Dec 5, 2026 (last circuit)",')
rep('"forecast": "Date to be re-issued after PIS (last schedule: Dec 9)",','"forecast": "Dec 9, 2026 (last circuit) — 9 d past contract",')
rep('"plan": "Nov 30",\n          "now": "date owed",\n          "note": "last schedule Dec 9; not re-issued since PIS"','"plan": "Nov 30",\n          "now": "Dec 9",\n          "note": "9 d past contract"')
rep('"mc": "MC package submitted Nov 3",','"mc": "MC GRANTED",')
rep('"scada": "boxes 6/6 · fibre loop 6/6",\n          "status": "At Risk"\n        },\n        {\n          "circuit": "12B",\n          "mc": "MC package pending · INV-07/08/10 open",','"scada": "boxes 6/6 · fibre loop 6/6",\n          "status": "Complete"\n        },\n        {\n          "circuit": "12B",\n          "mc": "MC GRANTED",')
rep('"scada": "boxes 6/6 · fibre loop 6/6",\n          "status": "Critical"','"scada": "boxes 6/6 · fibre loop 6/6",\n          "status": "At Risk"')
rep('"name": "Circuit MC 11A / 11B",\n          "plan": "Oct 2 / Oct 10",\n          "now": "GRANTED",\n          "note": "12A submitted Nov 3; 12B this week"','"name": "Circuit MC (all four)",\n          "plan": "Oct 2 – Oct 24",\n          "now": "GRANTED",\n          "note": "11A + 11B Nov 6; 12A + 12B confirmed Dec 7"')
rep('"asOfShort": "Dec 7 — PIS accepted Dec 3 · all inverters energized · Owner call today"','"asOfShort": "Dec 7 — MC all 4 circuits · PIS accepted Dec 3 · all inverters energized"')
rep('"asOf": "<strong>Dec 7 — the Owner accepted PIS (certificate dated Dec 3, 2026).</strong>','"asOf": "<strong>Dec 7 — MC granted on all four circuits; the Owner accepted PIS (certificate dated Dec 3, 2026).</strong>')
ri=s.index(' risks: [')
def drop(head):
    global s
    k=s.index('"headline": "'+head,ri); st=s.rindex('\n    {',ri,k); en=s.index('\n    },',k)+len('\n    },')
    s=s[:st]+s[en:]
for h in ['12B is the last circuit open','Milestone dates not restated since Oct 12']: drop(h)
open(D,'w',encoding='utf-8').write(s)
h=open(H,encoding='utf-8').read()
assert h.count('data.js?v=20261207a')==1
h=h.replace('data.js?v=20261207a','data.js?v=20261207b')
o='<li><strong>PIS ACCEPTED:</strong> Owner Acceptance of PIS Certificate dated Dec 3, signed copy received Dec 7.</li>'
assert h.count(o)==1
h=h.replace(o,'<li><strong>MC + PIS:</strong> MC granted on all four circuits (12A + 12B confirmed Dec 7); Owner Acceptance of PIS Certificate dated Dec 3. COD Dec 5 / SC Dec 9 per the last schedule.</li>')
open(H,'w',encoding='utf-8').write(h)
print('ok')
