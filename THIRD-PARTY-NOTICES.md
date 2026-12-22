---
title: App Design Elements third-party acknowledgements
created: 2026-11-03
---

# Third-party acknowledgements

App Design Elements is maintained by Dominik Lukeš. The external works below informed identified portions of its guidance. Their authorship remains with their respective authors. Acknowledging a source does not adopt its entire workflow, aesthetic preferences, architecture or licence for unrelated original content.

## Lessons incorporated into the maintained guidance

| Source and author | Inspected revision | Lesson and location | Reuse form |
|---|---|---|---|
| [Impeccable](https://github.com/pbakaus/impeccable), pbakaus and contributors | `9fadc41729c38fd47d7ae622b501558653f9d2e9` | Technical audit versus design critique, task-oriented Operate mode and scoped review in `references/cross-platform-desktop.md`. | Independently written integration guidance; the full external skill is installed separately. |
| [Desktop Taste Skills](https://github.com/MC-Archived/Desktop-Taste-Skills), MC and his Agents | `0fba492397629c79909380255199d3972c7ff5a0` | Preserve working workflows, evidence/impact/minimum correction, realistic states, density and matching comparison conditions in Evidence-led desktop review; task-dependent density in `references/layout-and-visual.md`. | Selected lessons rewritten in English. Its suite, templates, router and dependencies are not imported. |
| [macOS Golden Gate Design](https://github.com/gambadio/macos-golden-gate-design), Ricardo Kupper | `b7068fcaf5b857fcebef36399e8f64843d2ced8e` | Purposeful containers, pane structure and toolbar/overflow considerations in Containers express purpose and the platform review criteria. | Conceptual learning and independent synthesis; no complete skill or platform theme adopted. |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), Next Level Builder and contributors | `713eef51b04efc98d6fa565323b495f7c9c89fd4` | Positive/negative rule presentation, compact-label resilience and consistent icon checks in the layout review guidance. | Reference-informed criteria; no generator, dataset or scripts copied into this skill. |
| [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines), Vercel Labs | `434b7f91364665f2f733b310ec54809bf8f37937` | Visible focus, avoiding obscured focus, meaningful control names and overflow checks in desktop review. | Independently worded checks; no full rule corpus copied. |
| [agent-skills](https://github.com/mblode/agent-skills), Matthew Blode | `391508702523088f564fecfdd95ce76304efb117` | Separating source inference from measured results and matching a clearing check to the original trigger in Evidence-led desktop review. | Methodological learning; no browser probes or implementation copied. |
| [winappCli WinUI skills](https://github.com/microsoft/winappCli/tree/444d93ce4107608816292395b494da09f0419426/plugins/winui/agent-plugin/skills), Microsoft Corporation and Contributors | `444d93ce4107608816292395b494da09f0419426` | Preserve the actual framework, use platform-specific controls and verify APIs against the actual project. | Integration and review criteria; the unchanged external skills are installed separately. |
| [LLM UI smells catalogue](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb), birep | Gist `bb865b2799d3f86d55fde62d7911afbb`, revision unrecorded | Patterns to recognise in interface copy, colour and layout in [UI smells](references/ui-smells.md). | Catalogue consulted alongside Impeccable and Dominik Lukeš’s design requirements. |

The specific requirement to show a purpose for every command, distinguish core from supplementary commands, and prioritise Start reading aloud for broad task intent came from Dominik's own request. It is not represented as an imported ranking algorithm. Likewise, the two-top-bar rule and supplied overlap examples originate in his requirements and observations.

## Settings mockup icons

The [source mockup](design/2026-10-19-settings-locked/settings-window-locked-mockup.html) and [guide copy](docs/settings-mockup.html) load [Lucide 0.460.0](https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js) from unpkg at runtime. The screenshots also show these icons. Credit goes to the Lucide contributors and the original Feather authors. See the [upstream licence and credits](https://unpkg.com/lucide@0.460.0/LICENSE). The script is not bundled. Both copies can display the frames without the icons when the script is unavailable.

## Platform documentation and other reading

[Electron title-bar documentation](https://www.electronjs.org/docs/latest/tutorial/custom-title-bar), [Electron keyboard-shortcut documentation](https://www.electronjs.org/docs/latest/tutorial/keyboard-shortcuts) and [Microsoft title-bar documentation](https://learn.microsoft.com/en-us/windows/apps/develop/title-bar) ground the platform criteria. APIs and availability still need checking against the app's actual framework version.

Additional research-only sources include [Vercel's review adapter](https://github.com/vercel-labs/agent-skills), [Native-Feel Cross-Platform Desktop](https://github.com/yetone/native-feel-skill), [wshobson's UI-design collection](https://github.com/wshobson/agents/tree/main/plugins/ui-design), [SwiftUI Design Skill](https://github.com/Wholiver/swiftui-design-skill), [SwiftUI Pro](https://github.com/twostraws/SwiftUI-Agent-Skill), and [Bart Reardon's Mac behaviour skill](https://github.com/bartreardon/skills/tree/main/mac-arsed-mac-app). These are credited as reading, not dependencies. No text from Vercel's small review adapter was copied; no root licence was found in that adapter repository at the inspected revision. Its linked guideline source has its own retained MIT notice.

## Retained upstream licence and notice texts

- Impeccable: [Apache-2.0 licence](third-party-licenses/impeccable-license) and its [upstream notice](third-party-licenses/impeccable-notice.txt). The upstream notice includes credit to ehmo's MIT-licensed platform-design-skills; that notice is preserved as supplied, without claiming this skill incorporates those mobile platform-reference files.
- Desktop Taste Skills: [MIT licence and copyright](third-party-licenses/desktop-taste-license).
- macOS Golden Gate Design: [MIT licence and copyright](third-party-licenses/macos-design-license).
- UI/UX Pro Max: [MIT licence and copyright](third-party-licenses/ui-ux-pro-max-license).
- Vercel Web Interface Guidelines: [MIT licence and copyright](third-party-licenses/vercel-guidelines-license).
- Matthew Blode's agent-skills: [MIT licence and copyright](third-party-licenses/mblode-agent-skills-license.txt).
- Microsoft winappCli: [MIT licence and copyright](third-party-licenses/microsoft-winappcli-license).

These files preserve the upstream statements verbatim. Original contributions remain under this skill's LICENSE. Any future copied or adapted material needs its own source/version/reuse entry and any required original notice; installation alone does not confer local authorship.
