# Z30　她知道这一句离上一句过多久？

[本机回放](http://127.0.0.1:61222/) · [离线报告](report.md) · [下一轮](next.md)

本轮验证时间信息是否能改善知夏的跨日对话。完整手机日期和时分在日期问答中明显有效，相对时间标签没有稳定效果。三天整体自然度尚未证明提升。

## 资料

- [事前约定](plan.md)
- [时间单句结果](timepaths.jsonl)
- [时间混排](timeblind.txt)
- [时间统计](time-stats.txt)
- [顺序和完整日期对照](order-results.tsv)
- [上一轮真实回复回访](past.tsv)
- [三天路径](episodes.jsonl)
- [逐句请求审计](stats.txt)
- [暂停与发送回归](permit.tsv)
- [生活状态窗口测试](window.tsv)
- [来信路由测试](routes.tsv)
- [手机重放](traces.jsonl)
- [日程回归](safe.txt)
- [同刻冲突](race.tsv)
- [复算脚本](verify.sh)

运行 bash 95/verify.sh 会在临时目录中检查归档和重放，不会重新调用模型。
