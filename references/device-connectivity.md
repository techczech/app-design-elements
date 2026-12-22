# Element 22: Device connectivity

FOR AGENTS. Applies to any app where two or more devices must talk to each other during a live event or session: a host computer and a kiosk tablet, a presenter and audience phones, a laptop and a sensor.

Open the app and connect the other device directly. If the connection fails, explain why immediately.

## 1. Route

- **Same-room work never depends on the internet.** Use a local transport as the primary route (Apple: Multipeer Connectivity; otherwise Bonjour/mDNS + direct TCP, or Bluetooth LE). An internet route (tunnel, relay, cloud) is optional and labelled optional.
- **Assume the venue network may block discovery.** Managed networks can isolate clients or block tunnel protocols. Explain how to try another network, such as a phone hotspot.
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
- **One in-flight invitation at a time;** a stuck invitation means throwing the session away.

## 4. State the user can see

- **Show the route the user relies on first.** "iPad connected locally: <name>" in green; optional routes below, labelled optional. An optional route's failure never paints the whole window as "Connection trouble", and device counts include every route.
- **Lost is a designed state on both sides:** "Connection to the iPad lost at 09:50" / "Connection to the Mac lost — check-ins are saved on this iPad", with a big **Reconnect** button and the count of unsent items.
- **Can't-see guidance after 15 s** with no peer: "Can't see the Mac. Put both on the same Wi-Fi — try a phone hotspot if this network isolates devices."
- **A Test connection button** that answers yes or no within about 10 s, with the reason, and works without a session.
- **Version and build visible on the client's first screen,** so "which build do I have" is answered without menus.

## 5. Data never waits for the connection

- **Local edits are always allowed** on the host whatever the connection or session state; changes reach clients in the next snapshot.
- **The client queues durably;** every item carries an idempotent operation id; the host acknowledges only after a durable write and never refuses an item from its own client (late or unknown items are recorded and flagged).
- **Lists out in one click:** copy names, emails or both, for present or absent people, straight to the clipboard; no export dialog.

## 6. Diagnostics

- **A timestamped line for every link event** (helper start/stop, advertise, invitation, peer state, snapshot sent, item received, ack) in a log file the owner or an agent can read remotely.
- **The app's own words for each failure** ("This network is blocking the connection to the relay"), with the recovery action next to it.

## 7. Before the event

- Test on real devices before the event, on a network like the venue’s. Include sleep and wake on the host.
- Confirm that participants can install the intended build before the event.

## Tests every connected app carries

1. Pair with no session running; pairing survives app restart and update.
2. Every host QR is accepted by the client scanner; the typed code pairs.
3. Session start does not wait for the optional route (fake route that hangs).
4. Simulated host sleep/wake and network change: the client reconnects without user action within the target time.
5. Helper killed repeatedly: restarted every time.
6. Lost state and Reconnect shown on both sides; Reconnect recovers.
7. Client queue: items made while disconnected arrive exactly once after reconnection.
8. Local edits succeed in every session and connection state.
