from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(6, "Ethnography", "Qualitative Research Methods deck", 5)
    sub("Structure of a qualitative study; branches of research methods", 4,
      K("Five branches of research methods: quantitative · qualitative · mixed · experimental (cause–effect) · observational (watching without interference)") +
      F("Structure of a qualitative study: 1. research question → 2. data collection (interviews, observation) → 3. thematic analysis → 4. interpretation → 5. conclusion"))
    sub("What ethnography is and where it came from", 5,
      P("<b>In plain words:</b> ethnography = living among a group for a long time, watching and taking part, to understand their culture, practices and beliefs from the inside.") +
      T(["Figure","Contribution"],
        [["<b>Bronisław Malinowski</b>","'Father of modern ethnography'; Trobriand Islands; participant observation and holistic understanding; <i>Argonauts of the Western Pacific</i> (1922) — long-term engagement"],
         ["<b>Franz Boas</b>","'Father of American anthropology'; cultural relativism, historical particularism; fieldwork and full cultural description"],
         ["<b>Chicago School</b> (1920s–30s): Robert Park, Everett Hughes","Applied ethnography to urban issues (immigration, homelessness); moved it into sociology"]]) +
      K("Reading: Ryan (2017) 'An introduction to the origins, history and principles of ethnography'; lateral reading: Anna Tsing, <i>Friction: An Ethnography of Global Connection</i>"))
    sub("Where ethnography fits and where it doesn't", 5,
      T(["Applicable","Why"],
        [["Anthropology, sociology","Foundational — participant observation"],["Education","Classroom dynamics, teaching (Hammersley &amp; Atkinson 2007)"],
         ["Healthcare","Clinical environments, patient–provider interaction (Baker et al. 2016)"],["Public policy","How policies affect people on the ground (Lipsky 2010 — street-level bureaucracy)"],
         ["UX research","Real use of technology (Salvador et al. 1999)"]]) +
      T(["Not suitable","Why"],
        [["Quantitative studies","No statistical generalisation"],["Highly controlled experiments","Too much variability"],["Large-scale surveys","Trends need many respondents"],
         ["Time-sensitive research","Needs long engagement"],["Sensitive/confidential settings","Immersion threatens privacy"]]))
    sub("Steps in conducting ethnography", 5,
      F("1. Define the research question (what to explore in the cultural context)\n2. Select the field site (accessible community)\n3. Gain access and build relationships (gatekeepers, rapport, trust)\n4. Collect data (participant observation, interviews, focus groups)\n5. Field notes and reflexivity\n6. Analyse thematically (patterns and insights)\n7. Report as narrative with <b>thick description</b>") +
      T(["Dos","Don'ts"],
        [["Build trust","Don't rush"],["Be reflexive","Don't impose your views"],["Use multiple data sources","Don't neglect context (social, cultural, political)"],["Keep ethical standards (consent, privacy)","Don't ignore participants' feedback"]]))
    sub("Coding in ethnography: open, axial, selective", 5,
      T(["Level","What happens","Example: community gatherings"],
        [["<b>Open coding</b>","Break raw data into parts; label segments with codes; no preset categories","'family interactions', 'celebration', 'cultural rituals'"],
         ["<b>Axial coding</b>","Relate codes; connect categories and subcategories","Link 'community support' with 'family interactions'"],
         ["<b>Selective coding</b>","Find the <b>core category</b> and integrate everything around it","'Community resilience'"]]) +
      K("Iterative, not linear — revisit earlier stages","Descriptive codes (summarise) vs interpretive codes (deeper meaning)",
        "Origin (Added): Strauss &amp; Corbin's grounded theory coding"))
    sub("Validity and reliability in ethnography", 5,
      T(["Aspect","Meaning","Validity strategies","Reliability strategies"],
        [["Internal validity","Truth of findings for context and participants","Triangulation, member checking, thick description","Clear methodology, prolonged engagement"],
         ["External validity (transferability)","Applies to other contexts","Thick description, purposive sampling","Reflexivity (disclose bias)"],
         ["Reliability (dependability)","Consistency over time and researchers","Audit trail, code–recode","Triangulation, peer debriefing"],
         ["Construct validity","Captures the concepts studied","Established concepts, multiple perspectives","Consistent collection and interpretation"],
         ["Ecological validity","Reflects real-world behaviour","Naturalistic observation, long-term engagement","Repeated observations"],
         ["Ethical validity","Respects rights and well-being","Informed consent, cultural sensitivity","Transparency, reflexivity"]]))
    sub("Ethnography examples", 4,
      K("<b>Law</b>: courtroom observation — how judges' behaviour and cultural norms shape outcomes; systemic bias",
        "<b>Behavioural science</b>: community norms and health behaviour → tailored public health interventions",
        "<b>Public policy</b>: observing staff–beneficiary interactions in social programmes → barriers to access"))
