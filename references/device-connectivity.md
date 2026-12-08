# Element 22: Device connectivity

FOR AGENTS. Applies to any app where two or more devices must talk to each other during a live event or session: a host computer and a kiosk tablet, a presenter and audience phones, a laptop and a sensor. Derived from the AttendWell workshop of 20 Nov 2026, where the first real use of a Mac↔iPad link failed in eleven different ways; the evidence is in the AttendWell repo, `docs/incident-2026-11-20-workshop-connection.md`.

The owner's requirement in one line: open the app, connect the other device, no hoops; if it cannot connect, say so at once and say why, so no time is wasted.

## 1. Route

- **Same-room work never depends on the internet.** Use a local transport as the primary route (Apple: Multipeer Connectivity; otherwise Bonjour/mDNS + direct TCP, or Bluetooth LE). An internet route (tunnel, relay, cloud) is optional and labelled optional.
- **Assume the venue network blocks you.** Enterprise and university Wi-Fi (eduroam) isolates clients, so devices on it cannot discover or reach each other; venue firewalls block tunnel protocols (Cloudflare quick tunnels over QUIC failed at the venue). A phone hotspot is the reliable fallback; the app says so in plain words.
- **A route that changes its address on restart is not a route.** A quick-tunnel URL that changes whenever the session restarts orphans every paired client. Any address the client stores must be stable, or the client must be told of the change over another channel.
- **Starting a session never waits for an optional route.** Open the local route immediately; try the optional route in the background.
- **Prove the no-shared-network path on real hardware before relying on it.** Simulators do not model radios. Bluetooth / peer-to-peer Wi-Fi inside a helper binary bundled in a signed app needs its own entitlements and Info.plist keys (`NSBluetoothAlwaysUsageDescription`, `NSLocalNetworkUsageDescription`, `NSBonjourServices`) and must be tested with no shared network.

## 2. Pairing

- **Pair any time, without starting a session.** Setting up the night before is a core journey: connect, test, leave paired.
- **Pairing persists** across app restarts, updates, sleep and network changes. The client stores the key and reconnects on its own; rescanning is the exception.
- **One code, every scanner.** Every QR the host shows carries everything every client route needs (versioned payload); the client has one scanner that routes each payload. A code from an older host gets a plain-language message, never "this isn't a pairing code".
- **A typed fallback** for devices whose camera is missing or fails: a short code (eight characters) typed in seconds. Never a 43-character key.
- **No PIN for connection actions.** Admin actions on a participant-facing device sit behind one discreet, high-contrast "Connections" button, off the participant screen.

## 3. Staying connected

- **Hold a sleep assertion while a session is live** (macOS: `IOPMAssertionCreateWithName` / `ProcessInfo.beginActivity`; equivalent of `caffeinate -i`). Tell the user the lid must stay open.
- **Rebuild on every disturbance:** on system wake, on network-path change, on app foreground, and after N seconds without a connection, discard the transport session and advertiser/browser and create fresh ones. A stale session that "restarted advertising" can stay invisible indefinitely.
- **The supervisor restarts a crashed helper every time**, with backoff; never a one-restart limit.
- **One in-flight invitation at a time;** a stuck invitation means throwing the session away (Multipeer rules in AttendWell `docs/spike-multipeer-nearby-link.md`).

## 4. State the user can see

- **Show the route the user relies on first.** "iPad connected locally: <name>" in green; optional routes below, labelled optional. An optional route's failure never paints the whole window as "Connection trouble", and device counts include every route.
- **Lost is a designed state on both sides:** "Connection to the iPad lost at 09:50" / "Connection to the Mac lost — check-ins are saved on this iPad", with a big **Reconnect** button and the count of unsent items.
- **Can't-see guidance after 15 s** with no peer: "Can't see the Mac. Put both on the same Wi-Fi — a phone hotspot works; eduroam blocks this."
- **A Test connection button** that answers yes or no within about 10 s, with the reason, and works without a session.
- **Version and build visible on the client's first screen,** so "which build do I have" is answered without menus.

## 5. Data never waits for the connection

- **Local edits are always allowed** on the host whatever the connection or session state; changes reach clients in the next snapshot.
- **The client queues durably;** every item carries an idempotent operation id; the host acknowledges only after a durable write and never refuses an item from its own client (late or unknown items are recorded and flagged).
- **Lists out in one click:** copy names, emails or both, for present or absent people, straight to the clipboard; no export dialog.

## 6. Diagnostics

- **A timestamped line for every link event** (helper start/stop, advertise, invitation, peer state, snapshot sent, item received, ack) in a log file the owner or an agent can read remotely. On 20 Nov every diagnosis came from this log.
- **The app's own words for each failure** ("This network is blocking the connection to Cloudflare"), with the recovery action next to it.

## 7. Before the event

- Run the real-device checklist in a network like the venue's (eduroam) and with the host asleep and woken, the night before.
- Distribution (iPad via TestFlight): builds uploaded from Xcode must be added to the internal group by hand each time; Xcode's App Store Connect session can lapse ("Failed to Use Accounts"). Check both the evening before, or use an App Store Connect API key so agents can upload and distribute without the owner.

## Tests every connected app carries

1. Pair with no session running; pairing survives app restart and update.
2. Every host QR is accepted by the client scanner; the typed code pairs.
3. Session start does not wait for the optional route (fake route that hangs).
4. Simulated host sleep/wake and network change: the client reconnects without user action within the target time.
5. Helper killed repeatedly: restarted every time.
6. Lost state and Reconnect shown on both sides; Reconnect recovers.
7. Client queue: items made while disconnected arrive exactly once after reconnection.
8. Local edits succeed in every session and connection state.
