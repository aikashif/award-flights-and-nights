from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(9, "Qualitative Data Analysis: Coding and the Main Analytic Methods", "Qualitative Research Analysis deck · examined 2024", 5)
    sub("Coding: what it is and the three approaches", 5,
      P("<b>In plain words:</b> coding = attaching short labels to pieces of text (or images) so you can sort, compare and find patterns. A code is like a hashtag for a chunk of data.") +
      T(["Approach","How","Example"],
        [["<b>Deductive</b> (concept-driven)","Predefined codes from theory or earlier studies","Consumer study: 'customer satisfaction', 'product quality', 'service speed'"],
         ["<b>Inductive</b> (data-driven)","Codes emerge from the data","Online shopping interviews: 'ease of navigation', 'return policy clarity'"],
         ["<b>Combination</b>","Start deductive, add inductive codes","Most common in practice"]]))
    sub("Coding scheme, coding schedule, coding manual", 5,
      T(["Concept","Meaning","Example"],
        [["<b>Coding scheme</b>","Structured set of codes/labels for themes","'POS' positive feedback, 'NEG' negative feedback"],
         ["<b>Coding schedule</b>","Timeline and steps: initial review → first round of coding → second round (refine, patterns) → final review","Week 1 training; weeks 2–3 initial coding; week 4 review (e.g. 2 weeks coding + 1 week revision)"],
         ["<b>Coding manual</b> (codebook)","Guide for applying codes consistently: definitions, example excerpts, rules for use","'DEL' = delivery time; 'CST' = customer service — applies whenever participants mention staff interactions"]]) +
      TRAP("In content analysis a 'coding schedule' can also mean the coding sheet (Added: Bryman) — but your slides use it as the timeline."))
    sub("The coding process with an example (for the 2024 essay)", 5,
      F("Transcript extract (remote work): 'I can take my child to school and still log in by 9… but I never meet my team, so ideas stall.'\n1. Familiarise: read transcripts, note impressions\n2. Open (initial) coding: 'school run' · 'flexible start' · 'no face-to-face' · 'ideas stall'\n3. Group codes into categories (axial): Flexibility ← school run, flexible start ; Collaboration challenges ← no face-to-face, ideas stall\n4. Themes / core category (selective): 'Remote work trades personal control for collective creativity'\n5. Review with codebook; check across cases; memo-writing; member check\n6. Write up with quotes") +
      K("Code types: descriptive, in vivo (participant's own words), process, emotion, values, pattern (Added: Saldaña)",
        "Tools (Added): NVivo, ATLAS.ti, MAXQDA, manual colour-coding"))
    sub("Content analysis", 5,
      K("Systematic method that <b>quantifies</b> presence of words, themes, concepts; counts frequency; good for large text sets",
        "Applied to media, documents, communication",
        "Example: frequency of climate-change terms in newspapers; codes 'global warming', 'government policy', 'public opinion'",
        "Coding level: basic; themes pre-determined"))
    sub("Thematic analysis", 5,
      K("Identifies, analyses and interprets <b>patterns of meaning (themes)</b>; flexible; very widely used",
        "Used on interviews, focus groups, field notes",
        "Example: employees on remote work → codes grouped into 'flexibility', 'work-life balance', 'collaboration challenges'",
        "Coding: descriptive and interpretive — open coding then broader patterns",
        "Unlike content analysis: emphasises <b>meaning</b>, not counting") +
      F("Braun &amp; Clarke's six phases (Added — widely expected in answers)\n1. Familiarisation · 2. Generating initial codes · 3. Searching for themes · 4. Reviewing themes · 5. Defining and naming themes · 6. Producing the report"))
    sub("Grounded theory approach (GTA)", 5,
      K("Generates <b>theory from data</b>; <b>Barney Glaser and Anselm Strauss</b>, 1960s (<i>The Discovery of Grounded Theory</i>, 1967 — Added)",
        "<b>Inductive</b> — not testing hypotheses",
        "<b>Iterative</b> — collect and analyse together until <b>theoretical saturation</b>",
        "<b>Theoretical sampling</b> — choose participants by relevance to the emerging theory",
        "<b>Open → axial → selective coding</b> (Strauss &amp; Corbin version)",
        "Captures participants' lived experience and how they navigate reality",
        "<b>Constant comparison</b> and <b>memo-writing</b> (see Ch 11 reading)",
        "Difference: GTA is <b>explanatory</b> (builds theory), not just descriptive like thematic analysis"))
    sub("Discourse analysis and critical discourse analysis (CDA)", 5,
      P("<b>In plain words:</b> discourse analysis studies <b>how language is used</b> — in texts and talk — and how it creates meaning and social reality. CDA adds a focus on <b>power and ideology</b>.") +
      T(["","Discourse analysis","Critical discourse analysis"],
        [["Focus","Language, social context and meaning (verbal and non-verbal)","How discourse reflects, reinforces or challenges <b>power</b>"],
         ["Applications","Linguistics, sociology, political science (speeches, media), education (classroom talk)","Media narratives, social justice (marginalisation), policy language and ideology"]]) +
      F("Steps: 1. Define RQs · 2. Choose approach (language-in-use vs socio-political/CDA) · 3. Collect texts (interviews, speeches, articles) · 4. Contextualise (social, historical, cultural) · 5. Code · 6. Identify patterns · 7. Analyse language (vocabulary, grammar, metaphors, rhetoric) · 8. Interpret against RQs · 9. Summarise") +
      K("Example 1: political speech — rhetorical devices, framing of economic promises, emotional appeals; how speaker builds identity and authority",
        "Example 2: media on immigration — positive/negative word choices, statistics vs personal stories, how outlets construct narratives",
        "Added: Fairclough's three dimensions — text, discursive practice, social practice"))
    sub("Framework analysis (examined 2024)", 5,
      P("<b>In plain words:</b> a structured, step-by-step method that puts the data into a <b>matrix</b> — rows = cases (participants), columns = themes — so you can compare across people while keeping each person's context. Developed for <b>applied policy research</b> (Added: Ritchie &amp; Spencer, 1994, National Centre for Social Research).") +
      K("<b>Purpose</b>: manage large qualitative datasets systematically and transparently; answer applied/policy questions; compare within and between cases; combine deductive (pre-set) and inductive (emergent) themes; allow team analysis and audit trail") +
      F("Five stages\n1. <b>Familiarisation</b> — immerse in transcripts, note initial ideas\n2. <b>Identifying a thematic framework</b> — initial themes from familiarisation, research questions, prior issues\n3. <b>Indexing</b> — apply the framework to all data (code text segments)\n4. <b>Charting</b> — summarise data into the matrix (case × theme), keeping references to quotes\n5. <b>Mapping and interpretation</b> — find patterns, associations, typologies, explanations, recommendations") +
      T(["Example","Themes and process"],
        [["Women's experience of postnatal depression","Themes 'changes', 'causal explanations', 'dealing with PND', 'perceived impacts'; quotes indexed; matrix per woman; interrelations interpreted"],
         ["Mental health policy document","Framework 'access to services', 'stigma', 'funding', 'community support'; index sections; chart how each is addressed; judge gaps and biases"]]) +
      K("Added: Gale et al. (2013) expand it to seven stages — transcription, familiarisation, coding, developing the analytical framework, applying it, charting into the matrix, interpreting") +
      TRAP("Framework analysis ends in a <b>matrix (case × theme)</b> — that is the feature examiners want you to mention."))
    sub("Comparing analysis methods", 5,
      T(["Method","Focus","Application","Coding","Unique feature"],
        [["Content analysis","Frequency of words/themes","Media, documents","Basic, pre-set","Quantitative counting"],
         ["Thematic analysis","Themes and patterns","Interviews, focus groups","Descriptive + interpretive","Flexible; meaning"],
         ["Grounded theory","Theory from data","Social science, health, organisations","Open, axial, selective","Iterative theory-building"],
         ["Discourse analysis","Language in context","Media, talk, speeches","Interpretive","Language constructs reality"],
         ["CDA","Power and ideology","Media, politics, policy","Advanced interpretive","Inequality and power"],
         ["Narrative analysis","Structure of personal stories","Life stories","Structural","Plot, sequence, meaning of stories"],
         ["Documentary / policy analysis","Formal documents","Policies, reports","Content + interpretive","Assumptions and real impact"],
         ["Framework analysis","Case × theme matrix","Applied policy, health","Indexing + charting","Systematic, transparent"]]))
