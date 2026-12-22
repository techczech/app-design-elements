# Built-in agent skill (element 19)

Every app with a command-line interface (CLI) ships a matching agent skill. Offer the skill to each agent found on the computer, refresh only eligible app-owned copies after a verified backup and make the same version available separately.

## What ships

- Keep a single source in `resources/agent-skill/<app>/`. Bundle it as a resource with the packaging system for your app, for example with electron-builder’s `extraResources`.
- Contents: `SKILL.md` plus `references/`. `references/commands.md` is generated at build from the verb inventory (element 11), so the skill cannot drift from the CLI.
- Build stamps `metadata.app-version` into `SKILL.md`. Skill and app version are always equal.
- Use portable paths and public commands. Keep private extensions in a separate skill with a different name.
- Offer one installation for the skill and CLI. Put the CLI on the user’s `PATH`. Mark files installed by the app and verify ownership before updating them. If an unrelated command already uses that name, leave it in place and explain the conflict.

## Available separately

- Every release also publishes the skill on its own, for agents the app cannot reach and for people who do not install the app. Same content, same version.
- Record the app, version and source commit with the published skill. Verify that its content and version match the skill shipped in the app before completing the release.
- A separately installed copy carries `metadata.app` and `metadata.app-version` but no app marker. Show “Installed separately, version N” when known. Never adopt, replace, move, update or remove it. For a manual switch, show the location. Ask the person to back it up, verify the backup and move the folder or link themselves. Offer a fresh Install only after checking the destination is absent. Never follow a link.

## Agent features must update the skill

Any new feature exposed to agents must update the skill.

- A verb, CLI command or flag added, changed or removed is not finished until the skill describes it. This is part of the feature, in the same change, not a release chore.
- Hand-written `SKILL.md` or `references/` name every agent-exposed verb, excluding the generated `commands.md`. A verb left out on purpose is listed in `resources/agent-skill/not-in-skill.txt` with a reason.
- Test, in the normal suite: compare the verb inventory with the hand-written skill; fail naming each missing or stale verb. The failure blocks landing, so generating `commands.md` alone does not pass.
- Include the skill change in the design and review of each new command.

## Agents and folders

| Agent | Found by | Skill folder |
|---|---|---|
| Claude Code | `claude` binary, or the config folder | `$CLAUDE_CONFIG_DIR/skills`, else `~/.claude/skills` |
| Codex | `codex` binary, Codex app, or `~/.codex` | `~/.agents/skills` |
| Gemini CLI | `gemini` binary | `~/.gemini/skills`; skip if it already reads the `~/.agents/skills` copy |
| Antigravity | app in `/Applications` | `~/.gemini/antigravity/skills` |
| T3 Code | app in `/Applications` | none of its own: it runs Claude Code and Codex, so name it in the offer and connect those |

- Agent folders move. Keep this table as data in one module, and re-check it against each agent's docs at every release.
- A GUI app gets a thin `PATH`. Check `/opt/homebrew/bin`, `/usr/local/bin`, `~/.local/bin` as well.
- Resolve real paths and write each real folder once: two agents, or a symlinked config folder, can share one.

## The offer

- First run: one step in onboarding (element 12). Later: a Settings row, "Give your agents skills to use <App>", always present.
- List only agents found, one line each with a tick box, all ticked. If none are found, skip the step; Settings says none were found.
- Title: "Give your agents skills to use <App>". Text: "This will install a skill that tells your agent how to do things with <App>. You will be able to ask your agent to <features the skill enables>." The feature list is per app, in the person's terms. Buttons: Install skill, Not now.
- Folder names and paths stay out of the main text; a "What this does" disclosure names the selected skill folders and explains the CLI installation, updates and removal.
- Not now is final for that agent. An agent found later gets one offer, once.
- Show each agent’s state and reason. Offer Install for an absent destination, Remove for an unedited app-owned copy and Replace only under the safeguards below.

## Writes

- No file lock: Node on macOS has no lock released on crash. Keep state where concurrent writers cannot clash instead.
- The marker `.app-skill.json` records the app id, version and hash of each installed file. Verify the marker against the app’s installation record before treating a copy as app-owned. Check the actual files against those hashes separately to detect edits.
- Write to a temporary folder beside the target, then rename. For skill files, write only inside the chosen agent’s skills directory. Create that directory only for an agent the user selected. Handle the CLI separately as described above.
- Leave symlinks and copies with missing, invalid or foreign markers untouched, even after explicit confirmation. Show “Already has its own version” or the separate installation details above. The same protection applies to CLI commands and automatic refreshes.
- Keep edits. Only a verified app installation with a matching marker can offer Replace for an edited or newer copy. Explain the changes and obtain explicit confirmation in Settings. Before any replacement, including automatic refresh, save and verify a complete backup outside the destination. Keep it recoverable and show its location. If the backup fails or the target changes, stop and leave the original intact.
- Remove deletes only a folder the app owns, unedited. It leaves the agent's `skills` folder.
- A store or sandboxed copy that cannot write shows the skill's location and a Copy button.
- Recheck directory identity, marker, version, file list and hashes against the backed-up snapshot immediately before replacement. Rename the target aside, inspect what moved and restore it if it differs. Confirm the parent is the same real directory (device and inode) before any path-based delete. If uncertain, delete nothing and identify the leftover. Preserve the backup.
- A replacing write refuses an absent target. Only an install creates. If a newer copy arrives mid-write, stop and reassess it in Settings.
- Commands use a no-overwrite hard link, never a replacing rename.
- State in its own folder under user data: consent in `agents/<id>.json`, written only by the person's actions; results in `agents/<id>.result.json`, the only agent file refresh writes; `app.json` for onboarded and last version; `history.jsonl`, one complete line per append. Files replaced by temp then rename. Unknown ids never reach a path. Corrupt reads as absent. Status reads truth from disk. A refused or failed write is a state in Settings, never a startup failure.

## Refresh on update

- At a version change, refresh only the chosen agents’ unedited, verified app-owned copies after the backup check. Skip missing, separate, linked, edited and newer copies. Never add an agent they did not choose.
- A downgrade requires explicit Replace confirmation and the same verified backup in Settings.
- Update notices (element 17) still only tell and link; the refresh is what runs after the new version first opens. What's new mentions it only if the agent gained something the person would notice.

## Agent route

`<app> agent status|install|remove [--agent <id>] --json`, same module as the UI, same history file. `status` lists found agents, versions and states. No settings bypass: `install` from the CLI covers only agents named in the call.

## Tests

Disposable `HOME`: first connect; refresh after a version change; lower version refused; symlinked folder untouched; unmarked, separately installed and foreign copies untouched by Install, Replace, refresh and Remove, including via CLI; fresh install only after manual relocation; edited copy kept on cancellation; failed backup or changed target blocks replacement; verified backup restores the original after a confirmed replacement; remove leaves everything else; two agents sharing one real folder written once; read-only folder reported, app still starts. Release check: `metadata.app-version` equals the app version; the published copy has the same version; every command named in `SKILL.md` exists in the CLI; no absolute path or private store name in the packed skill.
