from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(6, "Publication Misconduct: Case Studies with Model Answer Points", "Week 9 + past papers", 5)
    sub("Class case 1: cooked-up data during COVID lockdown", 5,
      P("<b>Facts:</b> student had ethics approval and a paper accepted in a Scopus-indexed special issue; lockdown stopped data collection; student invented data from own ideas without telling the supervisor; supervisor found out and asked the editor to pull the paper.") +
      T(["Question","Answer points"],
        [["Did the supervisor do right?","Yes — fabricated data must not be published; protects science, journal and student's future. Better still: first talk to the student, document facts, report through the research integrity process, and give a fair hearing"],
         ["Did the student do right?","No — this is <b>fabrication</b>. Right action: tell the supervisor and editor honestly, request extension, change design (online interviews with amended ethics approval), or withdraw"],
         ["Lessons","Pressure (publish or perish, Scopus) drives misconduct; honesty and transparency; supervisors must create a safe space to report problems; amendments need IRB approval first"]]))
    sub("Class case 2: suspected plagiarism (COPE Forum)", 5,
      P("<b>Facts:</b> single author; similarity check showed <b>48%</b> overlap with a 5-author published paper in the introduction, methods and discussion; no citation; author didn't reply.") +
      K("COPE advice: contact the author once more with a clear <b>deadline</b>; say the institution will be asked to investigate if no reply",
        "No universal similarity cut-off — varies by discipline and editor; one study found <b>15%</b> a useful threshold; editors must read the overlap, not just the score",
        "If no malicious intent (e.g. junior researchers) → <b>educational</b> approach; intent is better judged by the institution",
        "Journal can't move the paper forward until questions are answered",
        "COPE <b>never</b> advises banning authors (legal implications)",
        "Class case 3: 'Possible plagiarism' (COPE case) — same process",
        "Lesson: 'Make your research count. Publish ethically.'"))
    sub("Fall 2024 exam: model answer points", 5,
      T(["Case","Q","Answer points"],
        [["Data fabrication + image duplication","Can the author explain credibly?","Only if genuine: original slides/stained sections, lab notebooks, animal records showing deaths, raw images with metadata. Uniform numbers in a high-mortality procedure and identical cell distribution with two antibodies are very unlikely → explanation hard; software can't detect, but experts can"],
         ["","Steps if not satisfied","Reject; contact institution for investigation (COPE); request raw data; inform co-authors; if already published — expression of concern then retraction; share with other journals if duplicate submission"],
         ["Duplicate publication (Chinese → English)","Must you cite your own earlier paper in another language?","Yes — it is the same data; readers, reviewers and meta-analysts must know; editors of both journals should agree; mark as secondary publication"],
         ["","Lack of awareness? Training enough?","Yes, a major cause for early-career researchers, but not the only one (pressure, incentives, weak supervision). Training is necessary but not sufficient — add mentoring, clear policies, checks, consequences"],
         ["No informed consent","Why is retrospective consent unethical?","See Ch 4: autonomy, consent must precede intervention, no real choice later, harm-free outcome doesn't fix the process"],
         ["","Non-medical research?","Rarely, with IRB approval, minimal risk, where prior consent impossible; ethics approval itself can't be retrospective"],
         ["Authorship: omitted student","Was refusing to pursue right?","Understandable (power imbalance) but not ideal; could write to the journal (COPE: all authors must agree), use university grievance/integrity office, ombudsperson, keep evidence (thesis drafts, emails)"],
         ["Authorship: gift author","Mandatory authorship forms?","Yes — create accountability, make contributions explicit; reduce but don't eliminate gift authorship; add contributor statements, training, policies against coercion"],
         ["Copyright","Why permission from publisher?","Publisher holds copyright after transfer; respect property and credit; legality"],
         ["","No money for fee?","Waiver request, redraw from data with citation, open-licensed alternative, fair dealing for minimal use, cite and describe"]]))
    sub("Spring 2024 exam: model answer points", 5,
      T(["Question","Answer points"],
        [["Is Heena's story believable?","No — forensic/biological images always vary; exact overlap of imperfections shows the same film"],
         ["Poulomi's role as mentor","Support and guide, but uphold integrity; check raw data; give Heena a fair chance to explain; report to research integrity officer; not cover up"],
         ["Evidence needed","Original films, raw data, lab notebooks, dates, instrument and sample logs, image metadata, independent expert analysis, witness statements"],
         ["What weighs on Poulomi","Fairness to a struggling mentee, risk of false accusation, lab reputation, her own responsibility as PI, possible publication of false data, legal/HR process"],
         ["Other experts to consult","Imaging technician, lab manager, co-workers who saw the experiments, statistician, other labs using the method, research integrity office"],
         ["Cost of a wrong decision to Poulomi / Heena","Poulomi: reputation, funding, retractions, liability. Heena: unjust career damage if innocent, or continued misconduct if guilty"],
         ["Importance to science and lab","False results mislead others and courts (forensic!), waste resources; lab trust and morale; fairness to colleagues"],
         ["Das: media hype","Distorts public understanding; inflates weak evidence; creates pressure; spreads false claims fast"],
         ["Institution and grant misuse","Repay funds, lose grants (UConn declined ~$900,000), audits, reputational loss, retractions in 11 journals, harm to co-workers"],
         ["Das' racism claim","Judge by evidence: 3-year investigation, 145 instances, 'intentional', 'designed to deceive' → claim not supported; but bias can exist generally"],
         ["Identity politics; where to seek help","Possible in peer review and hiring; seek help from university ombudsperson, research integrity office, grievance cells, COPE, funders, professional bodies"],
         ["Role of COPE and research office","COPE: guidance, flowcharts, forum for editors; research office: policies, training, ethics review, investigations, sanctions"]]))
