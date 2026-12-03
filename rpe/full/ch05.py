from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(5, "Publication Ethics: COPE, Misconduct, Authorship, Copyright", "Unit 3 · examined every year", 5)
    sub("COPE: Committee on Publication Ethics", 5,
      P("<b>In plain words:</b> COPE is the global body that sets best practice for ethical publishing and helps editors and publishers handle problems (plagiarism, authorship disputes, fake data). Journals that are COPE members follow its flowcharts.") +
      K("Non-profit; mission: define best practice in scholarly publishing ethics and assist editors, publishers and others",
        "Educates and supports, to make ethical practice the norm of publishing culture",
        "Founded <b>1997</b> by a small group of medical journal editors in the <b>UK</b>; now <b>12,000+</b> members in all fields",
        "Offers cases with advice (COPE Forum), guidance, education modules, flowcharts; authorship discussion document") +
      T(["COPE's 10 core practices",""],
        [["1. Allegations of misconduct (incl. whistle-blowers, pre- and post-publication)","2. Authorship and contributorship"],
         ["3. Complaints and appeals","4. Conflicts of interest / competing interests"],
         ["5. Data and reproducibility","6. Ethical oversight (consent, vulnerable groups, animals, confidential data)"],
         ["7. Intellectual property (copyright, plagiarism, redundant publication)","8. Journal management"],
         ["9. Peer review processes","10. Post-publication discussions and corrections"]]))
    sub("Why publication ethics matters", 5,
      T(["Harm to the research community","Harm to participants and the public"],
        [["Loss of trust in journals and research","Unethical research may directly harm participants"],
         ["Damage to careers, incl. innocent co-authors","Practice and policy may be based on fraudulent research"],
         ["Damage to institutions' reputations","Future research and funding misdirected"],
         ["Corruption of the evidence base; waste of time, effort, funds",""]]))
    sub("How common is misconduct? (Fanelli 2009)", 5,
      K("Systematic review: screened <b>3,207</b> papers; meta-analysis of <b>18</b> surveys of fabrication/falsification (not plagiarism)",
        "<b>2%</b> (95% CI 0.9–4.5) admitted misconduct themselves; <b>14%</b> (9.9–19.7) knew of misconduct by others",
        "Fanelli D. (2009) 'How Many Scientists Fabricate and Falsify Research?', <i>PLOS ONE</i> 4(5): e5738") +
      TRAP("2% = self-admitted; 14% = observed in others. Real rates are likely higher (under-reporting)."))
    sub("Who can commit publication misconduct?", 5,
      T(["Actor","Possible misconduct"],
        [["Authors / researchers","Unethical research; fabrication; falsification incl. image manipulation; plagiarism; selective reporting; redundant publication; inappropriate authorship; gift and ghost authorship; undeclared conflicts of interest"],
         ["Editors","Biased selection; favouring friends; breaching confidentiality; intentional delays for rivals"],
         ["Reviewers","Plagiarism of ideas/text/data; undeclared conflicts; breaching confidentiality; intentional delays"],
         ["Publishers","Same as reviewers (slide); also predatory practices (Ch 7)"],
         ["Funders","Suppressing inconvenient results; delaying publication; denying authors data access; biasing presentation; hiding their involvement"]]))
    sub("How journals prevent misconduct", 5,
      T(["Target","Measures"],
        [["Authors","Information and awareness; list authors' contributions; conflict-of-interest disclosure; ethics approval and reporting guidelines; post-publication debate; authorship guidance; screen for plagiarism, redundancy, image manipulation"],
         ["Reviewers","Conflict-of-interest disclosure; clear confidentiality expectations"],
         ["Editors","Processes for editors' and board members' conflicts; publish conflicts of all decision-making editors"]]) +
      K("Editors' concerns in arts, humanities, social sciences (COPE survey, Inside Higher Ed 2019): <b>authorship</b> (plagiarism accusations, fake submissions, plagiarism detection, self-plagiarism, multi-author contributions); <b>peer review</b> (responses to feedback, confidentiality, reviewer delays, alternative models, conflicting reviews, abuse); <b>mentoring</b> (attribution standards, minimising <b>salami publishing</b>, awareness, helping international authors with language)",
        "Qualitative research in these fields is harder to review and verify"))
    sub("Authorship: who deserves credit", 5,
      P("<b>In plain words:</b> an author is someone who made a real intellectual contribution and takes responsibility for the work. Credit must not be given away as a favour or taken from those who earned it.") +
      T(["ICMJE criteria (all four needed — Added)",""],
        [["1. Substantial contribution to conception/design, or data acquisition, analysis or interpretation","2. Drafting or critically revising for important content"],
         ["3. Final approval of the version published","4. Agree to be accountable for all aspects of the work"]]) +
      T(["Problem","Meaning"],
        [["<b>Gift / guest / honorary</b> author","Listed without contribution (HoD, supervisor, famous name) — COPE: remove the suspected gift author"],
         ["<b>Ghost</b> author","Real contributor (often a paid writer or junior) left out"],
         ["Omitted author","Contributor denied credit (e.g. student whose thesis was used)"],
         ["Order disputes","Who is first/corresponding author"]]) +
      K("Fall 2024 case 1: student left off a paper from her thesis; supervisor 'forgot'. COPE: send request to the journal; correction only if <b>all authors consent</b>. Student could pursue via ombudsperson, research integrity office, journal, COPE; supervisor's power makes students reluctant",
        "Fall 2024 case 2: gift authorship to a senior researcher who didn't know. Red flags: long author lists on simple papers. Remedies: contributor statements (e.g. <b>CRediT</b> taxonomy — Added), <b>authorship forms</b> signed by all authors before submission",
        "Authorship forms help but don't solve power pressure → also need institutional policy, training, safe reporting") +
      TRAP("Funding, supervision or being Head of Department alone does <b>not</b> qualify for authorship — acknowledge them instead."))
    sub("Duplicate / redundant publication, self-plagiarism, salami slicing", 5,
      T(["Practice","Meaning"],
        [["<b>Duplicate (redundant) publication</b>","Same study/data/results published again without disclosure — incl. in another language"],
         ["<b>Self-plagiarism</b> (text recycling)","Reusing your own published text without citation"],
         ["<b>Salami slicing</b>","Splitting one study into many thin papers to increase count"]]) +
      K("Fall 2024 case: English manuscript identical to the authors' own earlier Chinese paper, uncited",
        "Translated publication is acceptable <b>only</b> with permission of both editors, full disclosure, citation of the original, and clear notice to readers (ICMJE 'acceptable secondary publication' — Added)",
        "Why it's wrong: double-counts evidence (meta-analyses), wastes reviewers' time, may breach copyright of the first publisher, misleads about novelty",
        "Lack of awareness is a real cause among early-career researchers — training helps but must be combined with supervision, clear journal policies and incentives that value quality over quantity"))
    sub("Copyright, permissions and fair use", 5,
      P("<b>In plain words:</b> reusing a figure, table or text from a published work needs permission from the <b>copyright holder</b> — usually the <b>publisher</b>, because authors transfer copyright when they publish.") +
      K("Fall 2024 case: MK asked the textbook publisher and got free permission — correct",
        "Why ethically necessary: respects creators' labour and rights, honest attribution, legal compliance, avoids liability for the journal",
        "If the fee can't be paid: ask for a waiver or academic rate; ask the original author; use an open-licensed (Creative Commons) alternative; <b>redraw/adapt</b> a new figure from the underlying data with citation ('adapted from'); describe and cite instead of reproducing; quote a minimal part under <b>fair use / fair dealing</b> (Indian Copyright Act s.52 allows fair dealing for research, criticism and review — Added); ask the journal or institution library for help",
        "Never reproduce without permission just because it's 'critical'") +
      TRAP("Ask the <b>publisher</b>, not the author, unless the work is open access under a licence allowing reuse."))
    sub("Corrections, retractions and handling allegations", 5,
      T(["Tool","When"],
        [["Correction (erratum / corrigendum)","Honest error in part of a paper"],["<b>Expression of concern</b>","Serious doubts while investigation is pending"],
         ["<b>Retraction</b>","Findings unreliable (fabrication, falsification, major error), plagiarism, duplicate publication, unethical research"],
         ["Rejection / withdrawal","Before publication"]]) +
      K("Journal steps (COPE): ask author for explanation and <b>raw data / original images</b> → if unsatisfactory, contact the author's <b>institution</b> to investigate → reject or retract; inform co-authors; publish notices; COPE never advises banning authors (legal risk)",
        "Fall 2024 Q1: image duplication and too-uniform animal numbers — author can explain only with original slides, lab records, animal logs; journal can ask for raw data, independent expert review, institutional inquiry, reject, notify institution, retract if published"))
