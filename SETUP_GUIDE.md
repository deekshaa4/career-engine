# Install and use Career Engine

You do not need to provide a real CV to install this skill. Start with the fictional example. The skill itself is provider-portable instructions, not a standalone hosted app, browser extension or executable language model.

## Option A: ChatGPT account (where Skills are available)
1. On the repository's GitHub page, open **Releases** and download **Career_Engine_Installable_Skill_v0.1.0.zip** from the release assets. Do not choose the entire source-code ZIP for this path.
2. Sign in to your own ChatGPT account.
3. In the sidebar open **Plugins > Skills > Add > Upload from your computer**. Select the ZIP; if your interface requests individual files or a folder instead, extract it and select the complete career-engine folder containing SKILL.md. Review the instructions and follow the installation prompt. Feature availability may depend on your account/workspace.
4. Verify career-engine appears under Installed. Start a fresh chat and ask:
   ```text
   Use $career-engine for candidate demo-a only. Assessment only.
   JD: [paste job description]
   ```
5. If the skill is unavailable, use Option C. You can remove/disable an installed skill in the Skills interface. Reinstall a newer release intentionally; no automatic update is assumed.
6. Only when comfortable, supply your own private profile and master CV in an authorised private chat. Never upload them to GitHub.

Official guide: https://help.openai.com/en/articles/20001066-skills-in-chatgpt

## Option B: Codex (local user skill)
Download the standalone ZIP and extract it; if the archive is in Downloads on macOS:
```sh
mkdir -p "$HOME/.agents/skills"
# Do not overwrite an existing skill: inspect it first if the folder exists.
test ! -e "$HOME/.agents/skills/career-engine" && unzip "$HOME/Downloads/Career_Engine_Installable_Skill_v0.1.0.zip" -d "$HOME/.agents/skills"
```
Open a new Codex session; invoke the skill explicitly by name. For a project-only install, place the complete skill folder in that project's .agents/skills/ instead. Check your installed agent version's documentation if paths differ. Do not place private candidate profiles alongside source controlled code.
Reference: https://developers.openai.com/api/reference/cli

## Option C: Any assistant that accepts custom instructions
Download/open skill/career-engine/SKILL.md from the GitHub repository and paste its contents into a private conversation or project instructions. Then explicitly identify the candidate and output choice. This is manual reuse, not native skill installation. The assistant must support required tools for any requested external actions.

## Run the optional checker locally
Python 3.10+. The reference checker is free of external dependencies and works offline. Clone/download the source repository:
```sh
git clone https://github.com/deekshaa4/career-engine.git
cd career-engine
python3 src/check_application.py examples/assessment.json
python3 -m unittest discover -s tests -v
```
These commands assume the maintainer has published the repository. The checker evaluates self-supplied assertions, not actual job facts, AI output or CV formatting. No API keys needed.

## Optional document connectors
If the assistant supports Google Drive/Docs, connect your own account through its authorised plugin flow and choose a private folder for tailored outputs. Keep each candidate's master/profile separate. Full file output is opt-in. Connector permissions and available actions vary.

## Troubleshooting
- No Skills tab: use Option C.
- Skill not activated: explicitly ask to use career-engine and supply the skill text if necessary.
- Wrong candidate: stop, close that chat and begin a separate one with the correct identity.
- File conversion strips styling: check the final native document and rendered pages; fix and recheck before release.
- Unknown sponsorship: do not guess; ask the employer and check current official rules.
