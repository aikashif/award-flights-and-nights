from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(0, "Exam Pattern and How to Write a 10/15-Mark Essay", "read first", 5)
    sub("The two papers you have", 5,
      T(["","Spring 2024 end-term (DS-C-001)","Sample paper 2026"],
        [["Marks / time","30 marks, 3 hours, closed book","50 marks, 3 hours"],
         ["Format","Answer any <b>3 of 4</b> essays × 10 marks","Section A: 1 of 2 × 10 marks (~300 words) · Section B: 1 of 2 (~500 words) — 15 marks, or a case with 7 + 8 marks (paper shows 30 marks for B; expect more parts)"],
         ["Questions","Q1 Issues in collecting data through formal/informal interviews with individuals or groups · Q2 Steps of qualitative research design + coding process with examples · Q3 Qualitative tools for capturing human experience and how they differ · Q4 Purpose and process of framework analysis + data analysis","A1 Validity and reliability (rigour, trustworthiness) · A2 Flow of research + importance of underpinning theory · B1 Principles and stages of grounded theory with examples · B2 Case study of best/worst health systems — informal knowledge sharing: (a) evaluate participant observation, focus groups, interviews and how to sequence them (7) (b) data-collection protocol for one method: timeline, field notes, challenges and solutions (8)"]]) +
      P("<b>In plain words:</b> the exam asks <b>descriptive and applied essays</b> — define, explain steps, give examples, compare, and (in 2026) design a study for a case. Every answer needs <b>definitions + steps + an example + a critical point</b>."))
    sub("Topics to master (from both papers)", 5,
      T(["Topic","Asked","Chapter"],
        [["Data collection: interviews, focus groups, observation — issues and protocols","2024 Q1, Q3; 2026 B2","11"],["Qualitative design steps","2024 Q2","10, 11"],
         ["Coding (open/axial/selective; scheme, manual)","2024 Q2","6, 9"],["Framework analysis","2024 Q4","9"],["Validity, reliability, trustworthiness","2026 A1","5, 6"],
         ["Flow of research + underpinning theory","2026 A2","2, 3, 12"],["Grounded theory principles and stages","2026 B1","9, 12"],["Case-study design and method sequencing","2026 B2","11"]]))
    sub("Essay formula", 5,
      F("1. <b>Introduce</b>: define the key term (1–2 lines, cite the author: Glaser &amp; Strauss 1967; Lincoln &amp; Guba 1985; Ritchie &amp; Spencer 1994)\n2. <b>Explain</b>: principles / steps as numbered points with headings\n3. <b>Illustrate</b>: one running example (e.g. remote work, PhD students, health workers)\n4. <b>Evaluate</b>: strengths, limitations, how to address them (reflexivity, triangulation, member checking)\n5. <b>Conclude</b>: link back to the question") +
      K("300-word answer ≈ 4 short paragraphs or 6–8 points; 500-word ≈ 1.5 pages with a table or diagram",
        "Draw small diagrams: coding ladder, framework matrix, mixed-methods arrows, research onion") +
      TRAP("Don't write only definitions — 'discuss' and 'critically analyse' need examples and evaluation."))
