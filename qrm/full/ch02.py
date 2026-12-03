from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(2, "Problem Statement, Introduction and Literature Review", "Problem & LR deck", 5)
    sub("Flow of research", 4,
      F("Define problem, aim and objectives → literature review → formulate research questions → develop conceptual model (constructs, hypotheses) → identify methodology (approach, sampling, instrument) → data collection (ethical approval first) → data analysis → findings discussion → recommendations, implications, conclusion") +
      K("Comic ('Says who?' — 'Me, et al.'): every claim in academic writing must be supported by data or a reliable source"))
    sub("Identifying a societal problem and writing the problem statement", 5,
      F("1. Review literature: reports, government data, legitimate bodies, news, papers, chapters, proceedings\n2. Identify gaps (e.g. little research on how mental-health policies become accessible services)\n3. Consider real-world challenges (funding, staff shortage, stigma, infrastructure, regional gaps)\n4. Engage stakeholders (policymakers, professionals, NGOs, service users)\n5. Focus on relevance and impact\nFormula: <b>CAUSE → is leading to → PROBLEM → is leading to → CONSEQUENCE</b>\nExample: 'Inadequate implementation of public mental health policies is leading to unequal access to affordable and timely mental health services, resulting in persistent unmet mental health needs among vulnerable populations.'") +
      T(["Sample problem statements",""],
        [["Social media","High exposure → social comparison, cyberbullying → low self-esteem → anxiety, depression"],
         ["Gender","Cultural norms normalise inequality and violence → acceptance of gender-based violence"],
         ["Sanctions","Limit access to goods and finance → poverty, humanitarian crises"],["Cyberspace","No global norms → tension → cyber threats, harder diplomacy"],
         ["Literature","Few marginalised voices → under-representation → narrow view of identity"],["Language","Decline of indigenous language → loss of practices and cultural identity"]]))
    sub("Writing the introduction", 5,
      T(["Part","Example: women in contemporary Indian literature"],
        [["Introduction to the topic","Literature shapes gender perceptions; novels show women in evolving roles"],
         ["Context and background","Women once shown in domestic frames; post-liberalisation novels show resistant characters; feminist literary theory"],
         ["Societal problem statement","Little analysis of how agency and autonomy are built in Indian English novels after 2010"],
         ["Significance","Adds to feminist scholarship; understanding of post-liberalisation narratives"],
         ["Scope and limitations","Scope: Indian English novels after 2010, urban women. Limits: no regional-language works; textual analysis only"],
         ["Structure of thesis/paper","Chapter outline"]]) +
      T(["Not in the introduction","Why"],
        [["Detailed literature review ('Smith 2015 found…')","Belongs to LR"],["Methodological details (regression, simulations)","Belongs to methodology"],
         ["Results and findings","Belong to results"],["Heavy jargon upfront","Start simple, then theory"],["Personal anecdotes","Only in reflexive fields (autoethnography)"]]))
    sub("Literature review: meaning and purpose", 5,
      P("<b>In plain words:</b> a literature review is a <b>critical survey</b> of what is already known on a topic — it summarises, evaluates and finds gaps, not just lists studies.") +
      T(["Why do a literature review","Source"],
        [["Foundation: theory and context; fits work into the field","Creswell 2013"],["Identifies gaps and opportunities","Booth, Sutton &amp; Papaioannou 2016"],
         ["Refines research questions and hypotheses","Ridley 2012"],["Methodological insights",""],["Avoids duplication","Randolph 2009"],["Enhances credibility","Hart 2018"]]))
    sub("Searching: keywords, Boolean operators, themes", 4,
      K("Combine keywords: 'social media AND adolescents AND self-esteem' (narrow); 'mental health OR anxiety OR depression' (broad)",
        "Boolean: AND, OR, NOT; exact phrases in quotes: \"gender-based violence\"",
        "Take keywords from relevant articles; use database thesaurus / subject terms") +
      T(["","Keywords","Themes"],
        [["Definition","Specific search terms","Broader ideas emerging from the literature"],["Purpose","Find studies","Organise and synthesise the review"],
         ["Nature","Concise, predefined","Conceptual, emergent"],["Example","'social media', 'adolescents'","'Impact of social media on self-esteem'"]]))
    sub("Types of literature review", 5,
      T(["Type","Meaning","Example / reference"],
        [["<b>Narrative</b> (traditional)","Broad overview without strict method; interpretive; common in social science","Social media and public opinion on climate change (Green, Johnson &amp; Adams 2006)"],
         ["<b>Systematic</b>","Structured search, appraisal, synthesis with pre-defined inclusion criteria; transparent, replicable","Interventions reducing gender bias in STEM (Petticrew &amp; Roberts 2006)"],
         ["<b>Theoretical</b>","Compares theories, frameworks, models","Social capital: Bourdieu vs Coleman vs Putnam (Torraco 2005)"],
         ["<b>Meta-analysis</b>","Systematic review that statistically combines effect sizes","CBT for adolescent anxiety (Borenstein et al. 2009)"]]))
