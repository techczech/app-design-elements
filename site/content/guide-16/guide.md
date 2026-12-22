# App Design Elements

This guide covers the original 16 elements. The [current skill](https://github.com/techczech/app-design-elements/blob/main/SKILL.md) lists 23.

## What this is

One set of elements, built the same way in every app, so that a person who knows one app already knows how to drive the next. Commands, keys, menus, settings, help and agent access are not designed per app; each app fills the same frame with its own content.

Three properties make it a system rather than a style guide:

- **One registry, many readers.** Every command is registered once. The palette, the menu bar, the cheat sheet, the shortcut settings and the agent's operation list are all generated from that registry, so none of them can drift from the others.
- **Same gesture, same meaning, every app.** Reserved chords, menu layout and settings shape are identical across apps. Divergence is allowed only where an app's domain demands it, and is written down.
- **The agent is a user.** Anything the app can do with content, an agent can do through the same typed operations the UI calls; agents can read and change ordinary settings through the same changelog the user sees. For accounts they see only the connection state.

## The elements

| # | Element | Rule in one line | Reference |
|---|---|---|---|
| 1 | Command registry | Every command: id, name in the user's words, default chord or none, availability, run function. A keydown handler that is not a registered command is a defect. | `references/commands-and-keyboard.md` |
| 2 | Command palette `⌘⇧P` | The complete command surface, each command showing its current chord; `⌘⇧,` rebinds the highlighted command in place. | same |
| 3 | Reserved chords | `⌘⇧P` palette · `⌘⇧K` switcher · `⌘K` contextual actions · `⌘P` inspector · `⌘F`/`⌘⇧F` find/search everything · `⌘,` settings · `⌘/` cheat sheet. Never repurposed; an absent surface leaves its chord unbound. | same |
| 4 | Keyboard parity and rebinding | Every click target has a key path; every chord is rebindable; overrides are the truth. | same |
| 5 | Cheat sheet `⌘/` | Generated from the registry with effective chords; works while typing. | same |
| 6 | macOS menu bar | Generated from the registry; every command except `noMenu` repeat keys (with reason); shows effective chords; fixed frame: App (Settings…), Edit, View, app menus, Window, Help. | same |
| 7 | Contextual actions `⌘K` | What can be done to the current selection, here. Also the contextual help surface. | same |
| 8 | Switcher `⌘⇧K`, inspector `⌘P` | Only when the app's locked journeys need them. | same |
| 9 | Find and search | `⌘F` in the current document, `⌘⇧F` across everything. Default-on; omission needs a recorded reason. | same |
| 10 | Settings | Own window; one schema drives sections, search, reset for ordinary settings, changelog; Shortcuts page; keys in the platform’s encrypted store, connection state only in history; version from the running build. Present from the first release. | `references/settings.md` |
| 11 | Agent access | Content-verb law: every content operation is a typed headless verb the UI and the agent both call. Ordinary settings have a command-line read/change path through the same changelog. | `references/agent-access.md` |
| 12 | Onboarding | Temporary: Get started changes to Remove example when the example opens and disappears when the example is removed; an example project teaching commands as task chapters; a How this app works section. | `references/onboarding-and-help.md` |
| 13 | Help | After onboarding, help is contextual (`⌘K`, `⌘/`, Help menu), not a catalogue; no resident explainer copy in the interface. | same |
| 14 | Layout and visual | Application, not website; follows the system theme, light when there is no signal; bounded sections; scan axes and 70/30; negative space left; real icons; designed buttons; searchable, sortable lists. | `references/layout-and-visual.md` |
| 15 | States and errors | Empty, loading, refused, mid-operation, finished and error states are designed; errors are human-readable with a recovery action. | same |
| 16 | Wording | Plain literal sentences: what you do and what you get; one spelling convention per app; no internal jargon or ids as chrome. | same |

## How to use it

- **New app:** every element from the first release. Elements 1–7, 9, 10, 11 (content verbs) and 14–16 are unconditional. 8 depends on the journeys. 12–13 apply when the app has a first run.
- **Design round:** each direction is drawn inside this frame. A direction that moves Settings into a sheet, invents a different palette chord or drops the menu bar is out of bounds unless the owner reopens the rule.
- **Existing app:** adopt an element fully the next time its surface is being worked on (no partial adoption, no silent drift). The owner may order a retrofit sweep.
- **Release check:** walk the table. Record each element as met, not applicable (with reason) or failing. A failing unconditional element blocks "done".

## Tests every app carries

1. Every reserved chord resolves to its surface or is unbound.
2. Every cheat-sheet row and every menu item shows its command's effective chord.
3. Every command is in the palette, in the bindable set, and in the menu bar or `noMenu` with a reason.
4. Zero chord collisions.
5. Find each setting by label. For ordinary settings, check Reset and matching UI and CLI history entries. Verify that each agent permission change requires human approval and that agent writes, resets, Undo and imports cannot change permissions. For accounts, simulate connection state only. Check that history records state changes alone, with no Reset, and that generic writes and imports refuse secret fields. Test without secret values, including in fixtures, CLI arguments, JSON, exports and logs.
6. Every content command maps to a verb.
