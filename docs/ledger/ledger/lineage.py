from catalog import *
import hashlib
def read(p):
    return {n:s for s,n in (line.split()for line in p.read_text().splitlines())}
src=root/'training/experience-10/results'
R=read(src/'receipt.sha256')
A={n:s for n,s in R.items()if re.fullmatch(r'I[1-3]-170[12]-s192\.(log|safetensors)',n)}
assert len(A)==12
print('轮次\t起点清单\t相符增量\t相符日志\t清单摘要')
for j in (16,17,23,32,37,39):
    p=root/'training'/('experience-confirm-01'if j==17 else 'experience-'+str(j))/'start.sha256'
    assert read(p)==A
    for n,h in A.items():
        if n.endswith('.log'):assert hashlib.sha256((src/n).read_bytes()).hexdigest()==h
    print('E'+str(j),p.relative_to(root),6,6,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t')
