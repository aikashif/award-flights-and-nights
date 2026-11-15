from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(5, "Caste, Class, Meritocracy and Social Mobility", "Sessions 9–10", 5)
    sub("Session plan", 3,
      T(["Item","Detail"],
        [["Objective","Introduce class (definition, articulations); critically analyse whether people can change the group identities assigned at birth"],
         ["Subtopics","Class in contemporary India; social mobility in present-day India (caste–class interrelationships)"],
         ["Reading","Carol Upadhya (2014), 'Employment and Merit in the Indian IT Industry', in Satish Deshpande (ed.), <i>The Problem of Caste</i> (EPW / Orient Blackswan), pp. 141–151"],
         ["Case","Sara Dickey (2002), 'Anjali's Prospects: Class Mobility in Urban India', in Mines &amp; Lamb (eds), <i>Everyday Life in South Asia</i>, pp. 214–226"]]))
    sub("Social stratification", 5,
      P("<b>In plain words:</b> stratification = society arranged in <b>layers</b> (strata), so groups get <b>unequal</b> access to resources, opportunities and privileges. It exists in virtually all societies.") +
      T(["Term","Meaning"],
        [["Ascribed status","Given at birth (caste, race, sex)"],["Achieved status","Earned (education, occupation)"],
         ["Social mobility","Movement up or down the hierarchy — within a life (intragenerational) or across generations (intergenerational) (Added terms)"],
         ["Open vs closed system","Class = open (mobility possible); caste = closed (position fixed at birth)"]]))
    sub("Caste vs class", 5,
      T(["","Caste system","Class system"],
        [["Basis","Birth into hereditary groups; historically linked to occupation and status","Economic: wealth, income, education, occupation"],
         ["Status","<b>Ascribed</b>","<b>Achieved</b>"],["Mobility","Very limited","Up or down possible, across generations"],
         ["Rigidity","Rigid; occupation and marriage often fixed by caste","Flexible; depends on education, career, economic success"],
         ["Example","India: Brahmins, Kshatriyas, Vaishyas, (Shudras), Dalits","Western societies such as the US"],
         ["Meritocracy","Undermined by rigid caste boundaries","Success can come from skills, education, hard work"]]) +
      K("In India caste and class are separate in theory but <b>overlap</b> in practice: caste shapes access to education, networks and jobs"))
    sub("Meritocracy: idea and reality", 5,
      P("<b>In plain words:</b> meritocracy = positions and rewards should depend on <b>ability, effort and achievement</b> (exams, results), not on birth, race, wealth or background.") +
      T(["Why societies are not truly meritocratic","Meaning"],
        [["Structural inequalities","Unequal access to good schools and healthcare"],["Implicit bias","Unconscious discrimination in hiring, promotion, education"],
         ["Inherited advantages","Wealth and social advantages passed down give a head start"]]) +
      TRAP("'Merit' itself is produced by social conditions — this is Upadhya's key point (below)."))
    sub("The caste-based reservation debate: arguments for", 5,
      F("'While reservation ensured opportunities would be available for the socially oppressed, the existence of an environment to make adequate use of the opportunities remains muddled… Among those barriers is the perpetuation of normalised exclusionary behaviour – nuanced and blatant – driven by caste.'") +
      T(["Argument","Evidence on slides"],
        [["Exclusion is well documented","Few Dalit Ayurveda practitioners in Nepal due to past exclusion from Sanskrit learning; Kabiraj Prasad Rasali hid his Dalit identity and posed as Brahmin to study in India; Dalit doctors face harsher (even violent) consequences for mistakes"],
         ["Passive aggression","Beneficiaries branded lazy, undeserving, 'stealing' seats; told patients will shun them by surname"],
         ["Vicious environment","Dr Raji (MBBS), 18, faced casteist slurs from a roommate's parent at hostel allocation; some rooms allocated by caste; professors' pointed caste remarks"],
         ["Double trauma","SC/ST women face caste <b>and</b> gender harassment (intersection)"],
         ["Remedy","Institutions must cultivate <b>empathy</b>; professors should be role models, not sources of stigma"]]))
    sub("The reservation debate: arguments against", 5,
      F("'Special facilities and help should be given to poor children of all castes (even upper castes) or religions, to ensure them a level playing field… This, however, is different from providing reservations on caste basis.'") +
      T(["Argument","Claim"],
        [["Benefits few","Less than 1% of ~22 crore SCs gain (only a few lakh jobs), mostly the <b>creamy layer</b>; illusion that all benefit"],
         ["Greater harm","'Psychological crutches' — weakens effort; SCs should compete on merit"],
         ["Divides us","Divide-and-rule: animosity between SC/OBC and upper castes (90% denied vs 40% admitted)"],
         ["Politics","Vote-bank politics; perpetuates caste instead of destroying a feudal institution"]]) +
      K("Discussion question (notes): is caste-based reservation bad, or is its <b>implementation</b> bad?") +
      TRAP("In an exam, present <b>both</b> views, then evaluate with concepts: structural inequality, cultural capital, meritocracy myth."))
    sub("Upadhya: caste, class and employment in India's IT sector", 5,
      P("<b>In plain words:</b> IT is seen as modern, global and <b>caste-neutral</b> — hire by skill. Carol Upadhya shows old hierarchies still shape who gets in and who rises.") +
      T(["Mechanism","How it works"],
        [["Access to education","Upper castes have better schools, English, technical training — prerequisites for IT"],
         ["Social networks","Upper-caste middle-class networks help get jobs"],
         ["Subtle workplace bias","Caste not discussed openly but shapes interactions; lower castes face exclusion, weak integration"],
         ["<b>Cultural capital</b>","Language, manners, networks valued by IT are held mostly by upper castes"],
         ["Limited mobility","IT promises middle-class status, but mainly to those already with resources; lower castes rise less even when hired"],
         ["Gender + caste","Lower-caste women face dual barriers; lower-tier jobs, slow advancement"],
         ["<b>English as a class marker</b>","Needed for IT; access to English schooling concentrated in upper-caste, middle-class families"]]) +
      F("Upadhya: the merit argument 'ignores the social and economic factors that produce \"meritorious\" candidates in the first place', esp. the middle class's (mainly upper caste) monopoly over <b>cultural capital</b> and <b>social closure</b>. Industry need not discriminate deliberately — the 'global' worker profile makes entry harder for non-urban, lower caste/class people. Industry leaders urge English in government primary schools and soft-skills training.") +
      K("Conclusion: IT replicates pre-existing inequality; question the notion of meritocracy"))
