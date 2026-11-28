# D5 Part A, Step 1: AI expert evaluation of the D4 prototype

Team 05 Konnect · "First wash" on the Panasonic NA-F135A1 · Object evaluated: `konnect-prototype.html` (identical to `site/index.html`).

I found 23 issues in the Konnect D4 prototype. 4 are severity 3: a camera-blocked error that stays on all six steps above a drawing that is already showing; a "full to here" line with no real reference on the machine; the tap instruction sitting below the camera view; and a lid click that the app confirms by timer. 11 are severity 2 and 8 are severity 1.

---

## 0. Can an AI act as the expert evaluator? (the teacher's check, judged separately)

**Part 1: can an AI judge this prototype?** Yes, for what it can inspect. I read the full source and ran the build twice: once in a browser pane with the camera blocked (the drawing fallback), and once in your Chrome with a real webcam stream, where I placed the ring on the live view, went through all six steps, used Back, the dialog and Urdu, and measured positions. I also computed the contrast ratios from the palette. Findings are tagged with how I know them (see the legend in section 2).

**Part 2: is the stance (AI as the expert) sound?** Only as one inspector among several.

| Limit | Effect on this evaluation |
|---|---|
| I did not hold a phone at the real machine. The live run used a laptop webcam in a desktop Chrome window, and the picture was black (lens covered or blocked), so no real scene was seen | Real alignment, glare, reach and phone-sized layout are unknown |
| The browser pane blocks the camera, so the drawing-fallback findings (K1) come from a separate run at 390 × 844 px | K1 was not re-run in the live Chrome |
| No real users | Frequency and impact are reasoned, not observed |
| No TalkBack, VoiceOver or NVDA | Screen-reader findings come from reading the markup |
| I drafted the Urdu and wrote much of this app | I am not independent, and cannot judge the Urdu |
| The brief wants independent evaluators | I am one. The "Team (n/4)" column is left for the teammates' own inspections, done before they read this |

If a teammate cannot reproduce a finding, mark it "AI only" and decide whether to keep it.

## 1. Evaluator, inputs and methods

- **Evaluator:** Claude (AI), one inspector.
- **Inputs:** the running build and its source; the D2 requirements and D3 risks; the Part A accessibility audit. I did not watch the demo video.
- **Methods:** heuristic evaluation (Nielsen's 10, Shneiderman's 8), Norman's signifier, mapping, constraint and feedback checks, a cognitive walkthrough of the six-step path, and a WCAG 2.2 POUR pass.
- **Scale:** Nielsen's 0 to 4 (0 not a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe). Each rating is justified by frequency, impact and persistence.
- **Requirements (D2):** R1 identify each part first time; R2 reach the current step's instruction in ≤ 60 s and ≤ 3 page turns; R3 correct order, no cautioned action; R4 understand normal responses; R5 markings perceivable regardless of eyesight, language or print size.

## 2. Walkthrough summary (what each screen does)

| Screen | What I observed | Result |
|---|---|---|
| Home | One task card, a disabled "Other tasks" card, a model note, and "Is this normal?" and the language button in the header | Clear first choice; dead ends (K17) |
| Step 1 | Camera-blocked error appears above the drawing, which is already showing; "Looking for the detergent tray…" runs 2 s, then the tray is "found" | K1 |
| Step 2 | MAIN WASH / SOFTENER tags appear; SOFTENER gives a specific error; Next unlocks after MAIN WASH | Good error text; K5, K7 |
| Step 3 | "Full to here" line on the drum; Below / Above question; Above gives a specific error and "Check again" | Good recovery; K2 |
| Step 4 | Display ringed with "32 = wash time in minutes. Normal." | Strong; supports R4 |
| Step 5 | Two rings, two tags, two self-report ticks; success reads "✓ Choose Heavy/Bedding" | K21 |
| Step 6 | "I pressed Start", then a waiting state, then a click message | K4 |
| Done | Success, "Start again", "Home" | K13 |
| Dialog | Opens as a modal; three "normal" answers and "Something else" | K8 |

Legend for the register: **[Run]** seen in the running build with the camera blocked (drawing fallback, 390 × 844 px); **[Live]** seen in your Chrome with a real webcam stream (desktop window, 520 px-wide app column, 730 px screen height); **[Layout]** measured earlier with the live layout forced at 390 × 844 px; **[Code]** read in the source, not run.

## 3. Issue register

23 findings: 4 at severity 3, 11 at severity 2, 8 at severity 1. Accessibility findings (K11, K15, K20 and K21) use the same scale in the same table. After the merge, fill in Team (n/4) with how many teammates found each issue independently.

| ID | Issue | Where | Violates | Sev | Why this severity (frequency · impact · persistence) | Req. | Team (n/4) |
|---|---|---|---|---|---|---|---|
| K1 | When the camera is blocked or unavailable, the red "Camera is off or blocked…" box appears on **every one of the six steps**, above a drawing that is already showing. The box offers "Show a drawing instead", which the user is already looking at. The box is 195 px tall, so the part being named is pushed down: at Step 1 the camera area starts at y = 604 px on an 844 px screen, and at Step 3 the "Full to here" line is at y = 894 px, below the fold. [Run] | All steps (fallback path) | Nielsen #1, #9, #4 (error shown where there is no error to fix); Norman (feedback) | 3 | Every user whose camera is blocked or unavailable (the whole fallback path). The first thing they see is an error on a screen that works. Pushes the key content out of view. Persists across all six steps until "Show a drawing instead" is tapped. | R5, R2 | |
| K2 | The "full to here" line has no reference on the real machine. In drawing mode it sits on an illustration of an empty drum at a fixed height (55% of the picture). On the live camera it floats from wherever the user tapped. The user then answers "Where is the top of your load?" by guessing, and the app replies "Good. Below the line is fine". In the live run I tapped near the top of the camera view: the ring and the line were drawn there (line at 13% of the view's height) and "Below the line" was accepted. [Run] [Live] | Step 3 | Norman (mapping); Nielsen #2, #5 | 3 | Every user, at the one step that guards against overfill (R3). A confident wrong answer is the likely outcome. Persists. This is D3 open risk 6. | R3 | |
| K3 | On the live camera, the only text that says to tap the camera view ("Tap the detergent tray on the camera view…") and the "Place ring at the marked spot" button sit **below** the camera view. In the live run the box starts at y = 1066 px and the button at 1172 px on a 730 px screen (at 390 × 844 px: 973 and 1106); the sticky Back/Next bar covers the bottom 73 px. The visible screen shows the step sentence, a dashed ring and a greyed Next, as the screenshot showed. [Live] [Layout] | Steps 1, 3, 4, 5 (live) | Nielsen #1, #6; Norman (signifiers) | 3 | Every live-camera user on a phone, at the first step. Progress is blocked until they scroll or guess. Low persistence once learned. | R1, R2 | |
| K4 | After "I pressed Start", the app confirms the lid click on a 2 s timer and says "The click was the lid locking. That is normal." The timer runs whenever the facilitator checkbox "auto-recognise" is ticked, which is the default. The app never hears the lid. In the live run the click was confirmed 2.04 s after I tapped "I pressed Start", with no machine involved. [Live] | Step 6 | Nielsen #1 (visibility of true status); Shneiderman 3 | 3 | Every run unless the facilitator unticks the box. It reassures the user about a click that may not have happened, at the step built for R4 (0 fault readings). Persists. | R4 | |
| K5 | The greyed Next gives wrong or no feedback. Pressing it with no compartment chosen in Step 2 announces "Looking for the detergent tray… Line it up inside the white frame" (drawing-mode text) and moves focus to the camera-error box. In Step 6 before Start it announces "Looking for the lid…" (both confirmed on the live camera too, where focus goes to the step title). In Step 5 the right hint is announced but, with the camera blocked, focus still lands on the camera box. Nothing on screen says what is missing in Steps 2, 3 and 6. [Run] [Live] | Steps 2, 3, 5, 6 | Nielsen #1, #9; WCAG 3.3.1, 4.1.3 | 2 | Any user who presses the greyed Next, which looks pressable. They get silence on screen and a wrong message from a screen reader. Recovers once they find the missing action. | R2 | |
| K6 | Going Back clears answers already given. Back to Step 2 erases the MAIN WASH choice and locks Next again. Step 3's load answer and Step 5's two ticks reset the same way (Step 6's "started" state too, by the code), while placed rings are kept. Back from Step 6 to 5, 3 and 2 in the live run: Next was locked again each time. [Live] [Code] | Steps 2, 3, 5, 6 | Shneiderman 6 (easy reversal); Nielsen #3 | 2 | Any user who checks a previous step. Re-work, and it can look as if their choice was wrong. Persists. | R2, R3 | |
| K7 | Step 2's caution says to use the amount "for the water level shown on the display (manual, p. 36)". The display is not read until Step 4, and the amount is in the printed manual, not the app. [Run] | Step 2 | Nielsen #6; Shneiderman 8 | 2 | Every user at Step 2. They must leave the app or guess at the step where the cautioned action happens (R3). Persists. | R3 | |
| K8 | The "Is this normal?" empty state says "Point the camera at a light, number or part, or choose from the list", but the dialog has no camera and pointing does nothing. The dialog opened with focus on its title and returned focus to the page on close, so the dialog itself works. [Live] | Dialog | Nielsen #2, #4; Norman (false signifier) | 2 | Every time the dialog opens. The user may point the phone and wait before using the list. | R4 | |
| K9 | A button labelled "Facilitator controls (Wizard-of-Oz)" is visible in the footer of every screen. Anyone holding the phone can open it and tap "Recognised", "Not recognised" or "Lid click heard". [Run] [Live] | Footer, all screens | Nielsen #5; test validity | 2 | Every participant sees it. A curious or stuck user can bypass the checks, and it breaks the illusion of recognition. Persists. | R1, R4 | |
| K10 | There is no way to go to a step. Home opens Step 1 only, Next stays locked until each step passes, and every step waits for 2 s of "looking" before it can pass. A user who has already added detergent must redo Steps 1 to 4. [Run] | Home, all steps | Nielsen #7; Shneiderman 2 | 2 | Every lookup user. About 10 s of forced waiting plus the taps on a full run; on the live camera, four rings to place again. Persists. | R2 | |
| K11 | The sticky Back/Next bar covers the lower 73 px of the screen at rest. With the error box in place (K1), the MAIN WASH and SOFTENER tags at y = 786 to 847 px are under it on arrival at Step 2. On the live camera, the camera view extends to 871 px, below the bar. [Run] [Layout] | All steps | Nielsen #1; WCAG 1.4.10, 2.4.11 | 2 | Every phone user, every step. The content the step names is partly hidden until they scroll. Persists. | R2, R5 | |
| K12 | The simulated recognition accepts the ring wherever it is tapped, and the app then labels that spot "Detergent tray (inside lid)". In Step 2, MAIN WASH and SOFTENER follow the same offset, so a wrong tap puts both boxes over the wrong part. In the live run I tapped the bottom-right corner of the camera view at Step 1: the app replied "Ring placed on the detergent tray. Check it matches what you see.", labelled that corner "Detergent tray (inside lid)", and Step 2's MAIN WASH and SOFTENER boxes then appeared in the same corner. [Live] | Steps 1 to 5 (live) | Nielsen #5; Norman (mapping) | 2 | Only users who tap the wrong part, but then the app confirms their error. This is a known Wizard-of-Oz limit (D3 risk 3). The "Check it matches what you see" line mitigates it. | R1 | |
| K13 | The Done screen says "Everything you did matches the steps", but the app only knows what was tapped and ticked, not what happened on the machine. [Code] | Done | Nielsen #1 (honest feedback) | 2 | Every completed run. It tells the user they did it right, which is the claim R4 (confidence ≥ 6/7, 0 fault readings) tests. Persists. | R4 | |
| K14 | "Ring" is the app's word, not the user's ("place the ring", "Move ring"). In Urdu, "Move ring" (دائرہ ہٹائیں) reads as "remove the ring". The Urdu is AI-drafted and no native reader has checked it. [Code] | All live steps | Nielsen #2 (match with the real world) | 2 | Every live step. Mild in English, more confusing in Urdu. It is learned after one step. This is accessibility audit deferral D2. | R5 | |
| K15 | The live camera scene has no text description, and "Place ring at the marked spot" places the ring at the default position and accepts it. A screen-reader user can pass Steps 1 to 5 without identifying a part. [Code] | Steps 1 to 5 (live) | WCAG 1.1.1; Nielsen #5 | 2 | Few users, but for them the identification step is empty. The text instructions and the drawing mode mitigate it partly. This is accessibility audit deferral D1 and D3. | R1, R5 | |
| K16 | Tapping First wash triggers the browser's camera-permission request at once, with no line first saying why. If the user declines, they land in K1. [Run] | Home → Step 1 | Nielsen #10 | 1 | First run only. A cautious user may refuse, but the drawing fallback works. | R5 | |
| K17 | Home has two dead ends: the disabled "Other tasks" card, and "Wrong machine? Not in this prototype", which is text only. "Is this normal?" is also in the Home header, where there is nothing to be normal about. [Run] | Home | Nielsen #7; Norman (false signifier) | 1 | A user with another machine or task, once. Cosmetic. | R2 | |
| K18 | On the live camera, Step 6 has no ring: a floating tag ("Click = lid locked. Normal.") appears at the top-left of the camera, with nothing it points to. In the live run Step 6 showed no ring and no tag until the click was confirmed. [Live] | Step 6 (live) | Norman (mapping); Gestalt proximity | 1 | Every live-camera user at Step 6. The tag is understandable from its text. Minor. | R4 | |
| K19 | The tap instruction includes "Keyboard: arrow keys to move, then Enter." for every user, including touch users. [Live] | Steps 1, 3, 4, 5 (live) | Nielsen #8 | 1 | Every live-camera touch user. It lengthens the line that is already hard to see (K3). | R2 | |
| K20 | Some text is read twice by screen readers: the Step 2 instruction is in a hidden legend and again as a paragraph, and the Done screen has "Your wash has started" once as a status box and once as a hidden heading. [Run] [Code] | Step 2, Done | WCAG 1.3.1 (best practice) | 1 | Screen-reader users, once per screen. Mild. | R5 | |
| K21 | Step 5's success box reads "✓ Choose Heavy/Bedding" beside a ✓ icon. It re-uses the instruction title as the confirmation, so it reads as a command, and it shows two ticks. The app only knows the two boxes the user ticked. [Run] [Live] | Step 5 | Nielsen #2, #4; Norman (feedback) | 1 | Every user, once. The meaning is clear from the ticks. | R4 | |
| K22 | Overlay tags do not move away from the edge of the camera view. With the ring placed near the right edge, the Urdu SOFTENER tag ends at x = 1016 px while the camera view ends at 1004 px, so it is clipped; the two Urdu tags also overlap each other horizontally (799 to 994 px and 915 to 1016 px). In English the Step 4 tag ends at 1002 px, 2 px inside. [Live] | Steps 2, 4, 5 (live) | Nielsen #8; Gestalt (proximity); WCAG 1.4.4 | 1 | Only when the ring is placed near an edge, but Urdu tags are about a third longer. Persists for that step. | R5 | |
| K23 | "Start again" keeps every placed ring. The new run opens at Step 1 already "found" at the old position, without asking the user to tap again. If the phone or the machine has moved, the ring is wrong and the user is not asked. [Live] | Done → Step 1 | Norman (mapping); Nielsen #5 | 1 | Only on a second run in the same session. "Move ring" is still available. | R1 | |

## 4. Accessibility inspection

This section records what the running build and the source show. It does not draw on the demo video, a real phone or a screen reader.

| Check | What the build shows | Result |
|---|---|---|
| Text size | Body 18 px, labels 16 px, headings 20 to 26 px; nothing under 16 px | Pass |
| Text contrast | White on indigo button 9.4:1; dark indigo on pale pink 10.8:1; muted text on white 7.3:1; error text on error background 5.6:1; success 5.9:1; disabled label 5.2:1; pale lilac header subtitle on indigo 7.5:1 | Pass (R5 asks 4.5:1) |
| Overlay tags on the camera | White tags with dark text and a dark halo around the ring. Contrast over a real camera image was not measured | Not tested on a real scene |
| Colour as the only cue | Success shows ✓ plus words; errors show ! plus words and a heavier border; the SOFTENER choice also carries ✿ | Pass |
| Symbols paired with words | Tags name the part in words; the Step 2 buttons carry the printed words | Pass (R5) |
| Target size | Buttons 48 px; small buttons and facilitator buttons 44 px (WCAG 2.5.8 asks 24 px) | Pass |
| Focus visibility | 3 px focus outline on all controls, white in the header | Pass (code); not checked on a phone |
| Focus management | Focus moves to the step title on a new step, to the status box on an error, and back to the opener when the dialog closes. Pressing the greyed Next sends focus to the wrong box (K5) | Partly |
| Live announcements | One polite live region announces results; errors use `role="alert"` | Pass; K5, K20 |
| Reduced motion | Pulsing ring and spinner turn off under `prefers-reduced-motion` | Pass |
| Reflow and the fixed bar | The sticky bar covers the lower 73 px of an 844 px screen (K11) | Fail: K11 |
| Keyboard path for placing | Focus the camera view, arrow keys, Enter, or the "Place ring" button, which places at the default position | Partly: K15 |
| Language / RTL | `lang` and `dir` switch with the language button; Back and Next mirror. The Urdu text is unchecked | Pass in structure; K14 |
| Dialog | Native `<dialog>`, labelled by its title, focus returned to the opener | Pass |
| Screen reader | No TalkBack, VoiceOver or NVDA run | Not tested: K15, K20 |

## 5. What works (so the team keeps it)

- Specific, actionable errors: SOFTENER names the right compartment; "Above the line" says what to do and offers "Check again".
- Step 4 labels "32" in place with "Normal", which directly serves R4.
- One step per screen, with the caution in its own box and one filled primary action.
- Words always paired with colour and icons; every text pair passes 4.5:1.
- The drawing fallback exists and works end to end.

## 6. Top-priority recommendations

Fix the four severity-3 issues first. K1 and K3 sit on every path; K2 and K4 sit on the two steps that guard R3 and R4.

1. **Show the camera error only when there is nothing to show (K1, severity 3).** When the camera is blocked, go straight to the drawing and show one slim line ("Camera not available. Showing a drawing of your machine."), above the instruction and under 48 px high. Remove the "Show a drawing instead" button there, since the drawing is already shown. Check at 390 × 844 px that the part being named is visible without scrolling.
2. **Give the load line a real reference (K2, severity 3).** Say where the mark is on the real drum ("the line moulded on the inside of the drum") and make the on-screen line a picture of it, not a measure. Change the answer text to "Is the top of the load below the mark inside the drum?" and drop "you don't need to load less to be safe" until the mark is confirmed on the machine.
3. **Put the tap instruction above the camera view (K3, severity 3).** Move "Tap the [part] on the camera view" into the step instruction, drop the keyboard sentence for touch users (K19), and add a short "Tap here" label on the camera while the ring is dashed. Check at 390 × 844 px that the first action is visible without scrolling.
4. **Confirm the lid click only when it happens (K4, severity 3).** Turn off the 2 s auto-confirm for user testing, so the facilitator presses "Lid click heard" only when the real lid locks. Change the waiting state to "Listening for the lid… Did you hear a click?" with Yes and Not yet buttons.
5. **Give the greyed Next a real answer (K5, K6, severity 2).** When it is pressed, show and announce one line that names what is missing ("Choose a compartment to continue"), and stop resetting answers in `goStep()` so Back keeps them.

## 7. What was not evaluated

This evaluation never used a real phone at the machine, a real screen reader or real recognition. The findings cover what the app does on screen and in code. The rows list what is still open, which findings each gap affects, and how to close it.

| Not evaluated | Why | Affects | How to cover it |
|---|---|---|---|
| The demo video | I did not watch it | K1, K3 | A teammate checks K1 and K3 against the recording and adds times |
| The live camera on a real phone at the machine | The live run used a laptop webcam in a desktop window and the picture was black, so no real scene was seen | K2, K3, K11, K12 | Open the live link on the team phone at the NA-F135A1 and repeat Steps 1 to 6 |
| Screen-reader use (TalkBack, VoiceOver) | Only the markup was read | K5, K15, K20 | A TalkBack pass through Steps 1 to 6 and the dialog, logged step by step |
| Keyboard-only use on a device | Key handlers were read, not driven on the real device | K15, R5 | A screen recording of a keyboard-only run with the focus outline visible |
| Part recognition accuracy | Recognition is simulated (Wizard-of-Oz): any tapped spot is accepted | K12, R1 | State it as a limit; user testing measures whether people tap the right part |
| Lid-click detection | The click is confirmed by a timer or by the facilitator | K4, R4 | Tap "I pressed Start" without pressing Start on the machine and record what the app says |
| Overlay alignment in other light and angles | Nothing real was seen | K2, K12, R1 | Repeat Steps 1 to 3 from a lower and a higher position, and in dim light |
| Whether a "full to here" mark exists on the real drum | Not checked on the machine | K2, R3 | Look inside the NA-F135A1 drum and the manual |
| Urdu wording | No native Urdu reader has checked the strings; I drafted them | K14, R5 | A native reader checks every string, starting with "Move ring" |
| Real users | Frequency and severity were judged by reasoning, not observed | All issues | User testing with real participants |
| Other devices | No iPhone (Safari), tablet or screen narrower than 360 px | K3, K11 | Open the live link on an iPhone and on a narrow screen |
| Out-of-scope features | "Other tasks", other machine models, "Something else" in the dialog and anything after Start are not built | none | List them as scope limits |

## 8. AI disclosure

- This register was produced by Claude from the running build, its source and the team's D1 to D4 documents. Findings are tagged [Run], [Live], [Layout] or [Code] to show how each was established. The [Live] run used the team member's Chrome and a laptop webcam, with camera access allowed in the browser.
- The format follows the example document from another team member. A few findings (the lid-click timer, the off-screen tap instruction) overlap with that example's, because both builds share the same flow. Each was re-checked against our own build.
- Claude also wrote much of the app being evaluated, so the team should treat the register as one inspector's input.
- The "Team (n/4)" column is empty on purpose and must come from the teammates' own independent inspections.
