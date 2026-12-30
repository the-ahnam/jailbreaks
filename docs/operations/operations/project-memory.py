"""macOS point-in-time inventory. No process control or networking."""
import os,subprocess,ctypes,datetime,collections,sys
from pathlib import Path
from statistics import median
import time
if sys.platform!='darwin':raise SystemExit('macOS only')
root=Path(__file__).resolve().parents[3]
product=root/'research/Codex/product'
size=int(subprocess.check_output(['sysctl','-n','hw.memsize']))
lib=ctypes.CDLL('/usr/lib/libproc.dylib',use_errno=True)
class Usage(ctypes.Structure):
    # Prefix shared by rusage_info_v0 and rusage_info_v1.
    _fields_=[('uuid',ctypes.c_ubyte*16)]+[(k,ctypes.c_uint64)for k in 'user system wakes idle pageins wired resident footprint'.split()]+[('pad',ctypes.c_uint64*118)]
def run(*argv):
    return subprocess.run(argv,text=True,capture_output=True,check=True).stdout.splitlines()
def measure():
    cwd={}
    for a in run('lsof','-nP','-a','-u',str(os.getuid()),'-d','cwd','-Fpn'):
        if a.startswith('p'):pid=int(a[1:])
        if a.startswith('n'):cwd[pid]=a[1:]
    ps={int(y[0]):(int(y[1]),y[2]) for x in run('ps','-axww','-o','pid=,ppid=,args=') if len(y:=x.split(None,2))==3}
    skip={os.getpid(),os.getppid()}
    apps={}
    for pid,(pp,cmd) in ps.items():
        if pid in skip:continue
        folder=Path(cwd.get(pid,'/'))
        if folder==product or product in folder.parents or str(product)+'/' in cmd:
            if 'lab.py' in cmd:cat='实验室'
            elif 'viewer.py' in cmd:cat='查看器'
            elif '-m chat.' in cmd:cat='聊天服务'
            else:cat='项目其他'
        elif root==folder or root in folder.parents or str(root)+'/' in cmd:cat='仓库工具'
        else:continue
        apps[pid]=cat
    for _ in range(6):
        for pid,(pp,_) in ps.items():
            if pp in apps and pid not in apps and pid not in skip:apps[pid]=apps[pp]
    data={}
    for pid,cat in apps.items():
        u=Usage()
        if lib.proc_pid_rusage(pid,1,ctypes.byref(u))==0:
            data[pid]=(cat,u.footprint,u.resident)
    return data
data=[]
for n in range(3):
    if n:time.sleep(2)
    data.append(measure())
print('# 项目本机内存抽查')
print()
print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'· 物理内存',round(size/2**30,2),'GiB · 15% 阈值',round(size*.15/2**20,2),'MiB')
print()
print('macOS proc_pid_rusage 的 phys_footprint 为主，包含压缩、换出等账项，resident_size 另列。两个数不相加。按工作目录和明确路径归属，含其子进程。仓库工具作为额外保守估算。排除测量脚本、共享桌面、共享编辑器及无法归属于项目的应用。只测收尾后留驻的服务，不代表整轮历史峰值。')
print()
print('|采样|归属|进程数|占用 MiB|常驻 MiB|物理内存占比|')
print('|---|---|---:|---:|---:|---:|')
for j,apps in enumerate(data,1):
    for name in ['实验室','查看器','聊天服务','项目其他','项目小计','仓库工具','含工具总计']:
        entries=[v for v in apps.values() if v[0]==name or name=='含工具总计' or (name=='项目小计' and v[0]!='仓库工具')]
        if not entries:continue
        f=sum(v[1]for v in entries);r=sum(v[2]for v in entries)
        print(f'|{j}|{name}|{len(entries)}|{f/2**20:.2f}|{r/2**20:.2f}|{100*f/size:.2f}%|')
print()
print('最后一次采样的进程编号')
print()
for name in sorted(set(v[0]for v in apps.values())):
    print('-',name,' '.join(map(str,sorted(pid for pid,v in apps.items()if v[0]==name))))
