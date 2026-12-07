# Dec 7 (Jose): anemometer resolved Fri Dec 4 -> closed everywhere.
import re
D='data.js'; H='index.html'
s=open(D,encoding='utf-8').read()
def rep(src,old,new):
    n=src.count(old); assert n==1,(n,old[:80]); return src.replace(old,new)
m=re.search(r'// CACHE BUSTER [^\n]*',s); assert m
s=s[:m.start()]+'// CACHE BUSTER 20261207c - anemometer resolved Fri Dec 4 (closed); MC all four circuits; PIS accepted Dec 3'+s[m.end():]
s=rep(s,'Open with the Owner: anemometer (PJM closes the substation Dec 8 without it), ','Anemometer for PJM resolved Fri Dec 4. Open with the Owner: ')
ri=s.index(' risks: [')
k=s.index('"headline": "Anemometer: PJM closes',ri); st=s.rindex('\n    {',ri,k); en=s.index('\n    },',k)+len('\n    },')
s=s[:st]+s[en:]
open(D,'w',encoding='utf-8').write(s)
h=open(H,encoding='utf-8').read()
h=rep(h,'data.js?v=20261207b','data.js?v=20261207c')
h=rep(h,'<li><strong>ANEMOMETER (Owner&rsquo;s #1):</strong> PJM closes the substation Dec 8 without it. Provisional unit sourced (due ~Dec 3, confirm installed); contract units 3 weeks, EOSOL scope.</li>','<li><strong>ANEMOMETER:</strong> resolved Fri Dec 4 &mdash; PJM requirement met.</li>')
h=rep(h,'<tr><td><strong>Anemometer</strong></td><td><span class="pill-bad">Critical</span></td><td>Provisional unit sourced; PJM closes the substation Dec 8 without it.<details class="assess"><summary>Detail</summary>Contract units: 3-week lead time, EOSOL scope under the SCADA contract.</details></td><td>Confirm installed today.</td></tr>','<tr><td><strong>Anemometer</strong></td><td><span class="pill-ok">Closed</span></td><td>Resolved Fri Dec 4 &mdash; PJM requirement met.</td><td>&mdash;</td></tr>')
open(H,'w',encoding='utf-8').write(h)
print('ok')
