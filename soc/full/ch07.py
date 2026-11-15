from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(7, "Gender, Sexuality and Sexism at Work", "Sessions 12–13", 5)
    sub("Session plan", 3,
      T(["Item","Detail"],
        [["Objectives","Sex vs gender; socialisation of gender roles; family and household as a site of domination and patriarchy; violence against women; construction of masculinity and its pressures; LGBTQ movements; intersectionality"],
         ["Subtopics","Cisgender, socialisation, gender binary, heteronormativity, patriarchy, hegemonic masculinity, non-binary expression"],
         ["Readings","Wade &amp; Ferree (2019) <i>Gender: Ideas, Interactions, Institutions</i>, ch. 1–3; Jeyaranjan, Krishnan &amp; Anandhi (2002) 'Work, caste and competing masculinities', <i>EPW</i> 37(43)"],
         ["Pedagogy","Lecture, discussion, prompt-bias and data deconstruction using AI"]]))
    sub("Sex vs gender", 5,
      T(["Term","Meaning"],
        [["<b>Sex</b>","Physical differences: primary sexual characteristics (reproductive organs) and secondary (hair growth, breast tissue, body fat)"],
         ["<b>Gender</b>","The <b>symbolism of masculinity and femininity</b> we connect to being male-bodied or female-bodied"]]) +
      F("'Gender as the content and sex as the container' — Delphy (2002)\n'Gender is not something we are born with, and not something we have, but something we <b>do</b>' (West &amp; Zimmerman 1987) — something we <b>perform</b> (Butler 1990)\n'Women (and men) are not born, they are made' — Simone de Beauvoir") +
      TRAP("'Doing gender' = West &amp; Zimmerman; 'performativity' = Judith Butler; 'content/container' = Delphy."))
    sub("Stereotypes, distinction and stratification", 5,
      K("Gender binary thinking leads to <b>stereotypes</b> = fixed, oversimplified, distorted ideas about categories of people",
        "Employed women still described as 'wife of', 'mother of', 'daughter of'; proverb: 'He who follows his wife's advice will never see the face of god'",
        "<b>Distinction</b> = efforts to distinguish one's group from others; when women began wearing heels (1600s) men abandoned them as a sign of masculinity → clothing as artefacts of masculinity/femininity",
        "Distinction must be kept up to value some people more (power, prestige, wealth); classes, race, gay/straight, parties all divide us",
        "Group membership gives belonging but also uneven power"))
    sub("Gender is socially constructed: evidence", 5,
      T(["Evidence","Point"],
        [["Pink and blue (Anne Fausto-Sterling 2000)","Late 19th–early 20th c. America: <b>blue for girls, pink for boys</b> — colour codes are arbitrary signs that got 'naturalised'"],
         ["John Ibson (2006)","Old photos of men in intimate poses that today would be read as 'gay'"],
         ["Margaret Mead (1935), New Guinea","If biology decided gender roles, cultures would not differ. <b>Arapesh</b>: men and women both 'feminine'; <b>Mundugumor</b>: both 'masculine'; <b>Tchambuli</b>: roles opposite to the West"],
         ["Fausto-Sterling (2000)","'Labeling someone a man or a woman is a social decision'; beliefs about gender shape the knowledge produced about sex"],
         ["Blackless et al. (2000)","About <b>1 in 100</b> babies born with bodies that differ from standard male or female (intersex)"]]) +
      K("Socialisation: being a girl or boy is an <b>ongoing accomplishment</b>, done by the person and by those who interact with them",
        "Gender must be learned, <b>taught and enforced</b>; it requires work; we cannot do it alone",
        "Gender is <b>asymmetrical</b>: 'a gender system is first and foremost a <b>prestige structure</b>' (Ortner &amp; Whitehead 1981)"))
    sub("The gender binary and its problems", 5,
      K("<b>Gender binary</b>: only two kinds of people — male-bodied masculine and female-bodied feminine; men and women grouped as if all alike",
        "Men and women have more similarities than differences",
        "Intersex bodies prove not everyone fits two opposite sexes",
        "Gender identity = who we feel we are; may differ from social expectations (becoming a 'man' or 'woman' in India involves more than physical growth)",
        "Transgender people may take on the other option or reject the dichotomy") +
      T(["Term","Meaning"],
        [["Transgender","Gender identity does not match sex assigned at birth; many feel <b>gender dysphoria</b>"],
         ["Non-binary / genderqueer","Outside or between male and female"],["Gender fluid","No fixed gender identity; may change"],
         ["Pronouns","he/him, she/her, or singular they/them"],["<b>Cisgender</b> ('the 90 percent')","Identity and expression match assigned sex"],
         ["Heteronormativity (session term)","Assuming heterosexuality and the binary are normal/default"],
         ["Hegemonic masculinity (session term)","Dominant, idealised form of manhood that others are measured against (Added: Connell)"],
         ["Patriarchy (session term)","Social system of male dominance, incl. in family and household"]]) +
      K("Oppositeness <b>polices</b> the boundaries of masculinity and femininity; cisgender people even change bodies, dress and movement to stress difference",
        "Coco Layne's <b>'Warpaint'</b> project: moves from appearing male to female with hair, make-up and clothes"))
    sub("Gender across cultures: hijra and bacha posh", 4,
      K("<b>Hijra</b>: a third sex recognised by the governments of India and Bangladesh in official documents",
        "Cultures define their categories and the roles of non-binary people differently",
        "<b>Sex-switching</b>: biological girls become social boys where strict rules apply",
        "<b>Bacha posh</b> (Afghanistan): girls can't go out without a male escort, so a daughter lives as a boy to run errands and shopping; at puberty she becomes female again and a younger sister may take over"))
    sub("Gender binary glasses", 4,
      K("Socially trained 'glasses' let us see the world as others around us do — giving <b>cultural competence</b> — but also preserve the binary and distort our view",
        "We actively gender the world around us",
        "Conclusion: stereotypes fail to describe most people we know, even ourselves; the glasses constrain our worldview",
        "<b>Shadow pandemic</b> (slide video): rise in violence against women, esp. domestic violence during COVID-19 lockdowns (UN Women term — Added)"))
    sub("Case: the 'baddie' label", 4,
      T(["Aspect","Points"],
        [["Meaning","Confident, stylish, visually bold woman (now anyone) — compliment, aesthetic style and adopted online identity"],
         ["Origin","AAVE, where 'bad' = impressive; look (contour, full lips, brows, curves) from <b>Black and Latina</b> beauty traditions"],
         ["Timeline","Pre-2010s AAVE/hip-hop → 2014–16 Instagram, filters → 2018 peak 'Instagram face', BBL era → Kardashian-Jenner popularisation → split into heavy glam vs 'clean girl'; increasingly gender-neutral"],
         ["Gender","Began as hyperfemininity; Gen Z now uses it for anyone 'with it together' — how gendered slang travels"],
         ["Race","Cultural appropriation: features stigmatised on Black bodies, celebrated and monetised on white bodies"],
         ["TV franchise","Zeus Network 'Baddies' (successor to Bad Girls Club): critics — reinforces 'combative' stereotypes; defenders — visibility and entrepreneurship; 'professionalised spectacle'"]]) +
      T(["Empowerment framing","Critical framing"],
        [["Women own their sexuality and image","Repackages the <b>male gaze</b>; worth tied to attractiveness"],
         ["Self-branding, 'get the bag'","<b>Aesthetic labour</b> is costly, time-consuming, pressures others"],
         ["Self-defined identity","Like 'raunch culture', 'girlboss feminism' — individual empowerment sold instead of structural change"]]))
    sub("Gendered job segregation and the androcentric pay scale", 5,
      K("Occupations are heavily segregated (US BLS data): e.g. speech-language pathologist 98% female, preschool teacher 98%, dental hygienist 95%, secretary 95%, nurse 90%; roofer 99% male, mechanic 98%, carpenter 98%, firefighter 97%",
        "Prestige and pay <b>follow the sex of the job</b>: as women enter an occupation, status falls; as men enter, it rises",
        "<b>Androcentric pay scale</b>: strong correlation between wages and the gender composition of the job",
        "Old adverts (e.g. American Airlines 'Think of her as your mother') show jobs framed by gender",
        "Discrimination reported by 22% of men and 42% of women; highest for women in male-dominated workplaces"))
    sub("Benevolent and hostile sexism", 5,
      T(["","Benevolent sexism","Hostile sexism"],
        [["Form","Chivalry, 'protection' from dirty, dangerous, confrontational or 'unfeminine' tasks","Belief women belong at home / shouldn't do men's work; isolation, danger"],
         ["Effect","Stops women learning, showing skills, advancing — even when meant 'nicely'","Includes <b>sexual harassment</b> = reasserting dominance when women enter jobs men feel entitled to; women as a <b>symbolic threat</b>"],
         ["Examples","Treated as incompetent, passed over for good assignments, silenced, isolated, less support","Sexual comments, threats, violence"]]))
    sub("Double bind, glass ceiling, glass cliff, glass escalator", 5,
      T(["Concept","Meaning"],
        [["<b>Double bind</b>","To succeed she must 'do masculinity'; to be accepted she must 'do femininity'. Feminine = likeable but incompetent; masculine = competent but unlikeable"],
         ["<b>Glass ceiling</b>","Invisible barrier to top jobs; less training, mentoring, promotion; men start on higher pay and rise faster; ~3/4 of female Fortune 1000 executives say stereotypes are a barrier"],
         ["<b>Concrete ceiling</b>","Black and Latina women face harder barriers; 'angry Black woman', 'hot-blooded Latina' stereotypes doubly penalise them"],
         ["<b>Glass cliff</b>","Women promoted in crises into risky jobs; female CEO tenure about <b>half</b> of men's; failure blamed on 'couldn't handle pressure'"],
         ["<b>Glass escalator</b>","Men in female-dominated jobs ride up: better pay, promotion, support (stereotypes can still harm men)"]]))
    sub("Ideal worker norm, motherhood penalty, institutionalisation", 5,
      K("<b>Ideal worker norm</b>: total commitment to the job, no family distractions; assumes a homemaker partner or paid help",
        "Silicon Valley 'drag coefficients': SF apartment = 1 unit, spouse = 1, each child = 0.5",
        "<b>Motherhood penalty</b>: lower hourly wages after becoming a mother; <b>fatherhood premium</b>: married fathers' wages rise — from both real time spent and employers' <b>beliefs</b>",
        "Mothers do more of the <b>second shift</b> (unpaid home work) (Added: Hochschild)",
        "Gender is reproduced through <b>institutionalisation</b> (inequality taken for granted — 'just the way things are') and <b>legitimation</b> (ideologies make it seem fair)",
        "Gender inequality legitimated by twin ideologies of <b>paternalism</b> and <b>deference</b> — groups see each other as different but not as adversaries"))
