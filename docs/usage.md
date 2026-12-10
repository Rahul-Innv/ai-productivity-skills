# Use a Fieldbook skill

## Try one in an ordinary chat

1. Open [Start a task you keep putting off](../downloads/start-an-avoided-task.md). On GitHub, choose **Copy raw file** or open **Raw** and copy the text.
2. Paste the complete edition into a fresh conversation. Send your situation as the next message. For example, “I keep opening the expense form and stopping at the missing receipt. Help me make progress before my shift.”
3. Work with the answer. You can ask for a direct draft or change one detail. The [five-minute trial](trials/start-an-avoided-task.md) gives you an example with a missing address. Give the assistant the prompt and keep the suggested checks for yourself.

Each chat edition includes its own worked examples and evidence notes. For an API, supply the Markdown in the instruction role supported by your client, send the task separately, and carry the earlier messages into the next turn. If the instruction field is too short, use a fresh conversation or provide [the core](../skills/start-an-avoided-task/SKILL.md) and the relevant example when needed. Use tools your assistant actually has for any file creation or scheduling.

## Install one native skill

Download the [native ZIP](../downloads/start-an-avoided-task.zip?raw=true). It already contains the named skill folder, instructions, references, and license. Extract it **into** your project's skills directory. For example, these commands install it in a Codex project from a local clone of this repository. Run them from the project where you want the skill available, replacing the path inside the quotation marks.

```sh
mkdir -p .agents/skills
unzip "/path/to/ai-productivity-skills/downloads/start-an-avoided-task.zip" -d .agents/skills
```

The resulting entrypoint is `.agents/skills/start-an-avoided-task/SKILL.md`. In a new project session, type `$start-an-avoided-task` followed by your request. A direct folder copy from [skills/](../skills/) gives the same contents as extraction. Digests for the native and chat editions appear in the [download manifest](../downloads/SHA256SUMS).

## Host-specific paths

| Host | Project route | Evidence for this edition |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills/) | Extract into `.agents/skills/`. Select from `/skills` or mention `$<name>`. | CLI 0.172.0-alpha.2 discovered all ten. |
| [OpenCode](https://opencode.ai/docs/skills/) | Extract into `.opencode/skills/`. Inspect the discovered skills with `opencode debug skill`. | 1.19.6 discovered all ten and returned their packaged instruction bodies. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) | Extract into `.github/skills/`. Check with `copilot skill list --json`. | CLI 1.0.124 discovered all ten as project skills. |
| [Google Antigravity CLI](https://antigravity.google/docs/cli/gcli-migration/) | Extract into `.agents/skills/`. This is the current documented workspace location for migrated skills. | Documentation checked. This loader was not exercised. |
| [Legacy Gemini CLI](https://geminicli.com/docs/cli/skills/) | Its workspace skill path is `.gemini/skills/`. Discovery requires trusting the project. | 0.73.0 discovered all ten offline. On June 18, 2026, Google ended Gemini CLI consumer login service for free individual, Google AI Pro, and Google AI Ultra users. [Google's migration notice](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) |
| [Claude Code](https://code.claude.com/docs/en/skills) | Extract into `.claude/skills/`. From that project, invoke `/<name>`. | Documented route. Live model invocation remains untested. |
| [VS Code with Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | Extract into `.github/skills/`. In agent chat, choose the skill from the slash menu. | Documented route. The CLI check above concerns a different surface. |

Claude's web app documents upload of a ZIP containing a skill folder. Native skills require code execution/file creation to be enabled, subject to workspace settings. ChatGPT documents custom skills for eligible workspaces with upload enabled. For either web app, the full Markdown remains available to paste. Logged-in acceptance of these exact ZIPs was not tested on either uploader. [Claude web instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ChatGPT custom skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Check a download or build your own

From a clone of the repository, `python3 tools/build.py --verify` checks the committed downloads, SHA-256 manifest, [skill pages](skills/README.md), and machine-readable [catalog](../skills.json) against the source. Run `python3 tools/build.py` after editing a source skill to regenerate them. Both commands use the Python standard library. Native discovery and quality of replies are different tests. [Evaluation summary](evaluation.md)

To add a skill to your own copy, follow an existing folder in `skills/`, add its matching reader trial in `docs/trials/`, and link the trial from the trial index. Give the trial a title. Under `## How it works`, explain what a reader brings, what the assistant does, and what the reader can take away. Under `## Try it`, put the opening prompt in a Markdown blockquote. The skill page uses both sections. The build discovers the folder and generates its [skill page and library listing](skills/README.md), downloads, and catalog entry. Link to the skill page from the Fieldbook if it fits one of the situations in the opening table. Official versioned releases cover one skill at a time, with tags such as `read-for-use-v0.1.0`.

For a new illustrated skill, add its case to `gallery/index.html` and its alt text and standalone explanation to `gallery/examples.json`, keyed by the public skill ID. Render the PNGs with `node tools/render-visuals.cjs` using Playwright and Chromium (set `FIELDBOOK_CHROMIUM` for a local browser executable), then run the normal build. Agents can read each illustrated example in `visual.text` in the catalog. The skill instructions and individual downloads work independently of the images.
