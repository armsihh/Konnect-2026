# Konnect: First-wash camera guide (D6 prototype)

CS3014 Applied HCI, Team 05. A phone-camera guide for setting up and starting a heavy load on a **Panasonic NA-F135A1** top-load washing machine, one step at a time.

> **Working on D6?** Start with [d6/README.md](d6/README.md) and [d6/WHATS_LEFT.md](d6/WHATS_LEFT.md).
>
> Read [CONTEXT.md](CONTEXT.md) first if you want to build on this. See [CHANGELOG.md](CHANGELOG.md) for every change.

## D6 status

D6 revision done (see CHANGELOG, 2026-11-29): the five D5B recommendations plus smaller D5A fixes. Not yet done: a real-phone test of the D6 build over HTTPS, a native Urdu check of the new strings, and any re-test with users.

## D4 status (historical): what's done and what's left

**Done**
- [x] Part B app: 6-step first-wash flow, live camera with tap-to-place, drawing fallback
- [x] Three error paths (part not recognised, overfill, softener) plus camera-blocked
- [x] "Is this normal?" help, English/Urdu, design system and palette, component states
- [x] Mock backend (event log, simulated recognition) and facilitator panel
- [x] Deployed on GitHub Pages
- [x] Part A written: IA/card sort, wireframes (updated), critique record, AI-use note ([part-a/](part-a/README.md))
- [x] AI accessibility pre-check
- [x] Master context, changelog, run instructions

**Left**
- [ ] Test the live camera on a real phone over HTTPS (steps 5 and 6 on camera never tested)
- [ ] Manual keyboard-only walkthrough, logged in `part-a/03-accessibility-audit.md`
- [ ] Manual screen-reader walkthrough (NVDA or TalkBack), same file
- [ ] Re-check Part A accessibility fixes after the last edits (Part B re-check)
- [ ] Native Urdu reader checks all Urdu strings
- [ ] Team confirms the critique record (`part-a/04-critique-record.md`)
- [ ] Write the reflection in your own words (`part-a/06-reflection.md`)
- [ ] Update the Word report with Part A and the new Part B behaviour
- [ ] Record the video: 5 min max, captions, `05-Konnect-D4-Prototype.mp4`, one focused feedback question
- [ ] Optional: replace the drawn machine with your own photos (no faces)
- [ ] Everyone ready for the live demo

Tick items here when you finish them and add a line to [CHANGELOG.md](CHANGELOG.md).

## Files

| File | What it is |
|---|---|
| `konnect-prototype.html` | The working app (single file: HTML, CSS, JS, no framework, no build) |
| `site/index.html` | Copy of the app for GitHub Pages. **Re-copy after every edit** (see below) |
| `part-a/` | D4 Part A as markdown (IA, wireframes, accessibility audit, critique, AI-use note, reflection). Start at `part-a/README.md` |
| `Konnect_D4_PartA_Wireframes.drawio` | Part A wireframes (open at app.diagrams.net); export in `part-a/wireframes.svg` |
| `CONTEXT.md` | Master context: project, decisions, design, how it works, open work |
| `CHANGELOG.md` | Every change, newest first |

## Run on your laptop (webcam)

Browsers only allow the camera on `https://` or `localhost`, **not** when you double-click the file.

```bash
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/konnect-prototype.html` in Chrome or Edge, click **First wash**, and allow the camera.

## Run on your phone (needs HTTPS)

### Option A: GitHub Pages (recommended for the demo)

1. Push this repo to GitHub.
2. Repo page → **Settings** → **Pages** (left sidebar, "Code and automation").
3. **Source:** Deploy from a branch. **Branch:** `main`, folder `/ (root)`. Save.
4. Wait about a minute. Open `https://<your-username>.github.io/<repo-name>/site/` on the phone.
5. Allow camera access. It uses the **back camera**.

### Option B: laptop and phone on the same Wi-Fi

Phones refuse the camera on plain `http://` addresses, so the laptop address won't work by itself. Use a tunnel such as `npx localtunnel --port 8765` (or ngrok) to get an `https://` link, and open that on the phone.

### If the camera does not start

- Check the browser's site permissions for camera access (lock icon in the address bar).
- iPhone: use Safari. Android: use Chrome.
- The app shows "Camera is off or blocked". Tap **Show a drawing instead** to use the labelled drawing.

## How to use the app

1. Tap **First wash**.
2. On each step, **tap the real part on the camera picture** to mark it (tray, drum, Power button, control panel, Start button). The instruction and a **Tap here** label sit above and on the camera view. Keyboard: arrow keys to move, Enter to place. Or press **Mark the spot shown**.
3. Follow the step. The Next button stays greyed out until the step's own check is done; pressing it says what is missing. Back keeps your answers.
4. Already part-way? Use **Go to a step** on Home.
5. **Is this normal?** (top right) explains the display number, the lid click and the countdown at any time.
6. **اردو / English** switches the language.

## Facilitator panel (Wizard-of-Oz)

Since D6 the panel is **hidden from participants**. Open `konnect-prototype.html?facilitator=1` (or `site/?facilitator=1`) to show the **Facilitator controls** button at the bottom:

| Control | Does |
|---|---|
| Recognised / Not recognised | Forces the part-recognition result |
| Make next check fail | The next ring placement fails, showing the "part not recognised" error |
| Lid click heard | Confirms the lid click on step 6 (normally the user answers "Did you hear a click?" themselves) |
| Force drawing mode | Switches to the drawing without a camera |
| Reset to home | Clears placements and returns home |
| Download session log | Saves the event log as JSON |

## What is real and what is simulated

- **Real:** the camera feed, the overlay, ring placement, all choice and validation logic, the error messages, the "Is this normal?" dialog, English/Urdu, all component states, the event log.
- **Simulated (Wizard-of-Oz):** recognising the part. The app does not detect anything. You tell it where the part is by tapping, and a mock check "confirms" it after 0.7 s. Since D6 the lid click is confirmed by the user's own answer ("Yes, I heard a click" / "Not yet"), not by a timer.
- **Not tested:** recognition accuracy (out of scope at this fidelity), the Urdu text with a native reader, long-term use.

## After editing the app

`site/index.html` is a copy. Update it and push:

```bash
cp konnect-prototype.html site/index.html
git add -A
git commit -m "Describe your change"
git push
```

Then add a line to [CHANGELOG.md](CHANGELOG.md).

## Privacy

Do not commit the earlier submissions or the report. They contain names and student IDs. `.gitignore` already excludes them.
