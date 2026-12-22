# Use these elements with your own agent

This guide covers the original 16 elements. The [current skill](https://github.com/techczech/app-design-elements/blob/main/SKILL.md) lists 23. The [repository](https://github.com/techczech/app-design-elements) includes the skill and its reference files. The reference files hold the detail for each element, including the Settings design and the rules for letting an agent use an app.

To use it:

1. Download or clone the repository.
2. Put the folder where your agent reads skills. For Claude Code that is `~/.claude/skills/`. For any other agent, point it at SKILL.md.
3. Ask the agent to design, build, review or retrofit an app against it.

For a new app, the skill asks for every element from the first release. For an existing app, it asks for an element to be adopted fully the next time that part of the app is being worked on, with no partial adoption.

At each release, use the release-check table. Walk all 23 elements in the current skill and record each one as met, not applicable (with a reason) or failing. A failing element that applies to every app blocks calling the release done.

Because letting an agent use the app is one of the elements, an app built this way can also be operated by your agent, through the same actions the interface uses and a command line for ordinary settings. For accounts, the agent can check only the connection state.
