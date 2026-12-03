from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(12, "Course Readings: Theory, Reading Papers, Grounded Theory, Discourse, Action Research", "Readings", 5)
    sub("What is theory? (Lee 2025, 'So, What is Theory?')", 5,
      P("<b>In plain words:</b> theory is not only a grand, finished model. It is the <b>product of theorising</b>, which produces four kinds of outcomes on a continuum — concepts, principles, models and theories. A PhD moves you from knowledge <b>consumer</b> to knowledge <b>broker</b> by contributing to theory.") +
      T(["Definition","Author"],
        [["Theory from Greek <i>theoria</i> — to see, observe, contemplate",""],["'Logically interconnected sets of propositions from which empirical regularities can be derived' (testability)","Merton 1967"],
         ["'Ordered set of assertions about a generic behaviour… across a broad range of instances' (generalisability)","Sutherland 1975"],
         ["'Attempt of man to model some aspect of the real world'","Dubin 1978"],["Statement of relations among concepts within boundary assumptions","Bacharach 1989"],
         ["Explains what, how, why; boundary conditions who, where, when","Whetten 1989"]]) +
      T(["Outcome of theorising","Meaning"],
        [["<b>Concept</b>","Mental construct representing an object/phenomenon; foundation"],["<b>Principle</b>","Rule linking concepts; propositions follow, testable as true/false"],
         ["<b>Model</b>","Structured explanation of a phenomenon using concepts and principles; valid under stated assumptions"],["<b>Theory</b>","Model validated broadly — generalisable across contexts"]]) +
      T(["Approach to contribution","How"],
        [["<b>Theory-driven</b>","Test, extend, recontextualise established theories (new sectors, cultures, populations)"],
         ["<b>Phenomena-driven</b>","Define new concepts or principles from observed phenomena"],["<b>Review-driven</b>","Synthesise concepts and relationships across studies"]]) +
      K("Contributions = introducing, refining, expanding or replacing concepts, principles, models, theories","Use for 2026 A2: 'importance of underpinning theory'"))
    sub("What constitutes a theoretical contribution? (Corley &amp; Gioia 2011)", 5,
      T(["Dimension","Options"],
        [["<b>Originality</b>","<b>Incremental</b> (progressively advances understanding) vs <b>revelatory</b> (surprising, new way of seeing)"],
         ["<b>Utility</b>","<b>Scientific</b> (advances research, testable) vs <b>practical</b> (directly useful to managers/society)"]]) +
      K("Editors favour revelatory + scientifically useful (quadrant 1); call for theories with more <b>scope</b> — both scientific and practical utility",
        "<b>Prescience</b>: anticipating what we need to know — shaping the conversation on emerging problems",
        "Source: <i>Academy of Management Review</i> 36(1): 12–32"))
    sub("Why underpinning theory matters in doctoral research (2026 A2)", 5,
      L("Gives a <b>lens</b> to frame the problem and research questions (e.g. Diffusion of Innovations for digital learning)",
        "Links the gap to existing knowledge → shows <b>originality</b> and contribution (Corley &amp; Gioia)",
        "Guides design, sampling, interview guide, coding (deductive codes, framework analysis themes)",
        "Helps interpret findings and explain 'why', not just 'what'",
        "Lets you claim a <b>theoretical contribution</b>: extend, refine or challenge a theory (Lee)",
        "Sets boundary conditions (who, where, when) and supports transferability",
        "In grounded theory the theory is the <b>output</b> — but sensitising concepts still guide"))
    sub("How to read a paper (Keshav — three-pass method)", 4,
      T(["Pass","Time","Steps","Outcome"],
        [["1st","5–10 min","Read title, abstract, introduction; section headings; conclusions; glance at references","Answer the <b>five Cs</b>: Category, Context, Correctness, Contributions, Clarity"],
         ["2nd","Up to 1 hour","Read carefully, skip proofs; study figures (axes, error bars); note unread references","Summarise main thrust with evidence"],
         ["3rd","4–5 h (beginner), ~1 h (expert)","'Virtually re-implement' the paper; challenge every assumption","Reconstruct it from memory; find hidden assumptions, missing citations, flaws"]]) +
      K("Literature survey: Google Scholar → 3–5 recent papers → related-work sections → find shared citations and key authors → top venues → recent proceedings → iterate",
        "Writers: reviewers usually do only one pass → clear headings and abstract"))
    sub("Grounded theory and the constant comparative method (Kolb 2012)", 5,
      K("One of four common qualitative designs (with ethnography, case study, phenomenology); its distinct aim = <b>theory development</b>",
        "Developed by Glaser &amp; Strauss; theory emerges from data through multiple stages of collecting, refining, categorising",
        "Two core strategies: <b>constant comparisons</b> and <b>theoretical sampling</b>") +
      F("Constant comparative method — four stages (Glaser &amp; Strauss 1967, p.105)\n1. Comparing incidents applicable to each category\n2. Integrating categories and their properties\n3. Delimiting the theory\n4. Writing the theory\nCode and analyse at the same time; result: theory integrated, close to data, clear enough to test") +
      T(["Element","Point"],
        [["Data collection","Documents (corroborate), participant observation, interviewing; continue to saturation"],
         ["Analysis","Data reduction (select, simplify, abstract, transform — Miles &amp; Huberman); coding: open → axial (connect categories; inductive + deductive) → selective (core category)"],
         ["Theoretical sampling","Choose further cases to refine concepts: open coding — purposeful; axial — structured; selective — deliberate, until saturation"],
         ["Saturation","No new information; data redundant"],
         ["Trustworthiness","Reflexivity (researcher bias, reactivity), negative case analysis, triangulation, member checks, documentation, transferability; constant comparison + theoretical sampling themselves support validity"],
         ["Limitations","Labour-intensive; data management; credibility concerns; may not fit every question; analyse immediately after each interview"]]) +
      K("Versions (Added): Glaserian (classic, emergent), Straussian (systematic, open/axial/selective), Charmaz (constructivist)") +
      F("Example for 2026 B1: theory of how first-generation PhD students persist\nInitial purposive interviews (5) → open codes 'imposter feelings', 'peer WhatsApp support', 'supervisor silence' → memos → theoretical sampling of part-time and women scholars → axial: conditions (isolation) → strategies (peer networks) → consequences (persistence) → selective core category 'negotiated belonging' → saturation ≈ 25 interviews → write theory"))
    sub("Discourse analysis in journalism studies (Farkas 2023)", 4,
      K("Discourse analysis = umbrella of schools examining how humans <b>construct meaning, identity and cultural change</b>; shared premises, critical aim (describe and change the world)",
        "Process: compile an archive of texts (interviews, news, observation, policy, speeches, even surveys) → analyse construction of meaning, identity, power, antagonism, change — never in a vacuum",
        "<b>CDA</b> (Fairclough, Wodak; linguistics): discourse as language — 'the use of language seen as a form of social practice'",
        "<b>Discourse Theory</b> (Essex School: Laclau &amp; Mouffe; political philosophy): discourse as socio-political relations — 'any practice establishing a relation among elements'",
        "Differences small in practice (Torfing 2005)",
        "Journalism uses: war, sport, crime, referendums, immigration; <b>metajournalistic discourse</b> (Carlson 2016) — how journalists and others define what journalism is; Farkas studied fake news in Danish discourse",
        "Strength: puts power, antagonism, exclusion first (who defines 'good' journalism? who is 'us' vs 'other'?) · Challenge: no step-by-step method (Marttila 2016) — gives frameworks, not recipes",
        "Ethics: few for texts; interviews/observation need consent and care with sensitive data"))
    sub("Action research in health care (Meyer, BMJ)", 4,
      K("Barriers to using quantitative biomedical findings in practice → action research to find problems and solutions",
        "Style, not method; participatory, democratic, contributes to social science and change; feedback of findings; cycles; facilitator role",
        "Problems: participation can threaten; conflict; ethics negotiated throughout; hard to generalise; judge by learning",
        "Examples: clinical audit (Royal College of Physicians); lay participation in a London teaching hospital"))
