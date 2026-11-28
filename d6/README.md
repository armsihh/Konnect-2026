# D6 context: read this first

This folder holds the team's work on **D6: Iterate and Deliver** (CS3014 Applied HCI, 2 % of the grade). It is written for teammates and for any AI assistant (for example Claude) asked to "continue work on D6". Read this file, then [WHATS_LEFT.md](WHATS_LEFT.md), then the root [CONTEXT.md](../CONTEXT.md) for the app and design system.

## Rules (carry these over from the root CONTEXT.md)

- **Do not invent** fieldwork, test results, participant quotes, machine facts (button symbols, where the drum's maximum mark is, display numbers, error codes) or dates. If a fact is missing, leave a `[TEAM: …]` marker and ask.
- **Do not claim** anything is user-tested, accessible or recognised automatically unless a person did it. Part recognition is simulated (Wizard-of-Oz).
- **No names or student IDs in git.** Members are written as initials: **MZ, AT, AF, WS**. Real names live only in `d6/build/members.local.json` (git-ignored); ask a teammate for it if you need to build the Word files with names.
- **Keep IDs stable:** changes C01–C17, risks RD-01–RD-20, requirements R1–R5, D5A issues D5-01…D5-38, D5B codes (D-TAP, D-POWER…).
- Every app change: tag it in the code (`[C18]`, …), add it to [CHANGELOG.md](../CHANGELOG.md) and to the Part A iteration log, and copy `konnect-prototype.html` to `site/index.html`.
- Keep the limitation that the D5B sessions followed AI-drafted session scripts (D5B section 4.1). The D6 changes rest on that evidence; the report must say so.
- Git: teammates commit and push themselves. An assistant should only stage files and suggest a commit message.

## What D6 asks for (brief, summarised)

| Part | Deliverable | Graded on |
|---|---|---|
| A | Revised prototype implementing the top D5B recommendations; iteration log (each change → the D5B finding it addresses → what changed); responsible-design impact analysis (privacy, agency, transparency, bias, fairness, harms; risks with mitigations); AI-use note | Every change traceable to a D5B finding; a genuinely reviewed impact analysis |
| B | Final prototype (demo-ready, backup video); final report in six sections (problem and evidence D0–D1; synthesis and requirements D2; concept and rationale D3–D4; evaluation D5A–D5B; iteration and responsible design; limitations and future work); live demo; **individual** reflection and viva; AI-use note | A coherent evidence-to-decision story, honest limitations, genuine individual reflection |

File naming in the brief: `TeamNo-D6-TeamName.ext`, so **`B05-D6-Konnect.pdf` / `.mp4`** (check whether part suffixes are allowed).
AI is "encouraged" for every component, but each reflection must be the member's own and is defended in an individual viva. Impact-analysis judgments must be the team's own.

## The project in one paragraph

Konnect is a phone-camera guide for setting up and starting the first wash on one machine, the **Panasonic NA-F135A1** top-load washer (13.5 kg). D1B field sessions showed people cannot match the manual's words to the machine's symbol-only parts (tray inside the lid, two compartments), misread normal signals (a bare number on the display, the lid-lock click) and cannot act on limits like "13.5 kg". D2 turned this into requirements R1–R5. D3 chose concept M4-E (camera overlay) over a QR photo guide (tie at 7/10, settled on R1). D4 built it as a single static web page with tap-to-place Wizard-of-Oz recognition. D5A found 38 issues; D5B tested it with 5 participants at the real machine.

## Evidence the D6 changes rest on (D5B, n = 5)

| Req. | D5B judgement | Key evidence |
|---|---|---|
| R1 identify parts first time | Partly met | Only 2 of 5 identified every part unaided; D-TAP 4/5; D-POWER 4/5 |
| R2 reach the step ≤ 60 s, ≤ 3 page turns | Not met | T5: 0 of 5; D-JUMP 3/5; D-BACK 1/5 |
| R3 correct order, no cautioned action | Partly met | P3 moved on without pouring; P3 and P5 loaded above the drum's mark |
| R4 read normal responses, confidence ≥ 6/7 | Not met | 4/5 read the app's fixed "32" against a different display number as a fault; outside help 2/5 |
| R5 markings perceivable | Partly met | P2, P4 could not read small panel symbols |

D5B's five recommendations (called Rec. 1–5 here to avoid clashing with R1–R5): 1 make the first action visible; 2 show Power and Start, separate "choose" from "pour"; 3 make the lid-click and display messages true; 4 give the load line a real reference; 5 let a lookup user go to a step and keep answers on Back.

## What has been done (29 Nov 2026)

- **App** (`konnect-prototype.html`, copied to `site/index.html`): all five recommendations plus smaller fixes, tagged C01–C17. Summary in [CHANGELOG.md](../CHANGELOG.md); full trace in the Part A iteration log. Facilitator controls and the event log now appear only with `?facilitator=1`.
- **Checked:** whole flow in a desktop browser at 375 × 812, in drawing mode and with a simulated camera stream. **Not checked:** a real phone, the real machine, users, a screen reader, the new Urdu strings.
- **Documents** (drafts with `[TEAM: …]` markers), readable as markdown in [docs/](docs/):
  - [Part A](docs/B05-D6-Konnect_PartA.md): revised prototype, iteration log, impact analysis (20 risks), AI-use note, sign-off table.
  - [Part B final report](docs/B05-D6-Konnect_PartB_Final_Report.md): the six sections plus a traceability appendix.
  - [Demo and viva prep](docs/B05-D6-Konnect_Demo_and_Viva_Prep.md): demo set-up and script, failure plan, backup video, Q&A bank, viva focus per member.
  - [Reflection prompts](docs/B05-D6-Konnect_Reflection_Prompts.md): prompts only; members write their own reflections.
  - [Team handoff](docs/B05-D6-Konnect_Team_Handoff.md): task list with suggested owners.

## How the documents are built

The Word files are generated by Python scripts so content stays in one place:

```
d6/build/d6lib.py        shared formatting (black text, A4 portrait, cover page)
d6/build/gen_partA.py    Part A
d6/build/gen_report.py   Part B final report
d6/build/gen_demo.py     demo/viva prep + reflection prompts
d6/build/gen_handoff.py  team handoff
d6/build/build_all.py    builds everything
```

```
pip install python-docx
python d6/build/build_all.py
```

- Word files go to `d6/out/` (git-ignored). With `d6/build/members.local.json` present they carry real names and IDs on the cover; without it, initials.
- Markdown copies (always initials) go to `d6/docs/` and are committed. **Edit the scripts, not the markdown**, then rebuild. Needs `pandoc` for the markdown step.
- Once the team starts polishing in Word by hand, the scripts stop being the source. Agree on a cut-over point and say so in WHATS_LEFT.md.

## Where the earlier deliverables are

D1–D5 Word/PDF files are git-ignored (they contain names). Teammates have them locally (the team keeps them in sibling folders `d1`…`d5` next to this repo). The numbers in the D6 documents were copied from them; if you need a detail that is not in this folder, ask a teammate for the D5B report rather than guessing.
