from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(9, "Revision: Key Terms and Quick Comparisons", "revise last", 5)
    sub("Glossary of exam terms", 5,
      T(["Term","Meaning"],
        [["Ethics / morality","Formal system guiding conduct / personal beliefs"],["Axiology","Place of values in research"],["Ontology / epistemology","Nature of reality / how we know"],
         ["Fabrication","Making up data"],["Falsification","Manipulating data, images, processes, or omitting results"],["Plagiarism","Using others' work without credit"],
         ["FFP","Fabrication, falsification, plagiarism = research misconduct"],["QRP","Questionable research practices: bias, sloppy methods, data mining, hiding conflicts"],
         ["Duplicate / redundant publication","Same work published twice without disclosure"],["Salami slicing","Splitting one study into many papers"],
         ["Self-plagiarism","Reusing own text without citation"],["Gift / guest / honorary author","Credit without contribution"],["Ghost author","Contributor not credited"],
         ["Conflict of interest","Interest that could bias judgement (money, relationships)"],["Informed consent","Voluntary, informed, capable, understood agreement before participation"],
         ["Assent","Child's own agreement besides guardian's consent"],["IRB / IEC / RERB","Ethics committee that approves human-subjects research"],
         ["Belmont principles","Respect for persons, beneficence, justice"],["Anonymity vs confidentiality","Identity unknown even to researcher / known but protected"],
         ["COPE","Committee on Publication Ethics (UK, 1997)"],["ICMJE","International Committee of Medical Journal Editors (authorship criteria)"],
         ["Retraction / expression of concern","Withdraw unreliable paper / warning during investigation"],["APC","Article processing charge for OA"],
         ["Predatory journal","Charges fees without real peer review or editorial service"],["Hijacked journal","Fake site copying a real journal's title"],
         ["Think. Check. Submit.","Checklist to choose trusted journals"],["h-index / JIF / CiteScore / SJR / SNIP / FWCI","See Ch 8"]]))
    sub("Compare in one line", 5,
      T(["Pair","Difference"],
        [["Fabrication vs falsification","Invented data vs real data distorted"],["Misconduct vs honest error","Intent to deceive vs mistake (correct it)"],
         ["Research ethics vs publication ethics","Helsinki, IRB, laws vs ICMJE, COPE, journal policy"],["Anonymity vs confidentiality","No identifiers at all vs identifiers protected"],
         ["Gold vs green OA","Publisher's site (APC) vs self-archived repository copy"],["Popper vs Kuhn","Falsification vs paradigm shift"],
         ["Public vs private good","Knowledge for society vs degree, API, career"],["Methodology vs method","Logic of inquiry vs tool"],
         ["JIF vs h-index","Journal-level 2-year citations vs author-level balance of output and citations"]]))
    sub("Ten golden lines for answers", 5,
      L("Research ethics exists to protect <b>truth, people and trust</b>",
        "Purpose of research should be <b>public good over private good</b>",
        "Good practice = <b>honesty, transparency, accountability</b>",
        "Consent must be <b>prior, voluntary, informed and documented</b>",
        "Ethics approval is <b>prospective</b>, never retrospective",
        "Follow <b>COPE</b>: query author → seek explanation and raw data → involve institution → correct or retract",
        "Authorship = <b>contribution + accountability</b>; never a gift",
        "Disclose and cite <b>prior and translated</b> versions of your work",
        "Ask the <b>copyright holder (publisher)</b> for permission; adapt or redraw if needed",
        "Publish in <b>indexed, peer-reviewed</b> journals; use Think. Check. Submit."))
