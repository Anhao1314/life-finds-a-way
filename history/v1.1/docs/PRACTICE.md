# 实践指南 · Practice

[宪章](../CHARTER.md) · [研究计划](RESEARCH_PROGRAM.md)

## 先判断任务类型

| 任务 | 默认方式 |
| --- | --- |
| 明确、可逆、低风险 | 直接执行并检查结果 |
| 瓶颈不清、有多个可行解 | 建立基线，做最小判别实验 |
| 高成本或不可逆 | 明确授权、冻结验收、独立审查、必要时人工决定 |
| 缺资源或无法获得新证据 | 记录阻塞，停止或重新定义问题 |

不按模型品牌预设自主程度；以实际任务、能力证据与工具权限决定。轻量模型可缩小范围和增加验收，不必机械复制重型流程。

## 可直接使用的任务提示

```text
使命：真正需要改变什么，为什么值得做？
现实：当前基线、已知失败与已有资产是什么？
资源：时间、调用、计算和人类注意力预算。
边界：允许行动、禁止行动、需要另行授权的事项。
验收：可观察结果、比较对象、安全约束、停止条件。

请先核对现实，选择最有希望的路径。
可以反驳我的方案，但要给出理由或判别实验。
简单问题直接解决；重大不确定性先做最小验证。
在授权内推进，保留失败和未知，不自行放宽验收。
报告真实结果、成本、限制以及接受/回退/转向建议。
```

## 最小决策记录

```text
Decision ID / time / baseline:
Mission:
Hypothesis / alternative / no-change baseline:
Allowed scope / budget / stop conditions:
Frozen acceptance and negative controls:
Observed evidence / provenance:
Costs and adverse effects:
Unknowns / counterexamples:
Decision: ACCEPT | REVISE | REVERT | STOP | INCONCLUSIVE
Accepted scope / version / invalidation trigger / rollback:
Human approval when required:
```

用更短的记录也可以，前提是关键结论可追溯。实验状态与是否采纳分开记录；技术故障、未运行和科学失败不混用。

## 复盘与保留

先问是否改善了原目标，再问为什么。检查失败样本和成本，保留完整分母。候选经验先记录，经过独立检查后才变成正式基线。若环境变化，重新验证或撤回。

遇到反复工程故障时先检查继续尝试能否带来新信息。不要为满足“自进化”一词而生成更多模块、Agent 或自评报告。已有功能不满足验收时应保持真实状态。
