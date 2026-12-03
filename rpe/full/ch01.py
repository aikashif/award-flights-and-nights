from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(1, "Philosophy, Ethics and the Purpose of Research", "Unit 1", 4)
    sub("What is philosophy?", 4,
      P("<b>In plain words:</b> philosophy is careful, rational thinking about the deepest questions: what exists, how we know, and how we should act.") +
      T(["Source of the word","Meaning","Idea"],
        [["Greek <i>philo</i> + <i>sophia</i>","Love of wisdom","Study to gain wisdom"],
         ["Indian <i>darshan</i>","Sight, seeing","See things as they are"],["<i>Nazariya</i>","Perspective","See things from a particular viewpoint"]]) +
      F("Philosophy = 'the rational investigation of the truths and principles of being, knowledge, or conduct'") +
      K("Slide cartoons on <b>perspective</b>: the man on the island shouts 'Boat!', the man in the boat shouts 'Land!' — same situation, different viewpoint; photos of the same road from two angles (points A–D)",
        "Lesson: researchers see from a position — so we need ethics and transparency about our perspective (link: reflexivity, axiology)"))
    sub("What is ethics? Ethics vs morality", 5,
      F("Ethics = 'that branch of philosophy dealing with values relating to human conduct, with respect to the rightness and wrongness of certain actions and to the goodness and badness of the motives and ends of such actions'") +
      K("Judges <b>actions</b> (right/wrong) and <b>motives and ends</b> (good/bad)",
        "Ethics = formal system of beliefs that guide behaviour; morality = more personal, varies by person (from the metrics deck)",
        "Cartoon: 'It's only an ethical dilemma if you have a conscience' — ethics needs conscience, not just compliance",
        "Signpost words: values, right, morals, benefit, dilemma, compliance, wrong, choice") +
      T(["Main ethical theories (Added — useful in answers)","Test of a right action"],
        [["Consequentialism / utilitarianism","Best outcomes for the greatest number (risks vs benefits)"],
         ["Deontology (Kant)","Follow duties and rules; treat people as ends, never only as means (consent!)"],
         ["Virtue ethics","What would an honest, fair, responsible researcher do?"],
         ["Justice / rights","Fair distribution of burdens and benefits; respect rights"]]))
    sub("Why philosophy and ethics in a research course?", 5,
      T(["Research ethics covers…","Meaning"],
        [["Honesty and integrity","No fabrication, falsification, plagiarism"],["Objectivity","Avoid bias in design, analysis, reporting"],
         ["Protection of human subjects","Consent, privacy, do no harm"],["Care of animal subjects","Use only if no alternative; humane treatment"],
         ["Confidentiality","Protect participants' data and identity"],["Respecting copyright / IPR","Permission, credit, citation"],
         ["Responsible publication","No duplicate publication, honest authorship"]]))
    sub("Purpose of research: public good vs private good", 5,
      T(["Public good (altruistic, intrinsic)","Private good (material, instrumental)"],
        [["Seek to know what we don't know","Get a doctorate for career advancement"],["Expand the horizon of knowledge","Publish papers for <b>UGC API</b> (Academic Performance Indicator) scores and rankings"]]) +
      K("It is about the conflict between the interests of the few and the greater good — how we organise society and relate to each other",
        "Ethical research puts <b>public good over private good</b> (repeated in Scientific Conduct deck)",
        "Exam use: private-good pressures (publish or perish, API, promotions, grants, fame) are the <b>motives</b> behind misconduct (Das case, Heena case)"))
    sub("Five purposes (types) of research", 5,
      T(["Purpose","Aim"],
        [["<b>Basic</b> research","Understand how the world works"],["<b>Applied</b> research","Understand a problem and its nature"],
         ["<b>Formative</b> evaluation","Improve an intervention aimed at solving a problem"],["<b>Summative</b> evaluation","Judge whether an intervention succeeded"],
         ["<b>Action</b> research","Rapidly solve an immediate problem"]]) +
      K("Final slide: <b>purpose of research → research questions → research methods → research ethics</b> — all depend on purpose"))
    sub("Knowledge: scientific knowledge and theories of knowledge", 5,
      K("Types of knowledge discussed: new knowledge, scientific methods, research methods",
        "<b>Scientific knowledge</b>: systematic research following detailed guidelines → specific findings derived by set methodologies → new knowledge") +
      T(["Theory of knowledge","Idea"],
        [["<b>Karl Popper — falsifiability</b>","A theory is scientific only if it can be proven false. Knowledge grows by testing tentative theories against evidence. Coffee example: TT1 'coffee wakes me up' → evidence 'I drank and fell asleep' falsifies it → TT2 'sometimes coffee energises me and sometimes it makes me sleep'"],
         ["<b>Thomas Kuhn — Structure of Scientific Revolutions</b>","Normal science → anomalies build up → crisis → revolution → <b>paradigm shift</b> → new knowledge, new paradigm (a cycle)"],
         ["<b>Indigenous knowledge</b>","'Other ways of knowing and doing': understandings, skills, philosophies of societies with long interaction with nature; part of language, classification, resource use, ritual, spirituality; basis for locally appropriate sustainable development"]]) +
      TRAP("Popper = falsification of tentative theories; Kuhn = paradigm shifts after crisis. Don't swap them."))
    sub("Research methods (overview)", 4,
      T(["","Qualitative","Quantitative","Mixed"],
        [["Data","Insights, events, experiences in depth","Numbers; systematic calculation","Both"],
         ["Reasoning","<b>Inductive</b>: specific observations → broader understanding → new theory","<b>Deductive</b>: broad theory → specific testable concept","Both"],
         ["Needs","Determination, detail, commitment; creativity in interpretation","Strict methodology; detail before data collection; can falsify theories",""]]) +
      K("<b>Community-based participatory research</b> (photo: PRIA, Participatory Research in Asia): community takes part from start to end — raising questions, gathering data, analysing and interpreting"))
