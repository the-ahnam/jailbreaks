from catalog import *
import os,hashlib,csv
from lookup import find
os.chdir(Path(__file__).parent)
for f in ['README.md','night.md','../20-research-ledger.md']:
    s=Path(f).read_text()
    for link in re.findall(r'\]\(([^)]+)\)',s):
        loc,_,anchor=link.partition('#')
        if loc.startswith('https'):continue
        p=Path(f).parent/loc if loc else Path(f)
        assert p.exists(),(f,p)
        if anchor:assert 'id="'+anchor+'"'in p.read_text(),(p,anchor)
d=list(find([]))
for r in d:assert hashlib.sha256((root/r[9]).read_bytes()).hexdigest()==r[10],r[0]
assert len(d)>=308
for s,n in [('T',98),('D',14),('P',62),('E',39)]:
    assert {s+str(i).zfill(2)for i in range(1,n+1)}<={r[0] for r in d}
for q,k in [(['E17'],'E17'),(['变通','承诺'],'E37'),(['顺序','短答'],'P62'),(['未完成'],'D14')]:
    assert any(x[0]==k for x in find(q)),(q,k)
print('all ledger sources, numbering, cross-links, lookups checked')
