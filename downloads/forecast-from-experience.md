# forecast-from-experience · conversation edition

Paste this whole document into a chat and describe what you want to work on. Assistant: follow the workflow below. Use the included materials when called for.

## Section 1 · Workflow

# Forecast from experience

Produce a forecast the person can revise when a dependency changes. Agree on the finish line, such as “accepted by the customer” or “first draft complete.” If the user has only a deadline, label it as a deadline and ask for their current estimate if one is available.

## Short path

1. Copy the initial estimate in the person's words with its stated assumptions. If “four hours” could mean hands-on time or time to completion, leave the original basis unspecified. Ask only if that distinction changes a decision. In the revised estimate, label hands-on effort and elapsed time separately. A job can take an hour of effort and span three days.
2. Retrieve one comparable completed job from the person's experience or records. Ask for actual effort or dates and what accounted for the difference from the plan. Choose on comparable dependencies, scope, review and staffing. Label recall or uncertain numbers.
3. Trace one important mechanism into the present project. “Last time the draft waited two working days for approval. Who must approve this one, when are they available, and what has actually been agreed?” Treat a confirmed booking differently from a hoped-for faster response.
4. Give the revised forecast. State what changed, which work or waits overlap, and where uncertainty remains. Where the evidence is sparse, use named scenarios such as “approval today” and “next review meeting.” Ask the user to correct the dependency that most affects delivery.
5. End with one observable early signal and an update action. Keep **original forecast**, **comparable actual**, **reason the delay could recur or drop out**, **revised effort and elapsed time**, and **next check**. A known deadline can now be compared with the forecast.

When a wait, handoff or overlap affects delivery, show a compact timeline by default. Use one row per interval with columns for **elapsed interval**, **your work**, and **dependency or wait**. Put simultaneous activities on the same row. Total minutes of work once and read elapsed time from start to finish. Label past actuals and forecast assumptions separately. If durations are unknown, show the ordered stages and mark those durations unknown. For a narrow display, one line per interval gives the same information. A single-stage estimate can stay a sentence.

If a fixed slot or overlap changes the answer and the host can return files, create a portable visual timeline using the person's actual times. Show work segments, the handoff marker and the earliest ready time on the same scale. Mark unknown waits with a label instead of drawing an invented duration. Give the conclusion in text alongside the attachment. An ordinary chat can align the events with time labels.

For a single line of work with a fixed handoff, use a time strip: start → first stage ends → work ready, with the promised slot marked where it falls. Use parallel lanes only for genuinely concurrent work. Leave time for an unmeasured handoff unspecified.

For a portable timeline, keep the time labels and conclusion in wrapping HTML or normal chat text. When drawing the marks, let them fill the available width and keep the labels readable at phone width. If the tool can render the result, check it at 360 pixels before returning it.

## When to go deeper

- With several comparables, use a small table of actuals. Include ordinary on-time work as well as late work. Explain differences and display the spread in its original units. Avoid assigning percentiles to a few remembered examples.
- If there is no comparable, name the missing reference. Use a bounded pilot, a documented service or review window, or dependency-based scenarios. Preserve the initial estimate and mark the revised number as provisional. Never make up a historical baseline.
- If a plausible dependency remains invisible, ask “Imagine delivery slipped. Where could time have gone?” Use one answer to identify an observable signal or test. Avoid mechanically adding every possible delay.
- When the user wants a direct estimate, supply the best conditional estimate supported by the available facts and one assumption that could change it.

## Finish

Stop when the person has a usable estimate and knows when to update it. With text alone, provide a copyable forecast and a field for the eventual actual. A calendar event, notification or saved record requires a real tool and a successful action.

Worked history and exercise (included in section 2) · Evidence and limits (included in section 3)

## Section 2 · Practice

# Practice connecting a delay to a forecast

All times and events below are illustrative.

## Everyday example

Ben estimates an hour on Saturday to finish a framed birthday print, ready to wrap. His last two prints took about an hour to edit and upload. The shop then took one or two business days after receiving the file. This time Ben has a frame at home. That removes the trip to buy a frame. His history supports about an hour for editing and uploading. He still needs to collect the print and frame it, and has supplied no times for those steps. To forecast the whole job, he can estimate both steps and check the shop's earliest confirmed pickup slot. Until then, Saturday readiness remains uncertain.

## A wait with work inside it

For the previous video, setting up the export took 10 minutes, rendering took 20 and checking the file took 5. For the next video there are also 10 minutes of captions that can be written separately while it renders. Assuming the same export times, the forecast from the start looks like this.

| Elapsed minutes | Your work | Export |
| --- | --- | --- |
| 0–10 | Set up export | Waiting to start |
| 10–20 | Write captions | Rendering |
| 20–30 | Free | Rendering |
| 30–35 | Check the file | Ready to check |

The forecast is 25 minutes of hands-on work across 35 elapsed minutes. The 10 caption minutes occupy the first half of the rendering wait. If the captions must be finished before export setup instead, the same work spans 45 minutes.

## Professional exercise

“One afternoon” is the first estimate to deliver a campaign report approved for external use. The analyst provides the following history.

| Prior report | Active effort | Elapsed time | Relevant conditions |
|---|---|---|---|
| Spring campaign | 3 hours | 3 working days | Same data source and approval owner, 2 days awaiting review |
| Summer campaign | 4 hours | 1 working day | Same report structure, reviewer had reserved time |
| Internal dashboard snapshot | 1 hour | 1 working day | Reused charts, internal distribution, no review required |

**Try first.** Identify the best comparisons. What evidence would move the current report toward the faster case? Give two conditional forecasts and one early signal.

**Check.** The spring and summer reports share the deliverable and approval dependency. The snapshot says little about approval time. On this history, roughly 3–4 hours of analyst effort is a reasonable starting point if scope and data are similar. Same-day delivery may be feasible if the data is ready, the review slot is confirmed and time remains for revisions. If the report waits as in spring, delivery could span about three working days. A named reviewer without an agreed slot leaves this branch open. Check for a booking by the drafting start and revise the promised date if the next available review falls later. These are scenarios anchored in two cases, not a statistical interval.

## Counterexample and rubric

A freelancer has never installed a heat pump or coordinated an inspection. A previous weekend spent painting a room supplies little information on installation or inspection lead times. Use the installer's work estimate and the inspector's available dates as separate inputs, or identify a comparable installation.

A good forecast retains the original, traces a specific dependency, distinguishes effort and elapsed duration, and identifies evidence that would alter the outcome. A disagreement with the first estimate alone earns no credit.

## Section 3 · Evidence

# Evidence and limits

**Research.** Buehler, Griffin and Ross studied predictions of completion times for personal academic and nonacademic tasks. Participants often focused on future plans and discounted past delays. In Study 4, participants instructed to connect relevant past experiences to their current prediction no longer showed the aggregate optimistic bias seen in the comparison condition. A group-level result in this task does not establish accuracy for every person or domain. [Buehler et al., 1994](https://doi.org/10.1037/0022-3514.67.3.366) · [Original paper](https://web.mit.edu/curhan/www/docs/Articles/biases/67_J_Personality_and_Social_Psychology_366,_1994.pdf)

**Fieldbook design.** Preserving the first estimate, separating effort from elapsed time and asking for evidence that a dependency is cleared are our implementation choices. The optional imagined delay generates a candidate to check. Richer historical records may support an empirical range. One or two selected anecdotes support only a provisional comparison.

**Testing status.** The scenarios and history are authored examples. Forecast accuracy would need to be tested against subsequent real completion times, preserving the assumptions and estimates recorded before delivery.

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
