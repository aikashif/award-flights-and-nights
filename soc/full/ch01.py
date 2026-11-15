from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(1, "Émile Durkheim (1858–1917): Social Facts, Suicide, Solidarity", "Sessions 1–2", 5)
    sub("Who Durkheim is and why he matters", 4,
      P("<b>In plain words:</b> Durkheim, a French thinker, helped <b>found sociology</b> as its own science, separate from philosophy and history. His big idea: society is a real thing with its own forces, and those forces shape what individuals think and do.") +
      T(["Session item","Detail"],
        [["Objective","Introduce <i>Division of Labour</i> (1893), <i>Rules of Sociological Method</i> (1895), <i>Suicide</i> (1897)"],
         ["Subtopics","Social fact, division of labour, suicide, forms of solidarity"],
         ["Readings","Fulcher &amp; Scott (2003) <i>Sociology</i>; Ritzer &amp; Goodman (2003) <i>Sociological Theory</i>"]]) +
      K("Academic sociology has existed since the late 19th century","Durkheim studied societies and social groups, not individual minds",
        "His approach is <b>structuralist</b>: social structures strongly shape social action","Theoretical school: <b>functionalism</b>"))
    sub("Social facts", 5,
      P("<b>In plain words:</b> a <b>social fact</b> is a way of thinking, feeling or acting that exists <b>outside</b> any one person but still <b>pushes</b> people to behave in certain ways. Example: manners. Even if you ignore them, they still exist in your society.") +
      T(["Feature","Meaning"],
        [["<b>External</b>","Exists outside the individual; belongs to society or the group as a whole"],
         ["<b>General</b>","Applies to almost all members of a group, and touches almost all areas of life"],
         ["<b>Binding / coercive</b> (endowed with power of coercion)","Compels people to follow society's norms; you feel the pressure if you break them"],
         ["Ways of feeling, thinking and acting","What social facts consist of"]]) +
      T(["Type","Meaning","Examples"],
        [["<b>Material</b>","Institutionalised norms and laws; written codes or directly observable; <b>tangible</b>","Law, currency, government, architecture, technology"],
         ["<b>Non-material</b>","Unwritten codes of conduct, best practices; not visible but felt; <b>intangible</b>","Morality, values, chivalry, collective sentiments"]]) +
      K("Examples listed: religion, law, currency, government, morality, chivalry, technology, architecture, language, the family"))
    sub("Rules of method: treat social facts as 'things'", 5,
      F("1. Social facts must never be reduced to the level of the individual\n2. Because the whole is more than the sum of its parts ('1 + 1 = 3')\n3. Treat social facts as <b>things</b>: realities with their own laws, apart from how they appear to individuals\n4. Social facts go beyond intuition → study them by <b>observation and measurement</b>\n5. The distinctive subject matter of sociology = the study of social facts") +
      K("<b>Positivism</b>: study society like the natural sciences — empirical evidence (experiments, statistics), objective, logical, unbiased",
        "Research questions and hypotheses tested by controlled observation",
        "Sociology studies <b>institutions</b> and large social forces, <b>not individuals</b>") +
      TRAP("Durkheim = positivist and structuralist. Weber = interpretive (Verstehen) and individual-centred. Do not mix them up."))
    sub("Collective consciousness (conscience collective)", 5,
      P("<b>In plain words:</b> society is held together by a <b>shared set of beliefs, ideas and values</b> — the collective consciousness. Like social facts, it becomes so strong it seems to have a life of its own, independent of any person.") +
      K("Collective beliefs and practices are <b>coercive</b> on individuals as actors",
        "Strong in traditional (mechanical) societies; weaker and vaguer in modern (organic) societies"))
    sub("Suicide (1897): a social fact", 5,
      P("<b>In plain words:</b> suicide looks like the most private act, yet Durkheim showed that <b>suicide rates</b> follow social patterns. He did not study why one person kills themself; he studied the <b>social conditions</b> that raise or lower the rate.") +
      T(["Not only…","…but also"],
        [["Individual personality","Social relationships"],["Mental or emotional state","Community and family ties; religion"],
         ["Personal circumstances","<b>Social integration</b> and <b>social regulation</b>"]]) +
      K("He looked at: cohesiveness of society; a person's standing in society; standing in religious, social and occupational groups",
        "Suicide rate = a social fact: it shows <b>relative regularity</b> and patterns (not an exactly constant number) → open to statistical study",
        "Link: C. Wright Mills' <b>sociological imagination</b> — connect personal troubles to wider social structures",
        "Using rates we can predict suicide levels from social and economic change"))
    sub("Integration, regulation and the four types of suicide", 5,
      P("<b>In plain words:</b> two forces matter. <b>Integration</b> = how connected you feel to groups. <b>Regulation</b> = how much society guides you with rules and norms. Both <b>too little</b> and <b>too much</b> cause suicide.") +
      T(["Force","Level","Type","Meaning and example"],
        [["Social integration","Too <b>low</b>","<b>Egoistic</b>","Not belonging; excessive individualism; isolated, little support; meaninglessness, apathy, depression"],
         ["","Too <b>high</b>","<b>Altruistic</b>","Self-sacrifice for the group's perceived benefit (dying for a cause, not for self-interest)"],
         ["Moral regulation","Too <b>low</b>","<b>Anomic</b>","Normlessness, moral confusion; sudden change, e.g. extreme financial loss"],
         ["","Too <b>high</b>","<b>Fatalistic</b>","Oppressive rules, extreme expectations remove the self — slavery, persecution; feel destined by fate"]]) +
      F("Diagram axes: integration (vertical) — altruistic at top (high), egoistic at bottom (low)\nRegulation (horizontal) — anomic at left (low), fatalistic at right (high)") +
      TRAP("Anomic = <b>low regulation</b>; egoistic = <b>low integration</b>. Fatalistic is the opposite of anomic; altruistic the opposite of egoistic."))
    sub("Functionalism", 5,
      P("<b>In plain words:</b> society is like a body or a hanging mobile: each part — government, economy, education, family, media, religion — depends on the others and contributes to the <b>stability and functioning</b> of the whole (equilibrium).") +
      K("Each institution has a function that keeps society in balance","Durkheim is a founder of functionalist theory (later Parsons, Merton — Added)"))
    sub("Division of labour and the two forms of solidarity", 5,
      P("<b>In plain words:</b> what holds society together? In simple societies, <b>sameness</b>. In modern societies, <b>difference</b> — because specialisation makes us need each other. The division of labour's real function is <b>moral</b>: it creates solidarity.") +
      F("'The economic services that it can render are insignificant compared with the moral effect that it produces, and its true function is to create between two or more people a feeling of solidarity.' (1893, p. 17)") +
      T(["","Mechanical solidarity","Organic solidarity"],
        [["Society","Traditional, simple, pre-industrial, small groups","Modern, complex, industrial, large population"],
         ["Basis of unity","<b>Likeness</b> — same values, religion, background","<b>Interdependence</b> — different specialised roles"],
         ["Division of labour","Weak; no specialisation; each group does all functions (family, economic, political, religious)","Complex; many occupations; no unit can produce everything"],
         ["Collective consciousness","Strong, clear, intense, religion-based; shared by all","Weaker, fewer and more ambiguous shared ideas; individualism"],
         ["Law","<b>Repressive / punitive</b>","<b>Restitutive</b> (restore relations, compensation)"],
         ["Diversity","Homogeneous","Diverse occupations, ethnicities, religions, politics"],
         ["Institutions","Family does nearly everything","Family + education (skilled workers) + other institutions"]]) +
      K("Two key variables: (1) <b>extent of the division of labour</b>; (2) <b>extent of shared collective consciousness</b>") +
      TRAP("'Organic' = like body organs that differ but depend on each other. It is the <b>modern</b> form, not the 'natural' simple one."))
    sub("Anomie", 5,
      P("<b>In plain words:</b> anomie = <b>normlessness</b> — a breakdown of the shared rules that used to guide and unite people. People feel lost, isolated and anxious because society no longer reflects their values.") +
      K("Meaning: 'lack of the usual social or moral standards'",
        "Arises when old shared norms break down, e.g. rapid change; or when society does not provide jobs paying a living wage",
        "Durkheim: modern industrial societies are marked by moral confusion, i.e. anomie",
        "Results: isolation, anxiety (weak social control), feeling of not belonging; people react in different ways",
        "Link to suicide: low regulation → <b>anomic suicide</b>",
        "Added: Merton later used anomie in strain theory (gap between goals and means)"))
    sub("Learning outcomes checklist", 4,
      L("How Durkheim created sociology as a science","Why social facts and collective consciousness matter","How sociology should be studied (positivism, social facts as things)",
        "Sociology studies institutions, not individuals","Suicide research and its social factors; predicting suicide from social/economic change",
        "Foundation of his theory of structure; how functionalism creates equilibrium","Mechanical vs organic solidarity","How suicide relates to anomie"))
