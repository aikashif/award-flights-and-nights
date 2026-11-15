from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(8, "Political Economy, Environment, Globalization and Transnationalism", "Political economy session", 5)
    sub("Political economy and the environment", 5,
      P("<b>In plain words:</b> political economy (built on Marx's ideas of <b>labour, accumulation and crisis</b>) says environmental problems are not accidents — they are a <b>built-in part</b> of a capitalist economy.") +
      K("Crises are not aberrations: 'crisis means that the system is working'"))
    sub("The two contradictions of capitalism", 5,
      T(["","First contradiction","Second contradiction"],
        [["How capitalism undermines itself","<b>Overaccumulation, overproduction, underconsumption</b>","<b>Undervaluing the environment</b>: degradation and over-extraction of resources"],
         ["Mechanism","Wealth piles up with a few capitalists (needed for reinvestment) but workers are paid too little to buy the goods; firms see their own workers as workers, others' workers as consumers","To keep surplus, nature must be undervalued; resources contaminated (water) or over-extracted (oil) → limits production"],
         ["Result","Goods produced faster than bought → value stops circulating → crisis","Pollution harms worker health → higher costs, lower productivity; environment limits growth"]]) +
      K("Overproduction and underconsumption are basically the same thing",
        "<b>Social reproduction</b>: what it takes to keep people healthy and productive — get a worker back to work tomorrow (food, water) and produce new workers",
        "<b>New social movements</b> protect both workers and the environment; demand eco-friendly production",
        "Added: 'second contradiction' is James O'Connor's term"))
    sub("The spatial fix and uneven development", 5,
      P("<b>In plain words:</b> capitalism escapes its crises by <b>moving</b> — production or sales go to a new place. This is the <b>spatial fix</b> (Added: David Harvey).") +
      T(["Move","Which contradiction it fixes"],
        [["Logging firm moves on after clearing a forest","Second (for the firm — not for local people or nature)"],
         ["Factory moves to cheaper labour / weaker environmental rules","Both first and second"],
         ["Sell in new markets worldwide","First"]]) +
      K("Development is always <b>uneven</b>: firms profit, then leave workers and damaged environments when crisis comes",
        "<b>Globalization</b> = spread of production and consumption to the global scale — part of the spatial fix",
        "Image: e-waste dumping in poorer countries (Added description)"))
    sub("Environmental justice and eco-feminism", 5,
      K("<b>Environmental justice</b>: hazards are concentrated in minority and low-income areas",
        "Because they are poor or minorities? <b>Both</b>. Hazards placed near them, or they move where housing is cheap near hazards? <b>Both</b>",
        "Key reason: they have <b>less power to protest</b>",
        "<b>Eco-feminism</b>: patriarchy causes both environmental degradation and women's subordination (optional: <b>Vandana Shiva</b>)",
        "Women are most environmental activists, esp. on environmental health — doing social reproduction at home, they notice bad water and air first",
        "Expert knowledge treats the environment as external and can miss experience-based cues"))
    sub("Critiques of the political-economy view (economism)", 4,
      K("Too <b>anthropocentric</b> — hard to think about non-human entities",
        "Focuses too much on the economy and capitalism; leaves out other social and ecological relationships",
        "Defers environmental activism until economic problems are solved",
        "Example: Vietnam and Cambodia welcome manufacturing for growth (cheap labour) despite emissions, deforestation, pollution"))
    sub("Data centres as a spatial fix; data colonialism", 5,
      K("Protests and moratoria in the Global North (Ireland, Netherlands, parts of US) push data centres away",
        "Global South competes to host them: Chile and Uruguay (Google water disputes), Johor (Malaysia), Indian states",
        "Second contradiction again: <b>water and land undervalued</b> so computation can scale") +
      T(["Who bears the costs","Who gets the benefits"],
        [["Rural and Adivasi communities losing forest and commons; farmers competing for groundwater; women who collect most water; future generations (climate)","Tech firms; urban and global users; state revenue; a small number of skilled jobs"]]) +
      K("<b>Data colonialism</b> (Couldry &amp; Mejias 2019): data, like land and labour before, is taken from the periphery for the core; the South supplies resources and absorbs costs, value and control stay elsewhere"))
    sub("Can the environment outweigh development?", 5,
      T(["Idea","Meaning"],
        [["<b>Externalities</b>","Environmental costs left out of the price of 'cheap' AI"],
         ["Amartya Sen, <i>Development as Freedom</i>","Development = expanding people's <b>capabilities</b>, not just GDP or tech capacity — whose freedoms grow, whose shrink?"],
         ["<b>Pragmatic environmentalism</b>","Middle path: siting by community consent, renewable energy, recycled water, real stakeholder consultation (stakeholder analysis)"]]))
    sub("AI, scientific temper and caste", 5,
      K("<b>Article 51A(h)</b> of the Constitution: citizens should develop <b>scientific temper</b> — question, seek evidence, revise beliefs",
        "AI can spread knowledge but also undermine it: black-box outputs invite <b>deference</b> → closer to <b>scientism</b> than scientific temper; misinformation and <b>deepfakes</b>",
        "Technology doesn't create scientific temper by itself — depends on whether people can question how the tool works",
        "<b>Sambasivan et al. (2021)</b> 'Re-imagining Algorithmic Fairness in India': Western fairness frameworks overlook <b>caste</b>; proxies (surname, location, language) carry caste into algorithms",
        "Gendered digital divide in phone and internet access",
        "<b>Cisco case (California, June 2020)</b>: state civil rights agency (then DFEH) sued Cisco for a Dalit principal engineer (San Jose, since 2015); managers Sundar Iyer and Ramana Kompella allegedly enforced caste hierarchy → lower pay, fewer opportunities",
        "Technology <b>amplifies</b> existing structures; discrimination is social and political → needs regulation, diverse teams, audits, accountability, not only technical fixes"))
    sub("Globalization and developing countries", 5,
      T(["Area","Positive","Negative"],
        [["Economic inequality","Growth, open markets, FDI, jobs, incomes","Gains go to a small elite; wealth gap; unrest. E.g. oil (Nigeria), cobalt (DRC): revenue flows to foreign firms and national elites"],
         ["Culture","Access to diverse cultural products","<b>Homogenisation</b> ('Americanisation': McDonald's, Netflix, Disney); but also <b>hybridisation</b> — blending global and local. France sets quotas for French films"],
         ["Social change","Human rights, gender equality, sustainability via NGOs; social media movements (#MeToo, #BlackLivesMatter)","Clashes with traditional beliefs → tension and conflict"],
         ["Migration","Jobs and education abroad; <b>remittances</b>","<b>Brain drain</b>: home country loses talent"],
         ["Environment","International cooperation on climate and pollution","Degradation and depletion hit vulnerable communities"]]) +
      K("Conclusion: impact is multifaceted — opportunities plus inequality, cultural change and erosion of local identity; sociology is needed to analyse it",
        "Transnationalism (session title): people, firms and movements living and acting across borders at once (Added)"))
