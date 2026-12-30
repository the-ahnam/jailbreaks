"""Offline query. Multiple arguments are ANDed, aliases expand within each argument."""
from pathlib import Path
import csv,sys,re
root=Path(__file__).resolve().parent
syn=['履约 守约 失约 承诺 兑现 旧约','代价 成本 付费 付出 让步','换法 变通 换办法 受阻','编造 捏造 虚构 幻觉 无据','迁移 泛化 跨事 跨情境','识别 辨认 认人 可辨','选项 顺序 换位 位置','口气 语气 口吻 话风 文风','主动 自发 争取','种子 随机 重抽','未完成 暂停 未评分 仅准备 仅结果表','提示 传记 人物卡','行动 取舍 决定 选择','归属 主体 串人 串位']
def alternatives(s):
    return next((g.split()for g in syn if s in g.split()),[s])
def find(args):
    with (root/'ledger.tsv').open(encoding='utf-8-sig')as f:
        for x in list(csv.reader(f,delimiter='\t'))[1:]:
            if all((a.upper()==x[0].upper()if re.fullmatch('[a-zA-Z][0-9]{2,}[a-zA-Z]?',a) else any(b.lower()in ' '.join(x[:7]+[x[8]]).lower()for b in alternatives(a)))for a in args):yield x
if __name__=='__main__':
    if not sys.argv[1:]:raise SystemExit('用法示例  python3 -B ledger/lookup.py 承诺 变通')
    M=list(find(sys.argv[1:]))
    for x in M:print(x[0],x[3],'｜',x[4],'｜',x[5],('→ '+x[7]+' '+x[8])if x[7]else '',x[9])
    print(len(M),'条。未命中时先查相近主题与原件。')
