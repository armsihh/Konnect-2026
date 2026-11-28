import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from d6lib import *

OUT = os.path.join(OUTDIR, "B05-D6-Konnect_Team_Handoff.docx")
d = new_doc()
footer(d, "CS3014 D6 · Team handoff · B05 Konnect (internal)")
p = d.add_paragraph(); r = p.add_run("D6 team handoff: what is done and what is left"); r.bold = True; r.font.size = Pt(18)
para(d, "Prepared 29 Nov 2026. The task split below is a suggestion based on who did what in D3 to D5; swap freely.")

h(d, "1. Files")
table(d, ["File", "What it is", "State"], [
    ["Konnect repo: konnect-prototype.html (and site/index.html)", "Revised prototype, changes C01 to C17", "Done; browser-tested; needs a real-phone check and a push to GitHub"],
    ["Konnect repo: CHANGELOG.md, README.md, CONTEXT.md", "Change list and how to run (facilitator mode is now ?facilitator=1)", "Updated"],
    ["B05-D6-Konnect_PartA.docx", "Part A: revised prototype, iteration log, impact analysis, AI-use note", "Draft; open items listed on its first page"],
    ["B05-D6-Konnect_PartB_Final_Report.docx", "Part B report in the brief's six sections", "Draft; [TEAM] items inside"],
    ["B05-D6-Konnect_Demo_and_Viva_Prep.docx", "Demo set-up and script, backup video plan, Q&A bank, viva focus per member", "Working document"],
    ["B05-D6-Konnect_Reflection_Prompts.docx", "Prompts per member for the individual reflection", "Prompts only; each member writes their own"],
], widths=[5.6, 6.0, 5.0], size=9)

h(d, "2. Tasks")
table(d, ["#", "Task", "Suggested owner", "Done"], [
    ["1", "Push the repo and paste the GitHub Pages link into Part A 1.1.", "{AT}", "☐"],
    ["2", "At the machine: photograph the panel (Power and Start symbols), the tray and the maximum mark inside the drum. Tell whoever edits the app where the mark is and what the button symbols are, so the Step 3, 4 and 6 wording can be made exact.", "{AF} (machine at their home) or {AT}", "☐"],
    ["3", "Real-phone check of the D6 build over HTTPS (Part A 1.4 table), plus one keyboard run and one TalkBack or NVDA run.", "{WS}", "☐"],
    ["4", "Native Urdu check of all Urdu strings; list corrections.", "{AF}", "☐"],
    ["5", "Decide whether to run one or two unscripted verification sessions on the D6 build (risk RD-09, the instructor's guidance on simulated sessions). If yes, use the D5B protocol and record results honestly in the report's sections 5 and 6.", "Whole team", "☐"],
    ["6", "Review the impact analysis (Part A 3.2, 3.3), confirm RD-04, RD-17, RD-19 facts, and sign Part A 3.4.", "Each member", "☐"],
    ["7", "Complete both AI-use notes with what each member changed or verified.", "Each member", "☐"],
    ["8", "Read the report against D1 to D5 and fix anything that does not match; update section 5's risk paragraph after task 6.", "{MZ}", "☐"],
    ["9", "Print A3 photos for the demo (demo option A); rehearse the 6-minute script twice; assign roles.", "Whole team", "☐"],
    ["10", "Record the backup video B05-D6-Konnect.mp4 with captions.", "[TEAM]", "☐"],
    ["11", "Write your own reflection.", "Each member", "☐"],
    ["12", "Name every file as TeamNo-D6-TeamName (e.g. B05-D6-Konnect.pdf; check whether part suffixes are allowed) and export PDFs.", "[TEAM]", "☐"],
], widths=[0.8, 10.4, 3.6, 1.2], size=9)

h(d, "3. Things not to change without checking")
bullets(d, [
    "Every number in the report comes from D1 to D5. If you change one, change it at the source too.",
    "Keep the iteration-log IDs (C01 to C17) the same in the code, CHANGELOG and Part A.",
    "Do not describe recognition as real or the D6 changes as user-tested unless that has been done.",
    "Keep the limitation that the D5B sessions followed AI-drafted scripts (D5B 4.1); the report rests on that evidence.",
])
os.makedirs(OUTDIR, exist_ok=True)
d.save(OUT)
print("saved", OUT)
