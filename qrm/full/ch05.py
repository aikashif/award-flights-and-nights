from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(5, "Sampling, Saturation, Triangulation, Trustworthiness, Reflexivity", "Sampling & Ethics deck", 5)
    sub("Sampling in qualitative research", 5,
      P("<b>In plain words:</b> qualitative sampling picks a <b>small, information-rich</b> group to understand experiences deeply — not to generalise statistically. Size is usually decided by <b>saturation</b>.") +
      T(["Term","Meaning"],
        [["Population","Whole group of interest (the whole pot of soup)"],["Sample","Smaller group studied (a spoonful)"],["Sampling","Process of choosing the sample"],
         ["Sample space","All possible people/outcomes you could study (coin: heads, tails; school: all students)"]]))
    sub("Sampling techniques", 5,
      T(["Technique","When","Example"],
        [["<b>Purposive</b>","Specific characteristics/experiences matter","Long-term homeless people; immigrants of different backgrounds"],
         ["<b>Snowball</b>","Hard-to-reach or hidden population","Rare medical conditions via networks"],
         ["<b>Quota</b>","Represent set categories (age, gender, income)","Consumer preferences across age and income"],
         ["<b>Theoretical</b>","Grounded theory — pick people who can develop the emerging theory","Health workers' coping in a pandemic"],
         ["<b>Convenience</b>","Easy access","Students in the cafeteria"],["<b>Maximum variation</b>","Wide range of contexts","Immigrants by culture, stay, income"],
         ["<b>Homogeneous</b>","One subgroup in depth","First-generation college students"],["<b>Criterion</b>","Must meet set criteria","People recovered from a specific illness"]]))
    sub("Sample size and saturation", 5,
      T(["Factor affecting size","Effect"],
        [["Research question complexity","More complex → larger"],["Data saturation","Stop when no new insights"],["Nature of population","More diverse → larger"],
         ["Data collection method","Interviews need fewer than observation (richer data)"]]) +
      T(["Method","Typical size","Example"],
        [["Case study","1–10 cases","Leadership in five companies"],["Phenomenology","5–25","Cancer survivors"],["Grounded theory","20–60","Employee motivation theory"],
         ["Ethnography","30+ and long observation","Rituals in an indigenous community"],["Narrative","1–10","Refugee students' life stories"],["Focus groups","5–10 per group, 2–5 groups","Product preferences"]]) +
      F("Saturation approach: start with 5–10 → analyse alongside collection → expand if new themes appear → stop when none appear\nExample: work-from-home phenomenology — no new themes after 15 interviews → stop at 15"))
    sub("Triangulation", 5,
      P("<b>In plain words:</b> check findings from more than one angle so they are not biased by a single source or method — this raises credibility.") +
      T(["Type (Denzin — Added)","Meaning"],
        [["Method","Interviews + observation + documents"],["Data source","Different people, times, places"],["Investigator / researcher","Several researchers collect and analyse"],["Theory","Several theoretical lenses"]]) +
      K("Example: immigrants — interviews, daily-life observation, government immigration documents"))
    sub("Trustworthiness (Lincoln &amp; Guba — Added)", 5,
      T(["Criterion","Meaning","Quantitative parallel (Added)","How to achieve (Added)"],
        [["<b>Credibility</b>","Findings believable, reflect participants' experiences","Internal validity","<b>Member checking</b>, prolonged engagement, triangulation, peer debriefing"],
         ["<b>Transferability</b>","Can apply to other contexts","External validity","Thick description of context"],
         ["<b>Dependability</b>","Process consistent and rigorous","Reliability","Audit trail, code-recode"],
         ["<b>Confirmability</b>","Findings can be confirmed by others, not researcher bias","Objectivity","Reflexive journal, audit trail"]]))
    sub("Interpretation and reflexivity", 5,
      K("<b>Interpretation</b>: making sense of data — patterns, themes, conclusions; guided by a <b>theoretical framework</b> (e.g. resilience for health workers), <b>context</b> and <b>reflexivity</b>",
        "<b>Reflexivity</b>: reflecting on own biases, assumptions, experiences and their influence",
        "Techniques: research journal; discussing with colleagues; seeking feedback from participants and stakeholders",
        "Example: researcher studying marginalised communities reflects on own privilege"))
