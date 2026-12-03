from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(7, "Action Research and Participatory Action Research (PAR)", "Qualitative Research Methods deck + Meyer, MacDonald", 5)
    sub("Action research: definition and core elements (Meyer)", 5,
      P("<b>In plain words:</b> action research is research done <b>with and for</b> people, not <b>on</b> them, to solve a real problem and improve practice while producing knowledge.") +
      K("A <b>style</b> of research, not a specific method; first used in <b>1946 by Kurt Lewin</b> (intergroup relations, minority problems, US)",
        "Suited to identifying problems in (clinical) practice and developing solutions; usually uses qualitative methods (interviews, observation)",
        "Reading: Julienne Meyer, 'Using qualitative methods in health related action research' (<i>BMJ</i>, qualitative research in health care series)") +
      T(["Core element","Meaning"],
        [["<b>Participatory</b> character","Participants see the need for change and take an active role; researcher/researched boundary blurs; design negotiated; agreed ethical code; participation can be threatening and cause conflict"],
         ["<b>Democratic</b> impulse","Participants as equals; researcher as facilitator; findings fed back for validation; spirals of plan → act → observe → reflect → replan; needs strong interpersonal skills"],
         ["<b>Contribution to social science and social change</b>","Closes the theory–practice gap; uses practitioners' experience; practitioner-led research rising in Britain (NHS modernisation, clinical governance)"]]) +
      K("Health examples: Royal College of Physicians study on implementing clinical audit; partnerships between hospital staff and users; lay participation in care in a London teaching hospital (depth interviews, questionnaires, documents, participant observation)",
        "Judge success by <b>what was learned</b>, not only size of change; solutions emerge from the process; improves communication; gives practitioners ownership; challenges health hierarchies"))
    sub("Four types of action research", 5,
      T(["Type","Focus","Example"],
        [["<b>Experimental</b>","Test interventions in controlled settings","Teacher trials a flipped classroom, measures engagement and scores, refines"],
         ["<b>Organisational</b>","Systemic institutional problems, efficiency, culture","Hospital team redesigns workflow to cut waiting times"],
         ["<b>Professionalising</b>","Skills, ethics, standards via reflective practice","Social workers test a trauma-informed care protocol"],
         ["<b>Empowering</b>","Marginalised groups as co-researchers for social/political change","Rural community documents water scarcity to lobby policymakers"]]) +
      K("Added: typology from Hart &amp; Bond (1995), used by Meyer"))
    sub("Participatory Action Research (PAR): nature and roots (MacDonald)", 5,
      K("Democratic, equitable, liberating inquiry; participants involved in <b>all</b> phases; aims to understand <b>and</b> change; shared decision-making",
        "Philosophy: postmodern; multiple realities; objectivity seen as impossible; value-laden; morally committed to social change; rooted in <b>critical consciousness</b>",
        "Roots: Kurt Lewin's action research (1940s); <b>Paulo Freire</b>'s pedagogy of empowerment; international development, adult education, social movements",
        "Process: cyclical — fact-finding, action, reflection, further inquiry; decentralises power; participants are collaborators from design to dissemination",
        "Applications: health, education, agriculture, social work; social justice, empowerment, capacity building; MacDonald's own study of Aboriginal women's Pap smear experiences in rural First Nations communities",
        "Methods: focus groups, interviews in natural settings; values subjectivity and holism over prediction and control; challenges: balancing power, genuine participation",
        "Key authors: <b>Orlando Fals Borda</b> (<i>Action and Knowledge</i>, 1991); Kurt Lewin; <b>Reason &amp; Bradbury</b> (<i>Handbook of Action Research</i>, 2001)",
        "Reading: Cathy MacDonald, 'Understanding Participatory Action Research: A Qualitative Research Methodology Option'"))
    sub("Action research vs PAR", 5,
      T(["Aspect","Action research","PAR"],
        [["Definition","Solve immediate problems via plan–act–observe–reflect","Collaborative AR with affected/marginalised communities in every stage"],
         ["Focus","Problem-solving, improving practice","Empowerment, knowledge for social change"],
         ["Researcher","Central; guides and analyses","Co-participant, facilitator"],["Participants","Give data and feedback","Define problem, collect, analyse, act"],
         ["Objective","Practical solutions (education, health)","Address inequities, collective action"],["Collaboration","Limited","Deep, as equals"],
         ["Theory","Pragmatism","Critical theory, feminist theory, empowerment"],["Data","Surveys, interviews, observation, tests","Community discussions, participatory mapping, co-constructed interviews"],
         ["Ethics","Confidentiality, consent","Power imbalances, participant control, equitable sharing of results"],
         ["Examples","Teachers improve classroom strategy; hospital cuts waiting times","Community tackles water contamination; farmers and researchers address soil degradation"]]))
    sub("PAR applications, examples, dos and don'ts", 5,
      K("Applicable to conflict resolution and peacebuilding, organisational engagement and innovation, community art and urban planning") +
      T(["Field","Example"],
        [["Healthcare","Southern Fars, Iran: 25 health volunteers, two reflection–action cycles; community engagement rose from <b>4% to 36%</b> (BMC Public Health)"],
         ["Education","'Sample High School': students, teachers, families as co-researchers on discipline policy → improved interactions"],
         ["International relations","DR Congo: community capacity for conflict management and reconciliation (International Alert)"]]) +
      T(["Dos","Don'ts"],
        [["Foster collaboration — all voices","Don't impose solutions"],["Build trust","Don't rush (iterative)"],["Emphasise empowerment","Don't ignore power dynamics"],["Document progress","Don't neglect follow-up"]]) +
      T(["In PAR","Coding","Validity","Reliability"],
        [["Types","Open, axial, selective","Internal (true to experience), external (generalisable)","Internal (coders agree), external (replicable)"],
         ["Strategies","Mixed inductive–deductive; participants help code","Triangulation, member checks","Prolonged engagement, systematic collection"],
         ["Challenges","Subjective bias; managing diverse views","Scepticism about rigour","Observer bias; saturation hard"]]))
