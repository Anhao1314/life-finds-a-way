# 证据与反例 · Evidence

2026-12-09 汇编。以下链接固定到已读取的提交；它们说明为什么值得提出 v1.1 的问题，不是对 Life Finds a Way 整体效果的因果检验。

| 案例 | 原始观察 | 限制及方法启发 |
| --- | --- | --- |
| [Deep Native / lastgreen](https://github.com/Anhao1314/lastgreen/blob/65aebc2e227d02f2bf73f1cab2f1ec1888b7abd0/docs/v0.1-pilot-findings.md) | 十组完整配对中 raw 8/10、skill 7/10；工具调用中位数 29→36；配对时间比中位数 1.20 | 提前暂停的小样本，环境拒绝操作影响两组；不能否定所有技能或当前版本。流程开销不等于增量能力 |
| [ClaimLedger e2e_003](https://github.com/Anhao1314/ClaimLedger/blob/04b48b5225aa79afa4be1a80360c4c629a70ab75/experiments/e2e_003/results.md) | 40 项任务中 judged brief 35/40、pure RAG 35/40、hybrid 34/40；跨语言准入出现误拒 | 该语料未证明治理比良好 RAG 提升任务成功率；治理的审计、写入与冲突定位价值应单独测量 |
| [G1Runtime 状态](https://github.com/Anhao1314/G1Runtime/blob/bbb339b95c95bb350c0523d2767d79c00d233b20/docs/CURRENT_STATUS.md) | M2.4 scientific INCONCLUSIVE、integrity PASS；M2.5A 三固定单元各一次，有界 Hold | 发布不等于晋升研究基线；已见状态不等于独立泛化、真机安全 |
| [RL-Sentinel 状态](https://github.com/Anhao1314/RL-Sentinel/blob/74c08293c12e9cc7653acdeec4a59470f1e6feee/docs/CURRENT_STATUS.md) | 受控规则在 70% 时识别 6/12 失败、0/6 误停、一次弃权；原预测目标退役 | 自然失败泛化与生产干预安全未建立；失败可以支持停止某条研究路线 |
| [FCode 状态](https://github.com/Anhao1314/FCode/blob/5c86c00d89c45129c5a92e584fe96baa97ab9ad6/flowcredit/docs/CURRENT_STATUS.md) | 历史 OFFLINE_SCRIPTED Runtime 证据 | 不证明真实模型成功率或通用独立 verifier；须区分基础设施与模型收益 |
| [EvidenceRun 状态](https://github.com/Anhao1314/EvidenceRun/blob/9f7a7df0eeadda56ae8d9c4435026200045622d7/docs/CURRENT_STATUS.md) | 真实 Codex 执行与评审有记录；REAL_REPAIR_EVIDENCE_NOT_OBSERVED | 确定性修复测试不证明真实模型修复；产品验收独立于运行时回归 |

原始个人叙事见 [origin story](origin-story.md)，其中 FlowCredit 的反思是个人经验，不是本轮独立验证的用户效用研究。没有为了强化新理念而改写原有结论。

**证据等级不能随叙事升级。** 上表不是新实验、不是统一统计样本，也不能把不同任务、模型、预算或分母合并成一个总成功率。

## v2.0 补充

此处历史案例保持原始叙事与分母；外部研究见 [LITERATURE](LITERATURE.md)。对六个项目的选择是目的性选样，不是因果估计。新增解析示例见 [FORMAL_MODEL](FORMAL_MODEL.md)，当时的 [研究协议](RESEARCH_PROGRAM.md) 尚未执行。

## 2026-12-18 · 评分诊断

[R0a](../research/r0/README.md) 给出一个构造性反例。强制要求非必要步骤会在交付相同的两条路径之间制造 20 个百分点的通过率差。该结果说明评分偏差可以出现，不能估计现实发生率。
