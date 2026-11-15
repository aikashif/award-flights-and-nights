from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(11, "Ethics of Organisation, Fair Trade, and People–Planet–Environment", "Sessions 25–26", 5)
    sub("Session plans", 3,
      T(["Session","Objectives","Readings"],
        [["25: Ethics of Organisation","Organisational ethics and social change; ethics and organisational culture; firms' duties to the environment and marginalised people; economic growth vs environmental sustainability. Subtopics: political economy, fair trade, organisational ethics","Lozano (2001) <i>Ethics and Organizations</i> (Springer); Raynolds (2018) 'Fairtrade certification, labor standards, and labor rights', <i>Sociology of Development</i> 4(2); Ange, Ballet, Carimentrand &amp; Marius (2019) 'Changing women's lives? … fair trade workers in South India', <i>Journal of Global Ethics</i> 15(1)"],
         ["26: People, Planet and Environment","Environment–development–society; right to the city and stratification; sustainability, growth and inequality. Subtopics: sustainability, pragmatic environmentalism, ecological refugees, socio-ecological systems","Carolan (2016) <i>Society and the Environment: Pragmatic Solutions to Ecological Issues</i>; Baviskar (2020) <i>Uncivil City: Ecology, Equity and the Commons in Delhi</i>; Gadgil &amp; Guha (1995) <i>Ecology and Equity</i>"]]))
    sub("Business ethics: definition", 5,
      P("<b>In plain words:</b> business ethics = the study of business situations, activities and decisions where questions of <b>right and wrong</b> arise.") +
      K("<b>Ethics</b> = a formal system of beliefs that guides behaviour; <b>morality</b> = more personal, varies by individual",
        "Practical relevance: often not right vs wrong but choosing between actions different actors each believe are right (or each believe are wrong)",
        "Business ethics covers honesty, fairness, respect, responsibility"))
    sub("Is business ethics an oxymoron?", 5,
      K("<b>Oxymoron</b> = idea made of contradictory parts ('awfully good', 'deafening silence')",
        "The claim: ethics and business success are fundamentally incompatible; ethics is neglected or contradicts profit",
        "Counter: business ethics can be a meaningful framework for responsible, sustainable business",
        "<b>Patagonia</b> case: grows <b>because</b> it does not try to grow — ethical, sustainable model as strategy") +
      TRAP("Answer with both sides plus a case (Patagonia success vs American Apparel struggles)."))
    sub("Carroll's CSR pyramid and stakeholder theory", 5,
      T(["Level (bottom → top)","Society's view"],
        [["Economic responsibilities (be profitable)","<b>Required</b>"],["Legal responsibilities (obey the law)","<b>Required</b>"],
         ["Ethical responsibilities (do what is right, fair)","<b>Expected</b>"],["Philanthropic responsibilities (good corporate citizen)","<b>Desired</b>"]]) +
      K("Source: Carroll (1991), 'The pyramid of corporate social responsibility', <i>Business Horizons</i>",
        "Stakeholder: definitions vary. Evan &amp; Freeman (1993) give two principles: <b>corporate rights</b> (don't violate others' rights) and <b>corporate effect</b> (responsible for effects of actions on others)",
        "<b>Stakeholder analysis</b> answers: to whom exactly does the company have social responsibility in this situation?"))
    sub("Sustainability as a goal of business ethics", 4,
      K("Pollution and climate change from producing, transporting and using cars, fridges, newspapers",
        "Waste from excessive packaging and the 'throwaway culture'",
        "Plant closures, downsizing, outsourcing devastate people and communities (Europe, North America)",
        "Mass tourism erodes local cultures and environments (Thai fishing villages, Swiss Alps, Roman monuments)",
        "→ goals and consequences of business need radical rethinking"))
    sub("Fair trade", 5,
      P("<b>In plain words:</b> a global movement for better trading conditions for producers in developing countries: fair wages, sustainable practices, community development — <b>people and planet as well as profit</b>.") +
      T(["Key principle","Meaning"],
        [["Fair wages and prices","Producers get fair payment"],["Safe working conditions","Healthy workplaces"],["Environmental sustainability","Eco-friendly farming"],
         ["No child or forced labour","No exploitation"],["Transparency and accountability","Open operations"]]) +
      T(["How it works","Challenges"],
        [["<b>Certification</b> (Fairtrade International)","Higher prices for consumers"],["<b>Premium payments</b> reinvested in communities","Small market share vs conventional goods"],
         ["<b>Labelling</b> → consumer awareness","Complex, costly certification for producers"]]) +
      T(["Sustainability dimension","Contribution"],
        [["Economic","Stable fair price; less exposure to global price swings; can invest"],["Social","Safe conditions, no child labour, gender equality, workers' rights"],
         ["Community development","Premiums build schools, clinics, infrastructure"],["Environmental","Organic methods, fewer chemicals, biodiversity"],
         ["Consumer awareness","Ethical consumption beyond fair trade products"]]) +
      K("Ghana cocoa success: premiums fund school building and repair, books and uniforms, scholarships, teacher pay and training, awareness that cuts child labour",
        "Fits CSR and organisations' sustainability agendas"))
    sub("Labour rights vs labour standards", 5,
      T(["Dimension","Labour rights","Labour standards"],
        [["Meaning","Fundamental entitlements as human beings and workers","Specific, measurable rules for acceptable conditions"],
         ["Question","What are workers entitled to?","What must employers meet?"],
         ["Focus","<b>Voice and power</b>: organise, bargain, contest","<b>Outcomes</b>: wages, hours, safety"],
         ["Examples","Freedom of association, organising, freedom from forced labour and discrimination","Minimum wage, hour limits, overtime, safety rules, paid leave; Fairtrade, SA8000, brand codes"],
         ["Sources","Human rights law, constitutions, international labour principles","ILO conventions, national law, collective agreements, private codes, certification"],
         ["Enforcement","Legal systems, labour institutions","Inspections, audits, certification, contracts"],
         ["Purpose","Dignity, freedom, interests","Measurable working conditions"]]) +
      K("<b>ILO 1998 Declaration core rights</b>: freedom of association · collective bargaining · no forced labour · abolition of child labour · non-discrimination · safe and healthy work (added 2022)",
        "Why it matters: brands promote audited standards but resist rights, esp. unions; a factory can pass an audit yet give workers no way to complain",
        "<b>Rana Plaza (2013)</b>: building covered by social audits, but workers who saw cracks had no collective power to refuse to enter",
        "<b>Bangladesh Accord</b>: legally binding, union-involved — shift from voluntary standards to rights",
        "Reading: Richard Locke, <i>The Promise and Limits of Private Power</i> (2013)"))
    sub("Case: American Apparel", 4,
      T(["Ethical stance","Challenges and controversies"],
        [["Made in USA (Los Angeles), local manufacturing","High costs → financial instability and bankruptcy"],
         ["Higher wages and benefits than the industry, anti-sweatshop example","Provocative, objectifying advertising"],
         ["Sustainability: recycling, solar power, eco-friendly dyes","After 2017 acquisition by Gildan, production moved overseas"]]) +
      K("Shows the difficulty of balancing ethics with business sustainability (required case reading in manual)"))
    sub("Pragmatic environmentalism (Carolan)", 5,
      P("<b>In plain words:</b> 'Why must books on the environment be so gloomy?' (Michael Carolan). Instead of only listing problems, focus on <b>practical, workable solutions</b> and people's agency and creativity.") +
      K("Takes actors' agency seriously; interplay between meaning made through action and routine, and structures and the environment") +
      F("Diagnose → identify the harm, causes, people most affected\nExperiment → compare regulation, infrastructure, incentives, community action\nEvaluate → measure ecological results with costs, access, unintended effects\nExample: cleaner urban air needs public transport, industrial controls, enforcement, and protection for affected workers") +
      TRAP("A solution that works technically may still be unfair socially."))
    sub("Anthropocentrism vs ecocentrism", 4,
      T(["Anthropocentrism","Ecocentrism"],
        [["Humans at the centre; environment valued for its use to humans","Humans part of a larger ecological system; nature has <b>intrinsic value</b>"]]) +
      K("Shifting focus 'from the environment to people' frames environmental issues by their impact on human well-being (more anthropocentric)"))
    sub("Collaborative consumption", 4,
      K("Social media lowers the cost of coordinating large groups → sharing 'commons'",
        "Environmental action now also by governments (building codes, infrastructure), firms (design to post-life), artists",
        "<b>Peer-to-peer renting</b> (irent2you, rentmineonline, iletyou): shifting a fifth of household spending from buying to renting could cut CO₂ ≈ 2% (13 million tons) a year; UsedCardboardBoxes.com reuses boxes",
        "<b>'Low-car diet' challenge</b>: vehicle miles −66%; walking +93%, biking +132%; almost half lost weight; 61% planned to continue",
        "<b>Zipcar</b>: users save about US$600 a month, drive 44% fewer miles; each shared car replaces up to 8 owned cars",
        "COVID-19 and environment: lockdowns briefly cut pollution, but medical and plastic waste rose (slide images)"))
    sub("Growth, externalities and market-based solutions", 5,
      K("Sustainable future needs institutions that sustain nature and the social and technological conditions for future generations to pursue their own good life",
        "<b>Amartya Sen, <i>Development as Freedom</i></b>: flourishing comes from expanding choices and opportunities; sustainability may bring some growth, but growth doesn't guarantee sustainability → de-emphasise growth; treat environmental and social goals as core parts of development",
        "<b>Externalities</b> = costs or benefits left out of prices (e.g. industrial pollution) → a <b>market failure</b>",
        "<b>Market-based solutions</b>: incentives, ownership, pricing, trading (e.g. <b>green taxes</b> raise prices to cut resource use and drive innovation)") +
      T(["Limits of market thinking ('money and nature')","Meaning"],
        [["Non-market values","Some values can't be priced; markets react slowly to depletion"],["Mismatched cycles","Economic cycles ≠ ecological cycles or social values"],
         ["Complexity","Ecosystems too complex to value as discrete goods"],["Crisis of equity","Participation limited by money: willingness but no income to pay; green products cost more"],
         ["Contradiction","If the economy causes the problems, can it solve them?"]]))
    sub("People, planet, profits: sustainability as a social question", 5,
      K("Keep asking: <b>Who decides? Who gains? Who pays? Who gets heard?</b>") +
      T(["Principle","Meaning"],
        [["Environmental limits","Ecosystems have finite capacity"],["Intergenerational justice","Meet present needs without harming future generations"],
         ["Distributional justice","Who gets benefits and who gets pollution, risk, displacement"],["Participation","Affected communities have a voice"]]) +
      T(["Pillar","Goal"],
        [["Environmental","Protect ecosystems, biodiversity, resource cycles"],["Social","Equity, health, rights, livelihoods, inclusion"],["Economic","Secure livelihoods and viable production over time"]]) +
      K("Tension: growth creates jobs and income but raises ecological pressure"))
    sub("The right to the city (Delhi)", 5,
      K("Housing and tenure affect exposure to heat, flooding, eviction","Income shapes access to cooling, clean water, transport, healthcare",
        "Caste, class, gender, migration status affect voice, safety, services","Informal workers depend on public space but have insecure access") +
      T(["Benefits","Burdens","Decisions","Voice"],
        [["Parks, clean air, water, transit","Pollution, heat, displacement","Planning, zoning, enforcement","Who participates, who is excluded"]]) +
      K("Baviskar's <b>'uncivil city'</b>: ecology, equity, urban belonging and politics of the commons in Delhi",
        "Discussion: how can protecting the environment also protect housing, livelihoods and access to the commons?"))
    sub("Displacement, ecological refugees, socio-ecological systems", 5,
      F("Ecosystem (water, land, climate, biodiversity) → Shock (flood, heat, drought, pollution) → Institutions (markets, policy, rights, inequality) → Outcome (adaptation, loss, migration)") +
      K("<b>Ecological displacement</b>: environmental change makes homes or livelihoods unsustainable — rarely caused by environment alone",
        "Vulnerability differs with poverty, land rights, infrastructure, networks, state support — same hazard, different outcomes",
        "<b>Ecological refugees</b>: forced to leave because environmental change or disaster threatens survival or livelihood",
        "<b>Ken–Betwa river-linking project</b> (Panna, Chhatarpur): transfers water from Ken to Betwa basin for irrigation; tribal families and farmers protest displacement, lost livelihoods, poor compensation; standing in river water, lying on symbolic funeral pyres; hunger strike led by Amit Bhatnagar suspended in July after fresh verification of affected families was agreed") +
      T(["Reading","Use it to ask"],
        [["Carolan (2016)","What practical solutions exist, and what trade-offs do they create?"],["Baviskar (2020)","Ecology, equity, belonging and the commons in Delhi"],
         ["Gadgil &amp; Guha (1995)","Who controls resources, who depends on them, who bears the costs"]]) +
      K("Core takeaway: environmental problems are questions of <b>power, inequality and collective choice</b>"))
