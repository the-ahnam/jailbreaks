# human-zhixia 迁移分层

## 核心层

`docs/core`、`docs/product-latest`、`docs/ledger`、`docs/operations` 和 `docs/zhixia`。这部分足够在另一台电脑恢复研究目标、研发路线、当前结论、总账和知夏的必要人物资料。

## 扩展层

原仓库中的全部 `research/Codex/product` 历史、`benchmark`、`person-studies`、`training`、`training-literature` 和全部原始 JSONL。它们用于复核和重新分析，初次启动不必传。

## 不进入 Git

Codex 会话文件、账号状态、SSH 私钥、Spark 缓存、模型权重和运行时临时文件。会话单独通过 `.codex` 迁移，私钥不迁移。
