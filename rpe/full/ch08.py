from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(8, "Research Metrics and Research Databases", "Unit 6", 4)
    sub("Why metrics matter (and their ethical risks)", 4,
      P("<b>In plain words:</b> metrics count publications and citations to estimate impact. Committees, funders and collaborators use them — so they also create pressure that can drive misconduct and predatory publishing.") +
      T(["Use (Elsevier quick reference card)","Metrics"],
        [["Decide where to publish","CiteScore, SJR, SNIP, journal impact factor"],["Online profile","Percentile benchmarks, scholarly activity, mentions"],
         ["Promotion and tenure portfolio","h-index, citation count, percentile benchmarks, media mentions"],["Apply/report to funders","h-index, FWCI, citation count, media mentions, journal metrics"],
         ["Benchmark a research group","FWCI, field-weighted downloads, h-index (same field)"]]) +
      K("Gaming: excessive self-citation, citation cartels, salami slicing, predatory journals with fake impact factors (Added)",
        "Responsible use (Added): DORA (2012) and the Leiden Manifesto — judge the work, not the journal's IF"))
    sub("Key research metrics", 5,
      T(["Metric","Level","Meaning"],
        [["<b>Citation count</b>","Document/author","Number of citations received since publication"],
         ["<b>Document count</b>","Author/journal","Number of items published (use ORCID iD to collect)"],
         ["<b>h-index</b>","Author","h papers each cited at least h times; balances quantity and quality; corrects for one very highly cited paper or many uncited ones"],
         ["<b>Journal Impact Factor (JIF)</b>","Journal","Yearly average citations to articles published in the previous <b>2 years</b> (Clarivate, JCR, Web of Science); proxy for a journal's importance"],
         ["<b>CiteScore</b>","Journal","Average citations to recent documents; launched by <b>Elsevier, Dec 2016</b>, alternative to JIF; based on Scopus (Added: since 2020 uses a 4-year window)"],
         ["<b>SJR</b> (SCImago Journal Rank)","Journal","Weighted citations — a citation from a prestigious journal counts more"],
         ["<b>SNIP</b> (Source Normalised Impact per Paper)","Journal","Citations normalised for the field's citation habits"],
         ["<b>FWCI</b> (Field-Weighted Citation Impact)","Document/author","Citations ÷ expected for similar documents; 1.00 = world average; 1.48 = 48% above"],
         ["Altmetrics (Added)","Document","Online attention: news, social media, policy documents"],
         ["g-index, i10-index (Added)","Author","g: top g papers have ≥ g² citations; i10: papers with ≥ 10 citations (Google Scholar)"]]) +
      F("JIF 2024 = citations in 2024 to items published in 2022 + 2023 ÷ citable items published in 2022 + 2023\nExample: 600 citations / 200 items = <b>3.0</b>\nh-index example: citations 25, 18, 10, 6, 5, 2 → 5 papers have ≥ 5 citations → <b>h = 5</b>") +
      TRAP("JIF describes a <b>journal</b>, not the quality of one article or author."))
    sub("Research databases", 5,
      T(["Database","Coverage and access","Provider"],
        [["<b>Library catalogues</b>","Search a library's holdings by keyword, title, author, subject, series (card catalogues → online)","Libraries"],
         ["<b>Scopus</b>","≈ 71 million items, 1.4 billion references; multidisciplinary; journal rankings, author profiles, h-index calculator; limited free preview, full access by subscription","Elsevier"],
         ["<b>ScienceDirect</b>","≈ 16 million items; 2,500 journals, 40,000+ e-books from Elsevier; searching free (full text often paid)","Elsevier"],
         ["<b>Web of Science</b> (Web of Knowledge)","≈ 100 million items, 1.4 billion references; multidisciplinary; subscription only; institutions usually provide WoS or Scopus","Clarivate (formerly Thomson Reuters)"],
         ["<b>SSRN</b>","Preprint/working-paper repository ('Tomorrow's Research Today'); ~934,000 papers from ~484,000 researchers, 50+ disciplines","Elsevier (Added)"],
         ["<b>EBSCO free databases</b>","EBSCO Open Dissertations (1.2 million+ theses), GreenFILE (environment), LISTA (library and information science), Teacher Reference Center (230+ journals)","EBSCO"],
         ["<b>DOAJ</b>","Directory of Open Access Journals: community-curated, independent; ≈ 14,600 journals, 133 countries, 4.9 million articles; free","DOAJ"],
         ["<b>ERIC</b>","Education research; filters for peer reviewed and full text","US Institute of Education Sciences"],
         ["<b>JSTOR</b>","Journals, primary sources, books; open-access content; Text Analyzer","JSTOR (ITHAKA)"]]) +
      K("Ethical use: cite what you read, prefer indexed peer-reviewed sources, use legal access (library, OA versions), check retractions"))
