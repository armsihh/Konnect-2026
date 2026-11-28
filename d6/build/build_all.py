"""Build every D6 document.

  python d6/build/build_all.py

1. Word files with member names (from members.local.json) -> d6/out/  (git-ignored)
2. Markdown copies with initials only                    -> d6/docs/ (committed, for reading and for Claude)

Needs: python-docx (pip install python-docx) and, for step 2, pandoc on PATH.
Edit the gen_*.py scripts, not the markdown copies; then run this again.
"""
import os, subprocess, sys, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_D6 = os.path.abspath(os.path.join(HERE, ".."))
SCRIPTS = ["gen_partA.py", "gen_report.py", "gen_demo.py", "gen_handoff.py"]


def run_all(outdir, initials):
    env = dict(os.environ, D6_OUT=outdir)
    if initials:
        env["D6_INITIALS"] = "1"
    for s in SCRIPTS:
        subprocess.run([sys.executable, os.path.join(HERE, s)], check=True, env=env)


out = os.path.join(REPO_D6, "out")
run_all(out, initials=False)

if shutil.which("pandoc"):
    docs = os.path.join(REPO_D6, "docs")
    os.makedirs(docs, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        run_all(tmp, initials=True)
        for f in sorted(os.listdir(tmp)):
            if f.endswith(".docx"):
                md = os.path.join(docs, f[:-5] + ".md")
                subprocess.run(["pandoc", os.path.join(tmp, f), "-t", "gfm", "--wrap=none", "-o", md], check=True)
                body = open(md, encoding="utf-8").read()
                head = ("<!-- Generated from d6/build/" + "(gen_*.py) by build_all.py. Do not edit by hand; "
                        "edit the script and rebuild. Member names are shown as initials (MZ, AT, AF, WS). -->\n\n")
                open(md, "w", encoding="utf-8").write(head + body)
                print("markdown", md)
else:
    print("pandoc not found: skipped the markdown copies in d6/docs/")
