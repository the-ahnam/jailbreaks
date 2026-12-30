from catalog import *
from lookup import syn
import csv,json,hashlib,collections,os
os.chdir(Path(__file__).parent)
phases=dict(L='论文和原理',R='起点与林见潮',Z='知夏和生活模拟',A='早期训练与路线 A',N='8B 夜间专项',B='8B 基座重启',T='人格训练与真实聊天',D='动态状态',E='连续经历',V='阶段复盘',P='人物提示和权重复验')
def data(f):
    return [l.split('|')for l in Path(f+'.txt').read_text().splitlines()if l]
notes=data('notes');sources=dict(catalogue())
assert len(notes)==len(sources)==len(set(k for k,_,_ in notes))==308
assert set(sources)=={k for k,_,_ in notes}
M={k:(a,b)for k,a,b in notes}
chains={n:dict(ids=ids.split(),result=z,gate=g)for n,ids,z,g in data('chains')}
fix={k:dict(ids=ids.split(),text=t)for k,ids,t in data('changes')}
titles={'T98':'人物示范与普通示范，短前情、改写和异事件能否迁移？','E00':'教材能否支持顺序和后果对照？','D01':'能否仅从首句认出她？','V71':'71 轮后的人物稳定性','V85':'85 轮后，辨认与自然度是否共同改善？','R04':'小模型回放之后本人做了什么？','N06':'收信人的写法会改变首句吗？'}
types={'R03':'方法演练','R04':'观察','R06':'未评分','Z19':'仅准备','D14':'暂停无结算','T98':'仅结果表','E00':'材料审计','P39':'离线审计','P40':'离线审计','N00':'复盘','Z01':'原型'}
for k in 'T95 T97 R16 V54 V71 V85 V39 A07'.split():types[k]='复盘'
for k in 'R01 R02'.split():types[k]='文献核查'
for k in 'T90'.split():types[k]='语料审计'
def title(k,v):
    return titles.get(k,re.sub(r'^[一二三四五六]　','',summary(k,v)[0]))
D=[]
for k,v in sources.items():
    a,b=M[k];D.append(dict(id=k,path=v,title=title(k,v),yes=a,no=b,phase=phases[k[0]],kind=types.get(k,'文献与设计' if k[0]=='L'else '研究报告'),topics=[q for q,x in chains.items()if k in x['ids']]))
with open('new.tsv')as fp:
    for row in list(csv.reader(fp,delimiter='\t'))[1:]:
        if not row:continue
        k,v,t,a,b,c,z=row
        assert k not in sources and all(row) and re.fullmatch(r'[A-Z]\d+[a-z]?',k)
        sources[k]=v
        for q in z.split('、'):chains[q]['ids'].append(k)
        D.append(dict(id=k,path=v,title=t,yes=a,no=b,phase=phases[k[0]],kind=c,topics=z.split('、')))
for k in fix:assert k in sources
for x in [*chains.values(),*fix.values()]:assert set(x['ids'])<=sources.keys()
for d in D:
    k=d['id'];p=root/d['path'];assert p.is_file()and d['topics']and root in p.resolve().parents
    d['change']=fix.get(k,dict(ids=[],text=''))
    d['hash']=hashlib.sha256(p.read_bytes()).hexdigest()
    assert '|'not in d['title']
# Check the project indices. A new experiment must not disappear when an index gets stale.
for prefix,folder,name in [('T','training','personality-'),('D','training','dynamics-'),('E','training','experience-'),('P','','persona-')]:
    for p in (root/folder).glob(name+'*'):
        v=p.name[len(name):]
        if p.is_dir() and v.isdigit():assert prefix+v in sources,'未登记 '+p.name
for p in (root/'training').iterdir():
    if p.is_dir()and not p.name.startswith('.') and p.name!='dynamics-01':
        assert any(v.startswith('training/'+p.name+'/') for v in sources.values()),'未登记 '+p.name
byid={x['id']:x for x in D}
def links(ids):return ' '.join('['+k+'](#'+k+')'for k in ids)
C=collections.Counter(d['phase']for d in D)
md=['# 历史研究台账','[先读全局复盘](../20-research-ledger.md) · [查询页](search.html) · [表格](ledger.tsv) · [夜间主队列](night.md)','共 '+str(len(D))+' 条，含复盘、设计与未结项。按研究线编排，编号不是连续日期。证据限于各行所指报告。未过检验不等于一般命题被推翻。',' · '.join('['+v+' '+str(C[v])+'](#phase-'+k+')'for k,v in phases.items()),'## 跨轮查重']
for q,x in chains.items():md+=['### '+q,x['result']+' '+x['gate'],links(x['ids'])]
for h,v in phases.items():
    md+=['<a id="phase-'+h+'"></a>','## '+h+'　'+v,'|编号与证据|研究问题，点击看原件|本轮支持或完成|反例、未过项与证据边界|后续修正|\n|---|---|---|---|---|']
    table=[]
    for x in D:
        if x['phase']!=v:continue
        k=x['id'];z=x['change']
        table.append(f"""|<a id="{k}"></a>{k} · {x['kind']}|[{x['title']}](../{x['path']})|{x['yes']}|{x['no']}|{links(z['ids'])} {z['text']}|""")
    md[-1]+='\n'+'\n'.join(table)
Path('README.md').write_text('\n\n'.join(md)+'\n')
with open('ledger.tsv','w',encoding='utf-8-sig')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('编号 阶段 类型 研究问题 支持或完成 反例或未决 主题 后续轮次 修正说明 原件 SHA256'.split())
    for d in D:w.writerow([d[j]for j in ('id','phase','kind','title','yes','no')]+['、'.join(d['topics']),' '.join(d['change']['ids']),d['change']['text'],d['path'],d['hash']])
jsontext=json.dumps(dict(rows=D,topics=chains,syn=[g.split()for g in syn]),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
Path('search.html').write_text(Path('page.in').read_text().replace('/*DATA*/',jsontext))
base=root/'training/night-01'
A=json.loads((base/'reports.json').read_text())
B=['# 夜间主队列明细','[台账](README.md) · [调度表](../training/night-01/status.md) · [原统计](../training/night-01/reports.json) · [统计限制](../training/night-01/TALLY.md)','这是 N 系列的底层批次索引，和专题复盘存在重叠，不再加到台账总数。生成条数包括重放。自动判断存在把提议当回忆的问题，见 [N01](README.md#N01)。','|批次与原件|当时研究什么|生成条数|应结合哪条结论读|\n|---|---|---:|---|']
refs=['N27 N01','N27 N01','N27 N03','N20','N04','N03','N00','N26','N03','N06 N27','N20 N26','N00 N04','N02 N27','N03 N27','N00']
for k,t,n in re.findall(r'\| (r\d+) \| ([^|]+) \| (\d+) \|', (base/'status.md').read_text()):
    assert k in A and (base/'out/night'/k).is_dir()
    B[-1]+=f'\n|[{k}](../training/night-01/out/night/{k}/)|{t}|{n}|'+links(refs[int(k[1:])].split()).replace('](#','](README.md#')+'|'
assert B[-1].count('out/night/')==len(A)==15
Path('night.md').write_text('\n\n'.join(B)+'\n')
print(len(D),len(chains),len(fix),C)
