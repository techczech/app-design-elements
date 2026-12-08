# UI smells

Checklist for every app window, web page, mockup and design round. Shared by `app-design-elements` and `web-design-elements`. Each line: what to look for, then what to do instead. An item stays only when it shows state, guides attention to the next action or separates content the reader would otherwise confuse; "it looked too plain without it" is not a reason.

Sources: the owner's own rejections (marked *owner*), the LLM UI smells catalogue (birep, gist `bb865b2799d3f86d55fde62d7911afbb`), and Impeccable's craft floor (`impeccable/reference/craft-floor.md`).

## Copy

- **The interface talks about how it was built.** Build tools, frameworks, "processed locally in your browser", "real services, no mocks", phrases from the brief ("One campus. One app."). Delete them unless the person needs the fact to decide something; then say it in their terms ("Files never leave this computer").
- **The system's state instead of the person's.** "Your upload is in the queue", "Not processed yet". Say what the person can expect or do: "Transcribing, about 2 minutes".
- **Data names as labels.** A field or enum turned into a control ("Save 3 contacts as known people" from `relation: known`). Name the task in the user's words.
- **A hint that repeats its control.** `[Add a reference]` with a sentence explaining that it adds a reference. Make the label precise and drop the sentence.
- **A disabled button labelled with an instruction.** `[Select items to import]`. Keep the action's name (`Import`), disable it, and show the reason on hover or next to the selection.
- **Marketing verbs and slogans.** Elevate, supercharge, unleash, streamline, empower, unlock, transform, seamless, intuitive; "not just X, it's Y"; taglines and welcome lines ("Welcome back! Ready to…"); several slogans on a sign-in screen. *owner* (10 Oct 2026, "AI slop"). Write what the screen does: "Assign bugs, track progress".
- **Instruction lines under charts and headings.** *owner* (web filler rule). Cut them; the heading says what the thing is.

## Labels, badges and status

- **Eyebrows.** A small uppercase, letter-spaced or monospace label above a heading or card (`01 — OVERVIEW`, `// SYSTEM STATUS`, `SECTION`). Banned outright; the heading carries itself. *owner* (TalkWeaver "SECTION" label removed 24 Sep 2026).
- **Section numbers** (01 / 02 / 03) unless the order is information the reader needs.
- **Badges for normal states.** `ACTIVE`, `LIVE`, `SYNCED`, `VERIFIED`, `SYSTEM READY` on something that is always so. Show a badge only for a state that is not the default or that changes: `Offline`, `Error`, `Syncing (3 left)`.
- **Animated status.** A pulsing dot or glow on anything that is not a process running now.
- **Fake telemetry and invented numbers.** Dashboard-looking stats, uptime, counts or sparklines not backed by real data; the hero-metric template (big number, small label, supporting stats). Use supplied data or label illustrative values as illustrative.
- **Monospace as costume.** Monospace only for code, data, file paths, measurements and serial numbers.

## Colour and surface

- **Purple, violet, indigo, pink, berry, magenta.** Never. *owner* (10 Nov 2026). Includes the template indigo button (`#6366f1`, `#8b5cf6`).
- **Gradients and aurora.** Diagonal gradients, blurred colour blobs in the background, gradient text. Use a flat colour; emphasis comes from weight or size.
- **Glass and blur** as decoration rather than a specific effect a surface needs.
- **The "tasteful AI" look.** Cream or oatmeal paper, an editorial serif (Fraunces, Playfair, Cormorant) paired with a monospace, terracotta, clay or sage accents, `//` before headings. *owner* (cream rejected; browns, olives and dense teal or forest green called "muddy", 10 Nov 2026). Pick the look from the app's domain and draw palette options for the owner to choose.
- **Dark dense fills** over large areas, whatever the hue. *owner*.
- **Decorative backgrounds.** Stripes, grid overlays and noise textures unless the subject is a canvas, map or blueprint.
- **Coloured edge stripes** (a `border-left` or `border-right` over 1px) on cards, list items, callouts or alerts. *owner* (web filler rule).
- **Ghost cards and costume shadows.** A 1px border under a wide soft shadow (declare elevation once, border or shadow); hard offset block shadows (`4px 4px 0`) outside a neobrutalist design.

## Containers and layout

- **Cards as the page structure.** Rows of same-size cards with icon, heading and text; cards inside cards; a border round every section. Separate with spacing, dividers and type size; use a card only for a discrete object the person selects, moves or opens (`layout-and-visual.md`).
- **"Fingernail" tabs.** A coloured pill or notch sticking out of a card's top edge.
- **Equal weight everywhere.** Make the main workspace large and the secondary details compact.
- **Placeholder visuals.** Progress rings, sparklines and soft rounded rectangles standing in for content.
- **A modal** for a task that needs neither interruption nor protected focus.

## Icons and imagery

- **Emoji or Unicode glyphs as icons**, in headings, navigation, buttons or bullets (`🚀`, `✨`, `💡`). Use one established icon set in one stroke weight, and only where the icon adds meaning.
- **Sketch-style illustration.** Doodle SVG scenes and grain filters. Real illustration or none; crisp diagrams and geometry are fine.
- **Geometric masks** (circles, polygons, radial cut-outs) faking a photo subject's edge. Cut the image out properly or leave it square.

## Motion

- **Unmotivated motion.** Scroll parallax, animated gradient borders, hover lifts on non-interactive items, entrance animations on every block. Animate only a change of state or a move the eye should follow, and only when `prefers-reduced-motion` allows.
