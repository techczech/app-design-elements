---
title: Connect your agents (onboarding step, Settings card, later offer)
date: 2026-10-30
status: locked design
mockup: connect-your-agents-mockup.html
spec: ../../references/agent-skill.md (The offer, Writes, Refresh on update)
---

Seven stacked frames, light theme, Settings look from `2026-10-19-settings-locked`. Screenshots in `screenshots/frame-01.png` to `frame-07.png` (open the HTML with `#f1` to `#f7` to see one frame alone).

1. **Onboarding, three agents found.** Claude Code, Codex and Antigravity listed with ticked boxes. A grey line says T3 Code uses Claude Code and Codex and comes along with them. The heading reads "Give your agents skills to use TalkWeaver". Buttons read "Install skill" and "Not now". Folder paths appear only when you open "What this does".
2. **Disclosure open.** Names the three folders written and the command-line tool `talkweaver`. Says connected copies are updated with each app update and can be removed in Settings, under Agents.
3. **Finished.** Lists the connected agents, gives a sentence to try ("Ask Codex to make a ten-slide talk on how bees find flowers."), button Done.
4. **WriteFlex, one agent.** Same layout as frame 1. Only the wording changes: "You will be able to ask your agent to draft, edit and review your documents."
5. **Settings card.** Claude Code and Codex each show version 0.42.0 and Remove. Antigravity offers Install skill. Gemini CLI shows "Kept as it is" and "Already has its own version". Another agent shows "You have changed this copy. Replace saves a backup first." and offers Replace for this app-owned copy after confirmation. The separately installed copy has no Replace action.
6. **Later offer.** The status bar beside the version reads "TalkWeaver found Codex · Install skill?" The notice asks "Install the skill?" and offers Install skill and Not now. Shown once per agent.
7. **None found.** Settings card with an empty state that says nothing was found and that a later install will be offered.

Example details
- The folder names (`~/.claude/skills/...`, `~/.agents/skills/...`, `~/.gemini/antigravity/skills/...`) follow [the agent skill guidance](../../references/agent-skill.md); the builder re-checks them against each agent's docs.
- The changed-copy row uses the label "Another agent".
- The Settings pane is called "Agents", under a "Connections" group, as a stand-in for the real sidebar.
