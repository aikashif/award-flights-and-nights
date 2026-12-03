from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(0, "Exam Pattern & How to Answer Case Questions", "read first", 5)
    sub("What the end-term looks like (Spring 2024 and Fall 2024)", 5,
      T(["Item","Spring 2024","Fall 2024"],
        [["Course","DS-C-005 Research &amp; Publication Ethics, PhD","Same"],["Time / marks","3 hours, 50 marks, closed book","3 hours, 50 marks, closed book"],
         ["Structure","3 case studies: 20 + 20 + 10 (choice of one in Q3)","5 case studies × 10 marks (each 2 questions × 5 marks)"],
         ["Question style","10 short questions × 2 marks; 5 × 4 marks; 2 × 5 marks","2 × 5 marks per case"],
         ["Cases","Falsified forensic images (ORI case: Poulomi &amp; Heena); Dipak Das resveratrol fraud (UConn); ESRC cases: Waite (asylum seekers, forced labour) OR Heywood (integrity in UK/China/HK public services)","Data fabrication + image duplication; duplicate publication (Chinese → English); no informed consent (retrospective consent); authorship disputes (omitted student; gift author); copyright permission for a textbook figure"]]) +
      P("<b>In plain words:</b> the exam does not ask you to list definitions. It gives a <b>real misconduct story</b> and asks what you think, why, and what should be done. You score by <b>naming the ethical concept</b>, <b>applying it to the facts</b>, and <b>recommending fair steps</b>."))
    sub("Topics that came up (frequency)", 5,
      T(["Topic","2024 Spring","2024 Fall","Chapter"],
        [["Fabrication / falsification / image manipulation","✔✔","✔","3"],["Handling an allegation: evidence, mentor role, fair process, costs of a wrong decision","✔","✔","3"],
         ["Institutional response, COPE, university research office","✔","✔","3, 5"],["Duplicate / redundant publication, self-citation, translation","","✔","5, 6"],
         ["Informed consent, retrospective consent, ethics committee (IRB/IEC)","✔","✔","4"],["Vulnerable participants, anonymity, 'do no harm', illegality","✔","","4"],
         ["Authorship disputes, gift/guest authorship, authorship forms","","✔","5, 6"],["Copyright, permission, fair use","","✔","5"],
         ["Media hype of research, grant misuse, identity politics / allegations of bias","✔","","3, 6"],["Awareness and training of early-career researchers","","✔","3"]]) +
      K("Expect the same style: <b>5 case studies × 10 marks</b> or <b>20 + 20 + 10</b>","Philosophy, metrics and databases have not been directly asked, but use them to support answers (e.g. 'publish or perish', API scores as motive for misconduct)"))
    sub("A 5-step frame for every case answer", 5,
      F("1. <b>Identify</b> the issue and name it: fabrication / falsification / plagiarism / duplicate publication / gift authorship / lack of consent / copyright\n2. <b>Principle</b>: which value is broken — honesty, transparency, accountability, respect for persons, beneficence (do no harm), justice, fairness to co-authors\n3. <b>Apply to facts</b>: quote 1–2 details from the case (identical images, uniform animal numbers, consent never taken)\n4. <b>Process / who acts</b>: author → co-authors → supervisor/PI → institution (research integrity office, ethics committee) → journal (editor, COPE flowchart) → funder\n5. <b>Recommend + justify</b>: fair, proportionate steps (explanation, raw data, investigation, correction, retraction, training) and why they protect science and the public") +
      K("For 'Do you think…?' questions: give a clear <b>Yes/No/It depends</b>, then 2–3 reasons, then a balanced point",
        "Use course vocabulary: public vs private good, FFP, QRP, COPE, IRB, informed consent, autonomy, anonymity, confidentiality, beneficence, retraction, expression of concern, ICMJE authorship",
        "Each 5-mark answer ≈ 1 page; 2-mark answer ≈ 4–6 lines") +
      TRAP("Don't just retell the story. Name the concept, judge it, and recommend action with reasons."))
