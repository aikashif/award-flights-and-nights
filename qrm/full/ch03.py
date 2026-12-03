from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(3, "Research Gap, Problem, Questions and Objectives", "RG–RP–RQ–RO deck", 5)
    sub("From individual gaps to a consolidated research gap", 5,
      F("Step 1 Identify gaps in each study — types: theoretical, methodological, contextual, population, time, practical\nStep 2 Categorise gaps into themes\nStep 3 Look for common threads — what do they point to together?\nStep 4 Write one consolidated gap statement") +
      T(["Study","Gap","Category"],
        [["A","No research on digital learning in rural schools","Contextual"],["B","Few compare teachers' vs students' views","Stakeholder"],["C","No longitudinal evidence","Temporal"]]) +
      F("Consolidated gap: 'Although digital learning is widely studied, existing research largely overlooks rural school contexts, fails to integrate perspectives of both teachers and students, and rarely applies longitudinal designs…'"))
    sub("Aligning the gap with an underpinning theory", 5,
      K("Choose a theory that explains the gap: <b>Diffusion of Innovations (DOI)</b> — how, why and how fast innovations spread in a social system: social context, communication channels, time, adopter types (innovators, early adopters, early majority, late majority, laggards — Added: Rogers)",
        "Stakeholder gap → teachers and students may be different adopter categories",
        "Rural context → social systems and communication networks, infrastructure, peer influence, culture",
        "Time gap → adoption is a process over time",
        "Revised research problem: research focuses on individual acceptance and overlooks the <b>social diffusion process</b> in marginalised contexts → need a diffusion-based framework"))
    sub("Writing research questions and objectives", 5,
      T(["","Qualitative RQs","Quantitative RQs","Research objectives"],
        [["Form","Open-ended, exploratory","Specific, measurable, testable","Action statements derived from RQs"],
         ["Focus","How? Why? What are the experiences/perspectives?","What relationship? To what extent? How much? How significant?","Start with verbs: to explore, examine, measure, analyse, compare, evaluate"],
         ["Aim","Meanings, processes, narratives","Measure variables, test hypotheses",""]]) +
      T(["Topic: social media and academic performance","Qualitative","Quantitative"],
        [["RQ1","How do students perceive the impact of social media on study habits?","What is the relationship between hours on social media and GPA?"],
         ["RQ2","What challenges do students face balancing social media and studies?","Does excessive use significantly predict lower study time?"],
         ["RQ3","How does social media influence motivation and concentration?","Are there gender differences in the effect?"],
         ["RO1","To explore students' perceptions…","To measure the relationship…"],["RO2","To understand the challenges…","To analyse the effect…"],["RO3","To examine how social media influences…","To compare differences…"]]) +
      TRAP("Qualitative RQs avoid 'relationship', 'effect', 'significant' — those are quantitative words."))
