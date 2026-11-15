from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(3, "Max Weber (1864–1920): Social Action, Authority, Rationalisation", "Sessions 5–6", 5)
    sub("Session plan and Weber's approach", 4,
      T(["Session item","Detail"],
        [["Objective","Key Weberian concepts: ideal types and social action"],
         ["Subtopics","Verstehen, ideal type, subjective meaning of social action, types of authority, iron cage"],
         ["Readings","Fulcher &amp; Scott (2003); Ritzer &amp; Goodman (2003)"]]) +
      P("<b>In plain words:</b> Durkheim looked at society from outside; Weber looks from <b>inside the person</b> — what meaning does the actor give their action? The <b>individual is at the centre</b> of analysis."))
    sub("Verstehen and social action", 5,
      F("Sociology = 'a science which attempts the interpretive understanding of social action in order thereby to arrive at a causal explanation of its course and effects.'\nSocial action: action that, 'by virtue of the subjective meaning attached to it by the acting individual (or individuals), takes account of the behaviour of others and is thereby oriented in its course.'") +
      K("<b>Verstehen</b> (German) = to understand in a deep way: grasp the subjective meanings and motives actors give their actions in a specific context",
        "Subjective meanings explain why people behave as they do") +
      TRAP("Social action must <b>take account of others</b>. Purely reflex behaviour is not social action."))
    sub("Value neutrality", 4,
      K("Keep objectivity: don't let personal prejudice bias the study","Separate personal values from analysis for an accurate understanding"))
    sub("Ideal types", 5,
      P("<b>In plain words:</b> an ideal type is a <b>simplified model</b> that pulls out the essential features of something (bureaucracy, capitalism). 'Ideal' means pure/abstract — <b>not</b> 'best'.") +
      K("Analytical tool, not an accurate picture of reality","Lets us <b>compare</b> real cases with the model and see how close they are",
        "Examples: ideal type of <b>bureaucracy</b> (hierarchy, division of labour, impersonal rules, written records, merit selection); of <b>capitalism</b> (rational calculation, profit maximisation, market competition); the 3 types of authority; the 4 types of action"))
    sub("Four ideal types of social action", 5,
      T(["Type","Driven by","Example"],
        [["<b>Emotional (affective)</b>","Emotions, feelings","Fit of rage; joy at a celebration; helping a friend out of empathy"],
         ["<b>Traditional</b>","Custom, habit, tradition passed through generations","Cultural holidays, ceremonies, family roles by custom"],
         ["<b>Value-rational</b>","Deeply held values, beliefs, ethics — outcome doesn't matter","Giving much of one's income to charity from belief in helping others"],
         ["<b>Instrumental-rational</b> (means-end)","Calculated, efficient pursuit of a goal; choose best means","Studying for good grades; buying stocks for profit; fitness routine for health"]]) +
      T(["Value rationality","Instrumental rationality"],
        [["Acts to further or display values; material outcomes don't matter; only concern = values are expressed","Action is a <b>tool</b> to reach a goal; decide how to use resources as instruments to that goal"]]) +
      K("Tradition = values and beliefs passed on; people guided by the past","Modern societies favour <b>rationality</b>: deliberate, matter-of-fact calculation of the most efficient way to a task"))
    sub("Three types of authority (legitimate domination)", 5,
      T(["","Traditional","Rational-legal","Charismatic"],
        [["Basis","Long-standing customs and beliefs; inheritance or divine anointment","Belief in legitimacy of laws, rules; right of office holders to act under them","Extraordinary personal qualities and hold over followers"],
         ["Resides in","The person (by birth/tradition)","The <b>office</b>, not the person","The person's charisma"],
         ["Examples","Monarchies, tribal chiefs, patriarchal households, hereditary succession","Modern democracies, bureaucratic states, corporations, constitutions","Prophets (Jesus, Muhammad, Buddha), Gandhi, Martin Luther King Jr., Lenin, the Tatas"],
         ["Key feature","Bound by precedent — can't invent new rules","Impersonal, rule-bound, through bureaucracy; dominant in the modern world","Unstable, anti-institutional; needs ongoing proof (success)"],
         ["Sub-types / notes","Patriarchalism, patrimonialism (state as personal property), feudalism","US presidency: authority passes to the next president","Can be for good or bad"]]) +
      K("<b>Routinisation of charisma</b> (Veralltäglichung): charisma can't outlive the leader unless it becomes traditional (dynasty) or rational-legal (church bureaucracy, party)",
        "All three are <b>ideal types</b>; real systems mix them (a president's office + charisma; British monarchy = traditional inside a rational-legal state)"))
    sub("Bureaucracy", 5,
      P("<b>In plain words:</b> bureaucracy is the purest form of rational-legal authority: a highly structured, formal, <b>impersonal</b> organisation with a clear hierarchy and rules.") +
      T(["Characteristic","Meaning"],
        [["Specialisation / division of labour","Fixed areas of duty"],["Formal rules and regulations","Fixed jurisdictions governed by rules"],
         ["Clear hierarchy","Chain of command, lines of authority"],["Impersonality","Rules applied the same to everyone"],
         ["Written documents ('the files')","Records kept"],["Merit-based appointment","Technical qualification, not birth or charisma"],
         ["Separation of private and official life","Office is not personal property"],["Career with fixed salary","Promotion by seniority/merit"]]) +
      K("Efficient and predictable, but impersonal and potentially dehumanising → <b>iron cage</b>"))
    sub("The Protestant Ethic and the Spirit of Capitalism", 5,
      P("<b>In plain words:</b> why did modern rational capitalism appear first in Protestant Western Europe (and the US)? Weber argued that <b>religious ideas</b> helped create it — culture shaping the economy, the reverse of Marx.") +
      F("Observation: Protestants, especially Calvinists, over-represented among German business leaders\nSpirit of capitalism: disciplined, rational pursuit of profit as an end in itself, almost a moral duty + frugality + reinvestment + no idle luxury (Benjamin Franklin: 'time is money')\nCalvinist <b>predestination</b>: God already chose the saved (the elect) → anxiety → worldly success = <b>sign</b> (not cause) of salvation\n→ <b>inner-worldly asceticism</b>: prove faith by methodical work in a <b>calling</b> (Beruf), not by withdrawing like monks\n→ hard work + restrained consumption → reinvested profit → capital accumulation") +
      TRAP("Success was evidence of salvation, <b>not</b> a way to earn it."))
    sub("The iron cage and disenchantment", 5,
      K("Once established, rational capitalism no longer needs religion — the religious 'soul' evaporates, leaving a mechanical shell that traps people in efficiency and profit",
        "'Specialists without spirit, sensualists without heart'",
        "Iron cage = a social order so rational and organised that it is an invisible prison; people become unfeeling robots without individuality",
        "More rationalisation and bureaucracy → <b>disenchantment</b>, loss of freedom and human agency",
        "Rebuttal to economic determinism: ideas and values have <b>independent causal power</b>"))
    sub("Ritzer: McDonaldization and the irrationality of rationality", 5,
      P("<b>In plain words:</b> George Ritzer (<i>The McDonaldization of Society</i>) says the fast-food model is spreading to all for-profit institutions — universities, hospitals, sport, leisure. It extends Weber's rationalisation theory.") +
      T(["Dimension","Meaning"],
        [["<b>Efficiency</b>","'The optimum method for getting from one point to another'"],
         ["<b>Calculability</b>","Quantity (portion size, cost, time) — 'quantity has become equivalent to quality'"],
         ["<b>Predictability</b>","Same products and services over time and in all places, for clients and workers"],
         ["<b>Control through non-human technology</b>","Fast-moving queues, limited menus, few options, uncomfortable seats, scripted worker behaviour"]]) +
      K("No going back to home-cooked meals, chefs free to create, meals with surprises",
        "<b>Irrationality of rationality</b>: formal rationality fixes the best means by rules → leaves little choice → irrational outcomes; people dislike constraint → iron cage of scientific management"))
