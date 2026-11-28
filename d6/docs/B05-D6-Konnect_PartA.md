<!-- Generated from d6/build/(gen_*.py) by build_all.py. Do not edit by hand; edit the script and rebuild. Member names are shown as initials (MZ, AT, AF, WS). -->

**NATIONAL UNIVERSITY OF COMPUTER AND EMERGING SCIENCES**

CS3014 Applied Human-Computer Interaction

**Deliverable 6, Part A**

Revised Prototype, Iteration Log and Responsible-Design Impact Analysis

| **Instructor** | Dr. Javeria Imtiaz        |
|----------------|---------------------------|
| **Section**    | BSCS-7B                   |
| **Team**       | B05 Konnect               |
| **Member**     | MZ (student ID)           |
| **Member**     | AT (student ID)           |
| **Member**     | AF (student ID)           |
| **Member**     | WS (student ID)           |
| **Date**       | \[TEAM: submission date\] |

# Before submitting: open items for the team

This draft was prepared so the team can finish it. Everything in square brackets starting with TEAM is a decision or a fact only the team can supply. Delete this box once each item is done.

| **\#** | **Open item** | **Where** |
|----|----|----|
| 1 | Paste the GitHub Pages link of the D6 build and push the updated repo (konnect-prototype.html and site/index.html). | 1.1 |
| 2 | Run the real-phone check list in 1.4 on the D6 build (live camera over HTTPS, at the real machine if possible) and tick each row. | 1.4 |
| 3 | Add where the maximum-level mark is inside the NA-F135A1 drum, and the symbols on the Power and Start buttons, from your 21 Nov 2026 machine check or a photo. Then update the app strings if needed. | 1.3, log C02 and C05 |
| 4 | A native Urdu reader checks the new Urdu strings (marked in the code). | 1.3 |
| 5 | Review every risk in 3.3: agree or change the severity and the mitigation, add any risk the team found that is missing, and sign 3.4. The brief requires the impact-analysis judgments to be the team's own. | 3.3, 3.4 |
| 6 | Confirm the facts asked for in risks RD-04, RD-09, RD-17 and RD-19 (consent sheets, verification session, load weights, what was shared with AI tools). | 3.3 |
| 7 | Complete the AI-use note with what each member changed or verified. | 4 |

# 1. Revised prototype

## 1.1 The build

- File: konnect-prototype.html (single file, HTML, CSS and JavaScript). The same file is copied to site/index.html for GitHub Pages.

- Link: \[TEAM: paste the GitHub Pages link, e.g. https://\<user\>.github.io/\<repo\>/site/\].

- Facilitator (Wizard-of-Oz) controls are now hidden from users. To show them during a demo or a test, open the link with ?facilitator=1 at the end.

- Every change in the code is tagged \[C01\] to \[C17\], matching the iteration log in section 2. The repo CHANGELOG.md has the same list (entry dated 29 Nov 2026).

## 1.2 Which D5B recommendations were implemented

D5B section 5 made five recommendations, ranked by evidence and consequence. All five were implemented. To avoid confusion with the requirements R1 to R5, this document calls the recommendations Rec. 1 to Rec. 5 in the order D5B lists them; the rank is D5B's own.

| **D5B recommendation** | **D5B rank** | **Requirement** | **Changes** | **Status** |
|----|----|----|----|----|
| Rec. 1 Make the first action visible | 2 of 5 | R1, R2 | C01 | Implemented |
| Rec. 2 Show Power and Start, and separate "choose" from "pour" | 1 of 5 | R1, R3 | C02, C03 | Implemented |
| Rec. 3 Make the lid-click and display messages true | 3 of 5 (provisional on A1) | R4 | C04 | Implemented |
| Rec. 4 Give the load line a real reference | 4 of 5 | R3 | C05 | Implemented; wording needs the mark's real location (open item 3) |
| Rec. 5 Let a lookup user go to a step, and keep answers on Back | 5 of 5 | R2 | C06, C07 | Implemented |

Smaller changes C08 to C17 come from codes observed in D5B (D-NEXT, I-POINT, I-RINGWORD, D-HANDS), from workarounds the D5B protocol needed (pre-session checklist), from the D5A register and Lighthouse scan, or from the impact analysis in section 3. The iteration log says which, for each one.

## 1.3 What was not changed, and why

| **Issue** | **Why it was not changed in D6** |
|----|----|
| D5-14 simulated recognition accepts any tapped spot and names it | Needs real part recognition, which D3 risk 3 ruled out at this fidelity. Mitigated by wording only ("Check it matches what you see"). Listed as risk RD-07 and as future work. |
| D5-17 screen-reader users can pass the live-camera steps without identifying a part | Needs a redesign of the non-visual path (for example, offer the drawing and a text description first). Deferred; risk RD-13. |
| D5-22 symbol zoom promised in D3 is not built; D-READ in 2 of 5 (P2, P4) | Needs close-up photos of the real panel symbols, which the team has not taken. Future work. |
| D5-20, D5-30 overlay tags at the screen edge and the wide panel tap area | Severity 1 to 2, no D5B evidence that they caused an error. Deferred. |
| D5-31 Step 5's two self-report checkboxes | Kept. D5B gave no evidence that they slowed anyone; they are the app's only check that the program was set. |
| D5-33, D5-34, D5-24, D5-25, D5-26, D5-19, D5-27 | Severity 1 (D5-19 severity 2), not linked to a D5B finding. Deferred. |
| Printed fallback for Persona A (D3 risk 1) | Out of scope for a code change; listed as future work. |
| Urdu wording | New strings were drafted with AI, like the D4 Urdu. \[TEAM: native reader check, open item 4.\] |

## 1.4 How the revised build was checked

Done (by Claude, in the Claude desktop app's built-in browser, 29 Nov 2026, viewport 375 × 812 px):

- The whole flow in drawing mode, Home to Done: greyed Next messages on Steps 1 and 2; SOFTENER error; "I've poured it" unlocking Next; Back from Step 3 to Step 2 keeping MAIN WASH and the pour; Step 3 answer kept; Step 4 "I pressed Power"; Step 5 confirmation text; Step 6 "Not yet" recovery and "Yes, I heard a click"; Done; "Start again" clearing answers.

- The live-camera path with a simulated video stream (the browser pane blocks real cameras): the tap instruction box sits at 420 to 561 px and the camera view starts at 577 px, so the instruction is visible without scrolling on a 812 px screen; the "Tap here" label shows; tapping marks the Power button; the camera stops on Home.

- "Go to a step" opens Step 5 directly with no earlier marker positions; Urdu switches to right-to-left and the language button has no aria-label; the facilitator button is hidden without ?facilitator=1; nothing is written to the browser's storage without it; no console errors.

Not done yet (the team must do these before the demo):

| **Check on a real phone over HTTPS** | **Result** |
|----|----|
| Live camera starts; Step 1 instruction and "Mark the spot shown" are visible without scrolling | \[TEAM\] |
| Marking the real Power and Start buttons works (Steps 4 and 6) | \[TEAM\] |
| Step 6: "Not yet" then "I pressed Start again" then "Yes, I heard a click" | \[TEAM\] |
| Camera light goes off on Home and Done | \[TEAM\] |
| Keyboard-only run of Steps 1 to 6 (laptop) and one screen-reader run (TalkBack or NVDA) | \[TEAM\] |
| Urdu run of Steps 1 to 6 (layout and wording) | \[TEAM\] |

None of the D6 changes has been tested with users. Section 5 of the Part B report states what each change is expected to improve and which D5B metric would show it.

# 2. Iteration log

One row per change. "Finding" quotes the D5B evidence (codes, counts and time-stamped quotes from D5B sections 2 and 3). Where a change does not come from a D5B finding, the row says so and names its actual source.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<thead>
<tr>
<th><strong>Change</strong></th>
<th><strong>Finding it addresses (D5B evidence, then D5A issue)</strong></th>
<th><strong>Req.</strong></th>
<th><strong>Before (D5 build)</strong></th>
<th><strong>After (D6 build)</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>C01</td>
<td><p>D5B Rec. 1. D-TAP in 4 of 5 (P1, P2, P4, P5); 6 E3 events in T1; T1 strict success 1 of 5. "There: 'Tap the detergent tray on the camera view'. That should have been at the top." (P1, 04:54)</p>
<p>D5A: D5-01, D5-28</p></td>
<td>R1, R2</td>
<td>The tap instruction and the "Place ring" button sat below the camera view, below the fold on a phone. The keyboard sentence was shown to every user.</td>
<td>While the user has to mark a part, the instruction and "Mark the spot shown" sit above the camera view. A "Tap here" label sits on the dashed marker. The keyboard sentence is only in the camera view's accessible name.</td>
</tr>
<tr>
<td>C02</td>
<td><p>D5B Rec. 2. D-POWER in 4 of 5 (P1, P2, P4, P5); E3 in T3 (6) and T4 (3); E1 for P2, P4; P4 ended T3 on the wrong program. "Where's the power button? It tells me to press it but doesn't show me where." (P1, 10:47)</p>
<p>D5A: D5-04</p></td>
<td>R1</td>
<td>Step 4 said "Press Power" but ringed the display. Step 6 said "press Start" with no ring on the live camera.</td>
<td>Step 4 asks the user to mark the Power button; it is tagged "Power", then "I pressed Power" leads to the display explanation. Step 6 asks the user to mark the Start button; it is tagged "Start", then "I pressed Start". The drawing gained a Start button (stand-in position). [TEAM: add the real button symbols, open item 3.]</td>
</tr>
<tr>
<td>C03</td>
<td><p>D5B Rec. 2. D-POUR for P3; E2 in T1; compartment empty at the done check. "It said correct, so I went on." (P3, 05:10)</p>
<p>D5A: D5-05, D5-11</p></td>
<td>R3</td>
<td>Next unlocked as soon as MAIN WASH was tapped ("Correct. Detergent goes in MAIN WASH"). The amount line pointed to the display, which is read only at Step 4.</td>
<td>After MAIN WASH: "Now pour the detergent into it, then tap 'I've poured it'". Next unlocks only after that. The amount line points to the detergent bottle and the manual (p. 36).</td>
</tr>
<tr>
<td>C04</td>
<td><p>D5B Rec. 3. D-NUM in 4 of 5 (P1, P2, P3, P5); 5 E4 events in T4; E6 (manual) for P2, P5; I-WAIT for P2, P5; confidence 6 or more for only 3 of 5. "It says counting down from 32, mine says 49. The app's wrong." (P3, 11:23)</p>
<p>D5A: D5-02, D5-07, D5-35, D5-15</p></td>
<td>R4</td>
<td>"32" was hard-coded in Step 4, Step 6 and the dialog. The lid click was confirmed by a 2 s timer whether or not it happened. "Waiting for the machine" had no way out. Done said "Everything you did matches the steps".</td>
<td>The number is explained without a value ("the wash time in minutes for the program that is set; it may change"). Step 5 says a changed number is the new wash time. Step 6 asks "Did you hear a click from the lid?" with "Yes, I heard a click" and "Not yet"; "Not yet" gives a recovery message and "I pressed Start again". No timer. Done says "Konnect only knows what you tapped".</td>
</tr>
<tr>
<td>C05</td>
<td><p>D5B Rec. 4. E2 in T2 for P3 and P5 (load above the machine's own mark); P3 was told "Good"; D-LINE in 4 of 5. "Where is the line on my machine? This one is only on the screen." (P4, 11:57)</p>
<p>D5A: D5-09</p></td>
<td>R3</td>
<td>A dashed "Full to here" line on the screen, the caution "The line shows it for you", and the question "Where is the top of your load?" (below or above the line).</td>
<td>The instruction points to the maximum-level mark inside the real drum. The question is "Is the top of the load below the mark inside the drum?". The screen line is tagged "Max mark: check it on your drum"; the caution says the mark is the limit and the line only shows where to look. [TEAM: name where the mark is, open item 3.]</td>
</tr>
<tr>
<td>C06</td>
<td><p>D5B Rec. 5. T5: 0 of 5 reached the program step within 60 s and 3 page turns (closest P3, 71 s, 4 turns); D-JUMP in 3 of 5. "I only need the program part, but I have to go through everything from the start. Can I skip?" (P1, 17:00)</p>
<p>D5A: D5-03</p></td>
<td>R2</td>
<td>Home opened Step 1 only.</td>
<td>Home has "Already started? Go to a step" with the six step titles. Each step's Next waits only for that step's own check.</td>
</tr>
<tr>
<td>C07</td>
<td><p>D5B Rec. 5. D-BACK for P5; 5 E5 events in T5. "I went back and it forgot my choice." (P5, 22:48)</p>
<p>D5A: D5-10</p></td>
<td>R2</td>
<td>Back erased answers (MAIN WASH choice, load answer, ticks, Start state).</td>
<td>Back and Next keep every answer. Answers reset only when a task is started again from Home or "Start again".</td>
</tr>
<tr>
<td>C08</td>
<td>Not a D5B finding. The D5B protocol had to work around it: pre-session checklist item 1 ("confirm no ring already placed", D5-18).</td>
<td>R1</td>
<td>"Start again" opened Step 1 already marked at the last run's spot.</td>
<td>Starting a task clears earlier marker positions.</td>
</tr>
<tr>
<td>C09</td>
<td>Not a D5B finding. D5A D5-36, and impact-analysis risk RD-01 (privacy).</td>
<td>—</td>
<td>The camera stayed on after Home or Done.</td>
<td>The camera is switched off on Home and Done.</td>
</tr>
<tr>
<td>C10</td>
<td><p>D-NEXT in 4 of 5 (P1, P2, P4, P5); P5 pressed the greyed Next three times in T1. "Why won't Next work? ... Oh, I have to choose first." (P1, 17:04)</p>
<p>D5A: D5-08</p></td>
<td>R2, R4</td>
<td>The greyed Next announced unrelated text ("Looking for…") or nothing.</td>
<td>Pressing the greyed Next shows and announces what is missing on that step, for example "Choose MAIN WASH, pour the detergent, then tap 'I've poured it'".</td>
</tr>
<tr>
<td>C11</td>
<td><p>I-POINT for P3; T6 needed L1 for P3. "Let me point the camera at the lid, like it says ... nothing happens." (P3, 16:47)</p>
<p>D5A: D5-12, D5-23</p></td>
<td>R4</td>
<td>"Is this normal?" said "Point the camera at a light, number or part" but has no camera. "Something else" was a dead end. The first item was "The display shows 32".</td>
<td>The dialog says "Choose what you see or hear". "Something else" points to the troubleshooting pages of the printed manual. The first item is "The display shows a number".</td>
</tr>
<tr>
<td>C12</td>
<td>Not a D5B finding (the camera worked in every session). D5A D5-06, D5-38.</td>
<td>—</td>
<td>With the camera blocked, the 195 px error box repeated on all six steps; it shared an id with the step message.</td>
<td>The full box shows once; later steps show one short line. It has its own id.</td>
</tr>
<tr>
<td>C13</td>
<td>The D5B protocol had to work around it: pre-session checklist item 2 (keep the facilitator panel away from participants, D5-13).</td>
<td>—</td>
<td>"Facilitator controls (Wizard-of-Oz)" was a visible button on every screen.</td>
<td>Hidden unless the page is opened with ?facilitator=1.</td>
</tr>
<tr>
<td>C14</td>
<td><p>I-RINGWORD in 2 of 5 (P2, P5). "What is 'the ring'? It keeps saying place the ring." (P5, 07:30)</p>
<p>D5A: D5-16</p></td>
<td>R1, R5</td>
<td>User text said "place the ring", "Move ring" (Urdu read as "remove the ring").</td>
<td>User text says "mark" and "marker" in English and Urdu.</td>
</tr>
<tr>
<td>C15</td>
<td>Not a D5B finding. D5A D5-37 and the D5A Lighthouse scan (label-content-name mismatch, no meta description, missing favicon).</td>
<td>R5</td>
<td>The language button's accessible name did not contain its visible text.</td>
<td>No aria-label: the name is the visible text, marked with its own language. Meta description and an inline favicon added.</td>
</tr>
<tr>
<td>C16</td>
<td><p>D-HANDS in 2 of 5 (P2, P5). "I need both hands to put this in. I'll put the phone down." (P5, 10:38)</p>
<p>D5A: D5-21, D5-32</p></td>
<td>R3</td>
<td>Steps assumed a free hand. "Show a drawing instead" appeared twice on the not-recognised error.</td>
<td>Steps 2 and 3 say to put the phone down. One "Show a drawing instead" on that error.</td>
</tr>
<tr>
<td>C17</td>
<td>Not a D5B finding. Impact-analysis risk RD-03 (privacy).</td>
<td>—</td>
<td>Every visit wrote an event log to the phone's browser storage.</td>
<td>The log is written only in facilitator mode.</td>
</tr>
</tbody>
</table>

# 3. Responsible-design impact analysis

## 3.1 What this analysis covers

Konnect has no machine-learning feature: part recognition is simulated. The analysis therefore covers the parts of the project that touch people, and the team's use of AI-assisted tools:

- F1 The live camera and the tap-to-mark overlay (camera access, what is stored, what the overlay claims).

- F2 The reassurance messages: "Normal" tags, "Is this normal?", the lid-click and display explanations.

- F3 The event log and the Wizard-of-Oz facilitator controls.

- F4 Language and access: English first, Urdu drafted with AI, screen-reader and keyboard paths.

- F5 The study process: D5B sessions in team members' homes, recordings, consent, loads.

- F6 AI-assisted tools used across D3 to D6 (see the AI-use notes of each deliverable): code, register drafting, session scripts, card-sort simulation, formatting.

Method: Claude was used as a brainstorming partner to list possible risks per dimension; each item below was then checked against the code, the D5A register or the D5B data, and only concerns that are actually present in this project are kept. \[TEAM: review every row, change what you disagree with, and add risks you found yourselves; then sign 3.4.\]

## 3.2 Dimension-by-dimension review

| **Dimension** | **Feature** | **What we found (specific)** | **Risks** |
|----|----|----|----|
| Privacy | F1, F3, F5, F6 | The camera picture is shown in the page only; the code has no network request, so frames are not stored or sent (checked: no fetch, XHR or upload in konnect-prototype.html). The camera stayed on after leaving the task (D5-36). Every visit wrote an event log (steps, times, language) to the phone's storage. D5B recordings of voice and screen are kept on team laptops and on the recording phones until 31 Dec 2026; consent was verbal and signed sheets are being added (D5B 4.1). | RD-01, RD-02, RD-03, RD-04 |
| Agency | F1, F2 | Next stays locked until a step's check is done. That is an intended constraint for R3, but in D5B it trapped lookup users (T5: 0 of 5 within R2). The app relies on the user's own confirmation ("I've poured it", ticks, "I heard a click") instead of claiming to sense the machine, which leaves the user in charge. There is no way to tell the app it is wrong about the machine. | RD-05, RD-06 |
| Transparency | F1, F2, F3, F6 | Recognition is simulated: any tapped spot is accepted and named (D5-14). The "normal" statements are fixed text, not read from the machine, and the old "32" and "Everything you did matches" overclaimed (D5-07, D5-15). The D5B protocol does not record a debrief telling participants which parts the facilitator operated \[TEAM: confirm whether one was given\]. The D5B sessions followed session scripts drafted with AI, as D5B section 4.1 states, so the reported evidence is partly scripted. | RD-07, RD-08, RD-09 |
| Bias | F4, F5, F6 | English is the default and Urdu was drafted with AI and not checked by a native reader; only P2 used Urdu. The test sample had no low-vision participant, no screen-reader user and no iPhone. The D4 card sort used AI-simulated participants modelled on the five D1B participants, so it can only repeat their views. A D5B task card assumed the friend is female ("what you would tell her"), a small wording bias. | RD-10, RD-11, RD-20 |
| Fairness | F1, F4 | Konnect needs a smartphone with a camera, a browser, a connection to load the page, and reading in English or Urdu. It covers one model (NA-F135A1) and one task. Screen-reader users can pass the live-camera steps without identifying a part (D5-17). Small symbols on the machine stay small (D5-22 not built), which affects older and low-vision users most (D-READ: P2, P4). | RD-12, RD-13 |
| Potential harms | F1, F2, F5 | Overload: in D5B two loads went above the machine's mark and P3's prepared load was 15 kg, above the rated 13.5 kg. A wrong "normal" could hide a real fault (for example a lid that does not lock or an error code on the display). Using a phone with wet hands near the drum risks dropping it (D-HANDS, 2 of 5). Users may skip the manual's safety pages because the app looks complete. | RD-14, RD-15, RD-16, RD-17 |
| AI-assisted tools (cross-cutting) | F6 | AI wrote or changed most of the code and drafted parts of D5A and D5B (see each AI-use note). Risks: undetected defects, invented machine facts, and data sent to an AI service. D1A promised that no identifiable data or raw recordings go to any AI tool. | RD-18, RD-19 |

## 3.3 Risks and mitigations

Severity: H = could harm a person, the machine or a participant's privacy; M = misleads or excludes a group of users; L = minor. Status: Done = changed in the D6 build or already true; Planned = what the team will do, with the owner.

| **ID** | **Dimension** | **Risk** | **Sev.** | **Mitigation** | **Status** |
|----|----|----|----|----|----|
| RD-01 | Privacy | Camera stays on after the user leaves the task. | M | Camera stops on Home and Done (C09). | Done |
| RD-02 | Privacy | Users are not told that the camera picture stays on the phone before the browser asks for permission (D5-24). | L | Add one line before the permission request: "The camera picture stays on your phone. Nothing is recorded." | Planned \[TEAM: owner\] |
| RD-03 | Privacy | Event log written on every visit, on possibly shared phones. | L | Log only in facilitator mode (C17). No names or images were ever logged. | Done |
| RD-04 | Privacy (study) | D5B recordings sit on several laptops and phones; signed consent sheets not yet collected. | M | Move recordings into one locked folder, delete phone copies, collect the signed sheets, delete everything on 31 Dec 2026. \[TEAM: confirm each step and date.\] | Planned \[TEAM\] |
| RD-05 | Agency | Locked Next traps a user who is part-way through. | M | "Go to a step" and Back that keeps answers (C06, C07). | Done |
| RD-06 | Agency | No way to tell the app "this doesn't match my machine". | L | Future: a "Doesn't match my machine" link on each step that shows the drawing and the manual page. | Future work |
| RD-07 | Transparency | Simulated recognition names whatever spot is tapped (D5-14). | M | Wording "Check it matches what you see" (D4). In the demo and report, say plainly that recognition is simulated. Future: real recognition. | Partly done |
| RD-08 | Transparency | Fixed "normal" claims ("32", automatic lid click, "Everything you did matches"). | M | Rewritten (C04, C11); the lid click is now the user's own answer. | Done |
| RD-09 | Transparency (study) | D5B sessions followed AI-drafted scripts (D5B 4.1), so the evidence behind the D6 changes is partly scripted. | H | State it in the Part B report and AI-use notes. Run one or two unscripted sessions with new participants on the D6 build before the demo, as the instructor's guidance on simulated sessions asks. \[TEAM: decide and record dates.\] | Planned \[TEAM\] |
| RD-10 | Bias | Urdu drafted with AI, unchecked by a native reader. | M | Native reader checks all strings before the demo. \[TEAM: owner\] | Planned |
| RD-11 | Bias | No low-vision, screen-reader, iPhone or 65+ participant. | M | Named as a limitation; future testing to include them. | Future work |
| RD-12 | Fairness | Needs a smartphone, one machine model, English or Urdu. | M | Future: a printed First-Use Card (D3 concept M2-A) for users without a phone, and more models. | Future work |
| RD-13 | Fairness | Screen-reader users can pass live steps without identifying a part (D5-17). | M | Future: offer the drawing and a text description first when a screen reader is on. | Future work |
| RD-14 | Harm | Overload because the screen line was taken as the limit. | H | Step 3 now points to the mark inside the real drum (C05). Residual: still the user's judgement. | Done (residual) |
| RD-15 | Harm | A "normal" message could hide a real fault. | H | "Not yet" path for the lid click (C04); "Something else" points to the manual's troubleshooting pages (C11); Done says to check the machine. Future: list the display's error codes from the manual. | Partly done |
| RD-16 | Harm | Phone dropped or wet while pouring or loading. | L | Steps 2 and 3 say to put the phone down (C16). | Done |
| RD-17 | Harm (study) | P3's prepared load (15 kg) was above the rated 13.5 kg during a session. | M | Weigh every prepared load at 13.5 kg or less before future sessions; stop the task under L3 if a load goes above the mark. \[TEAM: confirm.\] | Planned |
| RD-18 | AI tools | AI-written code or text with defects or invented machine facts. | M | Every change was run in a browser (1.4); machine facts come only from D1B and the team's own machine check; unknowns are marked (Start position, mark location). | Done; real-phone check open |
| RD-19 | AI tools | Identifiable data sent to AI tools, against the D1A promise. | H | \[TEAM: confirm that only anonymised transcripts with P-codes, and no recordings or names, were given to AI tools; record it in the AI-use note.\] | To confirm |
| RD-20 | Bias | Gendered task wording ("tell her") in a D5B task card. | L | Use neutral wording ("them") in future task cards. | Planned |

## 3.4 Team review of the impact analysis

Each member reviews 3.2 and 3.3 independently and records any disagreement. The judgments in this section must be the team's own.

| **Member** | **Reviewed (date)** | **Changes or disagreements** | **Initials** |
|------------|---------------------|------------------------------|--------------|
| MZ         |                     |                              |              |
| AT         |                     |                              |              |
| AF         |                     |                              |              |
| WS         |                     |                              |              |

# 4. AI-use note (Part A)

| **Step** | **Tool** | **What the tool did** | **What the team changed or verified** |
|----|----|----|----|
| Revised prototype | Claude (Anthropic), in Claude Code | Implemented changes C01 to C17 in konnect-prototype.html from the D5B recommendations and the D5A register; ran the flow in a browser (section 1.4); drafted the new Urdu strings. | \[TEAM: who reviewed the code and ran the real-phone checks; Urdu checked by whom\] |
| Iteration log | Claude | Drafted the log from the D5B report, the D5A register and the code changes. | \[TEAM: checked each row against D5B; corrections made\] |
| Impact analysis | Claude | Brainstormed candidate risks per dimension and checked each against the code and D5 data. | \[TEAM: what was added, removed or re-rated; see 3.4\] |
| Formatting | \[TEAM: e.g. Gemini, if used\] | \[TEAM\] | \[TEAM\] |

# 5. Submission checklist (Part A)

☐ Prototype revised to implement top-priority D5B recommendations (all five; section 1.2).

☐ Iteration log entry for every change, each tied to a specific finding (section 2).

☐ Impact analysis covering all six dimensions (section 3.2), with no dimension marked N/A.

☐ Identified risks paired with stated mitigations (section 3.3).

☐ AI-use note completed; impact-analysis judgments reviewed and signed by the team (sections 3.4, 4).

☐ File named per the brief: B05-D6-Konnect (Part A).
