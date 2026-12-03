from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(2, "Ontology, Epistemology, Axiology & Methodology", "Philosophical foundations", 4)
    sub("Philosophical foundations of research", 5,
      P("<b>In plain words:</b> before choosing a method, every researcher holds beliefs about <b>what is real</b> (ontology), <b>how we can know it</b> (epistemology), and <b>what role values play</b> (axiology). These decide the <b>methodology</b>, which decides the <b>methods</b>.") +
      F("Ontological, epistemological, axiological &amp; methodological foundations form the base for all types of research\n(Guba &amp; Lincoln 1994; Creswell 1998; Creswell et al. 2007; Patton 2002; Savage 2006)\nSequence: Ontology + Epistemology → Methodology → Method"))
    sub("Ontology", 5,
      K("Ontology = study of the <b>nature of reality</b>: what exists? is reality single and objective, or multiple and constructed?",
        "Ontological assumptions are among the most important building blocks of our worldview — so basic we rarely question them — hence central to research in any discipline (Stahl 2007 and others)"))
    sub("Epistemology", 5,
      K("Epistemology addresses <b>how we come to know reality</b> and how researchers gain knowledge of the external world; the study of how knowledge is gained and the validity of claims to knowledge",
        "Questions: What is the <b>relationship between the knower and the known</b>? How do we know what we know? <b>What counts as knowledge?</b>"))
    sub("Axiology", 5,
      K("Axiology = the place of <b>values</b> in the research process; the theory of values",
        "Values are aspects of human behaviour that emerged in evolution and give us aims, goals and opinions that, through knowledge, direct our actions",
        "Link to ethics: axiology is where research ethics sits — whose values, which values, how they shape choices"))
    sub("Methodology and methods", 5,
      K("Methodology: what is the nature of the approach? Choices of methodology 'profoundly affect what one finds' (Kincheloe &amp; Berry 2004)",
        "Methodology is <b>determined by ontology, epistemology and axiology</b>. Even the most positivist quantitative researcher makes subjective choices (e.g. which statistic to apply)",
        "Methodological assumption: how the researcher goes about finding out what they believe can be known, based on prior epistemology",
        "<b>Methodology</b> = overall strategy and justification; <b>method</b> = specific tool (survey, interview)") +
      TRAP("Methodology ≠ method. Methodology is the logic; method is the technique."))
    sub("Quantitative vs qualitative paradigm (Creswell 1994)", 5,
      T(["Assumption","Question","Quantitative","Qualitative"],
        [["Ontological","What is the nature of reality?","Objective, singular, apart from the researcher","Subjective, multiple, as seen by participants"],
         ["Epistemological","Relationship of researcher to researched?","Researcher independent of the researched","Researcher interacts with the researched"],
         ["Axiological","Role of values?","Value-free, unbiased","Value-laden, biased"],
         ["Rhetorical","Language of research?","Formal, set definitions, impersonal voice, quantitative words","Informal, evolving decisions, personal voice, qualitative words"],
         ["Methodological","Process of research?","Deductive; cause and effect; static design, categories set before study; context-free; generalisation for prediction, explanation, understanding; accuracy via validity and reliability","Inductive; mutual shaping of factors; emerging design, categories found during research; context-bound; patterns and theories for understanding; accuracy via verification"]]))
    sub("Qualitative research and its designs", 4,
      F("'Not everything that can be counted counts, and not everything that counts can be counted.' — quote attributed to Albert Einstein on the slide (Added: often credited to William Bruce Cameron)") +
      K("Qualitative designs: in-depth interviews · focus groups · observation · projective techniques · ethnography · case studies · action research · grounded theory"))
    sub("Theory, theoretical framework, conceptual framework (Varpio et al. 2020)", 4,
      T(["Layer","Meaning"],
        [["<b>Theory</b>","Abstract description of relationships between ideas, statements, concepts that helps us understand the world"],
         ["<b>Theoretical framework</b>","Researcher-built structure explaining concepts and premises from the theory(ies) that ground the study — 'How does this theory shape the study?'"],
         ["<b>Conceptual framework</b>","Researcher-built, logically developed argument justifying the study; shapes design — 'Why is this research important? How does it add knowledge?'"]]) +
      T(["Objectivist deductive","Subjectivist inductive"],
        [["Refine theory through hypothesis testing; theory chosen and operationalised to create a framework; conceptual framework fixed before data collection; hypothesis generation, testing, falsification","Develop or refine theory from data; tentative framework refined as data come in; conceptual framework evolves with new insights; theory shapes ways of seeing (describe it)"]]) +
      K("Source: Varpio, Paradis, Uijtdehaage &amp; Young (2020), <i>Academic Medicine</i> 95(7): 989–994"))
