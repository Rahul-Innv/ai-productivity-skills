# AI Productivity Fieldbook

**A growing library of open-source AI skills for personal productivity, by [Rahul Krishna](https://github.com/Rahul-Innv).** The first ten help you apply what you read, start work you’ve put off, make a decision, or use a past project to forecast the next one. Each skill works from your own material. Depending on the task, you might leave with a practice card, a message ready to send, or a timeline you can check.

Paste one skill into chat or install its ZIP in a compatible AI assistant. Try the same exercise with one fact changed to see how well the assistant adapts.

**[Browse all skills](docs/skills/README.md)** · [Try a five-minute exercise](docs/trials/README.md) · [Individual downloads](downloads/) · [Choose an assistant](docs/usage.md) · [Machine-readable catalog](skills.json)

## Try a forecast

You have to hand an edited recording to a narrator at **14:00**. The last comparable recording took 50 minutes to record and 35 minutes to edit. You can start this one at **13:00**. Is the slot realistic?

<details>
<summary>Check the forecast</summary>

At the previous pace, recording ends at 13:50 and editing ends at 14:25. The narrator needs the finished cut, so the 14:00 slot is 25 minutes too early. A 12:35 start would leave zero margin. Any upload time still needs to be allowed for. That's the judgment this skill helps you make on your own project.

</details>

[![An answer-reveal card beside a work timeline showing the missed narrator handoff.](docs/images/fieldbook-gallery.png)](gallery/index.html?raw=true)

[Download ten interactive examples](gallery/index.html?raw=true) and open the file in your browser. Move the recording start time, reveal a practice answer, or choose an observed result in a decision tree. The examples work offline. To follow links from the gallery to a trial or chat edition offline, keep the repository folders together.

## Choose by what you want to do

| Situation | Skill page | What you can take away |
|---|---|---|
| I read the rule. Can I apply it tomorrow? | [Read for use](docs/skills/read-for-use.md) | A worked application or a question-and-answer card grounded in the source. |
| I know two methods but pick the wrong one. | [Choose a method](docs/skills/choose-a-method.md) | Two contrasting cases and the cue that changes your choice. |
| My answer looks plausible but fails a check. | [Repair a mistake](docs/skills/repair-a-mistake.md) | Corrected work and a fresh case to try before revealing its answer. |
| I keep opening the draft and closing it. | [Start a task you keep putting off](docs/skills/start-an-avoided-task.md) | An actual first edit, sendable message, or request for missing information. |
| This recurring task wears me out. | [Redesign draining work](docs/skills/redesign-draining-work.md) | One change to try, with a way to protect quality. |
| Does this goal still make sense for me? | [Reconsider a goal](docs/skills/reconsider-a-goal.md) | A decision to continue, change course, defer, or stop. |
| Two explanations imply different next steps. | [Find decision evidence](docs/skills/find-decision-evidence.md) | A feasible comparison and what you would do under each result. |
| How long will this project really take? | [Forecast from experience](docs/skills/forecast-from-experience.md) | A forecast separating hands-on work, waiting and the next handoff. |
| I kept my commitment, but the outcome hasn’t followed. | [Review follow-through](docs/skills/review-follow-through.md) | A factual check-in you can send or keep. |
| Last time went differently than expected. | [Improve the next attempt](docs/skills/improve-the-next-attempt.md) | One change and a measure that could tell you whether it helped. |

## Use a skill

**In an ordinary chat**, open one [Markdown edition](downloads/), copy its raw text into a fresh conversation, and send your real task. A text-only assistant can show a practice question now and its answer after your attempt. An assistant with file tools can also return a reusable card or graphic when the task calls for one.

**In a host that supports Agent Skills**, download one ZIP and extract the complete folder to the host's project skills directory. With the Skills CLI, preview the catalog or install one skill into an existing Codex project:

```sh
npx skills@1.10.1 add Rahul-Innv/ai-productivity-skills --list
npx skills@1.10.1 add Rahul-Innv/ai-productivity-skills --skill forecast-from-experience --agent codex
```

A repository-aware agent can select an entry from [skills.json](skills.json) and fetch its `instructions` or `chat` path. [Agent instructions](AGENTS.md) · [Host-specific installation and observed compatibility](docs/usage.md)

## Evidence and releases

Each skill has its own source folder and downloads. Formal releases are versioned one skill at a time. The skills include sources, worked examples, and limits. Simulations measured what assistants produced. The review guide lets you test usefulness on your own work. [Evaluation results](docs/evaluation.md) · [Tagged releases](https://github.com/Rahul-Innv/ai-productivity-skills/releases) · [MIT license](LICENSE)

If a skill helped you, you can **Star** the repository to find it again. **Fork** it if you want to adapt the exercises or maintain your own version. To suggest a new skill, describe a task the current collection misses and what a useful result would look like. To give feedback on an existing skill, share what you tried and what changed. Use a redacted or invented example in a public issue. [Share feedback](https://github.com/Rahul-Innv/ai-productivity-skills/issues)
