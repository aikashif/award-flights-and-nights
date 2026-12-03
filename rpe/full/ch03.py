from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(3, "Scientific Conduct & Scientific Misconduct", "Unit 2 · core of the exam", 5)
    sub("Conditions for ethical scientific conduct", 5,
      K("Purpose: public good over private good; desire to enhance human knowledge",
        "The research is <b>justified, necessary</b> and adds to existing knowledge",
        "Researchers are <b>qualified</b> to carry it out",
        "<b>Risks</b> to participants are outweighed by <b>benefits</b>",
        "Data management complies with law (e.g. data protection)",
        "Animals used only if there is <b>absolutely no alternative</b> (Added: the 3Rs — replace, reduce, refine)"))
    sub("Good scientific practice: 3 principles and 6 aspects", 5,
      T(["3 overarching principles","6 aspects of good practice"],
        [["<b>Honesty</b>","Research planning and conduct"],["<b>Transparency</b>","Data management"],["<b>Accountability</b>","Publication and communication"],
         ["","Authorship"],["","Collaborative research"],["","Conflicts of interest"]]) +
      T(["Institutional processes to ensure good conduct","Role"],
        [["Research training","By experts certified by reputed research universities"],["Internal audit by Research Dean's office","Checks academic research, ethical guidelines, data protection"],
         ["Institutional Research Ethics Committee","Reviews and approves projects (IRB/IEC)"],["Supervisors / committee members","Monitor student research"],
         ["Peer review","Scientific review of publications"]]))
    sub("Questionable research practices vs misconduct", 5,
      T(["Questionable research practices (QRP)","Scientific misconduct (FFP)"],
        [["Conscious or unconscious bias","<b>Fabrication</b>: making up data — unreported construction of data or substitution with fictitious data"],
         ["Sloppy methods or analyses","<b>Falsification</b>: distorting data — manipulating materials, equipment, processes; changing or leaving out data so research misleads"],
         ["Ignoring ethical guidelines","<b>Plagiarism</b>: using others' ideas, processes, results, text or special terms without proper credit"],
         ["Denying authorship to qualifying contributors; cooking data, data mining, concealing conflicts of interest",""]]) +
      K("Slide graphic: 3 categories — fabrication (making up data), falsification (distorting data), questionable research practices (cooking data, mining data, concealing conflicts of interest)") +
      TRAP("Fabrication = inventing data that never existed. Falsification = real data changed, selected or manipulated (e.g. duplicated image presented as a second experiment)."))
    sub("Who commits misconduct, and how often is it reported?", 4,
      T(["2008 Gallup poll of 2,296 NIH-funded researchers","Share"],
        [["Type suspected: fabrication or falsification","61%"],["Type suspected: plagiarism","35%"],["Other","4%"],
         ["Reported by the survey respondent","26%"],["Reported by someone else","35%"],["Not reported","34%"]]) +
      T(["Rank of researcher suspected of fraud","Share"],
        [["Postdoctoral fellow","26%"],["Senior PI","21%"],["Other","21%"],["Assistant professor / scientist","17%"],["Graduate student","16%"]]) +
      K("Source: The Scientist, 'Fixing fraud'","Misconduct happens at every career level — senior researchers too (Das case)"))
    sub("Why misconduct is unacceptable", 5,
      K("Brings <b>false knowledge</b> into a discipline","May <b>harm</b> those who rely on that knowledge (patients, policy)","Hurts the scholar's career and credibility","Breaks <b>public trust</b> in research",
        "Also (Added): wastes funds and others' time following false leads; leads to retractions; damages institutions and co-authors",
        "Fulbright quote: 'Science has … expanded our knowledge and our power, but not our capacity to use them with wisdom'"))
    sub("Scientific objectivity: questions to ponder", 4,
      K("What is science? Is scientific objectivity possible? How deep are differences between disciplines?",
        "Is there one scientific method for humanities, social and natural sciences? Is truth absolute or relative to perspective?",
        "Are there moral norms specific to science? What are scientists' responsibilities to society?",
        "For objectivity we must discuss the <b>nature of evidence</b>, the role of <b>theoretical perspectives</b>, meaning and interpretation, and ethics",
        "Slides: 'Perspective' cartoon and 'Different perspectives' photo"))
    sub("Responding to allegations of research misconduct", 5,
      F("1. <b>Report</b> the allegation (to research integrity officer / Dean of Research)\n2. <b>Preliminary assessment</b>: is it within the definition of misconduct? enough evidence?\n3. <b>Detailed inquiry / investigation</b>: secure raw data and notebooks, interview people, expert opinion, respondent's reply\n4. <b>Sanctions</b> if proven, under the university's research integrity policy (warning, retraction, loss of grants, termination)") +
      K("Fair process (Added): confidentiality, presumption of innocence, right to respond, protect the whistle-blower, proportionate outcome, notify journals and funders",
        "Honest error or difference of opinion is <b>not</b> misconduct; intent matters (Das: 'intentional', 'designed to deceive')"))
    sub("Applying it: the two 2024 misconduct cases", 5,
      T(["Case","Key facts","Points to make"],
        [["Poulomi &amp; Heena (ORI case 'Were these slides falsified?')","Two 'separate' experiments show identical forensic images; films overlap exactly; experiment cannot be repeated; senior colleagues agree it's a duplicate; Heena insists","Story not credible (biological/forensic samples always vary); mentor must be fair but act; evidence = raw data, notebooks, original films, metadata, instrument logs, expert opinion; weighing on Poulomi: Heena's welfare, lab reputation, her own liability, false accusation risk; costs of wrong decision: published false data or ruined career; consult imaging technicians, lab managers, co-workers, integrity office"],
         ["Dipak Das, UConn (resveratrol)","145 instances of fabrication/falsification, Photoshop; 60,000-page report; 11 journals notified; ~$900,000 grants declined; claimed racism","Media hype amplifies weak/false findings; grant misuse harms institution (repay, lose funding, reputation, audits); evaluate racism claim on <b>evidence</b> (due process was followed); identity bias can exist — seek help from ombudsperson, integrity office, COPE, funders; COPE and research office protect integrity"]]))
