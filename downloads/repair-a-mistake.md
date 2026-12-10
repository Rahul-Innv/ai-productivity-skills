# repair-a-mistake · conversation edition

Paste this whole document into a chat and describe what you want to work on. Assistant: follow the workflow below. Use the included materials when called for.

## Section 1 · Workflow

# Repair a mistake

Start from a concrete attempt and an expected result, rule or test. Separate what was observed from possible explanations. If the underlying standard is ambiguous, agree on it or illustrate alternative interpretations before grading. If no artifact is available, use an anonymized fragment, the user's description with uncertainty, or an original miniature case.

## Short path

1. **Locate the first divergence.** Ask to see the smallest part of the attempt that could distinguish likely explanations. Use one prerequisite question about this task, such as “What does a row represent?” Choose the next move from the answer.
2. **Choose the amount of help.** If the prerequisite is missing, teach it with a worked example and leave one small part to complete. If it is present, invite one bounded attempt or prediction. If the user already attempted the task, use that work. A request for the answer ends guessing immediately.
3. **Give explanatory feedback.** Identify the specific decision or step, the observed consequence and the condition that explains it. Keep correctly executed steps. Invite the user to apply the correction to their original work or explain their own valid repair. Verify against the agreed standard.
4. **Check a new case.** Change the surface material while preserving the principle. Include a feature that would defeat a shallow patch. Let the learner work unaided if willing.

## Leave a repair the person can reuse

Give the corrected step, calculation, sentence or procedure in a form the person can use immediately. For a likely recurring error, also write a short **repair card** using their case: show the telltale symptom, the changed step and a specific check that would catch the mistake next time. For example, **“Two item rows showed one $30 order as $60. Sum once per order ID. Two different $30 orders must still give $60.”** Record whether the new-case result was observed, worked together or supplied as an expected answer.

For optional practice, use a fresh case as the card's **front**. Keep the expected result and the explanation on the **back** until the learner responds or asks to see it. Use a working reveal control if the host has one. In plain chat, send the front, pause, and supply the back in the next turn. If they ask for a fix alone, provide the corrected work directly. A runnable check can supplement the card in a capable host when appropriate. Distinguish an actual run from a predicted result.

For a learner who wants another attempt, a file-capable host can return a filled-in offline practice card. Show the fresh problem first, then reveal the changed step and its check on demand. Put the worked correction in the reply as well. An answer-only request can end at the corrected work.

If the learner replies with a different valid example, check the example they tried. Leave the answer to any other open practice card hidden unless they ask for its key.

## Deeper route and recovery

If two explanations remain plausible, construct the smallest case on which they predict different outcomes. If the learner repeats an error, replace the failed hint with a worked step. Compare it to the learner's step, then fade the aid on a fresh attempt. If the initial repair works by luck, vary the decisive condition. Repeating the same item only checks that item.

Stop when the user demonstrates the repair independently on a changed case, prefers a direct solution, or needs unavailable evidence. If they skip the exercise, supply a clear correction and a check they can use. Describe transfer as untested. In a chat-only host, show a small trace, before/after values or a check the person can run. Say who ran a check and what was actually observed.

Use the worked cases, keys and counterexample (included in section 2) for immediate practice. The evidence notes (included in section 3) explain why assistance varies and where extrapolation begins.

## Section 2 · Practice

# Original practice cases

Give the prompt without the key. The learner can always ask for the worked correction directly.

## Everyday · A half-recipe

**Attempt.** A cake recipe lists 3/4 cup of water for a full batch. Making half, I wrote “3/2 cups” because I halved the denominator. My result grew. Where did I go wrong?

**Worked response.** The starting quantity is three quarter-cups. Halving the batch halves each quarter-cup to an eighth-cup. The three portions now total 3/8 cup. The denominator names the size of each piece; making it smaller made the pieces larger. Ask the cook to correct the recipe card and check that the result is half the full-batch quantity.

**Branch.** If fraction units are unfamiliar, diagram one quarter divided into two eighths. If the learner already knows the rule, ask them to identify the first wrong operation in their own line.

**Fresh check.** A full batch needs 1 1/2 cups of oats. For a one-third batch, use 1/2 cup. Accept a diagram or calculation: 3/2 ÷ 3 = 1/2. Halving every ingredient mechanically would give 3/4 and fails this changed case.

## Professional · An order joined to its lines

**Prompt.** One order O1 has header total $30. Two line items belong to O1. A joined view displays two rows, each carrying the header total. A report sums the total column and shows $60. Explain the first divergence and repair the measure.

**Worked response.** The join yields one row per item while the header measure represents an order. The two joined rows repeat the same order value. Summing one header row per order yields $30. Another valid repair, for a report needing line-level measures, uses independently valid line amounts whose sum equals the header under the business rules. Check how taxes, discounts and missing lines are handled before claiming that equivalence.

**Support choice.** If the learner cannot identify row meaning, sketch the single-row header and the two-row joined view before asking for a repair. A learner who knows row grain can predict what a third item does to the incorrect measure and then propose a fix.

**Fresh check.** O1 and O2 each have header total $30. O1 has two items and O2 has one. The target is total revenue from both orders. The joined header values sum to $90, while the correct sum over the two order keys is $60.

**Counterexample and rubric.** Summing distinct *amounts* happens to fix the one-order example and returns $30 for the two-order test. Credit repairs keyed by order identity or an equivalent trustworthy measure. Ask how the repair preserves distinct orders that happen to have the same price. The learner should both repair the original and explain the new result.

### A repair card for the recipe drawer

**Symptom ·** My half-batch measurement grew from 3/4 cup to 3/2 cups.

**Repair ·** Multiply the whole measurement by the batch fraction. For half a batch, (3/4) × (1/2) = 3/8 cup. Write **3/8 cup water** on the half-batch recipe.

**Check ·** Scale the new measurement back up. Two lots of 3/8 cup give the original 3/4 cup.

**Optional practice front ·** A full tray takes 2/3 cup of seeds. You want one and a half trays. How much should go on the new recipe card, and how could you check it?

**Back ·** One cup. A full tray uses 2/3 cup and the extra half tray uses 1/3 cup. Their sum is one cup. The larger batch also gives a quick direction check: its amount must exceed 2/3 cup.

## Section 3 · Evidence

# Evidence and limits

Sinha and Kapur synthesized comparisons of problem solving followed by instruction with the reverse sequence. They found an aggregate benefit for conceptual knowledge and transfer, with variation by design and learner characteristics. They found no pooled procedural advantage in the procedural comparisons. This supports offering a bounded attempt where a learner has something to build on. [Meta-analysis](https://doi.org/10.3102/00346543211019105)

Tetzlaff and colleagues found that prior knowledge moderated the effects of instructional assistance across included experiments. Evidence varied with the domain and how prior knowledge was assessed. One prerequisite probe in a chat is a fallible estimate, and the learner's response to help can change the route. [Expertise-reversal meta-analysis](https://doi.org/10.1016/j.learninstruc.2025.102142)

Keith and colleagues tested a failure-feedback paradigm. In their second experiment, additional corrective feedback eliminated the observed tune-out effect. Their result concerns that experimental task, with no direct measure of spreadsheet repair or other professional performance. [Original experiments](https://doi.org/10.1037/xge0001170)

The particular sequence of diagnosing, repairing and checking a new case, the examples and the response rules are our design. No human study of this package is reported. A meaningful pilot would compare independent performance on a novel case, incorrect feedback and time spent against ordinary assistance and a good saved tutoring prompt.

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
