from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(1, "What Qualitative Research Is: Definition, Philosophy, Ethics", "Session 1", 5)
    sub("Definition", 5,
      P("<b>In plain words:</b> qualitative research tries to <b>understand meaning</b> — how people experience and make sense of a social or human problem — by studying them in their <b>natural setting</b>, using words, stories and observations instead of numbers.") +
      F("Qualitative research = 'a research methodology that explores and understands the meaning individuals or groups ascribe to a social or human problem' (Added: Creswell)\nIt is a <b>naturalistic inquiry</b> seeking in-depth understanding of individuals or groups in their natural setting") +
      K("Course taught by Shantanu Trivedi, PhD (slides reuse a title from Prof. Mark Tranmer's research training programme)",
        "Light opener: PhD jokes ('Permanent Head Damage') — doctoral research needs resilience"))
    sub("Key characteristics", 5,
      T(["Characteristic","Meaning"],
        [["<b>Exploratory</b>","Discovers new insights and perspectives"],["<b>Inductive</b>","Builds theory from data instead of testing hypotheses"],
         ["<b>Subjective interpretation</b>","Focus on meanings, concepts and definitions participants give their experiences"],
         ["<b>Contextual</b>","Meaning shaped by social, cultural, historical context"],["<b>Flexible / emergent</b>","Design can change as the study goes on"],
         ["<b>Rich, descriptive data</b>","Detailed, in-depth insight"],["Researcher as instrument (Added)","Researcher collects and interprets the data personally"]]) +
      K("Scope: social sciences (sociology, anthropology, psychology, education, communication), humanities (history, literature, philosophy), business (marketing, OB, HR), health (nursing, medicine, public health)"))
    sub("Qualitative vs quantitative", 5,
      T(["Aspect","Qualitative","Quantitative"],
        [["Purpose","Explore and understand complex experiences","Quantify variables, test hypotheses, find relationships"],
         ["Data","Words, images, videos","Numbers for statistics"],["Methods","Interviews, focus groups, case studies, ethnography","Surveys, experiments, longitudinal studies, modelling"],
         ["Analysis","Thematic, narrative, discourse analysis","Correlation, regression, ANOVA"],["Outcome","Deep understanding, theory, rich description","Generalisable findings, significance, hypothesis validation"],
         ["Results","Subjective, context-specific, non-generalisable","Objective, generalisable, predictive"],["Design","Flexible, evolving","Structured, predefined"],
         ["Sample","Small, non-representative; purposive/theoretical","Large, representative; random/stratified"],["Researcher","Active participant in the setting","Detached"],
         ["Example","In-depth interviews with customers about feelings on a new product","Survey of 1,000 customers rating satisfaction 1–10"]]))
    sub("Research philosophy and the research onion", 5,
      P("<b>In plain words:</b> research philosophy = the beliefs, assumptions and principles behind how you approach a study. Philosophy = <b>reality + knowledge + value</b> (ontology + epistemology + axiology).") +
      T(["Onion layer (Saunders)","Options"],
        [["Philosophy","Positivism · interpretivism · pragmatism"],["Approach","Deduction · abduction · induction"],["Methodological choice","Quantitative · qualitative · mixed method"],
         ["Strategy","Experiment, survey, archival research, case study, ethnography, action research, grounded theory, narrative inquiry"],
         ["Time horizon","Cross-sectional · longitudinal"],["Techniques and procedures","Data collection and analysis"]]) +
      K("Qualitative research usually = <b>interpretivism + induction</b>; pragmatism often underlies mixed methods"))
    sub("Ethics in qualitative research", 5,
      K("Data are personal and sensitive → protect dignity, rights, well-being",
        "<b>Informed consent</b>: purpose, procedures, risks; voluntary; revocable any time",
        "<b>Confidentiality and anonymity</b>: protect identities; anonymise where possible",
        "<b>Respect</b>: autonomy, dignity, cultural values; no coercion or undue influence",
        "<b>Avoid harm</b>: psychological, emotional, social; be sensitive to power and vulnerability",
        "<b>Reflexivity</b>: reflect on own biases, assumptions and effect of your presence"))
