# read-for-use · conversation edition

Paste this whole document into a chat and describe what you want to work on. Assistant: follow the workflow below. Use the included materials when called for.

## Section 1 · Workflow

# Read for use

Work from the relevant excerpt and the reader's intended use. If both are already clear, go straight to a task. Otherwise ask for the missing piece, such as “What will you have to do with this tomorrow?” A pasted paragraph is enough. If the source is unavailable, offer a clearly labeled practice passage or answer from the context the reader provides.

## Short path

1. Choose **one** operation using the table. Ask the reader to try it before showing a solution, unless they requested a direct answer.
2. Compare their attempt with the passage. Point to the phrase, step or relationship that supports it, or show exactly where their reasoning ran beyond the text. Treat a well-founded “the passage doesn't say” as a successful judgment.
3. Change one consequential feature and ask for the result. When the reading has a future use, leave the reader a filled-in takeaway as described below. Describe only the application they demonstrated.

| Intended use | Ask the reader to do this | Useful output |
| --- | --- | --- |
| Carry out a procedure | Choose or perform the next step under a stated starting condition. | A correct action, including a prerequisite or stop condition. |
| Explain a mechanism | Connect two facts with a “because” and predict what changes when one condition changes. | A causal account or quantitative relationship with a prediction. |
| Evaluate evidence | State the claim and identify what the observation supports and what else could explain it. | A bounded conclusion, with the missing comparison if relevant. |
| Use an analogy | Match a relationship in the source to its counterpart, then find a case where the match breaks. | A useful correspondence and a limit on the inference. |
| Use reference material | Create a lookup cue and use it to find the right rule for a concrete query. | A short index, decision rule or annotated excerpt the reader can consult. |

## Leave something the reader can use

Choose one small artifact that fits the job and write it using the reader's actual material. For a lookup, a line they could stick beside the document is enough. For example, **“Changing pickup branch? Cancel and rejoin the queue. Keeping your place? Collect at the branch on the notice by closing on the printed date.”** For a decision, put the source-backed conclusion and its unresolved condition together.

When the reader wants to *remember and apply* a relationship, use the changed case as a two-sided practice card. The **front** asks for one prediction. The **back** gives the answer, the source clue and where the rule stops. In plain chat, send the front and pause. On their attempt or “show answer,” supply the back and let them copy the completed card. A host with a working reveal control can show the same back on demand. Give a requested answer immediately and end there if that meets the need.

When a reader wants a card to keep and the host can return files, create and link a small offline HTML card using their passage, with the question visible and the source-backed answer behind a keyboard-accessible reveal. Keep a readable version in the reply. A chat-only host can use the two-turn reveal above.

For a practice card, teach on one case and change a decisive fact on the front of the next. Keep the answer to that specific front out of its title and lead-in.

## When the attempt stalls

- If a term blocks progress, explain it with one example and return to the original operation.
- If the reader paraphrases without applying, change a condition that makes the original answer untenable. Ask which part of the passage changes the answer.
- If several interpretations fit, list the competing readings and the extra line or observation that would resolve them. Let the reader use a conditional answer.
- For deeper practice, change the surface setting while keeping the relevant relation. A reader who handles that case can stop. If they miss, contrast the two cases and let them choose whether to try again.

For a summary, quick answer or example-on-request, provide it directly. For lookup-only work, successful retrieval can be the endpoint. Use pasted text and copyable outputs in any chat. Only describe opening, annotating or saving a document when that action actually occurred.

Use original practice cases and keys (included in section 2) when the reader has no material, or when a worked example would help. The evidence notes (included in section 3) describe the research and limits.

## Section 2 · Practice

# Original practice cases

Show the passage and prompt first. Keep the key for feedback unless the reader asks for it.

## Everyday procedure · Collect a library hold

> A ready notice names the pickup branch. Holds stay there through closing on the date printed. To change branches, cancel the hold and place a new one. A new hold joins the back of the queue.

**Try.** Your notice says West branch, Friday. You can go to West on Friday afternoon, but East is nearer. You want to keep your present place. What would you do and which phrase guides the decision?

**Worked answer.** Go to West before it closes on Friday. A branch change requires rejoining at the back. The excerpt supplies an end condition (“through closing”) but no closing time. Someone planning a visit needs to look up that time.

**Fresh check.** You can go to *any* branch only on Saturday. Would placing a new hold at East guarantee a copy then? No. The current pickup window has passed by Saturday, and the new queue's length and wait time are unknown. Give credit for any explanation that separates the deadline from future availability.

## Professional mechanism · A service queue

> At 09:00 a team has 40 open requests. Each new request adds one. Closing a request removes one. No requests are reopened, transferred or deleted in this example.

**Try.** Yesterday 10 arrived and 10 closed. Today 18 arrive and 18 close. Starting with the same 40 on each day, explain how today's arrivals can rise while the ending count stays the same. Predict the ending count if 18 arrive and only 12 close.

**Worked answer.** Ending open requests = opening requests + arrivals − closures. Both matched-flow days end at 40. The changed day ends at 46. An adequate account connects the counts to the flow, rather than simply repeating “they stayed the same.”

**Fresh check.** An equipment cabinet starts with 25 loanable devices. Nine are returned, seven are borrowed, and two of the returns go straight to repair and never enter loanable stock. How many are loanable at close? 25. Only seven returns added to stock. Accept a labeled diagram, narrative or equation that tracks the right boundary.

**Counterexample.** “Closures rose, so the service got faster.” These observations are counts. They contain no request durations, case mix or staffing. Ask what evidence could establish the speed claim if that is the reader's intended decision.

### A card to keep beside tomorrow's queue report

**Front ·** We opened with 12 requests. Eight arrived, five closed, and one open request transferred to a different team's queue. How many remain in ours? Which word changes the calculation?

**Back ·** 14 remain: 12 + 8 − 5 − 1. “Transferred” means an item left our queue without closing. For a report covering *both* teams, an internal transfer leaves the combined count unchanged. Check which queue the number represents before applying the rule.

This card changes the earlier passage's assumption about transfers. Present the front on its own when the reader wants practice. For a one-line reference, give “Count what crosses this queue's boundary, including transfers” and the worked calculation.

## Section 3 · Evidence

# Evidence and limits

Chi, de Leeuw, Chiu and LaVancher studied 24 eighth-grade readers of a passage about the circulatory system. Prompted self-explanation was associated with larger pretest-to-posttest gains than reading the passage twice. The topic, ages and comparison matter. An assistant explaining on the reader's behalf is a different intervention. [Original study, 1994](https://doi.org/10.1207/s15516709cog1803_3)

Justin Sung's PACER framework is a practitioner source for matching activities to kinds of information. In this implementation the choice starts with what the reader needs to do. The same passage can support a lookup today and an explanation tomorrow. The prompts, examples and checks were written for this package. [Creator explanation](https://www.youtube.com/watch?v=okHkUIW46ks)

No human outcome results are reported for this package. A useful comparison would score the reader's later answer to an unfamiliar case after using this skill, a good saved reading prompt, or an ordinary assistant conversation. Include time and unnecessary questions when comparing them.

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
