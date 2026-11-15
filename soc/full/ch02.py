from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(2, "Karl Marx (1818–1883): Materialism, Class, Surplus Value, Alienation", "Sessions 3–4", 5)
    sub("Who Marx is and the session plan", 4,
      P("<b>In plain words:</b> Marx is the founder of <b>conflict theory</b>. His social theory is mainly a <b>critique of capitalism</b>: it shows how capitalism exploits workers, creates class conflict, and (he predicted) will be replaced by a classless communist society.") +
      T(["Session item","Detail"],
        [["Objective","Key Marxian concepts: features of capitalism, alienation"],
         ["Subtopics","Capitalism, alienation, economic determinism, surplus value, surplus labour"],
         ["Readings","Fulcher &amp; Scott (2003); Ritzer &amp; Goodman (2003)"]]) +
      K("Main interests: society's <b>economic structures</b> and <b>class relations</b>","Classes — proletariat (workers) and bourgeoisie (capitalists) — drive social change"))
    sub("Historical materialism", 5,
      P("<b>In plain words:</b> what drives history? Not ideas, but <b>material conditions</b> — how people produce food, clothing, housing, goods and services. These economic arrangements shape institutions, politics, ideas and relationships.") +
      F("'It is not the consciousness of men that determines their existence, but their social existence that determines their consciousness.'") +
      TRAP("This quote is the core of materialism. Weber argues the reverse arrow too: ideas (religion) can shape the economy."))
    sub("Economic determinism; base and superstructure", 5,
      P("<b>In plain words:</b> the economy is the foundation; everything else is built on top of it.") +
      T(["Concept","Meaning"],
        [["Economic determinism","Economic forces determine and shape political, social, cultural, intellectual and technological aspects of a civilisation"],
         ["<b>Base</b>","Forces and relations of production — the materials and resources that generate the goods society needs"],
         ["<b>Superstructure</b>","All other aspects of society: law, politics, religion, family, education, culture, ideas"]]) +
      K("Base shapes superstructure; superstructure (e.g. law, ideology) usually supports and justifies the base"))
    sub("Mode of production", 5,
      F("Mode of production = Forces of production + Relations of production") +
      T(["Forces of production","Relations of production"],
        [["Technology","Who owns property?"],["Tools and machines","Who works for whom?"],["Raw materials","Who controls production?"],
         ["Skills and knowledge; human labour","How is the product / wealth distributed?"]]) +
      K("Marx uses the mode of production to compare and understand different societies"))
    sub("Stages of history (evolution of society) and dialectics", 5,
      T(["Stage","Owners vs producers","Key feature"],
        [["Primitive communism (tribal)","No classes","Communal ownership; no private property"],
         ["Slave society","Patricians vs plebeians / slaves","Ruling class owns slaves' labour and takes their surplus"],
         ["Feudalism","Aristocrats (lords) vs serfs","Land is central; serfs work land for protection; rents and tributes"],
         ["Capitalism","Bourgeoisie vs proletariat","After the industrial revolution; owners of factories vs wage labourers"],
         ["Socialism → communism","Workers' state → no classes","Internal contradictions end capitalism; workers seize power, state controls production, then collective ownership"]]) +
      K("<b>Dialectics</b>: each stage (thesis) creates its opposite (antithesis); their class conflict produces a new stage (synthesis)",
        "History = a history of <b>class struggle</b>"))
    sub("Social class and class struggle (conflict theory)", 5,
      P("<b>In plain words:</b> a class is a group defined by its <b>relationship to production</b> — do you own the means of production or sell your labour?") +
      T(["","Bourgeoisie (capitalists)","Proletariat (workers)"],
        [["Position","Own the means of production (factories, machines, land)","Own only their labour; live on wages"],
         ["Who","Owners, managers who oversee but don't make","Those who actually produce"],
         ["Interest","Maximise profit; control production","Better pay and working conditions"]]) +
      K("Opposed interests → <b>capital vs labour</b> conflict; class struggle is the main agent of social change",
        "How society produces and distributes resources shapes its institutions and ideas"))
    sub("Features of capitalism and exploitation", 5,
      T(["Feature","Meaning"],
        [["Private ownership of means of production","Owned by individuals or firms, not society"],
         ["Profit motive","Production aims at profit: price goods above labour and production costs"],
         ["Specific inequality","An elite owns capital ('stored-up labour') and resources; workers must contract with them to survive"]]) +
      F("'…the worker sinks to the level of a commodity and becomes indeed the most wretched of commodities.' (Marx 1844, p. 70)") +
      K("Workers pay for the right to work with their <b>surplus labour</b>","Results: poverty, debased and alienated work"))
    sub("Surplus value and surplus labour", 5,
      P("<b>In plain words:</b> workers create <b>more value</b> than they are paid in wages. The extra — <b>surplus value</b> — goes into the capitalist's pocket as <b>profit</b>. That is <b>exploitation</b>.") +
      F("Surplus value = sale value of product − cost of production (materials, plant, labour power)\nSurplus labour = work time beyond what is needed to cover the worker's subsistence wage") +
      K("Marx follows the <b>labour theory of value</b>: labour creates value",
        "Wages are kept at <b>subsistence level</b> by a large pool of unemployed (reserve army of labour — Added term)",
        "Surplus labour explains how surplus value and profit are produced"))
    sub("Alienation: four dimensions", 5,
      P("<b>In plain words:</b> alienation = feeling like an outsider — estranged, isolated, disconnected. Under capitalism, work stops being self-expression and becomes only a way to survive.") +
      T(["From…","Meaning","Marx's words (slides)"],
        [["<b>Product</b>","Worker doesn't own or control what they make; it belongs to the capitalist; repetitive part of a larger product","'…the object which labour produces… confronts it as something alien, as a power independent of the producer'"],
         ["<b>Process</b> of labour","Work is forced, monotonous, designed by others for efficiency","'…in his work he does not affirm himself but denies himself… does not freely develop his physical and mental energy'"],
         ["<b>Other workers</b>","Competition for jobs pits workers against each other; others become tools; blocks class consciousness → <b>false consciousness</b>","'…the estrangement of man from man'"],
         ["<b>Self / species-being</b>","Humans are naturally creative producers; capitalism reduces work to animal survival","'…estranges from man… his human aspect'"]]) +
      K("Workers become objects — replaceable parts of a system","Image used: assembly-line work (Chaplin, <i>Modern Times</i> — Added)"))
    sub("Overcoming alienation: revolution and communism", 5,
      K("Changing perceptions is not enough — society must be <b>reorganised</b> (historical materialist view)",
        "<b>Proletarian revolution</b>: workers overthrow the bourgeoisie; Marx and Engels (<i>Communist Manifesto</i>, 1848) said it was inevitable, caused by worsening exploitation, conditions and wages",
        "Way out: (1) <b>abolish private property</b> in the means of production; (2) <b>collective ownership and control</b> by workers — no profit motive, no exploitation; (3) <b>classless society</b>",
        "In communism, accumulated labour enriches the worker's life; alienation lessens") +
      TRAP("Marx = class (economic) only. Weber adds status and party (Chapter on caste/class) and challenges economic determinism."))
