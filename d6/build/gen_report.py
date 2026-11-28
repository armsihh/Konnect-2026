import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from d6lib import *

OUT = os.path.join(OUTDIR, "B05-D6-Konnect_PartB_Final_Report.docx")
d = new_doc()
footer(d, "CS3014 D6 Part B Final Report · Team B05 Konnect")
cover(d, "Deliverable 6, Part B: Final Report", "Konnect: a camera guide for the first wash on an unfamiliar washing machine")

boxed(d, "Draft status (delete before submitting). Drafted from the team's D1 to D5 submissions and the D6 Part A. Text in [TEAM: …] needs a team decision or fact. Numbers are copied from the earlier deliverables; re-check any number you change there. The report argues one line: what the evidence said, what we built because of it, how it performed, what we changed, and what is still not shown.")

h(d, "Summary")
para(d, "First-time users of a household appliance struggle less with what to do than with where things are and whether what the machine does is normal. In five contextual-inquiry sessions (D1B) every participant failed at least once to match a part named or drawn in the manual to the real machine, and every participant misread or worried about a normal machine signal. We turned this into five measurable requirements (D2), compared twenty concepts against them (D3), and built a phone-camera guide for one machine and one task: the first wash on a Panasonic NA-F135A1 (D4). Expert inspection found 38 issues (D5A) and five test sessions showed the design met none of the five requirements in full: R2 and R4 were not met, and R1, R3 and R5 were partly met (D5B). The sessions pointed to specific causes: the first action and the Power and Start buttons were not shown, \"done\" did not mean \"poured\", the app's fixed \"32\" contradicted the real display, and the load line referred to nothing on the machine. D6 changes each of these. The changes have not been tested with users, and the D5B evidence behind them came from sessions that followed AI-drafted scripts, so the strongest claim this report makes is a traced set of design decisions, not a proven improvement.")

# ---------------- 1
h(d, "1. Problem and evidence (D0 to D1)")
para(d, "**Starting assumption (D0).** Users struggle to set up or troubleshoot household appliances because manuals fail to map components visually to where they are and what they do.")
para(d, "**Research question (D1A).** How do adult householders locate, identify and understand appliance components and operational steps when setting up or maintaining an appliance with a manual? The question was written about behaviour and names no solution.")
para(d, "**Method (D1A, D1B).** Purposive sampling of adults aged 18 to 60 who had used a manual in the past six months; a contextual inquiry at the appliance followed by a short interview; verbal consent; participants anonymised as letters. Five sessions: three on a Panasonic NA-F135A1 top-load washing machine (F, H, G) and two on an air fryer (I, J). Task: \"Show me how you would set the machine up and start a wash for a heavy load, using the manual if you want. Think out loud.\"")
para(d, "**What we saw.**")
table(d, ["Participant", "Outcome", "Breakdown that shaped the design"], [
    ["F (washer)", "Done in 7 min", "Overfilled the drum; guessed the tray symbol (\"the picture's tiny… I'm just guessing they are the same\", F-08); watched YouTube for about 4 min before Start; \"32 what? Minutes?\" (F-03)"],
    ["H (washer)", "Done in 7 min", "Expected detergent in the drum (H-11); poured into the small compartment because of its size, then self-corrected (H-12); \"Max 13.5 kg. How many kilos is this?\" and loaded half (H-05, H-06); \"Did I break it?\" at the lid click (H-14); messaged family"],
    ["G (washer)", "Done in 5 min", "Would never have looked inside the lid for the tray (G-07); unsure about the water level"],
    ["I (air fryer)", "Done in 7 min", "Unsure about preheat and the basket guard"],
    ["J (air fryer)", "Partly done", "Skipped preheat, overfilled, nearly dropped the basket; tried first and used YouTube"],
], widths=[2.6, 2.4, 11.6], size=9)
para(d, "**What this grounds.** The problem is a mapping problem seen from where the user stands: the machine shows symbols only and the manual shows words only (the NA-F135A1's tray is inside the lid, on the left, with two compartments marked by symbols), and limits are stated as numbers the user cannot act on (13.5 kg). A second problem is reading the machine's normal responses (the bare number on the display, the lid click). The evidence is five sessions with student participants and two appliances; it shows that these breakdowns happen, not how often.")

# ---------------- 2
h(d, "2. Synthesis and requirements (D2)")
para(d, "Affinity mapping of the D1B notes produced five themes. Three were present for all five participants:")
table(d, ["Theme", "Strength", "Example evidence"], [
    ["T1 Can't find the part", "15 notes, 5 of 5", "G-07, H-11, F-08"],
    ["T2 Machine signal misread", "14 notes, 5 of 5", "F-03, H-08, H-14"],
    ["T3 Manual is the last resort", "14 notes, 5 of 5", "F (YouTube), H (family)"],
    ["T4 Numbers that can't be acted on (supporting)", "8 notes, 4 of 5", "H-05, H-06"],
    ["T5 Steps buried in the booklet (supporting)", "8 notes, 3 of 5", "page-one readers vs lookup readers"],
], widths=[6.0, 3.4, 7.2], size=9.5)
para(d, "Three personas came from the participants: **A, the Careful First-Timer** (H, I), who reads from page one and fears breaking the machine, chosen as primary; **B, the Lookup User** (F, G), who goes to the machine first and looks up one table or number; and **C, the Try-First Fixer** (J). The primary point of view (POV-1, HMW-1) was that Persona A needs to match every named part and symbol to the real machine, from where they stand, before acting. A hierarchical task analysis of the wash (find instructions; identify parts; prepare and add detergent; load; set controls; start and interpret) located each breakdown in a sub-task.")
para(d, "The five requirements, with the success criteria that D5B later tested:")
table(d, ["Req.", "Requirement and success criterion (D2)", "Comes from"], [
    ["R1", "Identify each named part, control and symbol correctly the first time, without help: at least 4 of 5 participants; 0 detergent pours into the wrong compartment (0 basket removals without the guard for the air fryer).", "T1"],
    ["R2", "Reach the instruction for the current step in 60 s or less and within 3 page turns, for page-one and lookup readers.", "T5, T3"],
    ["R3", "Correct order of steps and no cautioned action (no overfill; detergent in MAIN WASH before Start); target 100 %.", "T4, T1"],
    ["R4", "Understand normal responses when they happen and finish alone: 0 fault readings; at most 1 of 5 seek outside help; confidence at least 6 of 7.", "T2, T3"],
    ["R5", "Critical markings perceivable regardless of print size, eyesight and language: symbols paired with words; contrast at least 4.5:1; English reachable without paging.", "T1, T2"],
], widths=[1.2, 12.4, 3.0], size=9.5)
para(d, "D2 could not set baselines for R2 timing and R4 confidence from D1B, because those were not measured for every participant; this was carried forward as a D3 risk.")

# ---------------- 3
h(d, "3. Concept and rationale (D3 to D4)")
h(d, "3.1 Why a camera overlay, over the alternatives", 2)
para(d, "Each member generated five concepts on their own (20 in total), spread across five places help could live: the printed page, the machine body, the machine's own behaviour, the phone, or a person. Every concept was critiqued the same way and scored 0 to 2 on each requirement (maximum 10), with a scope gate: could we prototype and test it without changing the appliance's hardware or firmware?")
table(d, ["Concept", "Score", "Scope gate", "Why it did or did not win"], [
    ["M3-E Guided first-use mode on the machine", "8", "Fail (needs a new control panel)", "Highest score, but cannot be built or tested by us, and cannot help machines already in homes."],
    ["M4-E Camera overlay (as refined)", "7", "Pass, hard to prototype", "Names parts on the live view from the user's own angle, the core of T1. Scores 2 on R1."],
    ["M1-D First-Use Guide via QR (photos)", "7", "Pass", "Tied on total. Its fixed photo answers the viewing-angle mismatch only in part (R1 = 1). Scores 2 on R2, but R2 was never timed in D1B."],
    ["M2-A First-Use Card (printed)", "6", "Pass", "Strong on R2; never reaches Persona C, who throws booklets away."],
], widths=[4.6, 1.3, 3.5, 7.2], size=9.5)
para(d, "The tie between M4-E and M1-D was settled on the primary problem: T1 was the strongest theme (15 notes, 5 of 5) and M4-E scored higher on R1. Before scoring, M4-E was refined with what worked in M1-D and M3-E: it opens on a task, shows one step at a time with cautions, tags normal responses, and draws a limit on the drum. D3 recorded the risks we carried forward, among them that live part recognition cannot be built at low fidelity, that hands may be full, that printed markings stay small, and that model-specific content must be correct.")
h(d, "3.2 What we built (D4)", 2)
bullets(d, [
    "**Scope:** one model (NA-F135A1), one task (\"First wash: set up and start a heavy load\"), six steps, English first with optional Urdu. A single static web page, so it runs on any phone browser over HTTPS.",
    "**Structure:** a card sort of 24 cards (with AI-simulated participants modelled on the D1B participants; 93 % agreement in a closed check) produced a hub-and-spoke start, a linear task, and one global utility, \"Is this normal?\".",
    "**Wizard-of-Oz recognition:** the user taps the real part on the live camera to place the overlay, and a simulated check confirms it. This tests the flow and wording, not recognition accuracy, which D3 said we could not build.",
    "**Design system and states:** a semantic palette with contrast checked by calculation, three type sizes, one style per component, every state from default to success, and three deliberately handled errors (part not recognised, overfill, detergent in SOFTENER) plus camera blocked.",
    "**Accessibility:** keyboard and screen-reader paths (focus moves to each step title; errors use role=\"alert\"), checked by the team's walkthroughs in D4 Part A.",
])

# ---------------- 4
h(d, "4. Evaluation evidence (D5A and D5B)")
h(d, "4.1 Expert inspection (D5A)", 2)
para(d, "Four registers (one per member) applied Nielsen's heuristics, a cognitive walkthrough and a WCAG 2.2 AA inspection to the D4 build, and were merged into 38 issues: 8 at severity 3, 18 at severity 2 and 12 at severity 1. A Lighthouse scan scored Accessibility 100 and Performance 100 on mobile at first load (92 with the camera running), and flagged a missing meta description, a missing icon and a language button whose accessible name did not match its text. Independence was limited and is stated in D5A: two registers share ten near-identical issues, and one evaluator wrote much of the app. The severity-3 issues were the input to D5B's tasks.")
h(d, "4.2 User testing (D5B)", 2)
para(d, "Five participants plus one pilot, all new to the machine and the app, recruited from neighbourhoods near the team; six goal-based tasks with think-aloud at the real NA-F135A1 in two team members' homes, on one phone (Redmi Note 10 Pro, Chrome). Metrics were frozen before the pilot: task success (S1 unaided, S2 after a prompt, F), time, a 7-type error taxonomy, page turns, the Single Ease Question and confidence after Start. Two members coded the transcripts independently (86.7 % agreement, kappa about 0.81).")
table(d, ["Task", "Strict success", "Lenient success", "Median time (s)", "Main errors"], [
    ["T1 Get the detergent in", "1 of 5", "3 of 5", "188", "E3 missed instruction (6), E5 (3)"],
    ["T2 Load", "2 of 5", "4 of 5", "107.5", "E2 load above the machine's mark (2)"],
    ["T3 Switch on and choose", "2 of 5", "4 of 5", "115", "E3 (6), E1 wrong button (2)"],
    ["T4 Start", "3 of 5", "5 of 5", "75", "E4 fault reading (5)"],
    ["T5 Take over mid-way", "2 of 5", "3 of 5", "96", "E5 interface recovery (5)"],
    ["T6 Is it normal?", "3 of 5", "5 of 5", "62", "E3 (1)"],
], widths=[4.2, 2.4, 2.6, 2.6, 4.8], size=9.5)
para(d, "Against the requirements (D5B section 3.3):")
table(d, ["Req.", "Judgement", "Key evidence"], [
    ["R1", "Partly met", "Only 2 of 5 (P1, P3) identified every part without a wrong part or prompt; D-TAP and D-POWER in 4 of 5; P4 finished T3 on the wrong program. No detergent went into SOFTENER."],
    ["R2", "Not met", "T5: 0 of 5 reached the program step within 60 s and 3 page turns (closest 71 s, 4 turns); D-JUMP in 3 of 5."],
    ["R3", "Partly met", "P3 never poured the detergent (\"It said correct, so I went on\", P3, 05:10) and loaded above the machine's mark; P5 loaded above it too."],
    ["R4", "Not met", "4 of 5 read the app's fixed \"32\" against a different number on the display (49) as a fault; 2 of 5 used outside help; confidence 6 or more for 3 of 5."],
    ["R5", "Partly met", "P2 and P4 could not read the small panel symbols; the rest of R5 belongs to the inspection; no low-vision participant."],
], widths=[1.2, 2.4, 13.0], size=9.5)
para(d, "Three causes explain most of these results, and they were all problems of the app's honesty or visibility rather than of the overlay idea: the first action and the Power and Start buttons were not shown; the app said \"correct\" or \"normal\" about things it could not know (a pour, a click, a number); and its load line referred to nothing on the real drum.")

# ---------------- 5
h(d, "5. Iteration and responsible design (D6 Part A)")
para(d, "All five D5B recommendations were implemented, plus twelve smaller changes. Each is logged against its D5B finding in Part A section 2. None has been tested with users; the right-hand column is a prediction to test, using the same D5B metric.")
table(d, ["D5B finding", "What changed (D6)", "Req.", "What would show it worked"], [
    ["4 of 5 did not know the first action (D-TAP); T1 strict success 1 of 5", "Tap instruction above the camera view; \"Tap here\" on the marker (C01); \"marker\" instead of \"ring\" (C14)", "R1, R2", "No E3 in T1 for at least 4 of 5; T1 strict success at least 4 of 5"],
    ["4 of 5 hunted for Power or Start (D-POWER)", "Power and Start are marked and named before \"press\" (C02)", "R1", "No D-POWER; no E1 in T3"],
    ["P3 moved on without pouring (D-POUR)", "\"I've poured it\" unlocks Next (C03)", "R3", "Compartment filled at every done check"],
    ["4 of 5 read the fixed \"32\" as a fault; 2 of 5 waited without knowing if Start worked", "No fixed number; \"Did you hear a click?\" with a \"Not yet\" recovery (C04)", "R4", "0 E4; confidence at least 6 of 7 for at least 4 of 5"],
    ["2 of 5 loaded above the machine's mark; the line was \"only on the screen\"", "Step 3 refers to the mark inside the drum (C05)", "R3", "No load above the mark"],
    ["0 of 5 met R2 when taking over; Back erased answers", "\"Go to a step\" on Home; answers kept (C06, C07)", "R2", "T5 within 60 s and 3 page turns for at least 4 of 5"],
], widths=[4.6, 5.0, 1.3, 5.7], size=9)
para(d, "The responsible-design review (Part A section 3) covered privacy, agency, transparency, bias, fairness and harms for the camera feature, the reassurance messages, the facilitator controls and log, language access, our study process and our use of AI tools. It found twenty risks. Five were fixed in the build (the camera now stops when the task ends, the event log is kept only in facilitator mode, \"normal\" claims no longer overclaim, Step 3 points to the real mark, and users are told to put the phone down). The highest remaining risks are that the simulated recognition names whatever spot is tapped, that a fixed \"normal\" message could still hide a real fault, and that the D5B evidence was gathered in scripted sessions. [TEAM: update this paragraph after your review in Part A 3.4.]")

# ---------------- 6
h(d, "6. Limitations and future work")
h(d, "6.1 What this project does not show", 2)
bullets(d, [
    "**Evidence base for the problem:** 5 D1B participants, all students or postgraduates, recruited through the team's networks, on two appliances; 3 of the 5 used the washing machine we built for.",
    "**Structure:** the D4 card sort used 5 AI-simulated participants modelled on those same 5 people, so it could not reveal a view they did not hold.",
    "**Test sample:** 5 stand-in participants (plus a pilot) from neighbourhoods near the team, not buyers of the NA-F135A1; no low-vision participant, no screen-reader user, nobody over 64; one Urdu reader.",
    "**Test conditions:** one machine model in two homes; one Android phone and Chrome; one team member held the facilitator, observer and Wizard-of-Oz roles in every session; fixed task order; sessions ran about 19 to 28 minutes against a planned 40; P3's prepared load (15 kg) was above the rated 13.5 kg.",
    "**Scripted sessions:** as D5B section 4.1 states, the participants followed session scripts drafted with AI, and the time stamps, quotes and error sequences line up with those scripts. The D5B results therefore reflect scripted sessions rather than independent observation, and every D6 change rests on that evidence.",
    "**Simulated recognition:** the app does not recognise anything; the user places the marker. Nothing here shows that automatic recognition of the NA-F135A1's parts would work, or how users would react to its errors.",
    "**D6 is untested:** none of the 17 changes has been tried by a user; the D6 build was checked only by the team and in a desktop browser with a simulated camera stream. [TEAM: update if you run the real-phone check or a verification session.]",
    "**Language:** the Urdu text was drafted with AI and has not been checked by a native reader.",
    "**Short exposure:** one first wash per person; nothing shows whether people use Konnect a second time or whether it changes how they read the manual.",
])
h(d, "6.2 What we would do with more time", 2)
numbered(d, [
    "Re-test the D6 build with 5 new participants who are not given scripts, using the frozen D5B tasks and metrics, so each prediction in section 5 is confirmed or refuted. Include one low-vision participant, one screen-reader user and one iPhone.",
    "Photograph the real NA-F135A1 panel, tray and drum mark, and use the photos for the drawing, the marker positions and the symbol zoom promised in D3 (D5-22).",
    "Prototype real recognition of the five parts (an on-device image model trained on photos of this one model) and test what users do when it is wrong.",
    "Add the display's error codes from the manual to \"Is this normal?\" so the app can say \"not normal, stop\" as well as \"normal\".",
    "Build the printed First-Use Card (D3 concept M2-A) as a fallback for Persona A and for users without a smartphone, and test which one Persona A picks up.",
    "Extend to a second model and a second task to see which parts of the design are model-specific.",
])

# ---------------- AI note
h(d, "AI-use note (Part B)")
table(d, ["Step", "Tool", "What the tool did", "What the team changed or verified"], [
    ["Final prototype", "Claude (Anthropic), Claude Code", "Implemented the D6 changes and ran the flow in a browser (see Part A).", "[TEAM: real-phone check, code review]"],
    ["Final report", "Claude", "Drafted the six sections from the team's D1 to D5 submissions and D6 Part A.", "[TEAM: each section checked against the source deliverable; what was rewritten]"],
    ["Demo preparation", "Claude", "Drafted the demo script, the backup-video plan and a list of likely questions.", "[TEAM: rehearsal; answers checked against the evidence]"],
    ["Individual reflections", "[Each member states their own use]", "Claude drafted prompts only (questions that point to each member's recorded role); it did not write any reflection.", "Each reflection is written by its author."],
    ["Earlier deliverables", "Claude, Gemini", "See the AI-use notes of D3, D4 and D5 (including the AI-drafted Register K and session scripts in D5).", "As stated there."],
], widths=[2.8, 2.8, 6.0, 5.0], size=9)

# ---------------- Appendix
h(d, "Appendix: traceability from evidence to the final build")
table(d, ["Req.", "D1B evidence", "D2 theme", "D3/D4 feature", "D5B result", "D6 change"], [
    ["R1", "F-08, G-07, H-11, H-12", "T1", "Named marker on the live view; MAIN WASH / SOFTENER choice", "Partly met", "C01, C02, C14"],
    ["R2", "F-12, H-15 (page-one vs lookup)", "T5", "One step per screen; Next and Back", "Not met", "C06, C07, C10"],
    ["R3", "F overfill; H-05, H-06; H-12", "T4", "\"Full to here\" line; SOFTENER error; cautions", "Partly met", "C03, C05, C16"],
    ["R4", "F-03, H-08, H-14, F-07", "T2, T3", "\"Normal\" tags; \"Is this normal?\"", "Not met", "C04, C11"],
    ["R5", "F-08, H-13", "T1, T2", "Words with symbols; contrast; English first, Urdu", "Partly met", "C14, C15 (zoom not built)"],
], widths=[1.1, 3.4, 1.6, 4.4, 2.0, 4.1], size=9)

os.makedirs(OUTDIR, exist_ok=True)
d.save(OUT)
print("saved", OUT)
