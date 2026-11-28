import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from d6lib import *

# ================= DEMO, VIDEO, Q&A, VIVA =================
OUT = os.path.join(OUTDIR, "B05-D6-Konnect_Demo_and_Viva_Prep.docx")
d = new_doc()
footer(d, "CS3014 D6 Part B · Demo and viva preparation · Team B05 Konnect (internal, not for submission unless asked)")
cover(d, "Deliverable 6, Part B", "Live demonstration plan, backup video, and viva preparation (team working document)")

h(d, "1. Live demonstration")
h(d, "1.1 Set-up decision", 2)
para(d, "The brief asks for the core task working end to end, live, not narrated slides. The washing machine will not be in the room, so pick one set-up and rehearse it:")
table(d, ["Option", "How", "Pros and cons"], [
    ["A (recommended)", "Print A3 photos of the real NA-F135A1 (panel from above, lid open with the tray, inside of the drum showing the mark). Point the phone's live camera at the prints and tap the parts.", "Shows the real camera and tap-to-mark flow. Needs the photos taken at the machine [TEAM: owner]."],
    ["B", "Run in drawing mode (\"Show a drawing instead\").", "Always works, no camera needed. Does not show the camera, which is the core idea."],
    ["C", "Bring a short clip of the session at the real machine as the backup video (1.4).", "Use only if A and B fail."],
], widths=[2.8, 7.6, 6.2], size=9.5)
para(d, "Set-up checklist (the morning of the demo):")
bullets(d, [
    "☐ Phone charged, brightness up, Do Not Disturb on, screen mirroring to the projector tested.",
    "☐ GitHub Pages link opened once on the room's network; camera permission already granted for the site.",
    "☐ Facilitator link (…/site/?facilitator=1) open in a second tab, in case recognition needs forcing.",
    "☐ Language set to English; the app on Home.",
    "☐ Backup video on a laptop and on a USB drive.",
    "☐ One person drives the phone, one person speaks, one person answers questions on evidence, one person watches the time. [TEAM: assign]",
])
h(d, "1.2 Demo script (about 6 minutes)", 2)
para(d, "Each step says what to do on screen, what to say, and which requirement and evidence it answers. Say plainly what is simulated.")
table(d, ["Time", "Do", "Say (talking points)", "Req. and evidence"], [
    ["0:00", "Home screen.", "In our field study every washing-machine user struggled to match the manual to the machine: one would never have looked inside the lid for the tray, one poured into the small compartment because of its size. Konnect puts the names on the machine itself, through the phone camera, one step at a time.", "Problem: D1B G-07, H-12; T1 5 of 5"],
    ["0:30", "Tap First wash. Show the instruction above the camera view and the \"Tap here\" label. Tap the tray.", "In testing four of five people did not know what to do first, because this instruction sat below the camera. We moved it above and added \"Tap here\". Recognition is simulated: you tap the part, and the app marks it.", "R1, R2; D5B D-TAP 4 of 5; C01"],
    ["1:15", "Step 2: tap SOFTENER first, read the error, then MAIN WASH, then \"I've poured it\".", "The SOFTENER error names the right compartment. One tester moved on without pouring because the app said \"correct\", so now Next waits for \"I've poured it\".", "R1, R3; D5B D-POUR (P3); C03"],
    ["2:00", "Step 3: answer \"No, above the mark\", show the error, \"Check again\", then \"Yes, below the mark\".", "Two testers loaded above the machine's own mark because our line was only on the screen. The question now refers to the mark inside the real drum.", "R3; D5B E2 in T2; C05"],
    ["2:45", "Step 4: tap Power, \"I pressed Power\", read the explanation.", "Four of five hunted for Power because we never showed it. And our old text said the display shows 32; on the real machine it showed another number after choosing a program, and four of five decided the app or the machine was wrong. The text now explains the number without fixing it.", "R1, R4; D5B D-POWER, D-NUM 4 of 5; C02, C04"],
    ["3:30", "Step 5: tick both, read the confirmation.", "If the number changes here, the app says that is the new wash time.", "R4; C04"],
    ["3:50", "Step 6: tap Start, \"I pressed Start\", answer \"Not yet\", read the recovery, then \"I pressed Start again\" and \"Yes, I heard a click\". Finish.", "Before, the app confirmed the lid click after two seconds whether or not it happened. Now the user tells us, and \"Not yet\" says what to check.", "R4; D5-02, D5-35, I-WAIT; C04"],
    ["4:40", "Back to Home. Use \"Go to a step\" → Step 5.", "Someone taking over mid-way could not reach the right step within a minute; none of five met R2. Now they can jump straight there.", "R2; D5B T5 0 of 5; C06"],
    ["5:10", "Open \"Is this normal?\", choose \"The lid made a click\". Switch to Urdu for a few seconds.", "The global help answers the three signals people worried about. Urdu is drafted with AI and still needs a native reader's check.", "R4, R5; D1B H-14"],
    ["5:40", "Stop.", "What we would change with more time: re-test these changes with unscripted participants, add photos and a symbol zoom, and try real recognition.", "Report section 6"],
], widths=[1.2, 4.6, 7.4, 3.4], size=8.5)
h(d, "1.3 If something fails during the demo", 2)
bullets(d, [
    "Camera does not start: tap \"Show a drawing instead\" and say \"this is the fallback the app gives when the camera is blocked\". Carry on in drawing mode.",
    "A tap lands on the wrong spot: tap \"Move the marker\" and place it again.",
    "Recognition stuck or the page frozen: switch to the facilitator tab, \"Reset to home\", and jump to the step with \"Go to a step\".",
    "Nothing works: play the backup video.",
])
h(d, "1.4 Backup video", 2)
para(d, "File name per the brief: **B05-D6-Konnect.mp4**. [TEAM: check whether the instructor wants the backup video submitted or only kept ready.] Record the phone screen (Android screen recorder) while running the demo script at the real machine if possible, with the camera pointed at the real parts. Add captions. Keep it to the same order as 1.2 and under about 5 minutes. Say on screen when recognition is simulated. Re-use the D4 video structure (repo video/VIDEO_SCRIPT.md) for captions and narration.")

h(d, "2. Questions to expect, with evidence-based answers")
para(d, "Every member should be able to answer each of these without notes. Answers point to the deliverable where the evidence lives.")
QA = [
    ["Which requirement does the camera overlay satisfy, and what is the evidence it was needed?", "R1. D1B: T1 \"Can't find part\" was the strongest theme (15 notes, 5 of 5). G-07 would never have looked inside the lid; F-08 guessed the tray symbol."],
    ["Why a camera overlay and not a QR photo guide, which scored the same?", "Both scored 7 of 10 and passed the scope gate. The breakdown in D1B was about the user's own viewing angle (I-05); a fixed photo answers it only in part (R1 = 1, overlay R1 = 2). The tie was settled on the primary problem, T1. The QR guide was stronger on R2, but R2 was never timed in D1B."],
    ["Why not the guided mode on the machine, which scored highest?", "It failed the scope gate: it needs a new control panel, so we could not build or test it, and it cannot help machines already in homes."],
    ["Does Konnect actually recognise the parts?", "No. It is Wizard-of-Oz: the user taps the part and a simulated check confirms it. D3 recorded that recognition could not be built at this fidelity, so we tested flow and wording, not recognition accuracy."],
    ["Did the design meet your requirements?", "Not in full. D5B: R2 and R4 not met, R1, R3 and R5 partly met. The causes were specific (instruction below the fold, Power and Start not shown, fixed \"32\", line with no reference), and D6 changes each one."],
    ["How do you know the D6 changes work?", "We do not yet. They are traced to D5B findings and checked in a browser, but not tested with users. Each has a prediction and a metric to check it (report section 5)."],
    ["What was the most serious problem you found?", "Ranked first in D5B: the app never showed Power or Start, and \"done\" on Step 2 did not mean poured (R1, R3). The most worrying for trust was the fixed \"32\" that four of five read as a fault (R4)."],
    ["Why five participants? Is that enough?", "Enough to expose the kind of problems found in D5A, not for statistics; every number is reported as a count (\"3 of 5\")."],
    ["What are the main limitations of your user testing?", "Five stand-ins from neighbourhoods near the team; one phone, one machine model, two homes; one person held all roles; fixed task order; P3's load was above the rated capacity; and the sessions followed AI-drafted scripts, so the results reflect scripted sessions (D5B 4.1)."],
    ["How did you use AI, and how did you check it?", "[Each member: answer from the AI-use notes of D3 to D6 and your own use. Be specific about what you verified.]"],
    ["What responsible-design risks did you find?", "Twenty (Part A 3.3). Fixed: camera now stops after the task, event log only in facilitator mode, no overclaiming \"normal\" messages, Step 3 points to the real mark. Still open: simulated recognition names any tapped spot; a \"normal\" message could hide a real fault; scripted D5B evidence."],
    ["Why does the user have to tick boxes and say \"I heard a click\"? Can't the app tell?", "It cannot sense the machine. Asking the user is honest about that and keeps them in charge; the old timer-based confirmation was a D5A severity-3 issue (D5-02)."],
    ["How is the app accessible?", "Keyboard and screen-reader paths with focus on each step title, errors announced, contrast checked, symbols paired with words, Lighthouse Accessibility 100. Not yet: a real non-visual path on the live camera (D5-17) and a symbol zoom (D5-22)."],
    ["Why English first with optional Urdu?", "D2 R5 requires English reachable without paging (the printed manual's English starts on p. 25). Urdu helps readers like P2, but is AI-drafted and unchecked."],
    ["What would you do with more time?", "Re-test D6 with unscripted participants on the same metrics; photos of the real panel and a symbol zoom; real recognition; error codes in \"Is this normal?\"; a printed fallback card."],
    ["Which persona did you design for and why?", "Persona A, the Careful First-Timer (H, I): the POV-1 persona, reads from page one and fears breaking the machine; the overlay also reaches B and C, who go to the machine or the phone first."],
]
table(d, ["Question", "Answer to give (with evidence)"], QA, widths=[6.0, 10.6], size=9)

h(d, "3. Individual viva preparation")
para(d, "The viva checks each person's own understanding. Everyone must be able to explain, unprompted, one team decision and the evidence behind it. Suggested decision for each member to own, based on what they did (change it if another fits you better):")
table(d, ["Member", "Decision to explain", "Evidence to cite", "Where it is"], [
    ["{MZ}", "How the D5B transcripts were coded and why the codes are trustworthy enough to act on", "Codebook from D5A issues, independent coding with WS, 86.7 % agreement, kappa about 0.81, two disagreements settled", "D5B 3.2"],
    ["{AT}", "Why the app asks the user to confirm (pour, Power, click) instead of claiming to know", "D5B D-NUM 4 of 5, D-POUR, I-WAIT; D5-02, D5-07; C03, C04", "D5B 5, D6 Part A log"],
    ["{AF}", "Why English is first and what the Urdu session showed", "D2 R5; P2's Urdu session (I-WAIT, I-RINGWORD); Urdu unchecked", "D5B 4.2, Appendix B"],
    ["{WS}", "Why the camera overlay (M4-E) won over the QR guide (M1-D)", "D3 scores 7 vs 7, R1 2 vs 1, T1 15 notes 5 of 5, scope gate", "D3 3.3 to 3.5"],
], widths=[3.0, 5.2, 5.6, 2.8], size=9)
para(d, "Each member should also be ready for: one limitation in their own words; one change they would make; how they personally used AI and what they checked.")

os.makedirs(OUTDIR, exist_ok=True)
d.save(OUT)
print("saved", OUT)

# ================= REFLECTION PROMPTS =================
OUT2 = os.path.join(OUTDIR, "B05-D6-Konnect_Reflection_Prompts.docx")
d = new_doc()
footer(d, "CS3014 D6 · Individual reflection prompts · Team B05 Konnect (internal)")
p = d.add_paragraph(); r = p.add_run("Individual reflection: prompts for each member"); r.bold = True; r.font.size = Pt(18)
para(d, "These are prompts only. The brief requires each reflection to be your own and to be defended in the viva, so nobody, and no AI tool, should write it for you. Use the prompts to remember what you did and what the evidence showed, then write in your own words. AI may be used as a thought partner (to question your assumptions or tidy wording); say so in your reflection's AI-use line.")
h(d, "What a strong reflection does (from the brief)")
bullets(d, [
    "Names a moment: \"In week X I assumed …; our data showed …; that changed how I …\".",
    "Refers to evidence by its ID (a D1B note, a D5B code or count, an issue number).",
    "Says what you, not the team, contributed, and what you would do differently.",
    "Is different from your teammates' reflections. Weak: \"I learned a lot about HCI and enjoyed working with my team\".",
])
h(d, "Suggested structure (about 400 to 600 words, [TEAM: check the required length])")
numbered(d, [
    "What I contributed (two or three specific things, with the deliverable).",
    "One assumption I held, and the evidence that changed it.",
    "One thing I would do differently, and why.",
    "What I will carry into future work.",
    "AI-use line: which tool, for what, what I checked.",
])
PROMPTS = {
    "{MZ}": [
        "In D3 your concept M1-D (QR First-Use Guide) tied with the winning camera overlay at 7 of 10 and lost on R1. Looking at D5B, where the app's problems were mostly about showing steps and being honest about the machine, do you still think the tie-break was right? What would M1-D have done with T5 (take over mid-way)?",
        "You held the code list linking names to P-codes and coded all five transcripts with {WS} (86.7 % agreement). What did coding teach you about the difference between what participants said and what they did? Which of the two disagreements (D-NUM vs D-TRUST at P3 11:23; D-TAP vs I-RINGWORD at P5 07:30) was harder to settle, and why?",
        "You translated P2's Urdu lines with {AF}. What was lost or gained in translation, and how would you handle a non-English session next time?",
        "[Add your own D5A register (A, B or F) and what you found that others missed.]",
    ],
    "{AT}": [
        "D5A disclosed that you wrote much of the app and drafted the Urdu, and that Register K was drafted with Claude, so your register was not independent of the design. What did that teach you about evaluating your own work, and what would you do differently?",
        "You led sessions P1, P3 and P5 and held facilitator, observer and Wizard-of-Oz roles at once. What did holding all three roles do to the session (for example the late lid-click press for P5, about 25 s)? What would you change in the protocol?",
        "Your D3 concept M2-A (First-Use Card) scored 6 and is now listed as future work for Persona A. Did the D5B results change your view of whether a phone is the right place for this help?",
        "The app said \"32\" because D1B saw 32 before Start; the real display showed another number after choosing a program. What does that say about building from a small set of field notes?",
    ],
    "{AF}": [
        "You ran P2's session in Urdu and led P2 and P4. P2 was the only Urdu reader; I-WAIT and I-RINGWORD both appeared for P2. What did the Urdu session show that the English sessions did not?",
        "P4 (55 to 64, reading glasses) could not read the small panel symbols (D-READ) and finished T3 on the wrong program. What did you see in that session that numbers in the report do not capture?",
        "Your D3 concept M3-E (guided first-use mode) scored highest (8) but failed the scope gate. Was the scope gate the right rule, and how did it feel to drop the best-scoring idea for a practical reason?",
        "[Add your own D5A register and one issue you rated differently from the merged severity.]",
    ],
    "{WS}": [
        "The camera overlay that the team built was your D3 concept M4-E. D5B found that its weak points were not the overlay itself but what surrounded it (instructions below the camera, Power and Start not shown, a line with no reference). What did that teach you about the gap between a concept and a working design?",
        "D3 noted M4-E's risks (hands full, tiny markings stay tiny, Persona A may stay on paper). Which ones did D5B confirm (for example D-HANDS 2 of 5, D-READ 2 of 5), and which did it not test?",
        "You coded all five transcripts with {MZ} and verified rows 9 to 15 of the coding sheet. What did you learn from checking codes against the transcript?",
        "[Add your own D5A register and what you found.]",
    ],
}
for name, items in PROMPTS.items():
    h(d, name)
    bullets(d, items)
    para(d, "Your reflection (write in your own words):", bold=True)
    boxed(d, "\n\n\n\n\n\n")

os.makedirs(OUTDIR, exist_ok=True)
d.save(OUT2)
print("saved", OUT2)
