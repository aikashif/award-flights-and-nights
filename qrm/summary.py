"""Qualitative Research Methods (DS-C-001) summary -> PDF.

Run: python3 qrm/summary.py
Content lives in qrm/full/chNN*.py; each module defines add(chap, sub).
"""
import sys, pathlib, importlib
here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here.parent / "nism-vd"))
sys.path.insert(0, str(here / "full"))
from summary_lib import render

CH = []
def chap(n, title, marks, stars):
    CH.append({"n": n, "title": title, "marks": marks, "stars": stars, "subs": []})
def sub(title, stars, body):
    CH[-1]["subs"].append({"t": title, "s": stars, "b": body})

for m in sorted(p.stem for p in (here / "full").glob("ch*.py")):
    importlib.import_module(m).add(chap, sub)

render(CH,
  eyebrow="O.P. Jindal Global University · PhD · DS-C-001 Qualitative Research Methods · End-term (answer any 3 of 4 essays, 30 marks, closed book)",
  title="Qualitative Research Methods Summary",
  lead="Every slide of your qualitative research decks — including slides that are only diagrams or pictures — explained from zero, plus an analysis of the Spring 2024 end-term paper. {n} subtopics. Each starts with 'In plain words', then tables, steps, examples and exam traps. The exam asks 10-mark essays, so the last chapter gives ready essay plans.",
  foot="Sources: your DS-C-001 decks (Session 1 introduction; Problem, Introduction &amp; Literature Review; RG–RP–RQ–RO; Research Designs; Sampling &amp; Ethics; Qualitative Research Methods; Qualitative Research Analysis; Qualitative Data Analysis; Qualitative Writing) and the Spring 2024 end-term paper. Lines marked 'Added' give short standard context (e.g. Braun &amp; Clarke, Ritchie &amp; Spencer, Lincoln &amp; Guba) that the slides assume.",
  html_name="../qrm/qrm-summary.html", pdf_name="../qrm/QRM-Summary.pdf", footer_label="Qualitative Research Methods · Summary")
