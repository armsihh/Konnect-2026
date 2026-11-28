# D6: what's left

Tick items as they are done and add a dated line under "Log". Owners are suggestions (MZ, AT, AF, WS); swap freely. An AI assistant can help with the items marked **(AI can help)**; the rest need a person, the machine, or a team decision.

## Needs a person or the machine

- [ ] **Push** the repo and paste the GitHub Pages link into Part A §1.1 (`gen_partA.py`). — AT
- [ ] **Machine facts** (at the real NA-F135A1; photos, no people): where the maximum-level mark is inside the drum; the symbols on the Power and Start buttons; their position on the panel. Then update the Step 3, 4 and 6 strings (English and Urdu), the drawing in `MACHINE_SVG` and the `G` positions **(AI can help once the facts are given)**. — AF or AT
- [ ] **Real-phone check** of the D6 build over HTTPS (Part A §1.4 table): live camera, Steps 1–6, "Not yet" path, camera light off on Home/Done; one keyboard-only run; one TalkBack or NVDA run; one Urdu run. Record results in Part A §1.4. — WS
- [ ] **Native Urdu check** of all strings in `T.ur` (new D6 strings especially). — AF
- [ ] **Decide on verification sessions:** run one or two unscripted sessions on the D6 build with new participants (risk RD-09; the instructor's guidance on simulated sessions). If run, use the D5B protocol and report real results in report §5 and §6. Never fill in results that did not happen. — whole team
- [ ] **Impact-analysis review:** each member reviews Part A §3.2–3.3, changes severities or mitigations they disagree with, adds missing risks, and signs §3.4. Confirm the facts in RD-04 (recordings and consent sheets), RD-17 (load weights), RD-19 (what was shared with AI tools) and the debrief question in §3.2 Transparency. — each member
- [ ] **AI-use notes** (Part A §4, report appendix): each member states what they changed or verified. — each member
- [ ] **Individual reflection:** each member writes their own (prompts in `docs/…Reflection_Prompts.md`). Not to be written by AI. — each member
- [ ] **Demo:** choose a set-up (recommended: live camera at A3 photos of the machine), print photos, assign roles, rehearse the 6-minute script twice. — whole team
- [ ] **Backup video** `B05-D6-Konnect.mp4` with captions (check whether it is submitted or only kept ready). — TEAM
- [ ] **Final files:** export PDFs, name per the brief (`B05-D6-Konnect…`), put the submission date on the covers. — TEAM

## An assistant can do (on request)

- [ ] After the machine facts arrive: update the app wording and drawing, add a changelog line, add a row to the iteration log, rebuild the docs. **(AI can help)**
- [ ] Optional deferred fixes, each needing a new iteration-log row tied to a finding: one-line camera notice before the permission prompt (RD-02, D5-24); progress ring counting steps done (D5-34); `lang="en"` spans for machine words in Urdu (D5-33); tags kept inside the camera view (D5-30). **(AI can help)**
- [ ] Re-read the report against D1–D5 sources (ask for the files) and fix any mismatch. **(AI can help)**
- [ ] Update report §5's risk paragraph and §6 once the team review, the real-phone check or any verification session is done. **(AI can help, from the team's real results only)**
- [ ] Update the demo script if the app changes. **(AI can help)**

## Log

- 2026-11-29: App revised (C01–C17) and browser-tested; Part A, report, demo/viva prep, reflection prompts and handoff drafted; docs build moved into `d6/build`.
