# Dec 7 2026 run: PIS accepted (Owner certificate Dec 3), TVANT Nov 23 cut, risks re-ranked.
import re
D='data.js'; H='index.html'
s=open(D,encoding='utf-8').read()
def rep(old,new,scope=None,count=1):
    global s
    src = s if scope is None else scope
    n=src.count(old); assert n==count,(n,old[:80])
    return src.replace(old,new)
# ---- cache buster
m=re.search(r'// CACHE BUSTER [^\n]*',s); assert m
s=s[:m.start()]+'// CACHE BUSTER 20261207a - PIS accepted by the Owner (certificate dated Dec 3); TVANT Nov 23 cut; risks re-ranked for the Dec 7 Owner call'+s[m.end():]
# ---- pvFieldTests block (scoped)
a=s.index(' "pvFieldTests": {'); b=s.index('"headline": "IV 316 of 479',a); b=s.index('\n',b)
P=s[a:b]
P=rep('"asOf": "TVANT commissioning portal (GEO), cut Thu Nov 12, 2026 (published 11:03 UTC)"','"asOf": "TVANT commissioning portal (GEO), cut Mon Nov 23, 2026 (published 10:01 UTC) — not re-cut since"',P)
P=rep('"scope": 419,\n        "done": 400,\n        "open": 19,\n        "pct": 95.47,','"scope": 419,\n        "done": 406,\n        "open": 13,\n        "pct": 96.9,',P)
P=rep('"c": "12B",\n        "scope": 107,\n        "done": 89,\n        "open": 18,\n        "pct": 83.18','"c": "12B",\n        "scope": 107,\n        "done": 95,\n        "open": 12,\n        "pct": 88.79',P)
P=rep('"z": "D",\n        "scope": 18,\n        "done": 0','"z": "D",\n        "scope": 18,\n        "done": 6',P)
P=rep('"vdc": "89/107"','"vdc": "95/107"',P)
P=rep('"trend": "','"trend": "<strong>Nov 23 cut: Vdc 400 → 406 of 419 (zone D 0 → 6 of 18, all on 12B).</strong> IV holds 316 of 479; grounding 20/23, continuity 18/23, precommissioning 20/23, MCU 12/13 unchanged. PRIOR — ',P)
P=rep('"headline": "IV 316 of 479, all validated; OTDR 4 of 4; grounding 20 of 23 — what is open is 12B"','"headline": "Vdc 406 of 419, IV 316 of 479 (Nov 23 cut); OTDR and VLF 4 of 4 — what is open is 12B"',P)
s=s[:a]+P+s[b:]
# ---- contract milestones
s=rep('"forecast": "Energization targeted Nov 19–20",\n  "status": "At Risk",\n  "note": "','"forecast": "ACHIEVED — Owner accepted PIS, certificate dated Dec 3, 2026",\n  "status": "Complete",\n  "note": "<strong>Dec 7: the Owner accepted PIS — Owner Acceptance of PIS Certificate dated Dec 3, 2026, signed copy received Dec 7. All inverters were energized Nov 24; the last two were brought into communication Dec 1.</strong> PRIOR — ')
s=rep('"forecast": "Dec 5, 2026 (last circuit)",','"forecast": "Date to be re-issued — needs 100% output, as-builts and the capacity / availability tests",')
s=rep('"forecast": "Dec 9, 2026 (last circuit) — 9 d past contract",','"forecast": "Date to be re-issued after PIS (last schedule: Dec 9)",')
# ---- commissioning.pv milestones
s=rep('"now": "Nov 19 backfeed",\n          "note": "SET backfeed Thu Nov 19; load test Tue Nov 24"','"now": "ENERGIZED",\n          "note": "all inverters energized Nov 24; last two communicating Dec 1"')
s=rep('"now": "Nov 24 load test",\n          "note": "40 A protection check at 69 kV needs export; up to 8 inverters hot-commissioned Nov 22–23"','"now": "PIS ACCEPTED",\n          "note": "Owner certificate dated Dec 3"')
s=rep('"plan": "Nov 30",\n          "now": "Dec 9",\n          "note": "9 d past contract; downstream dates owed"','"plan": "Nov 30",\n          "now": "date owed",\n          "note": "last schedule Dec 9; not re-issued since PIS"')
s=rep('"asOf": "Nov 9 — MC 11A + 11B granted · Vdc 400/419 · VLF 4/4 · energization ~Nov 19"','"asOf": "Dec 7 — PIS accepted (Dec 3) · all inverters energized · Vdc 406/419 · IV 316/479"')
# ---- control asOf
s=rep('"asOfShort": "Nov 18 — punch 62/145 closed (EPC) · backfeed Nov 19 · 12A+12B final Nov 19 · load test Nov 24"','"asOfShort": "Dec 7 — PIS accepted Dec 3 · all inverters energized · Owner call today"')
i=s.index('"asOf": "<strong>Nov 18 sweep'); j=s.index('",\n',i)
s=s[:i]+'"asOf": "<strong>Dec 7 — the Owner accepted PIS (certificate dated Dec 3, 2026).</strong> All inverters energized Nov 24 (the last held for heaters in its DC cabinets); the last two brought into communication Dec 1. TVANT Nov 23 cut: Vdc 406 of 419, IV 316 of 479, grounding 20/23, precommissioning 20/23. NO DAILY PRODUCTION REPORT SINCE OCT 29 — cable 257,764 lf (95.56%) and project figures held. Open with the Owner: anemometer (PJM closes the substation Dec 8 without it), steel inverter platforms vs earth pads, SWPPP closure, capacity / availability test procedure, as-builts. Punch list held at the Nov 18 register'+s[j:]
s=rep('"asOfISO": "2026-11-09",','"asOfISO": "2026-12-07",',count=s.count('"asOfISO": "2026-11-09",'))
# ---- risks: drop the three passed Nov items and the superseded backfill card, add five on top
ri=s.index(' risks: [')
def drop(head):
    global s
    k=s.index('"headline": "'+head,ri); st=s.rindex('\n    {',ri,k); en=s.index('\n    },',k)+len('\n    },')
    s=s[:st]+s[en:]
for h in ['Load test Tue Nov 24','SET backfeed Thu Nov 19','12A + 12B final electrical inspection','Inverter access: backfill around 23 inverters']: drop(h)
new=[
('CONTROLLING: GameChange close-out dispute (pending payment) — not attending tracker-commissioning calls','COD controlling constraint — Dec 7, 2026.','<strong>The main restriction to COD is the close-out dispute with the tracker supplier, linked to the pending payment: the supplier is not attending the tracker-commissioning calls.</strong> Trackers are not in tracking mode; the node-controller scan needs the supplier to enable its app, and the fibre converters for MCU 13 are supplier scope. COD needs 100% output and as-builts: all inverters are energized and communicating; the 20 two-string harnesses in Area D remain; substation as-built package sent for review Dec 3, PV as-builts undated. The Owner has also been asked by the supplier to pay it directly — commercial position held by management.','critical','Management + Commissioning'),
('Anemometer: PJM closes the substation Dec 8 without it — provisional unit sourced, contract units 3 weeks out','Wind measurement for PJM — Dec 7, 2026.','The Owner calls this the top item. A provisional unit was sourced to meet the PJM requirement while the SCADA supplier procures the contractual units (3-week lead time, inside the SCADA supply scope). <strong>Confirm the provisional unit is installed and reporting before Dec 8.</strong>','critical','Commissioning + SCADA'),
('Inverter platforms: Owner wants the steel platforms — earth pads seen as provisional and not compacted','Inverter access — Dec 7, 2026.','The Owner (Dec 2): install the steel platforms; the earth pads built are viewed as provisional and were not compacted. Keeping them needs a design submitted for Owner approval. Engineering proposals expected this week; no design issued yet. Commit a date for the design package plus compaction testing on the pads already built.','critical','Engineering + Site'),
('Capacity and availability test procedure owed to the Owner — being written from the contract','Test procedure — Dec 7, 2026.','The Owner asked Nov 30 for the capacity and availability procedure. It is being drafted from the contract with engineering input; no record yet that it was sent. Proposal: availability test runs now, capacity test when irradiance meets the contract minimum.','high','Commissioning'),
('SWPPP: Owner wants it closed — the Notice of Termination needs stabilization, realistic in spring','SWPPP close-out — Dec 7, 2026.','Weekly consultant inspections continue (last Dec 1): track-out on 50th Ave, silt fence down in A and C (areas stabilized, fence can be removed), minor gully in Area B reaching the access road, substation driveway to stabilize. Owner wants a joint walk with its environmental consultant and the civil subcontractor so the list is closed in one pass.','watch','Civil + Environmental'),
]
txt=''.join('\n    {\n      "headline": %s,\n      "title": %s,\n      "note": %s,\n      "level": "%s",\n      "owner": "%s"\n    },'%(__import__('json').dumps(h,ensure_ascii=False),__import__('json').dumps(t,ensure_ascii=False),__import__('json').dumps(n,ensure_ascii=False),l,o) for h,t,n,l,o in new)
s=s[:ri+len(' risks: [')]+txt+s[ri+len(' risks: ['):]
open(D,'w',encoding='utf-8').write(s)
# ---- index: data.js cache token
h=open(H,encoding='utf-8').read()
assert h.count('data.js?v=20261118b')==1
h=h.replace('data.js?v=20261118b','data.js?v=20261207a')
o1='<li><strong>OPEN:</strong> capacity &amp; availability test procedure, tracker commissioning (GameChange app),'
assert h.count(o1)==1
h=h.replace(o1,'<li><strong>CONTROLLING CONSTRAINT:</strong> GameChange contract close-out dispute (pending payment); the supplier is not attending the tracker-commissioning calls &mdash; trackers not in tracking mode, COD needs 100% output.</li>\n          <li><strong>OPEN:</strong> capacity &amp; availability test procedure,')
o2="<td><span class=\"pill-watch\">Open</span></td><td>All inverters energized Nov 24"
assert h.count(o2)==1
h=h.replace(o2,"<td><span class=\"pill-bad\">Blocked</span></td><td>GameChange close-out dispute (pending payment): supplier not attending tracker-commissioning calls. All inverters energized Nov 24")
o3='          <li><strong>SWPPP:</strong> weekly consultant inspections, last Dec 1. Owner wants it closed; NOT needs stabilization, realistic in spring.</li>\n'
assert h.count(o3)==1
h=h.replace(o3,'').replace('<li><strong>OPEN:</strong> capacity &amp; availability test procedure,','<li><strong>OPEN:</strong> SWPPP close-out (stabilization first), capacity &amp; availability test procedure,')
open(H,'w',encoding='utf-8').write(h)
print('ok')
