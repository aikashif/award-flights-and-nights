from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(4, "Qualitative Research, Ethnography, Objectivity vs Subjectivity", "Session 7", 5)
    sub("Session plan", 3,
      T(["Item","Detail"],
        [["Session","Experiential Learning Session 2: Social Research Methods"],
         ["Objective","Methods of qualitative research, issues of ethics and the researcher's role; activities inside and outside class"],
         ["Subtopics","Qualitative research; objectivity vs subjectivity"],["Pedagogy","Lecture, discussion, activity"]]))
    sub("Quantitative vs qualitative research", 5,
      P("<b>In plain words:</b> quantitative research <b>measures and counts</b>; qualitative research <b>understands and interprets</b> meanings, experiences and motives.") +
      T(["","Quantitative","Qualitative"],
        [["Data","Numerical, measurable","Non-numerical: text, images, observations"],
         ["Aim","Objectivity; remove subjectivity","Understand the subject's perspective; subjective judgement accepted"],
         ["Purpose","Test hypotheses, predict, examine relationships between variables, generalise","Explore complex phenomena, <b>generate</b> hypotheses, understand context"],
         ["Questions","How many? How much? To what extent?","<b>Why?</b> and <b>How?</b>"],
         ["Collection","Structured: surveys, experiments, observation with set variables","Interviews, focus groups, observation, open-ended questions"],
         ["Analysis","Statistics: regression, t-tests, ANOVA","Content analysis, thematic analysis, constant comparative analysis"],
         ["Findings","Generalisable to larger populations (with proper sampling)","Context-specific; hard to generalise"],
         ["Output","Precise numbers; charts, graphs, tables","Rich, in-depth insight; text, quotes, narratives"],
         ["Design","Structured, fixed variables and hypotheses","Flexible; evolves as the study goes on"],
         ["Fields","Economics, natural sciences, psychology (statistical modelling)","Anthropology, sociology, social sciences (behaviour and culture)"]]) +
      K("Qualitative asks questions that can't easily become numbers; uses in-depth interviews and participant observation; interviews are less structured and go deeper"))
    sub("In-class exercise: 'Invisible Rules'", 3,
      K("Groups of 5–6; find three <b>unwritten rules</b> people follow, only by observing (no asking)",
        "Report: the rule · where seen · what happened when someone followed or broke it · your interpretation",
        "Link: these are Durkheim's non-material social facts; breaking them reveals them (Added: Garfinkel's breaching experiments)"))
    sub("Qualitative methods and their business use", 5,
      T(["Method","What","Examples","Notes"],
        [["<b>One-on-one interviews</b>","Talk to people in depth, face to face or phone, 30 min to 2+ hours","Why a product missed sales targets; personal healthcare experiences","Builds brand–customer relationships; leads to testimonials"],
         ["<b>Focus groups</b>","Group discussion to answer why, what, how","Reactions to a new product concept; how demographic groups react to ads","Group dynamics bring out ideas one-on-one misses; good for product–market fit"],
         ["<b>Ethnographic research</b>","Most in-depth observation of people in their natural setting","Workplace culture in a tech startup; traditions in a remote village","Must adapt to the setting (geography); slow, hard, depends on researcher's skill"]]))
    sub("Ethnography, culture and thick description", 5,
      P("<b>In plain words:</b> ethnography literally means <b>'writing culture'</b>. Researchers hang out, observe and record everyday social life to understand how people make sense of their lived reality.") +
      T(["Term","Meaning"],
        [["Culture","Built and interpreted by the researcher from a group's actions and words, practices and routines, hidden rules, rituals and ceremonies that make the group what it 'is'"],
         ["<b>Thick description</b>","Not long narrative, but written interpretation of the nuance, complexity and significance of people's actions (Added: Clifford Geertz's term)"],
         ["<b>Participant observation</b>","Researcher watches and listens as people act in everyday matters; routines, rituals and rules recorded and analysed"],
         ["Ethnographic techniques","Participant observation, interviews, focus groups, field notes, artefacts, document analysis"]]) +
      K("Example shown: <b>Sudhir Venkatesh</b>, <i>Gang Leader for a Day</i> (2008) — years of participant observation with a Chicago gang",
        "Use ethnography when the research question needs deep understanding of a social context or culture; interpretive perspective; exploring and describing",
        "Rule: <b>research questions dictate the method</b>"))
    sub("Qualitative research design and the five senses", 4,
      K("Design = how you plan and set up the study: research questions, setting, participants, micro and macro contexts — all interact and reflect the complexity and <b>intersectionality</b> of people (McCall 2005; Hill Collins 2000; Crenshaw 2019)") +
      T(["Sense","Business example"],
        [["Sight","How shoppers look at product displays"],["Smell","Reactions to scents in a fragrance shop"],["Touch","Handling fabrics to choose clothing"],
         ["Taste","Taste tests by demographic group"],["Hearing","Effect of background music on shopping and mood"]]))
    sub("Limitations of qualitative research", 4,
      T(["Limitation","Why"],
        [["Time-consuming","Long fieldwork and analysis"],["Hard to generalise","Open-ended; participants control content; opinions reflect personal taste (focus group on a product)"],
         ["Labour-intensive","Categorising, recording, transcribing"],["Researcher dependence","Results rest on the researcher's skill and judgement"]]))
    sub("Research ethics", 5,
      P("<b>In plain words:</b> ethics is about a <b>mutually respectful relationship</b> with the people you study.") +
      K("Informed consent","Confidentiality and privacy","Careful treatment of sensitive topics","Transparency in reporting",
        "Avoid coercion and undue influence","Watch power imbalances","Respect participants' rights","Cultural sensitivity","Consider the impact of the research"))
    sub("The sociological dilemma: objectivity vs subjectivity", 5,
      P("<b>In plain words:</b> sociologists study human beings while being part of the society they study. Can sociology be a detached science, or must it embrace human experience?") +
      T(["","Objectivity (positivist)","Subjectivity (interpretivist)"],
        [["Founders","Auguste Comte; advanced by Émile Durkheim","Max Weber's <b>Verstehen</b> (deep understanding)"],
         ["View","Society as a machine; social facts are 'things' like physics or biology","Insight over measurement: humans have consciousness, can't be studied like atoms"],
         ["Stance","Distance, neutrality, measurable facts","Closeness, interpretation, lived experience"],
         ["Methods","Surveys, questionnaires, statistics, census data, controlled experiments, structured observation","Participant observation, ethnography, unstructured open interviews, personal diaries, letters, narratives"]]) +
      T(["Modern synthesis","Meaning"],
        [["<b>Reflexivity</b>","Researcher openly states biases and positionality"],
         ["<b>Triangulation</b>","Combine quantitative and qualitative methods for a full picture"],
         ["Weber's compromise","<b>Value relevance</b> (pick a topic by your values) + <b>value freedom</b> (unbiased rigour when collecting and analysing data)"]]))
