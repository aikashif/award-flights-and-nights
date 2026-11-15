from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(9, "Society and Technology: Artefacts, Stratification, Scientific Temper", "Sessions 17–18", 5)
    sub("Session plan", 3,
      T(["Item","Detail"],
        [["Objectives","Role of science and technology in society; link between technology, social stratification and discrimination; scientific temper and rationality"],
         ["Subtopics","Scientific temper; sociology of technology and artefacts; scientism and social stratification; modernity and the role of science"],
         ["Readings","Abha Sur (2002) 'Scientism and social justice: Meghnad Saha's critique of the state of science in India', <i>Historical Studies in the Physical and Biological Sciences</i> 33(1); Arturo Escobar (2011) 'Development and the anthropology of modernity' (Harding ed.); Langdon Winner (1980) 'Do artifacts have politics?', <i>Daedalus</i> 109(1)"]]))
    sub("Science and technology are social institutions", 5,
      P("<b>In plain words:</b> science and technology do not sit outside society. They are shaped by institutions, political priorities, economic interests, cultural values, history, and inequalities of class, caste, gender and geography.") +
      F("Usual view: technology → solves problems → society uses it\nSociology reverses it: <b>what social problems is a technology designed to solve, and whose definition of the 'problem' matters?</b>"))
    sub("Case: Aadhaar", 5,
      T(["Element","Aadhaar"],
        [["Problem defined","Duplication, identity fraud, inefficient welfare delivery"],["Technological solution","Biometric ID + digital database"],
         ["Institutional context","State welfare and administration"],["Social assumption","Everyone can be reliably identified through biometrics"],
         ["Possible consequences","Exclusion when authentication fails; privacy and surveillance worries; worse for people with limited digital access"]]) +
      K("When services are technologically mediated, a <b>technical failure becomes a social consequence</b> — and it is not shared equally",
        "Failure causes: fingerprint quality (e.g. manual workers, elderly — Added), connectivity, device problems"))
    sub("Langdon Winner (1980): Do artifacts have politics?", 5,
      P("<b>In plain words:</b> objects can carry power. A technology is <b>not politically neutral</b>; it can build in decisions made by designers and institutions.") +
      T(["A technology can…",""],
        [["Enable some behaviour","Restrict other behaviour"],["Distribute access unequally","Make some social arrangements easier to keep"],["Embed designers' and institutions' decisions",""]]) +
      K("Facial recognition: who designed it? what data trained it? whose faces are recognised accurately? who is monitored? who is excluded?",
        "<b>False positive</b> = wrongly matches the wrong person; <b>false negative</b> = fails to match the right person",
        "Gender Shades study (Joy Buolamwini, MIT; Inioluwa Deborah Raji, 2018): error rates highest for <b>darker-skinned women</b> (≈ 30% for one system) and near zero for lighter-skinned men (Face++, Microsoft, IBM, Amazon, Kairos)",
        "Added: Winner's example — Robert Moses' low bridges on Long Island parkways kept out buses (and the poor and Black people who used them)"))
    sub("Artefacts encode social relations: algorithms and platforms", 5,
      F("Algorithm → Platform → User\nAn algorithm decides: what is visible · what is recommended · who gets opportunities · who is flagged · who is excluded") +
      T(["Dating app design choice","Social effect"],
        [["Visibility","Profiles ranked, filtered or boosted → who is seen vs invisible"],["Recommendation","Matching may reinforce age, gender, location, education, lifestyle preferences"],
         ["Opportunities","Paid boosts and premium visibility"],["Flagging","Automated systems mark profiles as suspicious on imperfect signals"],
         ["Exclusion","Age limits, gender categories, location filters, verification rules"]]))
    sub("Technology and social stratification: online education", 5,
      F("Technology does not enter an equal society: inequality shapes Access → Use → Benefits → Risks\nAxes: class · caste · gender · rural/urban · education · language · disability · digital access") +
      T(["Social difference","Online education example"],
        [["Class","Laptops, private space, fast internet vs shared phones and data"],["Rural/urban","Connectivity and infrastructure differ"],
         ["Gender","A young woman may share a device or face limits on internet use"],["Language","English-dominant platforms favour English speakers"],
         ["Disability","No captions or screen-reader support excludes students"],["Education","Digital literacy affects navigation and judging information"],
         ["Digital access","Owning a smartphone ≠ reliable, affordable, high-quality access"]]))
    sub("Scientific temper vs scientism", 5,
      T(["Scientific temper","Scientism"],
        [["A <b>disposition</b>: ask questions, seek evidence, test claims, accept uncertainty, revise beliefs, separate evidence from assertion","A <b>belief</b> that scientific/technical knowledge is the only legitimate or sufficient way to understand social reality — should settle ethics, culture, politics too"],
         ["Google Maps: 'Let me check traffic, roads and whether the data is current'","'Google Maps says it, so it must be objectively correct'"],
         ["Respect for evidence; critical inquiry","Unquestioning faith in technical authority"]]) +
      K("Scientific temper is an <b>attitude</b>; scientism is a <b>claim about knowledge</b>",
        "Can we value science without assuming it exists outside society?",
        "<b>Amazon's experimental recruiting tool</b> reflected a male-dominated workforce and penalised CVs linked to women",
        "Constitution Article 51A(h): duty to develop scientific temper (Ch 8)"))
    sub("Meghnad Saha: science and social justice (Abha Sur 2002)", 5,
      K("Physicist Meghnad Saha challenged the idea that scientific development can be separated from social and political priorities",
        "Chain: scientific knowledge → state policy → development → social welfare",
        "Questions: who decides science's priorities? Does scientific progress automatically produce social progress? <b>It does not.</b>"))
    sub("Escobar: development and the anthropology of modernity", 5,
      K("Modernity presents science and technology as the path to development — but <b>whose</b> idea of development?",
        "Western models frame change as traditional → modern; underdeveloped → developed; local knowledge → scientific knowledge",
        "This can marginalise indigenous knowledge, local practices, alternative social organisation, non-Western views of nature and technology",
        "Technological progress must be judged <b>socially</b>, not only technically: power, priorities, institutions, consequences"))
