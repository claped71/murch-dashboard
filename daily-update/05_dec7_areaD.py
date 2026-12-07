# Dec 7 (Jose): Area D harnesses installed and functional.
import re
D='data.js'; H='index.html'
def rep(src,old,new):
    n=src.count(old); assert n==1,(n,old[:80]); return src.replace(old,new)
s=open(D,encoding='utf-8').read()
m=re.search(r'// CACHE BUSTER [^\n]*',s); assert m
s=s[:m.start()]+'// CACHE BUSTER 20261207d - Area D harnesses installed and functional (Jose, Dec 7); anemometer closed; MC all four; PIS accepted Dec 3'+s[m.end():]
s=rep(s,'all inverters are energized and communicating; the 20 two-string harnesses in Area D remain;','all inverters are energized and communicating; the Area D harnesses are installed and functional (Dec 7);')
open(D,'w',encoding='utf-8').write(s)
h=open(H,encoding='utf-8').read()
h=rep(h,'data.js?v=20261207c','data.js?v=20261207d')
h=rep(h,'llection and surplus cable removal; 20 two-string harnesses Area D; wire-management rings;','llection and surplus cable removal; wire-management rings;')
h=rep(h,'Tracker commissioning (GameChange); 20 Area D harnesses.','Tracker commissioning (GameChange). Area D harnesses installed and functional.')
open(H,'w',encoding='utf-8').write(h)
print('ok')
