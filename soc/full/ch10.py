from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(10, "Labour, AI and Stratification in the Digital Era", "Sessions 19–20", 5)
    sub("Session plan and framing", 4,
      T(["Item","Detail"],
        [["Lecturer","Dr Sneha Kadyan, O.P. Jindal Global University"],
         ["Objectives","How AI impacts technology and economy; debate ethical issues of AI; how AI impacts labour"],
         ["Subtopics","AI and ethics; labour and precarity; digital divide; insecurity and violence"],
         ["Readings","Sarukkai (2026) 'Pope, AI and the many meanings of Godhead', <i>Hindustan Times</i>; Behera &amp; Nigam (2025) 'Automation, AI and the Labour Market in India', <i>Indian Journal of Human Development</i> 19(1); Sarukkai (2018) 'Is AI a danger to humanity?', <i>The Hindu</i>; Doubkova &amp; Magdin (2026) 'The impact of AI on the labour market'"]]) +
      P("<b>In plain words:</b> AI is not only a technology story — it is about <b>work, inequality and power</b>. News headlines on the slide: 'Hyderabad declared AI capital of India'; 'Amazon laying off 16,000 as AI accelerates tech job losses'; AI in education; AI copying itself across devices.") +
      T(["Theme","Question"],
        [["AI and ethics","Who decides what AI should do?"],["Labour and precarity","Whose work is automated, whose made flexible?"],
         ["Digital divide","Who gets access, and on what terms?"],["Insecurity and violence","Who bears the harm when systems fail?"]]))
    sub("Why a sociology of AI?", 5,
      K("AI is a <b>social relation</b>, not just a tool (echoing Winner: artefacts have politics)",
        "<b>Built by people</b> — in institutions, for particular interests",
        "<b>Trained on unequal data</b> — data records the inequalities of the society that produced it",
        "<b>Deployed into stratified labour markets</b> — existing hierarchies shape who benefits"))
    sub("Readings on AI, identity and danger (Sarukkai)", 5,
      T(["Reading","Argument","Key theme"],
        [["Sarukkai (2026), HT: 'Pope, AI and the many meanings of Godhead'","AI unsettles ideas of human uniqueness, intelligence, consciousness; reshapes religious meaning and moral authority","AI challenges what it means to be human"],
         ["Sarukkai (2018), The Hindu: 'Is AI a danger to humanity?'","Separate speculative fears of super-intelligent machines from risks of systems in use now; imitating intelligence ≠ understanding; real danger = <b>bias</b> (hiring tools reproducing gender inequality)","Immediate danger lies in how AI is <b>used</b>, not machines taking over"]]) +
      K("Discussion: who defines intelligence, danger and progress? Which dangers are speculative and which are here now?"))
    sub("Ethical fault lines in AI", 5,
      T(["Issue","Meaning"],
        [["Bias and fairness","Systems reproduce inequalities in their data"],["Opacity","Decisions no one can fully explain (black box)"],
         ["Accountability","When AI harms, who is responsible?"],["Surveillance","Data collection tracking workers and citizens"],
         ["Data and consent","Whose data trains the model, on what terms?"],["Concentration","A few firms control the infrastructure"]]))
    sub("How AI reaches labour", 5,
      T(["Pathway","Meaning"],
        [["<b>Displace</b>","Tasks automated away"],["<b>Augment</b>","Workers assisted by AI tools"],["<b>Create</b>","New roles: data work, oversight"],["<b>Reorganise</b>","Work redesigned and monitored"]]) +
      K("<b>Tasks change before jobs disappear</b>, and effects are unevenly distributed (task-based view, not mass job-loss fear)"))
    sub("Readings on AI and labour; the evidence", 5,
      T(["Reading","Findings","Key theme"],
        [["Behera &amp; Nigam (2025)","India: displacement, shifting demand, skill mismatch, need to reskill; large <b>informal workforce</b> and unequal education/digital access complicate transition","Costs and benefits spread unevenly across groups"],
         ["Doubkova &amp; Magdin (2026)","Review of 2020–25 research: AI transforms more than eliminates; AI skills earn a wage premium; outcomes depend on organisations, institutions, policy","Effects not predetermined by technology; governance decides"]]) +
      K("<b>5.8%</b> of US firms used AI in 2017, <b>18.2%</b> weighted by employees (McElheran et al. 2024) → adoption concentrated in large firms",
        "Augmentation over substitution; skill and wage gaps widen; institutions (governance, unions, policy) decide",
        "Social shaping of technology (Howcroft &amp; Taylor 2023): technology not neutral, impacts not inevitable",
        "Most studies are from the US, Europe, China — what is missing for India (informality)?",
        "Poorly managed adoption → insecurity, weaker autonomy, precarious work"))
    sub("Labour and precarity", 5,
      T(["Form","Meaning"],
        [["Platform and gig work","Flexible but often without protections"],["<b>Invisible labour</b>","Data labelling and content moderation behind 'automated' systems (e.g. Indian textile workers training AI robots — video)"],
         ["<b>Algorithmic management</b>","Weakened autonomy, blurred responsibility"]]) +
      K("<b>Precarity</b>: insecure, unprotected work where risk shifts from firms to workers — insecure income, little bargaining power, weak social protection",
        "'Flexibility for whom?'"))
    sub("The digital divide as stratification", 5,
      F("Levels (Hargittai, van Dijk): 1. Access (devices, connectivity, cost) → 2. Skills (digital literacy) → 3. Quality of use (productive vs passive) → 4. Outcomes (who turns use into income and status)\nIntersects with: class · caste · gender · region · language · age") +
      T(["India","Example"],
        [["Gender","Women less likely to own/control a phone → less access and income"],["Caste and class","Cost, education, networks shape who gets skills and digital jobs"],
         ["Region","Rural and remote areas: weaker connectivity, services, training"],["Language","English-dominant tools exclude Indian-language speakers"]]) +
      K("Discussion: if access becomes universal, inequality in <b>outcomes</b> can remain (skills, use, conversion)"))
    sub("Insecurity and violence: three lenses on harm", 5,
      K("Insecurity is not only job loss — it is <b>losing predictability</b>: income volatility, job loss, constant pressure to reskill") +
      T(["Lens","Meaning","AI example"],
        [["<b>Structural violence</b> (Johan Galtung)","Harm built into social structures that limits life chances","Biased hiring or credit tools that repeatedly screen out the same groups"],
         ["<b>Symbolic violence</b> (Pierre Bourdieu)","Domination that appears natural, neutral or deserved","Algorithmic scores that make inequality look like <b>merit</b>"],
         ["<b>Direct and online violence</b>","Abuse, harassment, targeting through digital tools","Deepfake abuse, surveillance aimed at women and minorities"]]) +
      K("Women and marginalised groups are often hit hardest"))
    sub("Discussion questions and debate", 5,
      T(["Theme","Question"],
        [["Ethics","An AI hiring tool trained on past data screens out women — who is responsible?"],["Labour","Which jobs near you are transformed rather than eliminated, and who gains?"],
         ["Digital divide","If access becomes universal, why might outcome inequality remain?"],["Violence","When an automated decision harms someone, who is accountable?"]]) +
      T(["Motion: AI will deepen, not reduce, inequality at work — For","Against"],
        [["AI skills earn a premium; middle-skilled work most at risk; adoption concentrated in large firms","Most uses augment rather than replace; AI-exposed jobs grew in parts of Europe; institutions shape outcomes"]]) +
      K("Takeaway: AI is <b>socially embedded, not technologically determined</b> — ask who controls it, who benefits, who bears the costs"))
