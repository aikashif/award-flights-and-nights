from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(11, "Data Collection Tools: Interviews, Focus Groups, Observation (exam essentials)", "2024 Q1, Q3 · 2026 B2", 5)
    sub("Tools for capturing human experience — overview", 5,
      P("<b>In plain words:</b> qualitative tools collect people's <b>words, actions and artefacts</b> to understand experience. The main ones are interviews, focus groups, observation, documents/visuals and narratives. (Slides list them; details below are standard texts — Added.)") +
      T(["Tool","Captures","Example","Differs because…"],
        [["In-depth (one-to-one) interview","Personal meaning, feelings, life history","Cancer survivors' experiences","Private, deep, individual voice"],
         ["Focus group (6–10)","Shared views, group norms, interaction","Reactions to an ad campaign","Group dynamics create data; less depth per person"],
         ["Participant / non-participant observation","What people actually do in context","Classroom or ward routines","Behaviour, not self-report"],
         ["Ethnography","Culture over time","Village rituals","Long immersion, many tools"],
         ["Documents, artefacts, diaries","Recorded meanings, policies, private reflection","Patient diaries; policy texts","No researcher influence at creation"],
         ["Visual methods / photo-elicitation","Emotion, unspoken meaning","Adolescents' mental-health photos","Image prompts talk"],
         ["Narrative / life history","Stories over time","Refugee students' life stories","Sequence and plot of a life"],
         ["Projective techniques","Hidden attitudes","Sentence completion","Indirect"]]))
    sub("Interviews: types and conduct", 5,
      T(["Type","Feature","Use"],
        [["Structured (formal)","Fixed questions and order","Comparable answers; little depth"],["Semi-structured","Guide with probes; flexible order","Most common in PhD research"],
         ["Unstructured / informal","Conversation; follows participant","Ethnography, life history"],["Group interview / focus group","Moderator, 6–10 people","Interaction and shared views"]]) +
      F("Process: interview guide (from RQs) → pilot → sampling and access → consent → build rapport → open questions + probes → record and take notes → transcribe verbatim → member check")) 
    sub("Issues in collecting data through interviews (2024 Q1)", 5,
      T(["Issue","Explanation","How to handle"],
        [["Access and gatekeepers","Hard to reach people; gatekeepers filter","Multiple routes, snowballing, trust-building"],
         ["Rapport and trust","Participants guarded","Time, empathy, neutral venue, explain purpose"],
         ["Power imbalance","Researcher seen as authority; elite interviews reverse it","Reflexivity, participant control, neutral setting"],
         ["Interviewer bias / leading questions","Researcher shapes answers","Open, neutral questions; pilot; guide"],
         ["Social desirability","People say what sounds good","Assure confidentiality, indirect questions, triangulate"],
         ["Recall problems","Memory errors","Prompts, documents, diaries"],
         ["Language and culture","Meaning lost in translation","Local language, trained interpreters, back-translation"],
         ["Sensitive topics and emotional harm","Distress","Right to skip/stop, referral, debrief"],
         ["Confidentiality and consent","Identifiable quotes","Pseudonyms, secure storage, informed consent"],
         ["Recording and transcription","Equipment, time, accuracy","Backup devices, verbatim transcripts"],
         ["Informal interviews","Unplanned, not recorded, consent unclear","Field notes soon after; retrospective consent rules"],
         ["Group-specific (focus groups)","Dominant voices, groupthink, conformity, confidentiality among members, scheduling","Skilled moderation, ground rules, round-robin, follow-up individual interviews"],
         ["Online interviews","Connectivity, rapport, privacy","Test tech; private space"]]))
    sub("Focus groups and observation", 5,
      T(["","Focus groups","Participant observation","Individual interviews"],
        [["Strengths","Interaction, shared norms, many views fast","Actual behaviour in context; tacit knowledge; informal practices","Depth, sensitive topics, personal meaning"],
         ["Limitations","Dominant voices, conformity, less depth, confidentiality","Time, access, observer effect (Hawthorne), ethics of covert roles, interpretation bias","Self-report, social desirability, recall, time-consuming"]]) +
      T(["Observer role (Gold — Added)","Meaning"],
        [["Complete participant","Fully involved, identity hidden (covert)"],["Participant-as-observer","Involved, identity known"],
         ["Observer-as-participant","Mainly observing, brief interaction"],["Complete observer","No interaction"]]))
    sub("Applying it: the 2026 health-system case study (B2)", 5,
      P("<b>Task:</b> case study of best and worst health care systems; RQ = informal knowledge-sharing networks and collaborative practices.") +
      K("Use a <b>multiple (collective) case study</b> — contrasting cases (Yin — Added)",
        "<b>Participant observation</b>: sees informal sharing (corridor talk, WhatsApp groups, handovers) that people don't report; limits — access, time, observer effect, patient confidentiality",
        "<b>Focus groups</b>: reveal shared norms and group dynamics of collaboration; limits — hierarchy (doctors vs nurses) silences juniors → separate groups by role",
        "<b>Individual interviews</b>: depth, sensitive issues (blame, conflict), individual network maps; limits — self-report",
        "<b>Sequence</b>: 1) observation first (map real networks, build rapport) → 2) interviews (explain what was seen, individual meaning) → 3) focus groups (test emerging themes, shared views) → integrate by triangulation in a case × theme matrix; cross-case comparison best vs worst") +
      F("Protocol for participant observation (B2b)\nWeeks 1–2: ethics approval, gatekeeper access, information sheets, consent; pilot observation\nWeeks 3–10: observe wards, handovers, meetings, break rooms — set shifts (day/night), 3–4 hours each\nField notes: date, time, setting, people (roles, coded), verbatim snippets, who shares what with whom, channels (talk, phone, notes), jotted notes → expanded within 24 h; separate <b>descriptive</b> vs <b>reflective</b> notes; sketches of network ties\nWeeks 11–12: member checks, exit, thank participants\nChallenges → solutions: access refused → senior sponsor; observer effect → prolonged engagement; patient privacy → no patient identifiers, observe staff spaces; busy staff → short informal chats; bias → reflexive journal, second observer; emotional stress → debriefing") +
      K("For interviews protocol instead: guide with 8–10 open questions and probes, 45–60 min, audio-recorded, transcribed, pseudonyms, timeline of 20–30 interviews to saturation"))
