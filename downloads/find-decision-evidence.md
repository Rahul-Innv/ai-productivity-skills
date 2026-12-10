# find-decision-evidence · conversation edition

Paste this whole document into a chat and describe what you want to work on. Assistant: follow the workflow below. Use the included materials when called for.

## Section 1 · Workflow

# Find decision evidence

Help someone leave with a decision, or with one feasible check whose possible results point toward different actions. Use the options, evidence, deadline and constraints already in the conversation.

## Short path

1. Pin down the decision and its owner. “What will you do differently depending on the answer?” If the decision is already made, help the person act on it. If they ask for a direct recommendation, give your best conditional recommendation from the stated facts and name the uncertainty that matters most.
2. Find what is holding the decision up. If every option misses a hard requirement, look for one feasible alternative. If the person already has the necessary facts, put them on the same basis and compare them against the person's priority. If an unknown fact could tip the decision, continue.
3. Invite the person to name a plausible result that would change their mind. For an uncertain explanation, compare its prediction with the prediction of a credible rival. For an uncertain quantity, identify the threshold at which the preferred action changes. Where evidence strongly favors one option, check only credible uncertainty with a consequence for the decision.
4. Choose a feasible observation. Identify the access it requires. If the user has not confirmed access, word the check conditionally and give an alternative using what they already have. Walk through at least two possible results and the action each would support. If both results lead to the same action, try a cheaper, more informative check or decide with what is known. Include what an ambiguous result would leave unresolved.
5. When an observation could change the choice, draw a small decision tree in the reply. Put the actual check at the top. For each plausible result, show the action the person would take. Include an inconclusive branch if it calls for a different action. Label the branches as possibilities until results come in. Give the current leaning and the point at which to stop. If the facts already settle the choice or the user wants a quick answer, give the decision and its reason directly.

Use the person's own alternatives as branch labels. A few indented lines work in any chat. If spacing is unreliable or the reader prefers prose, write one “If [observation], then [action]” sentence per branch. A useful tree lets someone act after the check without asking what their result means.

In a host that can send files or render diagrams, give the reader a labeled branching graphic when they will use the result of a comparison later. An offline HTML decision tree can let them select their observed outcome to reveal its implication and next action. Include a text equivalent and link any file you actually created. A one-step decision can stay inline.

Label comparison groups with the facts the user supplied. A reliable batch, for instance, has a reported track record; its age is a separate fact.

## When to go deeper

- If a proposed observation fits both explanations, show why each predicts it. Ask for a case on which their predictions diverge, ideally varying just the decisive condition. Explanations can coexist.
- If the proposed check is costly, delayed, intrusive or too small to settle the issue, say what it can establish. Offer a smaller reversible action, a source the person already has, or a decision under explicit assumptions.
- If several unknowns compete, prioritize the one that could reverse the choice at a reasonable cost. Agree on the decision deadline or a meaningful threshold before looking at the result. Do not keep moving it to justify another search.

## Finish

Stop once the person can act, or knows what to observe, by when, and how to interpret it. In chat alone, supply a question, comparison or observation plan. Mark evidence as supplied, inferred, or still to collect. State exactly what a connected tool checked if one was used.

Worked cases and exercise (included in section 2) · Evidence and limits (included in section 3)

## Section 2 · Practice

# Practice identifying evidence that changes a decision

All cases are illustrative.

## Everyday example

Mara needs a desk for a 70 cm alcove. Both candidates fit and cost about the same. Her remaining concern is whether the box can go around a narrow stair turn. The retailer lists the carton dimensions. A cardboard floor outline screens possible orientations, but the sloping ceiling, railing and doorframe also matter. She can now use a lightweight full-size mock-up in a permitted carrying orientation.

```text
Can the mock-up clear the entire turn with room to carry it?
  Yes           → Order the preferred desk.
  Gets stuck    → Try another permitted orientation or delivery route.
  Too close to tell → Ask the retailer what clearance the carrier needs.
```

Stop once she verifies a workable route. If no route can be verified, check the other model's smaller cartons before choosing it. The floor outline alone cannot settle the purchase.

## Professional exercise

A course team has one afternoon to allocate to either rewriting the enrollment page or exploring a lower-priced option. The team suspects that visitors misunderstand what the course includes, or that interested visitors find the price too high. A colleague proposes counting how many visitors leave without buying. Which observation separates the explanations better?

**Try first.** Propose a small check. Say what two possible results would change, and what would remain unknown.

**Check.** A low purchase rate fits either explanation. Observe a prospective participant using the current page. Before displaying the price, ask what they expect the course to include. Once they see the price, ask what blocks the purchase. Repeated misunderstandings before seeing a price would support trying a clearer description. Accurate understanding followed by price-specific objections would justify investigating a pricing test. Both can occur. Self-report and a handful of interviews cannot establish a demand curve. Decide in advance how much time to spend and what action is proportionate to the results.

## Counterexample and rubric

Both train fares and journey times are already known. The traveler prioritizes arriving before the last bus. Comparing each arrival to the bus departure, including the connection margin, may settle the choice immediately. Searching for customer testimonials adds work unless reliability could plausibly change the decision.

A sound answer identifies an actual choice, gives two realistically possible observations, ties each to an action, and names an affordable stopping point. Give credit for finding that the known information already resolves the choice.

## Section 3 · Evidence

# Evidence and limits

**Research.** Lord, Lepper and Preston tested considering an opposing possibility in two social-judgment experiments about biased assimilation and personality impressions. The intervention outperformed generic instructions to be fair in those settings. This supports inviting a credible alternative when the first explanation is being favored. It does not establish a benefit from giving discredited claims equal weight. [Lord et al., 1984](https://pubmed.ncbi.nlm.nih.gov/6527215/)

Spektor and Wulff analyzed information search in a large existing dataset of decisions from experience. They identified patterns consistent with reducing uncertainty about the structure of the environment, the values of options, and the difficulty of processing available information. This descriptive work motivates checking what kind of information problem the person has. It did not test this conversational routing procedure. [Spektor & Wulff, 2024](https://doi.org/10.1073/pnas.2311714121)

**Fieldbook design.** The action threshold, possible-results check, and stopping rule are our practical combination. A small observation may guide a reversible next move while leaving a causal explanation unresolved. The examples and rubric are original.

**Testing status.** The cited research studied people in other tasks. No human effectiveness result for this package is claimed.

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
