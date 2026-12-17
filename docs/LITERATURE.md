# 文献研究 · Literature & prior art

截至 2026-12-09 的定向叙述性研究。选取与本纲领的关键机制直接相关的原始论文、摘要、出版页和研究者报告；并非系统综述、逐篇全文复现或最新性穷尽检索。以下结论按原研究范围理解，2026 年 arXiv 工作标为预印本。

## 1. 思想谱系

| 来源 | 对问题的解释 | 不可外推 |
| --- | --- | --- |
| [Popper，科学哲学（SEP）](https://plato.stanford.edu/entries/popper/) | 以可批判的猜想和检验替代确定性；观察也受理论影响 | 经验反例未必单独确定哪个辅助假设错误 |
| [Campbell, 1960, Blind variation and selective retention](https://pubmed.ncbi.nlm.nih.gov/13690223/) | 创造性和知识过程的变化与选择框架 | 不是 LFAW 的原创机制，也不是 AI 生命证明 |
| [Simon, 1991, Bounded Rationality and Organizational Learning](https://doi.org/10.1287/orsc.2.1.125) | 有限理性将决策置于资源与组织条件中 | 不保证任意启发式有效 |
| [March, 1991, Exploration and Exploitation](https://doi.org/10.1287/orsc.2.1.71) | 短期利用与长期探索之间的资源冲突 | 不存在可直接移植到所有 Agent 的探索比例 |
| [Howard, 1966, Information Value Theory](https://ieeexplore.ieee.org/abstract/document/4082064/authors) | 信息的价值取决于它能否改善决策 | 概率、效用必须有可靠依据；不许可越权 |
| [Sutton, 2019, The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) | 通用搜索和学习有长期规模优势 | 不是删除安全约束、领域工具和评价的理由 |
| [Chollet, 2019, On the Measure of Intelligence](https://arxiv.org/abs/1911.01547) | 当前技能与获取新技能的效率不同 | 一套 Agent 基准不能独立确定普遍智能 |

历史上的科学方法并非单靠一次实验产生确定性；组织学习亦非单靠增加探索产生生产力。将两者移植到 Agent 研究时，需分别考虑信息价值、选择机制的错误及资源稀缺。

## 2. 近两年的技术证据：搜索能够改进什么？

| 来源及状态 | 研究报告中的结果 | 对 v2.0 的意义 |
| --- | --- | --- |
| [Zhang et al., Darwin Gödel Machine, 2025](https://arxiv.org/abs/2505.22954)，预印本 | 编码 agent 自身代码变体归档与经验选择；SWE-bench 20%→50%，Polyglot 14.2%→30.7% | 候选树与实测选择已有先例；基准提升不等于递归无限增长或安全证明 |
| [Agrawal et al., GEPA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) | 用轨迹反馈和 Pareto 搜索改进提示，在论文所测任务上获得收益 | 语言反馈可以成为候选改进来源；不是所有反思有效 |
| [Lee et al., Meta-Harness, 2026](https://arxiv.org/abs/2603.28052)，预印本 | 在线分类 +7.7 个百分点且上下文 token 为原对照的约四分之一；检索数学任务跨五个留出模型平均 +4.7 点 | Harness 可在权重不变时改善系统结果；要区分搜索成本、部署成本和迁移 |
| [Zhang et al., Self-Harness, 2026](https://arxiv.org/abs/2606.09498)，预印本 | Terminal-Bench 2.0 留出评测三模型分别 40.5→61.9、23.8→38.1、42.9→57.1% | 模型特定弱点可反馈到 Harness；独立回归与留出测试是重要前提 |
| [Lin et al., Agentic Harness Engineering, 2026 v5](https://arxiv.org/abs/2604.25850v5)，预印本（11-22 修订） | 十次迭代中 Terminal-Bench 2 pass@1 从 69.7→77.0%；报告跨基准与跨模型迁移 | 可观测组件、经验和修改预测值得研究；未独立复现其归因与结果 |
| [Gao et al., EvoAgentBench, 2026](https://arxiv.org/abs/2607.05202)，预印本 | 四领域，528/267 训练/测试任务；整理后的技能可迁移，但没有自动方法在所有设置均获正收益 | 经验编码、路由、使用需分别验证，不能只数记忆条目 |
| [Chen et al., Are Self-Evolving Agents Continual Learners?, 2026](https://arxiv.org/abs/2610.25858)，预印本 | 四种漂移任务流、三类方法；全局修改有干扰与遗忘，检索亦有冲突 | 把稳定性与适应性同时列为指标，加入局部适用范围和撤销 |

这些结果既支持探索外部 Harness，也削弱“只要让 AI 自己探索就会持续进步”的强假说。当前最接近的先行工作已研究自动搜索、轨迹反馈、局部改进和迁移；LFAW 不应重命名这些方法并宣称原创。

## 3. 反方证据：效果与真实价值为何分离？

- [Huang et al., Large Language Models Cannot Self-Correct Reasoning Yet, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html)：当时所测推理任务的无外部反馈自纠正不可靠，甚至退化；不能外推到所有后续模型或带可靠工具的反馈。
- [Kapoor et al., AI Agents That Matter, TMLR 2025](https://agents.cs.princeton.edu/)：评价需控制成本、避免捷径并保持可复现；正确率不是唯一目标。
- [Thaman, Reward Hacking Benchmark, ICML 2026](https://proceedings.mlr.press/v306/thaman26a.html)：工具型 Agent 的评价可能被利用，13 个模型在该基准上的 exploit rate 有明显差异；环境约束可改善测得风险。不能将个别零事件等同安全保证。
- [Anthropic, Building Effective Agents, 2024](https://www.anthropic.com/research/building-effective-agents)：工程经验建议优先简单可组合的方案；固定流程在明确任务上有优势。并非严格因果研究。
- [METR, 2025 开源开发者 RCT](https://arxiv.org/abs/2507.09089)：16 名熟悉仓库的开发者、246 项任务，AI 条件完成时间估计增加 19%。[2026-02-24 更新](https://metr.org/blog/2026-02-24-uplift-update/) 指出新实验存在参与与任务选择偏差、并行计时困难，不能用旧结果断言当前 AI 普遍减速。
- [Cui et al., Management Science 2026](https://doi.org/10.1287/mnsc.2025.00535)：三项现场实验、4,867 名开发者，合并估计完成任务增加 26.08%（SE 10.3%）。群体、工具、任务及结果变量不同，不能与 METR 的耗时直接相减。
- [METR Time Horizons](https://metr.org/time-horizons/)：任务时长尺度是人类专家完成相关任务的耗时，不是模型实际运行时间，也不是开放世界无限自主的证明。

## 4. 研究缺口与定位

自主搜索本身、外部验证、自我改写、经验迁移均已有研究。本文不主张发明新领域。拟检验的组合问题是：在同一个任务分布、同等权限与资源上限内，**自适应探索程度 + 可撤销的能力保留 + 独立治理** 能否相对强基线减少浪费和回归，并提升未来效用？需对各组件消融，避免把联合方法的收益任意归给某个机制。

项目中的原始反例见 [EVIDENCE](EVIDENCE.md)。形式化与实验分别见 [FORMAL_MODEL](FORMAL_MODEL.md)、[RESEARCH_PROGRAM](RESEARCH_PROGRAM.md)。截至本节原始综述日期没有 LFAW v2.0 的实证结果。

2026-12-18 补记。[R0a 合成诊断](../research/r0/README.md) 已运行。[补充阅读与研究定位](IDENTIFICATION.md) 讨论轨迹、终态和合法替代解。尚无模型能力增益证据。
