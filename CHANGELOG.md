# Changelog

Newest first. Add a line here for every change you make.

## 2026-12-04 (D7): Camera picture back to full size

- Why: the camera is the main feature. The "fit the step on one screen" change made the picture smaller (down to about 264 px tall) and sometimes moved it to the side of the buttons.
- Step screens: the picture is full width and full size again, as before (320 × 426 px in the laptop phone frame). It is never shrunk or moved beside the buttons, and the page no longer scrolls by itself after an answer. The page scrolls and the Back / Ask / Next bar stays pinned at the bottom.
- Kept: Save & exit and the 🌐 language button in the header, the small "Manual p. n" button, and the round chat button in the bottom bar.
- Tested: step 1 (drawing mode, guest flow) in headless Edge: picture 320 × 426 px, no JavaScript errors. Not tested: camera mode, a real phone.

## 2026-12-04 (D7): Step screens keep their full camera space

- Why: with the floating chat button on step screens, the bottom bar was pushed down to leave room for it, so the camera picture shrank (about 264 px → 214 px tall in the laptop phone frame).
- On step screens the same round chat button now sits inside the bottom bar, between Back and Next, instead of floating. The picture is back to its earlier height (264 px, measured). Other screens keep the floating round button.
- Tested: step 1 (drawing mode, guest flow) measured in headless Edge. Not tested: a real phone, the camera mode.

## 2026-12-04 (D7): One language button everywhere; the same chat button everywhere

- Language: the language row in the header is gone on every screen. Every screen now has the same button at the top right of the purple header: the globe sign and the current language's name (for example "🌐 English ▾"). It opens the language sheet. On step screens it sits next to "Save & exit", and on Account it is shown too (same control, same place everywhere).
- Bubbles: the round chat button now shows on every screen (landing, sign-in, sign-up, edit details and the steps), always in the same bottom-right place (consistency). On step screens it replaces the "Ask" button in the bottom bar, and it sits above that bar, never on it.
- When a short page leaves the button bar above the bottom of the screen (for example Sign in), the chat button follows the bar instead of covering "Create an account" below it. Screens with no pinned bar get room at the bottom so the button never covers the last item.
- Tested: landing, sign-in and sign-up screenshots in headless Edge (phone frame). Not tested: the signed-in screens (Home, steps, Account) with these changes; a real phone.

## 2026-12-04 (D7): Less scrolling, most important information first, no hidden buttons

- Why: on a phone the step screens were about two screens tall (the picture alone ~620 px), so the result message, the answer buttons and the manual link sat below the fold. Hands are busy while washing, so scrolling is costly.
- Step screens:
  - "Save & exit" and the 🌐 language button moved into the purple header (the brand is not shown on steps).
  - The full-width manual link became a small "Manual p. n" button next to "Use camera".
  - The picture now takes the height that is left (at least 15rem), keeping its 3:4 shape, so markers stay on the right parts. When it gets narrow, the two small buttons move beside it.
  - A new answer or message that would land under the bottom bar scrolls into view (for example after choosing MAIN WASH).
  - Tighter spacing between the title, instruction, caution, picture and status.
- Hidden buttons fixed:
  - Done: "Start another wash" sat behind the tab bar. Pinned button bars now sit above the tab bar.
  - The round chat button no longer covers a pinned button bar.
  - Bottom bars stopped being pinned in any window under 600 px tall (for example a laptop browser showing the phone frame), so Next could fall off-screen. That now only happens below 480 px (landscape phones).
- Landing: smaller picture; the three buttons come right after the title, then the privacy note, then How it works.
- Home: the main action (Continue / First wash) comes first, and the guest "Create account" note moves under it.
- Done: Back to Home and Start another wash come first; the guest card is below them.
- Tested (headless Edge, laptop phone frame 390 × 796):
  - Steps 1, 2, 4 and 6 fit with no scrolling. Steps 3 and 5 scroll 19–34 px once their answers appear (the bottom bar stays pinned).
  - Landing buttons all visible on the first screen.
  - Guest/account flow (19 checks) and the drawing-mode step test pass; no JavaScript errors.
  - Urdu (right-to-left) and Extra large text checked by screenshot. With Extra large text the steps still scroll, by design (the text gets the room).
- Not tested: a real phone.

## 2026-12-04 (D7): Less text across the whole app

- Why: people read this app while washing, with wet or busy hands. Each message now says one thing in one short sentence, so the key words are easy to spot (Nielsen #8 aesthetic and minimalist design; cognitive load).
- 62 messages shortened in English, Urdu and Roman Urdu. Covers: the landing page and How it works, sign-up/sign-in, the machine picker, Home, Help, Account, the camera messages, step feedback and errors, Is this normal?, the manual note and Bubbles.
- Examples:
  - "Use the amount on your detergent bottle, or the table on manual p. 6." becomes "Use the amount on your detergent bottle (manual p. 6)."
  - "The display now shows a number. It is the wash time in minutes…" becomes "The number is the wash time in minutes. It may change with the program. Normal."
- Home no longer shows "What do you want to do?" under the greeting.
- Kept on purpose, only shorter:
  - safety cautions (13.5 kg / the mark is the limit; do not pour onto clothes; do not open a locked lid)
  - "put the phone down" (C16 / RD-16)
  - the camera tips (40 cm, light)
  - the prototype notes (accounts on this device only; Bubbles is not a live AI; sample manual)
  - "Konnect only knows what you tapped"
- Manual page contents are unchanged (reference text).
- The Urdu and Roman Urdu are AI-drafted and need a native check.
- Checked in headless Edge: guest/account test (19 checks) and steps 1–2 in drawing mode pass, with no JavaScript errors; screenshots of Landing, Home and Account. Not checked on a phone.

## 2026-12-04 (D7): Step screens: no step count, smaller titles, shorter instructions

- The top bar no longer shows "Step n of 6"; the stepper (1-6 with Prepare / Set / Start) is the only progress indicator. Screen readers still hear "Step n of 6 · phase" (hidden text).
- Step titles ("Find the detergent tray" etc.) use one smaller size (`--t2`, was `--t1`) on all 6 steps (new class `.steptitle`).
- Instructions under the titles are shortened to one or two short sentences in English, Urdu and Roman Urdu. The facts are unchanged; Step 3 still says to put the phone down (C16 / RD-16). Step 6 no longer repeats "check the detergent is in MAIN WASH" (Step 2 checks it). The Urdu and Roman Urdu are AI-drafted and need a native check.
- Design-rationale note updated.
- Checked in headless Edge (screenshots of steps 1, 3, 6). Not checked on a phone.

## 2026-12-04 (D7): Step screens show the phase once

- The top bar now says only **Step 1 of 6**. The phase (Prepare / Set / Start) appears once, under the step buttons, instead of twice. Screen readers still hear "Step 1 of 6 · Prepare" from the top bar (hidden text). Design-rationale note updated.
- Checked in headless Edge at 390x760 (screenshot of step 1). Not checked on a phone or with a screen reader.

## 2026-12-04 (D7): Help: simpler manual section

- The manual card on Help now shows only the machine name (**Panasonic NA-F135A1**) with **Manual** under it. The two extra page links ("Is this normal?", "Troubleshooting") were removed from Help; they are still in the manual contents.
- Below it, a plain dashed line says **More manuals coming soon** (not a button). New string `moreMan` in EN, UR and Roman Urdu; the Urdu is AI-drafted and needs a native check.
- Checked in headless Edge at 390x760 (screenshot). Not checked on a phone.

## 2026-12-04 (D7): Changes from the HCI and usability evaluation (HCI-001 to HCI-015)

Each change is tagged `[HCI-0xx]` in the code comments. Accounts are kept.

- **HCI-001** On a step, the main button is the step's own confirmation ("I pressed Power", "I've poured it") until it is done, then it becomes Next. A line above the bar says what is missing; pressing Next scrolls to it and highlights it.
- **HCI-002** On steps, Ask (Bubbles) is in the bottom bar (Back · Ask · main button), and the round chat button is hidden. Tab screens have extra bottom space so nothing ends up under the chat button.
- **HCI-003** Before the browser asks for the camera, a card explains why ("Nothing is recorded or sent") with **Turn on camera** and **Show a drawing instead**. If the camera is blocked: Chrome steps plus **Try again**.
- **HCI-004** (interim fix) When a part is marked, the marker is drawn on a still photo ("Photo of your machine", **Retake photo**), so it can't drift. A dark or covered camera picture hides the markers and says "Camera picture is too dark" instead of "Live camera".
- **HCI-005** Step screens use a compact header: Save & exit, "Step n of 6 · phase", and a 🌐 button that opens the language choice. There is no brand row and no language switch at the top.
- **HCI-006 / 007** Order on a step: title, instruction, caution, camera, answers, manual link. **Mark it for me** (was "Mark the spot shown") sits on the picture.
- **HCI-008** (accounts kept) Get started still leads to sign-up. **Try it without an account** is now a full button. A guest who creates an account later (from Account, or the new card on the "Your wash has started" screen) keeps their machine, progress, history and settings. Back from sign-up returns to the guest session.
- **HCI-009** Unsupported machines are shown in a plain "Coming soon" list with no radio buttons. The machine can't be saved without a model. The "Other tasks" card was removed from Home.
- **HCI-010** A 3-way switch whose labels don't fit is shown one option per row.
- **HCI-011** No "Progress saved" toast. The Continue card on Home shows "Saved at …".
- **HCI-012** Roman Urdu tabs are "Ghar / Madad / Mera account", and the badge is "Camera (live)". **Needs a native check.**
- **HCI-013** Not adopted (team decision): Konnect stays a normal web page, not an installable app. Rated cosmetic in the report.
- **HCI-014** The idle-alert setting is now "Buzz and flash if I stop for 1 minute during a wash", with a helper line explaining what happens.
- **HCI-015** Step 5 has the instruction above the boxes as their group label.
- Design-rationale panel updated to match (landing, step screen).
- New strings (EN, UR, Roman Urdu): `accKept`, `doneGuestT`, `doneGuestP` and the HCI strings above. The Urdu and Roman Urdu are AI-drafted and need a native-reader check.
- **Checked in headless Edge (390×760):**
  - Landing button order.
  - Guest → step 3 → Save & exit → Account → Create account keeps the machine and step 3 (also saved in storage).
  - Back from sign-up returns to the guest session.
  - The Done-screen card appears for guests only.
  - The new strings show in all three languages.
  - Drawing mode, steps 1–2: Next explains why and highlights the missing part; the caution comes before the picture.
  - No layout overflow at Extra large.
  - No JavaScript errors.
- **Not checked:** the live camera path (the headless camera stayed on "loading"), the dark-picture and photo marker on a real camera, and a real phone over HTTPS.

## 2026-12-03 (D7): Layout works at every text size (Standard, Large, Extra large)

- Rows with a button (Account: name + **Edit**, My machine + **Change**) now move the button below the text when there isn't room, instead of squeezing the text into a thin column (at Extra large the machine name used to break as "Panas / onic / NA- / F135").
- At Large and Extra large the pictures beside text (task, avatar and machine icons) are smaller, so the words get the room.
- Yes/No answer buttons on a step sit one above the other when side by side would break them into one word per line.
- The header's language switch and the Preferences switches (e.g. Text size: Standard / Large / Extra large) fit on narrow phones; "Roman Urdu" wraps onto two lines if needed.
- Manual contents: a long title such as "Troubleshooting" moves below its page number instead of running off the screen.
- Bubbles chat: the "Prototype…" note now scrolls with the messages, so the conversation gets more room; **Send** drops below the question box when the text is too big for one line. On opening, the chat scrolls only as far as needed to show the whole greeting.
- Step screens: extra space above the Back/Next bar, so the round chat button no longer covers the last answer button when you scroll to the bottom.
- Account: the e-mail address lines up correctly in Urdu (right-to-left).
- Checked in headless Edge: all 13 signed-in screens at 320 px wide (Standard, Large and Extra large in English; Extra large in Urdu and Roman Urdu) have no sideways overflow; screenshots at 390 px. The landing and sign-in pages are not affected because text size is a signed-in preference. Not checked on a phone.

## 2026-12-03 (D7): Idle alert after 1 minute

- The first-wash idle alert now starts after **1 minute** with no tap or key press (was 15 seconds), so it doesn't go off while someone is pouring detergent or loading clothes. It still lasts 5 seconds, repeats after another minute, at most 3 times. Design-rationale note updated.
- Checked in headless Edge (virtual clock): no alert at 59 s, alert with vibration at 61 s.

## 2026-12-03 (D7): Bubbles chat: the type-and-send bar no longer scrolls away

- Fixed: when the conversation got long, the whole chat box scrolled, so the question box and **Send** button moved up with the messages. Now only the messages scroll; the Bubbles header and the type-and-send bar stay fixed. Cause: on a laptop the chat box took its height from the browser window instead of the phone frame. The chat box now fills the phone frame (max 720 px) and cannot scroll itself.
- Also fixed (it was there before this change): on a wide but short window (under 480 px tall, e.g. a phone held sideways) dialogs were sized as if inside the phone frame while the page showed the full-screen app. Dialogs now use the same size rule as the page.
- Checked in headless Edge at 390×760, 1400×900, 1400×700 and 1400×560 after a few questions: the bar's bottom lines up with the chat box's bottom and the messages scroll on their own. Not checked on a phone.

## 2026-12-03 (D7): Camera / drawing switch moved above the picture

- On the first-wash step screens, the **Use camera** button (and **Show a drawing instead** / **Move the marker** when the live camera is on) now sits just **above** the camera picture or drawing, under the manual link, instead of below the step's answers.
- Checked in headless Edge at 390 px: Step 2 in English and Step 1 in Urdu, button is before the picture. Not checked on a phone or with the live camera.

## 2026-12-03 (D7): Idle alert during the first wash

- On the step screens of the first wash, if nobody taps the screen or presses a key for **15 seconds**, a **5-second alert** starts:
  - **vibration** (5 pulses);
  - a **buzzer sound** (5 two-tone beeps, made with Web Audio; no sound file);
  - the **flashlight** turns on, when the live back camera is in use and the browser allows it (mostly Android Chrome);
  - the **screen flashes** slowly between pink and white (1 s fade, under the WCAG 3-flashes-per-second limit; steady pink with reduced motion), with a 🔔 card "Still there? You're on Step n. Tap anywhere to carry on." and a big **I'm here** button.
- Any tap or key stops it at once. A tap on the alert closes it on release, so the same tap can't press a button underneath. Focus returns to the step title. It repeats after another 15 s with no taps, at most 3 times, then waits for the next tap.
- While a step is open the app asks the browser to keep the screen awake (Screen Wake Lock), so the light alert can be seen. A web page can't switch a screen back on once it has gone off.
- It pauses while the manual sheet or the chat is open, and while the app is in the background. **Account → Preferences → "Alert me if I stop tapping during a wash": On | Off** (default On).
- Browser limits: iPhone Safari has no web vibration or flashlight control; there the sound and the flashing screen still work. Sound is unlocked by the user's earlier tap.
- The facilitator panel has an "Idle alert now" button for test sessions; the log records alert shown and answered (step and count only).
- New strings in EN/UR/Roman Urdu (**Urdu and Roman Urdu need a native-reader check**); design-rationale note added for the step screen.
- Checked in headless Edge (virtual clock): no alert at 14 s, alert at 15 s with vibration and sound started, it ends by itself at 20 s, the tap on "I'm here" closes it without passing through, Off setting means no alert, stops after 3 alerts; screenshots in light, dark and Urdu. **Not checked on a real phone**: vibration, the buzzer's loudness, the flashlight and the wake lock all need a test on an Android phone and an iPhone.

## 2026-12-03 (D7): Bubbles button is now a round chat icon; Bubbles says hi

- The "Ask Bubbles" pill is now a **round 60 px button with a chat icon** (white speech bubble with three dots, on indigo with a white ring), same place (bottom right, bottom left in Urdu, above the tab bar or Back/Next bar). Screen readers still hear "Ask Bubbles" (aria-label), and it has a tooltip on desktop.
- **Bubbles says hi every time the chat opens:** after a short "Bubbles is typing…", the first open shows the full greeting (now starting "Hi! 👋"), later opens show "Hi again! 👋 What can I help you with?". The chat scrolls to the top of the greeting so "Hi" is visible. Changing language with the chat open does not add another greeting.
- Landing step 3 now says "Tap the round chat button 💬…" instead of naming the old label. Design-rationale note updated. New strings in EN/UR/Roman Urdu (**Urdu and Roman Urdu need a native-reader check**).
- Trade-off: the button no longer has a visible word on it; the speech-bubble icon is the common chat sign, and the Help tab still has a labelled "Ask Bubbles" row.
- Checked in headless Edge at 390 px: the button on Home in light and dark mode, first open (English, and Urdu in dark mode) and reopen ("Hi again"). No script errors. Not checked on a phone.

## 2026-12-03 (D7): Dark mode; no duplicate language row on Account

- **Account:** the language row in the header is hidden on the Account screen, because Preferences → Language is right there. It still shows on every other screen.
- **Dark mode:** new preference **Screen colour: ☀ Light | ☾ Dark** (Account → Preferences, after Text size). It switches at once and is remembered on this device (`konnect_theme`) and in the user's preferences; on the first visit it follows the phone's own light/dark setting. The header, buttons and brand colours stay; backgrounds go dark navy and text/borders that used dark indigo switch to light lavender. Aimed at 4.5:1 text contrast, not measured with a tool. The camera tags and machine drawings keep their light colours.
- New strings in EN/UR/Roman Urdu (Urdu روشن / گہرا and Roman Roshan / Gehra **need a native-reader check**); design-rationale notes added under Account.
- Checked in headless Edge at 390 px, dark mode: Account (no language row, Screen colour control, machine dropdowns), Account in Urdu, Home, Step 2, the Bubbles chat, Help; light mode unchanged. Fixed two dark-mode problems found that way (stepper current step and the "Go to a step" label were too faint). No script errors. Not checked on a phone, and contrast not measured.

## 2026-12-03 (D7): Change machine with two typable dropdowns

- Account → My machine → **Change** opens a panel in place (instead of going back to the picture cards) with two dropdowns you can **type in or pick from**: **Machine type** (Washing machine, Air fryer, Fridge) and **Model**. Typing filters the list; ▾ shows every option; ↑ ↓ Enter Esc work; a typed name that exactly matches an option is accepted. Built as an ARIA combobox + listbox; results count is announced to screen readers. Search also matches the English and Roman Urdu names, so typing "fridge" finds فریج in Urdu.
- The model list follows the type: Washing machine → Panasonic NA-F135A1, and "Other washing machines (coming soon)" (shown but can't be picked); Air fryer and Fridge → "Models coming soon". No real air fryer or fridge models are listed. [TEAM: add real models if the app should support them.]
- **Save changes** stores the machine and shows "Machine saved."; otherwise it explains what is missing (pick a type / pick a model / air fryers and fridges are coming soon). **Cancel** closes the panel; it also closes when leaving the Account tab. The first-time machine picker (picture cards) is unchanged.
- New strings in EN/UR/Roman Urdu (**Urdu and Roman Urdu need a native-reader check**); design-rationale note added under Account.
- Checked in headless Edge at 390 px: filtering ("fr" → Air fryer, Fridge), arrow + Enter, no-match message, exact typed match, disabled option can't be picked, each Save message, a successful save; Urdu layout with a typed English word. No script errors. Not checked on a phone or with a screen reader.

## 2026-12-03 (D7): "Is this normal?" moved into Bubbles

- Removed the pink **"Is this normal?"** button from the header, and its pop-up. Bubbles now answers those questions: the chat's first tappable questions are "What is the number on the display?", "I heard a click. Is that OK?" and the new "The number is going down", using the same answers as before, each with an "Open manual p. 14" button.
- Help tab: the list of signals is replaced by a large **Ask Bubbles** row ("Is this normal? A click, a number, the time going down…") that opens the chat; the Manual links stay.
- The **Ask Bubbles** button no longer shows on the landing (registration) page. It now appears only after sign-in or guest start.
- Updated wording that pointed to the old button: landing step 3, Help intro, Bubbles' greeting, design-rationale notes (EN/UR/Roman Urdu; **new Urdu and Roman Urdu need a native-reader check**). Removed the unused strings.
- Checked in headless Edge at 390 px: no button on landing, header without the old button, Help tab, an English chat (tapped question) and an Urdu chat (typed Roman Urdu question) opened from Help; no script errors. Not checked on a phone.

## 2026-12-03 (D7): "Bubbles" chat helper

- New **"Ask Bubbles"** button (bubble-face icon + label, bottom right, mirrored to bottom left in Urdu) on every screen except the sign-in, sign-up and edit-profile forms. It sits above the tab bar or the sticky Back/Next bar, and Home/Help/Account get extra bottom space so it never hides the last item.
- Tapping it opens a chat sheet: Bubbles greets the user, offers tappable questions (Help with this step, detergent tray, MAIN WASH or SOFTENER, how much detergent, how much to load, the display number, the lid click, "it won't start"), and accepts typed questions. Answers come with an "Open manual p. X" button; from a step the manual opens as a sheet so the step is kept.
- **Not a live AI.** Answers are fixed and picked by keyword matching (English, Urdu, Roman Urdu) from the app's own wording (step text, "Is this normal?" answers, sample manual). The chat says so at the top and when asked "who are you". A real AI would need a server to hold the API key; it can't go in this static page.
- Privacy: in facilitator mode the log stores only the matched topic, never what the user typed. The conversation is kept only until sign-out or page close.
- New strings in English, Urdu and Roman Urdu; **the Urdu and Roman Urdu are AI-drafted and need a native-reader check.**
- Checked in headless Edge at 390 px: button placement on Home, an English chat (typed question, tapped question, unknown question), an Urdu chat opened from Step 4; keyword matching on 26 sample questions in the three languages (all correct after fixing two). Not checked on a phone or with a screen reader.

## 2026-12-03 (D7): Roman Urdu

- Added **Roman Urdu** (Urdu in English letters, left to right, `lang="ur-Latn"`) as a third language: every app string and the sample manual.
- Language choice in the header: a row under the Konnect name reads "Language" followed by **English | اردو | Roman Urdu**, each in its own script; the current one is filled white and ticked ✓. One tap switches, there is no hidden menu. (A first version used a globe icon with "EN" that opened a dialog; it was replaced because household users may not read a globe icon or "EN" as "language".) Buttons are 44 px tall. In Urdu the row is mirrored. Account → Language has the same three options.
- The chosen language is remembered on this device (`konnect_lang`), also before sign-in. Arrow direction now follows the text direction, not the language.
- **The Roman Urdu is AI-drafted and needs a native-reader check.**
- Checked in headless Edge: page loads in Roman Urdu, the dialog lists the three languages, switching to Urdu turns the page right to left, the sign-up checklist and password error appear in Roman Urdu, no script errors. Not checked on a phone or by eye.

## 2026-12-03 (D7): password rules

- Sign-up password must be 8–32 characters with an uppercase letter, a lowercase letter, a number and a symbol (spaces don't count as a symbol). A checklist under the field ticks each rule as the user types (with "done"/"not yet" for screen readers); the error names only the rules still missing. English and Urdu strings added; **the Urdu is AI-drafted and needs a native-reader check.**
- Sign-in only checks that a password was entered, so accounts made before this rule still work.
- Not browser-tested (no Node or headless browser on this machine).

## 2026-12-03 (D7): rebuilt app shell

- Replaced `konnect-prototype.html` (and `site/index.html`) with the team's D7 build (`B05-D7-Konnect.html`): landing page, sign-up/sign-in and guest mode (accounts kept in `localStorage` on this device only), machine picker, Home with "Continue where you left off" and a step list, bottom tab bar (Home, Help, Account), Account preferences (language, text size, camera or drawing), a 6-button stepper grouped into Prepare / Set / Start, hash routing so browser Back works, a phone frame on desktop, and an in-app sample manual with a page link on every step.
- The D6 behaviours (C01–C17) are kept, but the `[Cxx]` tags were removed from the code comments. HCI notes are now in `[HCI: …]` comments and the facilitator-only "Design rationale" panel.
- The sample manual's page numbers, detergent amounts and error codes (U11, U12) are written for the prototype and are not taken from the real NA-F135A1 manual; the page itself says so. [TEAM: check these against the real manual or remove them.]
- Not yet traced to D5B findings in an iteration log, and not tested on a phone.

## 2026-11-29 (D6): iteration on the D5B findings

Every change is tagged in the code as `[C01]`…`[C16]` and traced in the D6 Part A iteration log.
- C01 (D5B rec. R1, D5-01, D5-28): on the live camera the tap instruction and its button sit **above** the camera view; a "Tap here" label sits on the dashed marker; the keyboard sentence is only in the camera view's accessible name.
- C02 (D5B rec. R2, D5-04): Step 4 marks and names **Power**, Step 6 marks and names **Start**, before asking the user to press them. The drawing has a Start button (stand-in position).
- C03 (D5B rec. R2, D5-05): Step 2 needs "I've poured it" after MAIN WASH before Next unlocks; amount text points to the bottle and manual p. 36 (D5-11).
- C04 (D5B rec. R3, D5-02, D5-07, D5-35, D5-15): no hard-coded "32"; Step 5 re-explains a changed number; Step 6 asks "Did you hear a click from the lid?" with Yes / Not yet and a recovery message; no auto-confirm timer; Done no longer says "everything you did matches".
- C05 (D5B rec. R4, D5-09): Step 3 refers to the maximum mark inside the real drum; question "Is the top of the load below the mark inside the drum?"; "The line shows it for you" removed.
- C06 (D5B rec. R5, D5-03): "Go to a step" list on Home.
- C07 (D5B rec. R5, D5-10): Back/Next keep answers; answers reset only when a task is started again.
- C08 (D5-18): starting a task clears earlier marker positions.
- C09 (D5-36): camera stops on Home and Done.
- C10 (D5-08, D-NEXT): greyed Next shows and announces what is missing on that step.
- C11 (D5-12, D5-23, I-POINT): "Is this normal?" no longer says to point the camera; "Something else" points to the manual's troubleshooting pages; the "32" item became "The display shows a number".
- C12 (D5-06, D5-38): camera-blocked box shown once, then a one-line note; it has its own id.
- C13 (D5-13): facilitator panel hidden unless `?facilitator=1`.
- C14 (I-RINGWORD, D5-16): "ring" replaced by "marker"/"mark" in all user text (English and Urdu).
- C15 (D5-37, D5A Lighthouse scan): language button has no aria-label (name = visible text); meta description and inline favicon added.
- C16 (D5-32, D-HANDS / D5-21): one "Show a drawing instead" on the not-recognised error; Steps 2 and 3 say to put the phone down.
- C17 (impact analysis RD-03, privacy): the event log is written only in facilitator mode (`?facilitator=1`); an ordinary visit stores nothing in the browser.
- New Urdu strings are AI-drafted and not checked by a native reader.
- Tested by Claude in the desktop browser pane at 375 × 812 in drawing mode and with a simulated camera stream (the pane blocks real cameras). **Not tested on a real phone or with users.**

## 2026-11-04 (session 3): Part A items, wireframe update, two build fixes

- Added the `part-a/` folder: README index, information architecture (card sort), wireframes write-up, accessibility audit (AI pre-check only; manual K and S logs left blank), critique record (AI reviewer, rounds 1 and 2), AI-use note, reflection (blank for the team).
- Wireframes: added row 3 to the draw.io file (P1 Placing, P2 Checking, P3 Found for tap-to-place) and exported `part-a/wireframes.svg` (simplified rendering; the .drawio is the master).
- Build fix: on the live camera the success text said "Found the …", which overclaimed because recognition is simulated. It now says "Ring placed on the …. Check it matches what you see." (English and AI-drafted Urdu).
- Build fix: `scroll-padding-bottom` so the sticky Back/Next bar does not cover a focused control.
- Updated `CONTEXT.md` (repo layout, Part A pointers, open work) and `README.md`.
- Not tested: manual keyboard/screen-reader walkthroughs, live camera on a phone, Urdu layout.

## 2026-11-04 (session 2b): new palette and UI restyle

**Why:** the team supplied a 4-colour palette and an inspiration screenshot (not to be copied 1:1).

- New palette: pink `#F9B1B6`, mauve `#AD7099`, violet `#8A6499`, indigo `#3F3D8A` (sampled by eye from the swatch image; confirm exact hex values if the team has them). Indigo is brand/buttons/headings; pink is accent surfaces; **mauve is decorative only** (white on mauve is 3.8:1). Success green, error red and caution amber are kept separate so state is never confused with decoration.
- Indigo hero header with a 4-band palette stripe; white sheet with rounded top; "Is this normal?" is a pink pill (dark indigo text, about 5.3:1).
- Pill buttons with a raised shadow (signifier of pressable); radius 16 px cards; bottom action bar (Back / Next) now sticky so it is always visible.
- Step header is a pink card with a circular progress ring (n/6) replacing the segmented bar. The ring is decorative (`aria-hidden`); the "Step n of 6" text remains.
- Home: icon card plus task button with a chevron (flips in RTL); the disabled task is visibly muted.
- Done screen: large green check (decorative).
- Dialog: pink top edge and tinted empty state. Info status boxes use pink-soft with an indigo icon.
- Focus ring is indigo on light surfaces and white on the indigo header.
- Behaviour, text, focus management and ARIA are unchanged. **Contrast of the new pairs has been checked by calculation only; re-run the manual accessibility checks.**
- Not yet checked: Urdu/RTL layout with the new styles, live camera on a phone.

## 2026-11-04 (session 2): tap-to-place on the live camera

**Why:** the old overlay used fixed screen positions. On a real machine the rings would not line up with the real tray or panel.

- Added **tap-to-place**: on the live camera the user taps the real part once; the ring moves there. Everything else in that step group (MAIN WASH / SOFTENER compartments, "Full to here" line, tags) moves with it.
  - Anchor groups: tray (steps 1 and 2), drum (3), display (4), control panel (5).
  - Step 2 reuses the tray placement from step 1. Going back to a placed step keeps its ring.
  - Offsets are clamped so the ring stays inside the view.
  - Step 6 on the live camera shows only the "Click = lid locked. Normal." tag (no ring).
- **Keyboard and non-pointer access for placing:** the camera view is focusable. Arrow keys move the ring, Enter places it. A "Place ring at the marked spot" button does the same.
- Added a **"Move ring"** button once a part is found (live camera, steps 1 to 5).
- Added a new recognition state, **checking** ("Checking the …", loading style), using the mock recognition service (700 ms).
- Drawing mode is unchanged: fixed positions and the 2 s auto-recognise.
- Added a **mock backend in the page**:
  - `mockRecognise()` returns a simulated result.
  - `log()` stores events in `localStorage` (`konnect_log`, last 300).
  - Facilitator panel: **Make next check fail** (triggers error a, part not recognised) and **Download session log**.
- Facilitator buttons raised from 40 px to 44 px (fixes deferred accessibility item D3).
- Added four new strings in English and Urdu: `place`, `placeHere`, `checking`, `moveRing`. **The Urdu is AI-drafted and needs a native-reader check.**
- Created `site/index.html` (copy for GitHub Pages) and this documentation.

**Tested** (headless-style, in a desktop browser with a fake camera stream): placing by tap and by keyboard; forced "not recognised" error and recovery; softener error keeps Next disabled; overfill error and "Check again"; no JavaScript errors up to step 4.
**Not tested:** steps 5 and 6 on the live camera, Urdu mode with placement, a real phone over HTTPS.

## 2026-11-04 (session 1): initial D4 build

- Built the single-file web app: Home, 6 steps, Done, "Is this normal?" dialog, English/Urdu with RTL.
- Built the three error paths: (a) part not recognised, (b) load above the line, (c) detergent in SOFTENER; plus a camera-blocked path with a drawing fallback.
- Built the design system (palette tokens, 3-level type scale, 4/8/16/24/32 spacing, components, 8 states).
- Wizard-of-Oz facilitator panel with auto-recognise after 2 s.
- Produced the card sort (24 cards, 5 AI-simulated participants, 93% closed-check agreement), the draw.io wireframes, and the Word report.
- Automated accessibility pre-check (AI-run, not the manual walkthrough): fixed drawing symbols being read aloud, bare "⚠" announcement, and duplicated overlay controls.

## Earlier project stages (not in this repo)

D0 assumption, D1A research plan, D1B fieldwork (5 sessions), D2 synthesis, D3 concept selection (M4-E Camera overlay). Summary in [CONTEXT.md](CONTEXT.md).
