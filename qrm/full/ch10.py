from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(10, "Analysis as a Process (Miles &amp; Huberman), Gioia Method, and Writing Up", "QDA + Qualitative Writing decks", 5)
    sub("Three components of qualitative data analysis (Miles &amp; Huberman)", 5,
      T(["Component","Meaning","Example"],
        [["<b>Data condensation</b> (reduction)","Select, focus, simplify, abstract, transform raw data (transcripts, field notes) without losing key meaning — summarising, coding, categorising","'Online PhD coursework is convenient but isolating' → Convenience (+), Isolation (−); workplace satisfaction → 'management support', 'peer relationships', 'work-life balance'"],
         ["<b>Data display</b>","Organise condensed data visually — matrices, charts, networks","Matrix: rows = respondents, columns = themes (Student A: flexibility / isolation; B: accessibility / low interaction; C: time-saving / tech issues)"],
         ["<b>Conclusion drawing and verification</b>","Interpret patterns, themes, relationships; verify by re-checking, cross-checking, alternative explanations","'Flexibility valued but interaction lacking' → online education needs hybrid engagement; verify by cross-checking respondents, literature, member checking, triangulation"]]) +
      F("RAW DATA → [condensation] → CODES → CATEGORIES → THEMES → [display] → MATRICES / DIAGRAMS / TABLES → [conclusion &amp; verification] → INSIGHTS + VALIDATED FINDINGS\n'Students feel online classes are flexible but lack interaction' → codes [Flexibility] [Lack of interaction] → Theme 1 Benefits; Theme 2 Challenges (interaction gap)") +
      K("Lessons: analysis is <b>integrated</b> (design, collection, coding, display, verification together); systematic methods add transparency; stay responsive to evidence (not mechanical); reflect on how your understanding changed; methodological competence is ongoing practice"))
    sub("The Gioia methodology (Gioia, Corley &amp; Hamilton 2013)", 5,
      P("<b>In plain words:</b> a systematic inductive method that moves from participants' own words (1st-order) to researcher themes (2nd-order) to big theoretical dimensions — shown in a 'data structure' diagram. Aim: <b>build new concepts or theory</b>, not just describe.") +
      F("1. Data collection: rich data (semi-structured interviews, focus groups, documents); anonymity; verbatim transcripts — e.g. 25 interviews with social entrepreneurs\n2. <b>1st-order concepts</b> (informant-centric): participants' words, no interpretation — 'we help each other because no one else will' → mutual dependence; 'I can't trust outsiders' → outsider distrust\n3. <b>2nd-order themes</b> (researcher-centric): patterns → community-based trust networks\n4. <b>Aggregate dimensions</b>: trust networks + shared goals + collective identity → Collaborative Social Capital Formation\n5. <b>Data structure diagram</b>: 1st-order → 2nd-order → aggregate") +
      K("Best for exploratory theory-building with rich data and transparency between voices and abstraction — e.g. NGOs building trust with rural communities; identity in remote work; digital inclusion; artists' 'cultural resistance'; museum curators' narrative identity",
        "Source: <i>Organizational Research Methods</i> 16(1): 15–31"))
    sub("Steps from analysis to writing", 4,
      T(["Step","What to do"],
        [["Data familiarisation","Read many times; note impressions"],["Data coding","Build a coding scheme; NVivo / ATLAS.ti"],["Theme identification","Group codes; relate themes"],
         ["Theme analysis and interpretation","Analyse each theme against RQs and theory"],["Writing the analysis","Coherent narrative; clear language; claims backed by quotes"],
         ["Writing the discussion","Implications; link to literature; limitations"],["Writing the conclusion","Key findings; contributions; future research"]]))
    sub("Structure of a thesis/report and the final chapter", 5,
      T(["Chapter","Purpose"],
        [["1 Introduction","Context, background, significance, aim, structure"],["2 Literature review and theoretical framework","Prior work, gap, theoretical lens"],
         ["3 Methodology","Design, instruments, analysis"],["4 Analysis and results","Findings"],["5 Discussion","Findings vs theory and literature"],
         ["6 Conclusion and recommendations","Contribution, future directions"],["References, appendices",""]]) +
      T(["Final-chapter part","Contents","Example (digital literacy and rural women)"],
        [["Summary","Problem, objectives, design, major findings per RQ, theory used","Digital literacy raised confidence and governance participation (Empowerment Theory, Kabeer 1999); patriarchy and cost limited inclusion"],
         ["<b>Contribution</b>","Theoretical · empirical · methodological · practical/policy","Extends Empowerment Theory with digital capability; evidence from 12 states; PLS-SEM + narrative inquiry; inputs to Digital India, Skill India"],
         ["Limitations","Methodological, data, theoretical, scope","Selected states; cross-sectional; self-report (social desirability); one theory"],
         ["Recommendations and future research","Policy, practice, academic, theoretical, future directions","Community mentors; mobile micro-learning; longitudinal design; add Capability Approach (Sen 1999); cross-country comparison"]]))
    sub("Concept map: design of a qualitative study and four major approaches", 5,
      F("Five-step design (2024 Q2): 1. Formulate the problem statement · 2. Formulate the research purpose · 3. Select sample and collect data (interviews: highly structured / semi-structured / unstructured; observation: complete observer ↔ active participant; documents/artefacts) · 4. Analyse data (thematic analysis) · 5. Write up findings") +
      T(["Approach","Purpose","Data","Analysis / output"],
        [["<b>Phenomenology</b>","Describe the essence of a lived experience","In-depth interviews with ~5–25 people who experienced it; <b>bracketing</b> of researcher's assumptions","Significant statements → meanings → essence; rich description of essential structures"],
         ["<b>Ethnography</b>","Describe a culture-sharing group","Participant observation, interviews, field notes; fieldwork","Holistic description; cultural themes"],
         ["<b>Case study</b>","In-depth study of bounded case(s)","Multiple sources (interviews, documents, observation)","Rich description of the case; types: intrinsic, instrumental, collective (Stake — Added)"],
         ["<b>Grounded theory</b>","Generate a theory (induction)","Interviews; theoretical sampling to saturation","Open → axial → selective coding; constant comparison; theory presentation"]]) +
      K("Validity &amp; reliability strategies on the map: member checks, triangulation, peer review, audit trail, researcher reflexivity, prolonged engagement, thick description (transferability), multi-site designs, modal comparisons, reader–user generalisability"))
