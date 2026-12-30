from pathlib import Path
import re,sys
root=Path(__file__).resolve().parents[1]
def source(k,path):
    p=root/path
    assert p.is_file(),p
    yield k,path
def catalogue():
    for i,path in enumerate(['03-session-to-weights.md','08-person-training.md']+[str(v.relative_to(root)) for d in ['person-studies','training-literature']for v in sorted((root/d).glob('0*.md'))],1):yield from source('L%02d'%i,path)
    for i,path in enumerate('verification.md precedents.md replay/README.md replay/observation-01.md replay/spark-comparison.md editor/protocol.md identity/README.md identity/followup/README.md identity/source/README.md first-person/README.md first-person/round2/README.md first-person/models/README.md first-person/paths/README.md first-person/state/README.md first-person/overnight/README.md 04-evidence.md'.split(),1):yield from source('R%02d'%i,path)
    for i,d in enumerate('/ sources memory promise replan alignment transit habit timing rhythm enact present evidence repair recipient forecast pending followup character'.split(),1):
        yield from source('Z%02d'%i,'zhixia/'+(''if d=='/'else d+'/')+'README.md')
    yield from source('Z20','benchmark/README.md')
    for i,d in enumerate(['pilot01','pilot02','perspective','route-a']+['route-a'+str(i)for i in range(2,7)],1):yield from source('A%02d'%i,'training/'+d+'/README.md')
    yield from source('A01b','training/pilot01/compare/README.md')
    yield from source('N00','training/night-01/README.md')
    for i,n in enumerate('REVIEW DELIVERY FOURTH ECHO CARD SPEAKER CONTACT EPISODE REGRET REPEAT CROSS WINDOW RHYTHM LIVE SAMPLING CONCRETE FOLLOWING HALF LOCKED LOOP MISSED PHRASE SPARE TIMING TURN WEEK'.split(),1):
        yield from source('N%02d'%i,'training/night-01/'+n+(''if i<4 else '-RESULTS')+'.md')
    yield from source('N27','training/night-01/OBSERVATIONS.md')
    for i in range(1,5):yield from source('B%02d'%i,'training/base8-%02d/README.md'%i)
    for i in range(1,99):
        yield from source('T%02d'%i,'training/personality-%02d/'%i+('results.md'if i==98 else 'README.md'))
        if i in (54,71,85):yield from source('V%d'%i,'training/review-%d/README.md'%i)
    for i in range(1,15):
        yield from source('D%02d'%i,'12-personality-dynamics.md'if i==1 else 'training/dynamics-%02d/'%i+('prereg.md'if i==14 else 'README.md'))
    for i in range(40):
        yield from source('E%02d'%i,'16-experience-log.md'if i==0 else 'training/experience-confirm-01/REPORT.md'if i==17 else 'training/experience-%02d/README.md'%i)
        if i==20:yield from source('E20b','training/experience-20/fit/README.md')
    yield from source('V39','18-persona-prompt-review.md')
    for i in range(1,63):yield from source('P%02d'%i,'persona-%02d/'%i+('README.md'if i==1 else 'report.md'))
def clean(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').replace(chr(96),'').strip()
def summary(k,path):
    lines=(root/path).read_text().splitlines()
    if k=='E00':lines=lines[14:21]
    if k=='D01':lines=lines[50:112]
    title=clean(lines[0].lstrip('#')).strip()
    title=re.sub(r'^(?:[A-Z]\d{2}|第 *\d+ *轮|M\d *第 *\d+ *轮)[ ·　、：]*','',title)
    ok=[(n+1,clean(s)) for n,s in enumerate(lines)if len(clean(s))>=26 and not s.startswith(('|','#','[','2026','>','!'))and ' · 'not in s[:18]]
    if k=='D01':ok=[(n+50,s)for n,s in ok]
    if k=='E00':ok=[(n+14,s)for n,s in ok]
    return title,ok
if __name__=='__main__':
    for k,path in catalogue():
        if k[0]not in sys.argv[1]:continue
        t,b=summary(k,path)
        print(k,t[:28],(b[0][1]if b else '?')[:int(sys.argv[2])])
