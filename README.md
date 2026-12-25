# Replica Universal

Rebuild a website or app workflow from a URL, screenshots, a screen recording or a written brief. Give your AI a reference and a goal. Replica helps it map screens, write original code, exercise the result and report the gaps.

Works with [OpenCode](#use-replica-in-opencode), Codex, Antigravity, Gemini CLI, GitHub Copilot and Claude Code. Other assistants can use the standalone prompt.

**[Download ZIP](https://github.com/KrishMandiya/replica-universal/archive/refs/heads/main.zip)** · **[Copy the standalone prompt](https://raw.githubusercontent.com/KrishMandiya/replica-universal/main/skills/replica/SKILL.md)** · **[Browse the 11 guides](skills/replica/references)** · **[MIT license](LICENSE)**

## Give this to your agent

```text
Install Replica Universal from https://github.com/KrishMandiya/replica-universal
Read the README and inspect skills/replica. Install that folder as a personal
skill for this agent. Preserve any existing customizations. Verify installation
and tell me how to invoke it. If installation isn't available, use SKILL.md
as instructions for this chat and explain which tools are available.
```

If your assistant cannot open links, attach or paste [SKILL.md](skills/replica/SKILL.md) and add your request. Chat-only assistants can draft plans and code. Browsing, writing files, running tests and deploying require corresponding tools and permissions.

## Try a first task

> Use Replica to rebuild the five-color workflow from https://coolors.co/generate as an offline web app. Generate colors with Space, keep locked colors, save palettes locally and export CSS. Use an original design. Test desktop and phone layouts and list any missing behavior.

![Tintpress, a worked example showing five editable color swatches](examples/preview.png)

Open [examples/tintpress.html](examples/tintpress.html) locally after downloading the ZIP. It runs without a server. The [example feature matrix](examples/features.csv) records six implemented capabilities and three exclusions. This example uses the [public generator guide](https://coolors-help.zendesk.com/hc/en-us/articles/360010581980-Generate-a-palette) as a behavior reference.

## Install locally

Download and extract the ZIP, then open a terminal in the folder containing `install.py`. Or clone with Git.

```sh
git clone https://github.com/KrishMandiya/replica-universal.git
cd replica-universal
```

Use Python 3.10 or newer for the commands below. Substitute `python3` on macOS or Linux or `py -3` on Windows if needed. The installer copies files locally and needs no network, package manager or API key.

| Agent | Personal install | Location |
| --- | --- | --- |
| [OpenCode](#use-replica-in-opencode), [Codex](https://developers.openai.com/api/reference/cli), [Antigravity](https://antigravity.google/docs/skills/), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `python install.py` once for all five | `~/.agents/skills/replica` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py --agent claude` | `~/.claude/skills/replica` |
| Other [Agent Skills](https://agentskills.io/) hosts | `python install.py --dest "/path/to/skills"` | `/path/to/skills/replica` |

- **One project** — add `--project "/path/to/project"` to a shared or Claude install. The project directory must already exist. For remote agents, include the installed skill in the remote workspace.
- **No Python** — copy the entire [skills/replica](skills/replica) directory into the host's skills directory. Python is only needed for the installer and optional utilities.
- **Verify** — repeat the installation command with `--check`. This checks the files. Start a new agent session and ask it to use Replica to map a screen without editing files. In Codex try `$replica`, in Claude Code try `/replica`, and in other hosts use a natural-language request.
- **Update or remove** — move the installed `replica` folder outside the skills directory, preserving any edits. To update, install from a fresh download. Check for another project or personal copy if the old version still appears.

Compatibility is based on documented skill paths. Discovery, approval prompts and supported tools vary by host and version. You can use the standalone prompt even if the agent has no skills menu.

## Use Replica in OpenCode

[OpenCode discovers skills](https://opencode.ai/docs/skills/) in shared and OpenCode-specific folders. If you already ran `python install.py` for another agent on this machine, skip to **Try it in OpenCode**. A copy installed only in `~/.codex/skills` needs a shared installation for OpenCode to find it.

### Choose one installation

Run one pair of commands from the [downloaded repository](#install-locally). The second command verifies that the installed files match this download.

**All projects, shared with other agents** (recommended)

```sh
python install.py
python install.py --check
```

**One project** — replace the example path with an existing project folder. This creates `.agents/skills/replica` in that project.

```sh
python install.py --project "/path/to/project"
python install.py --project "/path/to/project" --check
```

**OpenCode only, across projects** — use OpenCode's own skills folder.

```sh
python install.py --dest "~/.config/opencode/skills"
python install.py --dest "~/.config/opencode/skills" --check
```

**Without Python**, copy the entire [replica folder](skills/replica) into `.opencode/skills/` in your project. Check that the resulting path is `.opencode/skills/replica/SKILL.md`. Keep the scripts, guides and templates alongside it. The six optional utilities require Python.

### Try it in OpenCode

Start a new OpenCode session in your target project. Attach a screenshot and ask the agent to load the skill by name.

> Load the replica skill using the skill tool. Map the screens and actions in this screenshot. List what you can observe and what you need to infer. Leave project files unchanged.

Once the map looks right, try a build request.

> Use Replica to implement the main workflow in this project's existing stack. Include empty and error states. Run the available tests and tell me which behaviors still need verification.

If the skill is missing, check the exact capitalization of `SKILL.md`, confirm the session is running in the intended project and check that the agent has permission to load `replica` with the `skill` tool. If an older copy loads, check for a project-level `.opencode/skills/replica` overriding the shared copy.

## What the skill does

One entry point loads the guides it needs. Ask for one stage or a complete build.

| Stage | Deliverable |
| --- | --- |
| Recon | Source list, screen map, user flows and feature matrix |
| Architect · Design | Data model, integration plan, UI components and design tokens |
| Build · Backend | Working user flows, state handling, persistence and authorized integrations |
| Test · Diff | Reproducible tests, bug reports, feature coverage and optional PNG comparisons |
| Entrepreneur · Brand | Evidence from linked reviews, prioritized fixes and original identity |
| Launch · Deploy | Store copy, release checks and deployment with authorization |

For example, ask *“Map the checkout flow in these screenshots. Flag assumptions and stop before coding.”* Or *“Use Replica to compare my existing app with this brief. Test the missing states and fix the top two issues.”*

Working notes go in `replica/` inside the target project. Keep private references out of public repositories and production builds. Use material you have permission to access. The workflow reconstructs observable behavior with fresh implementation and branding. A URL alone cannot supply private data, proprietary algorithms, licensed assets or service credentials.

## Run the utilities

From this repository, try these commands. Replace sample inputs with your own for real comparisons.

```sh
python skills/replica/scripts/parity.py examples/features.csv --markdown
python skills/replica/scripts/contrast.py skills/replica/assets/tokens.json
python skills/replica/scripts/listing.py skills/replica/assets/listing.example.json
python skills/replica/scripts/imgdiff.py reference.png candidate.png --out diff.png
python skills/replica/scripts/reviews.py reviews.csv --out feedback.md
python skills/replica/scripts/sweep.py path/to/app --avoid "Reference Name"
```

Each utility accepts `--help`. Feature coverage depends on the matrix you supply. Review excluded rows, test evidence and missing must-haves before interpreting a score. A layout comparison requires matched screenshots.

## Contributing and credits

Run `python -B -X utf8 -m unittest discover -s tests -v` before contributing. For new host integrations, include a documentation link and a test that installs into a temporary directory.

This independent adaptation builds on [Jake Schincariol's Replica Skill](https://github.com/Jakeschincariol/replica-skill/tree/77c9436fb3d18c3d58169efb8caf4fe906b0dc51). It retains the six utilities, templates and adapted stage guides, and adds a shared skill entry point, chat fallback, offline installer and installation tests. The original [MIT notice](LICENSE) is included in both the repository and the installable folder.

The [test workflow](.github/workflows/tests.yml) runs on pushes and pull requests. It checks Python 3.10 and 3.13 on Linux, Windows and macOS. [View the latest test results](https://github.com/KrishMandiya/replica-universal/actions/workflows/tests.yml).
