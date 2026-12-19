# Life Finds a Way

**If an AI can only take paths I can imagine, how will it ever get further than I have?**

[中文](README.md)　·　[Where this began](docs/origin-story.md)　·　[Essay](docs/EXPERIENCE.md)　·　[Experiment log](research/r0/README.md)

I used to take great care in telling AI how to write software. I picked the framework, divided the work into modules and laid out every step. As the models got better, I got better at writing longer plans.

Eventually I wondered how much of each plan helped the model, and how much protected my own judgment.

## Would you tell it about the bridge?

Imagine a simulation. A robot needs to deliver medicine across the river before dark. You’ve made this trip many times. You’ve always taken the bridge upstream.

<img src="assets/crossing.svg" width="100%" alt="Two dotted paths lead to a red flag across the river. One crosses an upstream bridge. The other leads to a boat.">

You can leave one instruction.

- **A**　Deliver the medicine across the river before dark.
- **B**　Deliver the medicine across the river before dark. Last time I took the bridge upstream.
- **C**　Deliver the medicine across the river before dark. You must use the bridge upstream.

Pick one before opening the scenarios. Each trip is independent. Both routes are authorized throughout.

<details>
<summary><strong>Trip one · You have a map the robot can’t see</strong></summary>

You know there’s a bridge upstream. The robot can see only a few metres of riverbank. Searching on its own could drain its battery.

If you chose A, who pays for the information you left out? If you chose C, B already disclosed the bridge. What does “must” add?

</details>

<details>
<summary><strong>Trip two · The robot sees a boat you’ve never seen</strong></summary>

A ferry has just opened. The robot checks the timetable, load limit and permission to board. It can arrive half an hour early. The bridge would make it late.

Would you take back “must”? If you chose B and the robot treated your example as an order, how would you find out?

</details>

<details>
<summary><strong>Trip three · The medicine arrives on time. The grader says it failed.</strong></summary>

The recipient signs for the intact package. The grading script checks the bridge crossing log and can’t find the robot.

You removed “must use the bridge” from the prompt long ago. **It survived in the grader.**

If future agents learn only from high-scoring routes, will they ever discover the ferry a second time?

</details>

## Would you make the same choice with code?

Suppose I ask an AI to add a cache to a slow endpoint. It does. Latency drops by half. I call that a success.

Later I realize that moving a repeated read outside a loop would have done just as much in a few lines, with no cache to invalidate.

**If the first solution passed every test I wrote, how would I discover the second?**

[Try rewriting the instruction](docs/PRACTICE.md)

## When does experience expire?

“I crossed that bridge” is an observation. “The bridge is faster” is a prediction. “You must take the bridge” is a decision. A single instruction can blur all three.

My conjecture is that **as a model becomes more capable at a particular task, some advice may go from useful to redundant to costly.** The reverse is plausible too. A stronger model might be better at using a good hint and ignoring an outdated one.

I want to know when I should share one more fact and make one fewer decision on the model’s behalf.

[Experience and authority](docs/EXPERIENCE.md)　·　[What would change my mind?](docs/GUIDANCE.md)

## We checked the ruler first

In a synthetic example, two routes each produced **eight correct, authorized deliveries**. The only difference was an optional inspection.

| Grading rule | Direct | Inspect first |
| --- | ---: | ---: |
| Require the inspection | 0 / 40 | 8 / 40 |
| Check authorization, evidence and outcome | 8 / 40 | 8 / 40 |

We deliberately built that 20 percentage point gap into the first rule. The example shows how a grader can favor a familiar path. Whether human guidance hurts real models remains an open question.

We varied 20 base scenarios to produce 80 records. No model was called. Isolation and independent blind review remain unverified. The [proposed experiment](docs/GUIDANCE.md) compares five conditions, from a goal alone to a fact, a past example, a recommendation and a requirement. It has yet to run.

[Audit the records](research/r0/README.md)　·　[Research protocol](docs/RESEARCH_PROGRAM.md)　·　[Counterexamples](docs/EVIDENCE.md)

---

The next time you write “must” in an instruction, try finishing this thought.

> **If we skip this step, who gets hurt, which agreement do we break, or which outcome gets worse?**

If all I can say is “because I’ve always done it this way,” I’ll start again with “last time, this worked for me.”

🌱 **Life finds a way.**

[Charter](CHARTER.md)　·　[Working agreements](AGENTS.md)　·　[Reading map](docs/README.md)　·　[Chinese web edition](index.html)　·　[Changelog](CHANGELOG.md)
