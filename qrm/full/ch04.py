from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(4, "Research Design: Design vs Methodology, Mixed-Methods Designs", "Research Designs deck", 4)
    sub("Research design vs research methodology", 5,
      T(["Basis","Research design","Research methodology"],
        [["Definition","Blueprint: how the study will be done","Logic, philosophy and justification of the approach"],
         ["Core question","How?","Why is this approach appropriate?"],["Nature","Practical, execution-oriented","Conceptual, theory-driven"],
         ["Elements","Sampling, tools, time horizon, structure","Philosophy (positivism, interpretivism, pragmatism), approach, strategy"],
         ["Policy example","Quasi-experiment comparing a district with a digital health scheme vs one without","Pragmatism to justify surveys + interviews"],
         ["Health example","Longitudinal tracking of patient adherence for 6 months","Interpretivism or mixed methods"],
         ["Problem example","Low telemedicine adoption → cross-sectional survey across regions; vaccination dropout → cohort study","Mixed methods (access + trust); positivist or pragmatic"],
         ["Outcome","Structured data","Justification and interpretation"],["Sequence","After methodology","<b>Before</b> design; guides it"]]))
    sub("Mixed-methods designs", 5,
      T(["Design","Order","When to use","Example"],
        [["<b>Explanatory sequential</b> (QUAN → qual)","Quantitative first, then qualitative to explain","Surprising or unclear numbers; need 'why/how'","Survey shows women engineering students drop out more → interviews explain pressures; 20% rise in business registrations after tax incentive → interviews check the cause"],
         ["<b>Exploratory sequential</b> (QUAL → quan)","Qualitative first, then build/test a tool","New topic; unknown variables; no scale exists","Focus groups on 'digital burnout' → new scale tested on 5,000 workers; ethnography of a community → regional survey"],
         ["<b>Convergent / concurrent</b> (QUAN + QUAL)","Both at once, analysed separately, then merged","Triangulated view in one phase","AI tutor: test scores + weekly journals; cortisol + interviews on job stress"]]) +
      K("Concurrent designs may be quantitative-primary (qual embedded) or qualitative-primary (quan embedded)",
        "Capitals show priority: QUAN = dominant, qual = supporting (Added: Creswell notation)"))
