# Settings (element 10)

Status: rules and the shared visual design are locked (2026-10-19).

## Decided

- **Every app has Settings from its first release.** Minimum: version read from the running build, a Shortcuts page covering every command, the app's real preferences.
- **Own window**, the macOS convention. Opened by `⌘,`, by App menu › Settings…, and by the palette. Not a sheet or panel over the main window. One instance; reopening focuses it.
- **One schema.** Each setting declared once: `key`, `label` (user's words), `section`, `type` (toggle, choice, text, number, path, chord, secret, permission), `default`, validation, optional help line. The window, search, reset and changelog are generated from the schema; no hand-built form fields beside it. A secret field describes the control only. It has no default or stored value in this schema.
- **Search** across labels, help lines and section names; results show the section they belong to.
- **Changed from default is visible** on each ordinary setting, with a per-setting Reset. Reset restores the default. Undo reverses a change by restoring the previous value.
- **Settings changelog** (the Changes section): for ordinary settings record old → new, when and who (you / agent / app migration / import). Each has Reset. Record resets too. For accounts record only a change of connection state, such as Connected → Not connected. No entry if the state stays the same. Never offer Reset or Undo for a connection.
- **Shortcuts page:** every registry command, searchable, its effective chord, rebind in place, conflicts shown, reset one or all.
- **Accounts and keys:** add, replace and remove keys only through the secure account controls. Store them only in Keychain or the platform’s encrypted store. Keep secret values out of history, status, exports, tests, logs, generic settings JSON and CLI arguments. Exclude account fields from imports and from all settings resets.
- **Agent permissions:** require explicit human approval in Settings for each change. Show agents only the current state. Exclude permissions from generic writes, all resets (including section and app resets), Undo, exports and imports. Apply these rules to agent commands as well as to the window.
- **About and updates:** the version of the running build, not a constant typed in the UI.
- **Agent path:** for ordinary settings use `<app> settings list | get <key> | set <key> <value> | reset <key> | changes`, with `--json`, writing through the same store and changelog. For accounts return only the connection state and refuse set and reset. An open Settings window updates live when a setting changes from outside.
- **Moving settings between Macs:** by hand — Export settings… writes one file; Import settings… previews old → new, then applies; imported changes enter Changes attributed to the file, with Undo import. Account keys are never exported. No synced folder.
- **Storage:** one file for ordinary settings in the app's user-data folder plus the changelog; the keymap overrides live in the same store, not browser storage.

## Typical sections

General · Appearance (System / Light / Dark; light when there is no signal) · app-specific sections · Shortcuts · Accounts and keys · Changes · About and updates. App sections are named by what the user is doing, not by subsystem.

## Locked design (2026-10-19)

Mockup: `design/2026-10-19-settings-locked/settings-window-locked-mockup.html` (16 frames; notes in `design-notes.md` beside it). Build to it.

- **Frame:** sidebar (search; shared sections; the app's own sections under its name; “Changes” and “About and updates” pinned at the bottom) + one section as grouped cards + a fixed right inspector, 70/30. Window about 1000×690.
- **Inspector:** nothing selected → recent changes (who, when and Reset for ordinary settings, connection state only for accounts, link to all changes). Ordinary setting selected → what it does, default, current, changed by, history of this setting, Reset, the agent command. Account selected → connection state only. Permission selected → current state and approval requirement, without agent commands. On Changes → the selected entry's setting.
- **Agent change:** row highlighted with "Changed by <agent> just now" and a link to its Changes entry; Changes badge shows new entries.
- **Changes:** newest first, filter by setting, filters All / You / Agents / App updates / Imports; ordinary entries show old → new, who, when and Reset. Account entries show only transitions in connection state. Reset entries are themselves listed.
- **Settings file:** card at the bottom of General (Export settings…, Import settings…) and App menu items under Settings…. Export file records app version and Mac; never account keys. Import shows a preview sheet (count, old → new, skipped settings with reason, "already match" count), one Import button, no per-row checkboxes; refused state for a wrong file. Imported entries form one batch in Changes with Undo import; each entry resets on its own.
- **Agent path additions:** `settings import <file>`, `settings undo-import --last`, `settings export <file>`.

## Tests

Open each permission directly and through search. Check that neither view offers a toggle, Reset or agent write command. Verify that generic writes, Reset, Undo and imports leave permissions unchanged and that changing one requires human approval.

Use a simulated account with connection states only. Verify that connecting and disconnecting each record one state transition. Replacing a key without changing the connection records nothing. Check history, status, JSON, exports and logs for allowed fields only. Confirm that the CLI and imports reject secret fields and that Reset all leaves connections alone.
