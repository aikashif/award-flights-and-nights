from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(4, "Protecting Participants: Consent, IRB, Belmont Principles", "Research ethics · examined every year", 5)
    sub("Three domains of research ethics (Tangen 2014)", 5,
      P("<b>In plain words:</b> research ethics is not one thing. Reidun Tangen's 'ethical matrix' shows three overlapping areas, and quality of research (and research metrics) sits where they meet.") +
      T(["Domain","Standards"],
        [["<b>A. Ethics within the research community</b>","Freedom of research, independence, professional integrity, good research practice, respect for colleagues and students = quality of the research process and results (complex because ontology, epistemology, theory and methodology are inseparable)"],
         ["<b>B. Protection of participants</b>","Protect from harm; respect dignity, integrity, freedom = well-being and autonomy; weigh risks and benefits for participants and their groups; listen to participants' voices; respect reputation and interests of groups and organisations"],
         ["<b>C. Value and role of research in society</b>","Relevance for practice and policy; value for groups (e.g. children); instrumental value (applicability) or value as independent systemic critique"]]) +
      K("Source: Tangen (2014), 'Balancing Ethics and Quality in Educational Research — the Ethical Matrix Method', <i>Scandinavian Journal of Educational Research</i> 58(6)"))
    sub("Protections owed to research subjects (code of ethics)", 5,
      T(["Protection","Includes"],
        [["From physical or psychological harm","Loss of dignity, autonomy, self-esteem"],["Privacy and confidentiality","Identity and data protected"],
         ["Against unjustifiable deception","Deception only if justified, approved and debriefed (Added)"],
         ["Voluntary informed consent","Guardians consent for minors; minors over about 7 also give their own <b>assent</b> (age may vary)"]]) +
      K("Ethics sources (slide): <b>research</b> — Declaration of Helsinki, institutional ethics committee, local laws; <b>publication</b> — ICMJE, COPE, journal editorial policies"))
    sub("Voluntary informed consent: the four elements", 5,
      P("<b>In plain words:</b> a person agrees to take part <b>freely</b>, <b>knowing</b> what will happen, and <b>able</b> to decide. (The slide text is the Nuremberg Code wording — Added.)") +
      T(["Element","Meaning"],
        [["<b>Capacity</b>","Legal capacity to consent"],["<b>Voluntariness</b>","Free choice, no force, fraud, deceit, duress, over-reaching or coercion"],
         ["<b>Information</b>","Nature, duration, purpose; methods; expected inconveniences and hazards; possible effects on health or person"],
         ["<b>Comprehension</b>","Enough understanding to make an 'enlightened decision'"]]))
    sub("What a consent form must cover", 5,
      L("What participants are asked to do, by whom, for what purpose; researcher's identity, affiliation, contact; <b>IRB contact</b>",
        "Risks of taking part","Rights: review material and <b>withdraw</b> at any time",
        "Whether real names, other names or <b>pseudonyms</b> will be used","How results will be disseminated; any benefits (money or other)",
        "Freedom to take part or not <b>without prejudice</b>","Children: signed by legal guardian (children can't give full consent)",
        "Written in second person ('You have the right to…') and plain language"))
    sub("IRB / ethics committee: what it checks and when review is needed", 5,
      T(["IRB criteria",""],
        [["Risks above 'minimal risk'?","Risks minimised? reasonable vs benefits?"],["Equitable subject selection; no coercion in recruitment","Appropriate consent process and documentation"],
         ["Data monitoring for subject safety","Privacy and confidentiality provisions"],["Extra safeguards for vulnerable people","Is annual continuing review enough? Do staff have expertise?"]]) +
      K("Review needed only for <b>research with human subjects</b>: a living individual about whom an investigator (professional or student) obtains (1) data through <b>intervention or interaction</b> (incl. email, participant observation) or (2) <b>identifiable private information</b> (where people expect no observation, or information given for a purpose and not expected to be public)",
        "Approved protocols reviewed <b>at least annually</b> until data collection ends",
        "<b>Amendments must be approved before</b> implementation — except an urgent change for subjects' safety, which must be reported to the IRB promptly",
        "JGU: <b>Research &amp; Ethics Review Board Committee (RERB)</b> ensures JGU research meets international standards; protects JGU and researchers from issues and delays; improves publication and grant chances and credibility") +
      TRAP("Ethics approval comes <b>before</b> data collection. It cannot be granted after the fact."))
    sub("The Belmont Report: three principles", 5,
      T(["Principle","Meaning","Requirements"],
        [["<b>Respect for persons</b>","Treat people as autonomous; never only as a means to an end","Obtain and document informed consent; respect privacy; extra protection for those with limited autonomy"],
         ["<b>Beneficence</b>","Minimise harm, maximise benefit","Least-risk procedures; use data from procedures already done; risks reasonable vs benefits and knowledge; keep confidentiality promises; monitor data for safety"],
         ["<b>Justice</b>","Fair sharing of burdens and benefits","Select subjects equitably; avoid exploiting vulnerable or convenient populations"]]) +
      K("Belmont Report (US, 1979 — Added) after abuses such as the Tuskegee syphilis study"))
    sub("Exam application: retrospective consent", 5,
      P("<b>In plain words:</b> Fall 2024 Q3 — patients were punctured and treated without consent; the authors asked to get consent <b>afterwards</b>. Why is that unethical even if no one was harmed?") +
      K("Consent protects <b>autonomy</b> (respect for persons) — the right to decide <b>before</b> anything is done to your body or data; afterwards the choice is gone",
        "Patients can't refuse or withdraw from what already happened → consent becomes a formality; may be pressured to agree",
        "Absence of harm is luck, not ethics; ethics judges the <b>process</b> (deontology), not only the outcome",
        "IRB approval ≠ consent; approval assumed consent would be taken → protocol violation; report to IRB",
        "Journal: cannot publish; may report to institution (COPE); authors must disclose",
        "Non-medical research: retrospective consent can be acceptable only in narrow, IRB-approved cases — e.g. covert observation or naturally occurring data where prior consent would defeat the study, minimal risk, debriefing and right to withdraw data; retrospective <b>ethics approval</b> is generally not acceptable"))
    sub("Exam application: vulnerable participants (ESRC cases)", 5,
      T(["Case","Ethical issues","Good practice from the case"],
        [["Dr Louise Waite — asylum seekers and refugees' experiences of forced labour (England)","'Doubly vulnerable' hidden population; gatekeepers; meaningful consent; anonymity through analysis and write-up; illegality (status, work); trauma; power imbalance","Iterative 'do no harm' discussions; anonymity explained, independence from authorities stressed; written consent at the <b>end</b> (after they know what they shared) + redaction + debriefing; participants help choose interpreters; neutral, convenient venues (not like Home Office interviews); monitoring data at the end; 'serious harm' protocol and referral; no official IDs; self-chosen pseudonyms; password-protected contacts; multiple access routes (snowballing limited); mobile phones to withdraw any time; flexible place and time"],
         ["Prof. Paul Heywood — integrity management in UK, China, Hong Kong public services","Studying possibly corrupt powerful officials; duty to participants vs duty to citizens; anonymity in small populations; IP logs on government intranet; metadata","Full anonymity but use information to expose corrupt <b>practices</b> not named people; clear survey introduction = informed consent; group Grades 1–5 to enlarge pool; no department details; careful metadata; guarantees even against a 'motivated intruder'; work with governments but keep control of data"]]) +
      K("For a Delhi / India replication: refugee status and fear of police/deportation, language and interpreters, literacy (oral consent), gatekeeper NGOs, risk of disclosure of illegality, data protection (DPDP Act 2023 — Added), researcher safety, political sensitivity; for officials — hierarchy, fear of reprisal, RTI, small senior cadres easy to identify"))
