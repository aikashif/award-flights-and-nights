from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(7, "Open Access, Fake Journals and Predatory Publishers", "Unit 4 · weeks 7 and open-access deck", 5)
    sub("Open access: meaning and models", 5,
      P("<b>In plain words:</b> open access (OA) means <b>anyone can read and download</b> the paper free. It does <b>not</b> mean anyone can publish in the journal, and not all OA journals are fake.") +
      T(["Model","How it works"],
        [["<b>Gold</b> OA (+ print)","Final article free on the publisher's site; often an <b>APC</b> (article processing charge) paid by author/funder"],
         ["<b>Green</b> OA (+ print)","Author self-archives a version in a repository (institutional, SSRN); journal may be subscription"],
         ["<b>Hybrid</b> OA","Subscription journal (library fees) + APC to make single articles open — 'double dipping' concern"],
         ["<b>Diamond / platinum</b> OA (Added)","Free to read and free to publish; subsidised"]]) +
      T(["Who subsidises APCs / OA",""],
        [["University in-house journals (Open Journal Systems)","Consortiums"],["Academic societies","Foundations and non-profits"],
         ["Governments (e.g. NSF, NIH)","Institutional grants to pay APCs"]]) +
      K("<b>Knowledge Unlatched</b> (Sept 2012, Frances Pinter): 'Global Library Consortium' model for OA books, response to the crisis in monograph publishing; partner OAPEN hosts the collection",
        "OA citation advantage: ScienceOpen collection by Jon Tennant — most studies (46) found an OA citation advantage, 7 found none, others inconclusive"))
    sub("Why fake journals exist", 5,
      K("Technology made online OA publishing easy","A market for OA charging authors (APC model)","<b>'Publish or perish'</b> pressure in academia (and API scores in India)",
        "Market size: about <b>USD 74 million</b> in 2014 (BMC Medicine study); predatory publishers published about <b>0.5 million</b> articles in 2014",
        "Numbers of predatory publishers and journals rose sharply 2012–2016; hijacked journals up <b>283%</b> (2015–2017)",
        "Authors from Asia and Africa make up <b>&gt;75%</b> of authors in predatory journals"))
    sub("Two kinds of fake journals and their features", 5,
      T(["Kind","Meaning"],
        [["Non-existent journals","Only a website to exploit researchers"],["<b>Hijacked / clone</b> journals","Copy the title of a well-known journal with a fake website"]]) +
      T(["Features of fake journals (Butler 2013, <i>Nature</i> 495: 'The dark side of publishing')",""],
        [["1. No revision or peer review","2. Weak websites, simple submission format"],["3. No clear scope; 'multidisciplinary'","4. Very short time from submission to publication"],
         ["5. Fee hidden; told privately after acceptance","6. Claim links to Europe and the West"],["7. Publish repetitive papers or copies from other journals","8. Spam e-mail advertising"],
         ["9. Grand names: 'World', 'International', 'Global'",""]]) +
      T(["Signs a journal may be predatory (American College of Sports Medicine)",""],
        [["Open access and require fees","Poor or no editing and peer review"],["Unethical business practices; services not as advertised","<b>False claims about impact factors or indexing</b>"],
         ["Don't follow accepted publishing standards","Aggressive solicitation of manuscripts"]]) +
      K("Definition (Shamseer et al.): predatory journals 'actively solicit manuscripts and charge publication fees without providing robust peer review and editorial services' — no agreed definition",
        "Photo of a librarian among shelves: likely <b>Jeffrey Beall</b>, who coined 'predatory publishing' and kept 'Beall's list' (Added)"))
    sub("India and predatory publishing", 5,
      K("Nature Asia headline: 'India tops submissions in predatory journals'",
        "Moher et al. (2017, <i>Nature</i>): Indians were <b>27%</b> of senior authors in biomedical fake journals",
        "Shen &amp; Björk (2015, <i>BMC Medicine</i> 13:230): Indians wrote <b>35%</b> of articles in fake journals 2010–2014; corresponding authors by region: <b>India 34.7%</b>, Asia excl. India 25.6%, Africa 16.4%, North America 9.2%, Europe 8.8%, South America 2.3%, Australia 1.5%",
        "Publishers' location (2014 infographic): India 27.1%, North America 17.5%, Asia excl. India 11.6%, Europe 8.8%, Africa 5.5%, not determined 26.8%",
        "Dora &amp; Kampa (2023), 'Predatory Publishing in Indian LIS Research', <i>Serials Review</i> 49(1–2): authors by institution — <b>state universities 42.88%</b>, government colleges 16.76%, private/deemed universities 8.61%, national institutes 7.83%, private colleges 7.60%, central universities 6.94%, other countries 6.66%, others 2.71%",
        "Added: UGC's response — UGC-CARE list (2019) of credible journals"))
    sub("Harm of publishing in predatory journals", 5,
      K("<b>GcMAF case</b>: an unapproved anti-cancer drug paper was retracted from <i>Cancer Immunology and Immunotherapy</i>, yet articles promoting it appeared in predatory journals; the drug sold online at €660 per 2.2 ml vial claiming it was 'peer reviewed and published by some of the world's top journals' → patients harmed",
        "Pollutes the evidence base; misleads policy and the public; wastes funds",
        "Author's work is not indexed, poorly preserved, not credible; harms career and institution's reputation",
        "Class question: what harm to society or environment if you publish in a predatory journal?"))
    sub("How to identify trusted journals and contain predatory publishing", 5,
      T(["Tool","Use"],
        [["<b>Think. Check. Submit.</b>","Cross-industry checklist (ALPSP, DOAJ, INASP, ISSN, LIBER, OASPA, STM, UKSG, publishers): do you know the publisher? have you read its papers? is it easy to contact? is peer review clear? is it indexed (DOAJ)? COPE/OASPA member? are fees clear?"],
         ["Elsevier <b>Researcher Academy</b>","Free e-learning for early/mid-career researchers (e.g. 'Finding the right journal')"],
         ["DOAJ, Scopus, Web of Science, UGC-CARE (Added)","Check genuine indexing (fake journals claim false indexing and impact factors)"]]) +
      K("Elsevier recommends: education and awareness with partners; key role for institutes and funders; evaluation focused on <b>quality over quantity</b>; transparent citation-based metrics and partnerships to assess research performance"))
