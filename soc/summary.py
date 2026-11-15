"""Sociology (JGU end-term) summary from 11 lecture decks -> PDF.

Run: python3 soc/summary.py
Content lives in soc/full/chNN*.py; each module defines add(chap, sub).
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
  eyebrow="JGU · Sociology end-term · Durkheim · Marx · Weber · Qualitative research · Caste, class, race, gender · Political economy · Technology, AI, ethics",
  title="Sociology End-Term Summary",
  lead="Every slide of your 11 lecture decks — including the slides that are only pictures or diagrams — explained from zero. {n} subtopics. Each starts with 'In plain words', then tables, key quotes, examples and exam traps. Stars show how likely a topic is to be examined (core theory and comparisons score highest).",
  foot="Sources: your 11 lecture decks (Durkheim, Karl Marx, Weber 2026, Qualitative Research Class 1, Caste–Class–Mobility, Sociology of Race, Gender &amp; Sexism at Work, Political Economy–Globalization–Transnationalism, Society and Technology, AI–Labour–Stratification, Ethics). Readings named on the slides: Fulcher &amp; Scott (2003) Sociology; Ritzer &amp; Goodman (2003) Sociological Theory. Lines marked 'Added' give short context the slides assume.",
  html_name="../soc/sociology-summary.html", pdf_name="../soc/Sociology-End-Term-Summary.pdf", footer_label="Sociology · End-Term Summary")
