# Z36　结构化输出修复后，候选情绪是否值得保留？

[报告](report.md) · [下一步](next.md) · [单请求结果](single36.jsonl) · [错误诊断](diag.txt)

Z35 的 ValueError 根因是 max_tokens=8 截断 JSON。改为 16 后 24/24 请求成功，事实句 24/24 保留。候选选择仍过于偏向通用 0 号，尚未证明自然度提升。
