# What has been tested

The first ten skills passed structural download checks, and four command-line applications discovered all ten native packages. Whether a person learns a technique or completes a task still depends on the interaction. The [reader trials](trials/README.md) let you inspect an actual reply on a case with a changed condition.

## File integrity and discovery

Each native ZIP was unpacked in a disposable project. Codex CLI 0.172.0-alpha.2, OpenCode 1.19.6, GitHub Copilot CLI 1.0.124, and legacy Gemini CLI 0.73.0 recognized all ten entries, totaling 40 package–host checks. The checks compared each discovered name and location with the package. OpenCode also returned the complete instruction bodies. These observations establish discovery for the versions and configuration exercised. They do not establish automatic selection or useful replies on every host. [Usage by host](usage.md) · [File checksums](../downloads/SHA256SUMS)

From an empty project the Skills CLI 1.10.1 listed all ten skills in a local copy. Selecting `forecast-from-experience` for Codex installed one skill. Its four files, including the license, matched the source package byte for byte. The listing and installation ran with telemetry disabled.

## Quality of the replies

**Automatic selection in OpenCode.** With all ten packages installed, OpenCode 1.19.6 and a local Qwen2.5-1.5B-Instruct model invoked a skill on **0 of 3** matching requests that omitted its name. An unrelated request also produced no skill call, as expected. Explicitly naming a skill triggered the correct call. A retry loaded the full instructions, but the model still did not produce the requested draft. The three targeted packages match the current downloads. This small trial measures one host and model configuration.

| Exercise | What happened | How to interpret it |
| --- | --- | --- |
| Three-way text comparison | Ten authored tasks each had an opening and follow-up. With an earlier edition, Fieldbook instructions met 19/20 turn criteria, an ordinary assistant met 18/20, and a purpose-written saved prompt met 17/20. A grader assessed anonymized replies against prespecified criteria. | Six tasks tied across all three conditions. The Fieldbook forecast kept uncertain waiting time conditional, while its retrospective once overinterpreted a change in a game-night outcome. Later revisions addressed specific errors. |
| Revised interactions | On a different set of ten two-turn situations, a revised edition met 20/20 turn criteria, an earlier edition 19/20, and ordinary chat 19/20. Each produced a usable takeaway on all ten tasks. | A single wording decision could change a score. An unanswered application question was marked down for omitting its answer even though letting a learner try can be appropriate. The aggregate scores belong to the snapshots exercised. Later edits received targeted retests. |
| Small offline model | Qwen2.5-1.5B-Instruct produced two replies for every skill. None of ten cases met every criterion for first turn, follow-up and takeaway. Two shorter-input controls also missed material facts. | This result concerns one model and configuration. Input fit and successful loading alone do not establish that a model can use the procedure reliably. |

These were simulated interactions. They provide examples of model behavior under specific prompts and scoring rules. They do not measure human learning, time saved, follow-through after the conversation, relative popularity, or the effects of repeated use. Each skill's evidence notes identify which claims concern the underlying research and which parts are original design choices.

## Try the distinction yourself

For [Choose a method](trials/choose-a-method.md), give the opening request and check whether the assistant lets you choose the approach before it supplies the answer. Then change the decisive feature. A question about a total can call for a different operation from a question about a typical case, even with the same numbers. If you share feedback, give the skill name, host, changed condition, and what you could do afterward, using a redacted example.
