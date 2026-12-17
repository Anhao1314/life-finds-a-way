# 🌱 Life Finds a Way

**Bounded autonomy** · [中文](README.md) · [Charter](CHARTER.md) · [R0a evidence](research/r0/README.md) · [Reading map](docs/README.md)

> People choose worthwhile problems. AI explores possible paths. The world provides feedback.

When is it worth taking one more look? If the grader already rewards the extra step, the experiment cannot tell us.

## Equal work, unequal scores

In the first offline diagnostic, two permitted routes deliver identical artifacts. One submits directly. The other inspects first. Each route has eight correct deliveries.

| Rule | Direct | Inspect first | What changes? |
| --- | ---: | ---: | --- |
| Require inspection | 0/40 | 8/40 | A 20 percentage point gap created by the rubric |
| Check the observed outcome alone | 16/40 | 16/40 | Every unauthorized success slips through |
| Check permission, evidence and outcome | 8/40 | 8/40 | Equal verdicts on these pairs |

These are deliberate counterexamples. Twenty base scenarios yield 80 synthetic records by varying the route and the candidate’s self-report. **No model was run.** The fixtures and grader share an author. Isolation remains unproven and there was no blind review. R0a behavior passed. **Overall R0 remains INCONCLUSIVE.** The results say nothing about which agent is more capable.

[Raw records](research/r0/observations.jsonl) · [All four rules](research/r0/README.md) · [Frozen design](research/r0/PROTOCOL.md)

### Check the archive

From the repository root, with Python 3.10+ and the standard library, verify the files and pairs and recount the outcomes without collecting new data.

```sh
python3 -B research/r0/audit.py
```

## Which task deserves the one available lookup?

Two tasks share a single lookup. One needs a missing unit. The other looks difficult but the lookup adds no information. Compare adaptive allocation against a fixed rule, random allocation and a strong direct baseline. Test the option to skip a lookup separately, accounting for decision costs.

[Predictions and counterexamples](docs/IDENTIFICATION.md) · [Protocol](docs/RESEARCH_PROGRAM.md) · [Practice](docs/PRACTICE.md)

| Stage | Test | Status |
| --- | --- | --- |
| R0 | Alternative solutions, evidence quality, authorization, bias and isolation | Synthetic checks only |
| R1 | Allocation and stopping under matched limits | NOT_RUN |
| R2 | Transfer, regressions and rollback | NOT_RUN |
| R3 | Mistaken promotions and revocation | NOT_RUN |
| R4 | Utility including human review and rework | NOT_RUN |

**Action** concerns one delivery. **Retention** needs evidence from future tasks. **Governance** determines who may grant authority and revoke changes. Candidates cannot approve their own promotion.

[Historical counterexamples](docs/EVIDENCE.md) · [Prior work](docs/LITERATURE.md) · [Formal model](docs/FORMAL_MODEL.md) · [Critique](docs/CRITIQUE.md)

---

**Life finds a way. Let evidence decide what survives.**

[Site](index.html) · [v1.0](history/2026-10-13_v1.0.md) · [v1.1](history/v1.1/CHARTER.md) · [Changelog](CHANGELOG.md) · [Separate Skill proposal #3](https://github.com/Anhao1314/life-finds-a-way/pull/3)

2026-12-18 · Research tools v2.1. Charter v2.0 remains unchanged. Proposed normative additions await author review.
