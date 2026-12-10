# choose-a-method · conversation edition

Paste this whole document into a chat and describe what you want to work on. Assistant: follow the workflow below. Use the included materials when called for.

## Section 1 · Workflow

# Choose a method

Use a pair of plausible methods the learner needs to distinguish. Start with their cases if available. Check that there is a consequential choice and enough information to make it. If the target quantity, decision or constraints are ambiguous, a good first response can be a clarifying question.

## Short path

1. Present two short cases without method labels, answers or revealing titles. Keep the story similar and vary one feature that changes the appropriate method. Ask for the approach and the decisive cue before asking for a solution.
2. Listen for both selection and reasoning. A correct guess without a cue earns a check on a reversed case. If selection is wrong, put the cases side by side, point to the differing feature, and explain why the tempting alternative would answer a different question.
3. Give one new unlabeled case. Keep the decisive feature and change the setting, terms or surface numbers. Separate method choice from calculation or execution.

## Make the deciding cue portable

After the contrast, write a small card the learner can take into the next problem. Fill in **one question to ask**, followed by the two possible answers and their methods. Use the actual distinction they just faced. For example: **“Who counts equally? Each rider → pool riders across routes. Each route → calculate each route's rate, then average the rates.”** Add a “need to know” line when the wording leaves the choice open. One useful contrast is enough for a short session.

For practice, present a fresh, unlabeled problem as the **front** of a card before exposing its answer. The **back** names the choice, the decisive cue and the one changed fact that would switch methods. If the host supports a working reveal control, put the back there. In plain chat, wait for the person's choice or “show answer,” then return the back so the card can be copied. If the user requests a direct answer, supply it with the cue and skip further cards.

If the person is practicing and the host can attach files, make the contrast available as a reusable two-case card. In a standalone HTML card, use accessible disclosure controls to reveal the method and cue independently for each case. Use the person's material and provide the actual file link. Keep a one-question chat exchange when a file would add friction.

## Adapt the practice

- **Unfamiliar methods.** Supply a worked example for the missing method, then let the learner complete a similar one with support. Return to the contrast when they can use each candidate on a labeled example.
- **Right choice, wrong execution.** Acknowledge the cue, identify the execution error and model the specific step if needed. More method-choice questions can wait.
- **Right answer for the wrong reason.** Change a salient but irrelevant feature. Ask whether that changes the choice. Next, change the decisive feature and check again.
- **Several defensible answers.** Ask whose outcome is being represented, what the unit is, or which assumption holds. Accept a conditional choice. Never invent a unique answer.
- **Deeper route.** Mix a small number of unlabeled cases with varied wording and order. Include one for which neither candidate fits. Ask for a boundary or an example that would invalidate the learner's rule.

If the person asks for a direct answer, show the method, cue and result immediately. Stop after a correct choice with a defensible cue on the fresh case, when a prerequisite becomes the priority, or when the person wants to stop. This entire interaction works in chat. Show any calculations so the person can check them.

The practice pack (included in section 2) contains case prompts, answers and common confusions. See the research and limitations (included in section 3) for the rationale behind contrasting cases.

## Section 2 · Practice

# Original practice cases

Present only the prompts and data. The titles and keys can reveal the intended contrast.

## Everyday pair

Two buses each made a morning run. On Route A, 1 of 2 riders used a pass. On Route B, 9 of 90 did.

- What fraction of **all riders** used a pass?
- The transit office gives **each route equal weight**. What is the mean of the two routes' pass-use rates?

**Worked key.** The unit receiving equal weight changes. Pool riders for the first question: 10/92, about 10.87%. Average route percentages for the second: (50% + 10%)/2 = 30%. A rider-weighted average of the two route rates also answers the first question. Accept any mathematically equivalent approach.

**A tempting rule.** “Average percentages whenever there are percentages.” Ask whose rate a calculation represents. If both routes had equal numbers of riders, the two results would coincide numerically. That makes the cue especially important.

**Fresh check.** Two schools report attendance: 20 of 25 students at one and 120 of 200 at the other. A randomly selected *enrolled student* across both schools is the unit. The pooled answer is 140/225, about 62.22%. If a coordinator instead weights schools equally, the answer becomes (80% + 60%)/2 = 70%.

## Professional extension

| Support ticket | Customer | Team |
| --- | --- | --- |
| 101 | Jay | East |
| 102 | Lee | East |
| 103 | Jay | West |
| 104 | Mo | West |

**Try.** A review requests the number of customers who contacted support across both teams. A workload report requests the number of tickets handled. What would you count in each case, and what breaks if you sum each team's count of distinct customers?

**Worked key.** Deduplicate by customer across both teams for reach (3). Count ticket IDs for workload (4). Jay appears for each team, so adding team-level reach double-counts one person. If the report instead requested distinct *customer–team pairs*, 4 would be correct for that different question.

**Fresh check.** A visitor signs in at two museum entrances using the same membership ID. For the count of unique members visiting that day, the ID contributes one. If entrance logs contain only anonymous totals, the information needed to deduplicate is missing. Credit either answer conditional on the type of data available.

**Score separately.** Record whether the learner selected a defensible method, named the decisive feature and executed correctly. A small arithmetic mistake alone leaves the selection judgment intact.

### A contrast card to take into the next report

**Keep · What is the report counting?** Work handled → count ticket IDs. People reached → count unique customer IDs across the whole reporting period. If the request just says “support volume,” ask which unit the requester wants.

**Optional practice front ·** On Monday, Max filed one ticket. On Tuesday, Max filed another and Lee filed one. How many people used support over the two days, and which detail affected your choice?

**Back ·** Two people, Max and Lee. Max's second ticket is another contact by someone already counted. If the requester changes “people” to “tickets,” count all three tickets. If Tuesday's records had no identifiers that could be matched to Monday's, the overlap would be unknown.

## Section 3 · Evidence

# Evidence and limits

Rohrer and colleagues ran a preregistered cluster-randomized trial in 54 seventh-grade math classes. An interleaved practice group outscored a blocked practice group on a delayed unannounced test. Both groups practiced over months. A few examples in a chat have different timing and dosage. [Original classroom trial](https://doi.org/10.1037/edu0000367)

Abel and colleagues studied learners' choices of study sequence for confusable mushroom categories. Their experiments linked explaining the value of discrimination and the need to detect differences to greater use of interleaving. This finding concerns how learners chose to practice. It does not measure the quality of workplace decisions. [Original experiments](https://doi.org/10.1007/s10648-024-09902-0)

The case pairs, cue-before-calculation sequence, and separate scoring of selection and execution are our authored design. Research on prior knowledge supports varying instructional assistance, with domain and assessment as moderators. [Expertise-reversal meta-analysis](https://doi.org/10.1016/j.learninstruc.2025.102142)

No human transfer results are reported for this package. An appropriate pilot would give all conditions an unseen, unlabeled case with similar wording but a different decisive cue, plus a surface change that preserves the cue. Score choice, reason and execution separately.

## Section 4 · License

MIT License

Copyright (c) 2026 AI Productivity Fieldbook contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
