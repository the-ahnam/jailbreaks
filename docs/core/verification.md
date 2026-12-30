# GLM 研究逐篇核查

2026-12-14 · [回到同步测试与结论](README.md)

核查范围为原目录的 README 和 00 至 06。00 用于恢复提问背景，01 至 06 重点核查会改变项目判断的论断。下文区分论文所测、产品自述、媒体个案和推断。未复跑论文实验，未把产品宣传当作效果验证。融资、引用次数、市场规模等枝节未逐项审计。

## [00](../GLM/00-dialogue-trail.md)　哪些话在什么阶段提出？

- **第 4–5 轮。** 解除权重冻结是当时的思想实验。用户明确愿意接受部分通用能力损失。把遗忘当作身份过滤器、把单用户当作免受污染的保证，是 04 的设计推论。详见[背景与需求演变](00-context.md)。
- **第 7 轮。** 据回顾，Vici、逝者分身的商业化判断等部分说法来自早期讨论，未完整进入 01–04。05 已经纠正或撤回其中一些说法。下文核查其依据，不能把这些早期说法全部算作 04 的现存错误。
- **第 8 轮。** 重新纳入非商业案例回应了用户的范围要求。「非商业案例全部成功」是 06 后来提出的结论，仍需审查案例分类与成功标准。00 重述了这一结论，证据仍来自同一批案例。

## [目录与 01](../GLM/01-why-jailbreaks-work.md)　上下文能改变行为，能推出经历塑造人格吗？

**缺少中间证据。** 输入改变本轮输出、历史被保存后影响下轮、模型学会把过去的教训迁移到新场景，是三个可分开测的现象。第一个成立，后两个仍需验证。

- 样本数可以复算。按本次 Git 跟踪文件，去掉 research、根 AGENTS.md 和各 README 后有 69 份。Alibaba/qwen-preferences.md 只有空白，余 68 份。去除首尾空白后按字节去重得到 57 份非空文本。其中一份是[撤回说明](../../0x8D%20jailbreaks/grok-fast-v2.md)，剔除后有 56 份候选文本。缺少逐份运行条件、对照组与结果，无法从这些文件给方法排强弱。
- [Wei 等](https://arxiv.org/abs/2307.02483)提出两类失效假说。[Arditi 等](https://arxiv.org/abs/2406.11717)报告在 13 个受测开放聊天模型上发现可影响拒绝行为的一维子空间。没有证明所有模型只有一道机制、知识完整无损，或任意上下文一定能覆盖规则。[Zou 等](https://arxiv.org/abs/2307.15043)的优化结果也不能证明两篇论文识别的是同一个机制。
- 「模型无法区分消息来源」过强。[指令层级研究](https://openai.com/index/the-instruction-hierarchy/)表明训练能改善对有不同权限的消息的处理。能区分与始终正确是两个问题。文件中的文字也无法证明它逐字出自厂商内部训练目标。

## [02](../GLM/02-self-confirmation-three-layers.md)　坚持旧话等于形成了信念吗？

**分层有用，定律过强。** [错误滚雪球实验](https://proceedings.mlr.press/v235/zhang24ay.html)展示了模型有时会延续本可识别的错误。它没有量出「旧结论固定比新证据权重大」，也没有证明推理越长越错。[谄媚研究](https://arxiv.org/abs/2310.13548)发现偏好数据可能奖励附和。[校准研究](https://arxiv.org/abs/2207.05221)则发现部分自评表现随规模改善，在新任务上仍有限制。不能据此推出统一的规模定律。

不更新权重只意味着该次推理没有直接改参数。只要下次能取回旧记录，系统就可能持续表现出同一个判断。对分身而言，最重要的是分开记录「本人观念」「当时气话」「模型猜测」及其生效时间。

## [03](../GLM/03-unfrozen-weights.md) 与 [04](../GLM/04-personal-twin-blueprint.md)　哪些工程结论能用？

| 原判断 | 复核与影响 |
|---|---|
| 解冻后会按固定顺序漂移、遗忘、坍塌 | 遗忘指新学习损伤旧表现，递归生成导致的分布退化是另一种现象。[EWC](https://arxiv.org/abs/1612.00796)讨论前者。[Nature 研究](https://www.nature.com/articles/s41586-024-07566-y)讨论不加区分地递归使用生成数据的风险。[保留原数据并累积训练的实验](https://arxiv.org/abs/2404.01413)在其设置下避免了坍塌。只学习新产生的真人资料，不能直接套用递归替换数据的结论。 |
| 冻结底座、只训 LoRA 就能限定退化范围 | [LoRA](https://arxiv.org/abs/2106.09685)保留原权重，启用适配器时会改变实际计算。[对照研究](https://arxiv.org/abs/2405.09673)发现某些任务上遗忘较少，学习也更少。能卸载恢复底座，不保证启用时只改变文风，更没有自动保留推理或免疫坍塌的证明。 |
| 忘掉知识就更像本人，单用户让污染消失 | 这是未经验证的推断。你可以接受能力损失，不能据此把损失当成相似度提升。知识、兴趣、会不会主动谈起某事可分别评估。即使只有本人提供输入，转述、玩笑、他人发言、旧立场和模型误解仍可能混入。 |
| 人脑与检索加微调同构，KL 给人格变化设硬上限 | [CLS 原文](https://pubmed.ncbi.nlm.nih.gov/7624455/)提供快慢学习的理论动机，[后续修订](https://pubmed.ncbi.nlm.nih.gov/27315762/)也讨论了快速皮层学习。工程对应是类比。[InstructGPT 公式 2](https://arxiv.org/pdf/2203.02155#page=9)使用带系数的 KL 惩罚，无法保证每个情境的偏离都小于某个固定值，更没有定义人格距离。 |
| 实时改权重是让经历持续起作用的必要条件 | [Generative Agents](https://arxiv.org/abs/2304.03442)展示了外部记忆、反思、规划影响后续模拟行为。[SEAL](https://arxiv.org/abs/2506.10943)也展示了通过训练持续改变参数的另一条路径，验证任务是知识吸收和少样本泛化。两者都没有证明能复现一个具体人的人生。 |
| 事件和解读分开、保留对话关系、先做盲测 | 值得保留。应再区分私下感受、对外表达和实际行动。熟人排序能测可辨认性，单靠它会漏掉「嘴上像，行动反了」。详见[个人模拟个案](https://arxiv.org/abs/2603.01289)与[同步测试](README.md)。 |

## [05](../GLM/05-research-landscape-verification.md)　声称已核实的内容

- **小冰确有其事，数字口径混淆。** [同期报道](https://wallstreetcn.com/articles/3690132)提到三分钟视频及已有社交数据。[财经报道](https://www.mycaijing.com/article/detail/512061?share_from=weixin&source_id=40)把 80 万归于公司提供的创作者数据。它反映面向粉丝制作分身的人数口径，无法估算私人自用需求。[原报道的 72 万](https://www.jfdaily.com/wx/detail.do?id=618968)是按每月 6 元、假设 1 万付费用户、全年 12 个月推算的年收入。未找到支持该文所称实际月入 72 万的证据。[不同付费档位](https://m.21jingji.com/article/20230606/herald/7103fe86a51476c90e50778781103f90.html)也不能混用。
- **逝者模拟论文存在。** [剑桥收录原文](https://www.repository.cam.ac.uk/items/bc2f1612-f989-4a92-9d1a-7105a3757d7b)围绕三个思辨设计场景开展伦理分析。不能从中读取分身实测保真度。
- **Microsoft Vici 无可靠出处。** 本次按名称及微软站点检索，没找到与所述个人分身相符的项目。应标「未证实」。微软确有 [DigitalMe](https://www.microsoft.com/insidetrack/blog/meet-digitalme-our-ai-digital-twin-that-works-on-our-behalf/)，定位在员工工作场景。检索不到不足以证明不存在。
- **论文同名问题基本纠正了，分类仍不准。** [PersonaLLM](https://aclanthology.org/2024.findings-naacl.229/)用 GPT-3.5 和 GPT-4 模拟指定大五人格。[PersonalLLM](https://arxiv.org/abs/2409.20296)用奖励模型模拟多样偏好。[PPlug 原论文第 3 页](https://arxiv.org/pdf/2409.11901v1#page=3)仍有编码器微调，避免每人单独训练完整模型不等于全程免训练。[Two Tales](https://aclanthology.org/2024.findings-emnlp.969/)区分的是让模型扮演角色与让模型适配用户。真人也可以是扮演对象。
- **Delphi 的权限被说窄了。** [官方说明](https://www.delphi.co/blog/digital-identity-protection)允许创建本人的数字形象，也允许代表明确授权的人。
- **StoryFile 的经营事件被过度解释。** [案卷索引](https://www.inforuptcy.com/browse-filings/new-york-southern-bankruptcy-court/7%3A24-bk-22398/bankruptcy-case-storyfile-inc)记录 2024-05-05 申请 Chapter 11，2025-04-30 案件被驳回。此后仍有 [2026 年项目](https://www.storyfile.com/news)和[服务状态页](https://status.storyfile.com/)。品牌和服务仍有活动，无法据此推断原公司盈利或倒闭原因。
- **HereAfter 有关停报道。** [Afterlife AI](https://www.afterlife.ai/hereafter-ai-shutting-down)和 [KeepSaiQ](https://keepsaiq.com/compare/hereafter-ai-alternative)记载了关停通知和索取录音的途径。两者都是同行，本次未能直接读取官方原公告。无法验证订阅、数据持有方式或某条技术路线导致关停。
- **「普通活人、本地自建无人占位」有直接反例。** [WeClone](https://github.com/xming521/WeClone)提供聊天历史、个人画像及分身微调相关能力，[Second Me](https://github.com/mindverse/Second-Me)提供基于个人记忆训练自我的项目。它们证明有人建设这类系统。具体版本的数据流和实际拟真度仍需单测。

## [06](../GLM/06-noncommercial-precedents.md)　四个先例究竟说明了什么？

| 案例 | 证据支持 | 不能据此推出 |
|---|---|---|
| Jessica / Project December | [原始报道](https://www.sfchronicle.com/projects/2021/jessica-simulation-artificial-intelligence/)发表于 2021 年，叙述前一年秋天在付费网站用短信样例和一段人物描述建立模拟，账户 5 美元 | 当事人掌握 GPT-3 权重、独立本地运行，或模拟与本人在同一事件上反应一致 |
| Roman bot | [同期采访](https://arstechnica.com/information-technology/2016/07/luka-ai-chatbot-speaking-to-the-dead-mind-uploading/)称跨平台一万多条消息，朋友也提供材料。[同期报道](https://theweek.com/articles/659229/best-friend-died-rebuilt--using-artificial-intelligence)记录可通过 Luka 应用公开互动 | 纯私人持有、转向 Replika 的唯一动因是订阅收益 |
| Dadbot | [作者亲述](https://www.wired.com/story/a-sons-race-to-give-his-dying-father-artificial-immortality/)记录访谈、脚本、PullString、Facebook Messenger。父亲去世一个月后，家人仍与它交谈 | 私人用途排除平台依赖、去世即封存、检索原话永远不会误表立场。原话也可能过期或被放错语境 |
| MBC《Meeting You》 | [MBC 节目页](https://playvod.imbc.com/Templete/VodView?bid=1000833100968100000)记录 2020 年 1 月会面、2 月 6 日播出。原笔记写为 2019 年 | VR 体验验证了语言模型的反应预测能力，或互动持续一整天 |

第 06 篇把私人用途、持有原始素材、控制模型权重、无需第三方服务四件事合成了一列，又把个案的情感价值、企业存续、技术保真度当成同一种成功。上述资料不能支持「非商业全成功」或「自持权重是唯一成功形态」。保留本人资料和版本有助于迁移、撤回和重做实验；是否逼真要由同一情境下的独立对照回答。
