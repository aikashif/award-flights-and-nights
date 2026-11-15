from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(6, "Sociology of Race and Ethnicity", "Race session", 5)
    sub("What race is: a social construction", 5,
      P("<b>In plain words:</b> race is a category <b>society creates</b> — it picks some inherited physical traits (like skin colour) and treats them as important. It is not a biological fact, but it has <b>real consequences</b> because people act as if it matters.") +
      F("Race = 'a socially constructed category of people who share biologically transmitted traits that a society defines as important'") +
      T(["Loose everyday uses of 'race'","Example"],
        [["Skin colour","'The Caucasian race'"],["Religion","'The Jewish race'"],["Nationality","'The British race'"],["Whole species","The human 'race'"]]) +
      K("Racial meaning is made by <b>historical, social, economic and political</b> processes, not biology",
        "Slavery in the Americas tied labour exploitation to racial classification; ideas of Black inferiority <b>justified an economic system already in place</b> (notes: 'White man's burden')",
        "Legacies: segregation, mass incarceration, wealth gaps, educational inequality",
        "Race shapes housing, wealth, health, policing, education, employment") +
      TRAP("Social construct ≠ 'not real'. It is real in its <b>effects</b>."))
    sub("Race vs ethnicity", 5,
      T(["","Race","Ethnicity"],
        [["Basis","Socially assigned categories, historically linked to physical traits","Shared culture: ancestry, language, religion, nationality, tribe, customs, traditions"],
         ["Origin","Often <b>imposed</b> by dominant groups","Often <b>self-identified</b> (can also be imposed)"],
         ["Example","Black, white, Asian (US categories)","Punjabi, Tamil, Igbo, Kurdish, Irish"]]) +
      T(["Context","Ethnic examples"],
        [["India","Adivasi communities, religious minorities, regional and linguistic groups — ethnicity often intersects with caste and religion"],
         ["US / UK","Black, Latino, South Asian and other communities"],["Global","Rohingya (Myanmar), Uyghurs (China), Roma (Europe)"]]))
    sub("Minority groups (Louis Wirth, 1945)", 5,
      F("Minority group = 'any group of people who, because of their physical or cultural characteristics, are singled out from the others in the society in which they live for differential and unequal treatment, and who therefore regard themselves as objects of collective discrimination.'") +
      K("Being a <b>numerical</b> minority is not required — the defining trait is <b>lack of power</b>",
        "Example (Added): Black South Africans under apartheid were a majority but a minority group") +
      TRAP("Minority = less power, not fewer people."))
    sub("Types of racism", 5,
      T(["Type","Meaning"],
        [["<b>Discrimination</b>","Unequal treatment of a person based on their group membership"],
         ["<b>Ideological racism</b>","Belief system claiming a racial group is inferior, built into a society's culture"],
         ["<b>Institutional discrimination</b>","Pattern of unequal treatment built into the daily operations of society (laws, schools, banks, police)"],
         ["<b>Modern racism</b>","Subtle, indirect prejudice where people want to seem 'not racist'; uses neutral, 'objective', colour-blind language; explains inequality by culture and individual choice; selective perception ignores structures"]]) +
      K("Prejudice = attitude; discrimination = behaviour (Added)"))
    sub("Racial microaggressions (Sue et al., 2007)", 5,
      P("<b>In plain words:</b> brief, everyday verbal, behavioural or environmental slights — intentional or not — that send hostile, insulting or negative messages to people of colour.") +
      T(["Type","What it is","Example"],
        [["<b>Microassault</b>","Explicit, deliberate attack: name-calling, avoidance, discrimination; most 'old-fashioned'","Racial slur; refusing to sit next to someone; displaying a swastika"],
         ["<b>Microinsult</b>","Often unconscious rudeness that demeans racial heritage or identity","'You're so articulate.' 'How did you get this job?'; assuming lower intelligence or a security threat"],
         ["<b>Microinvalidation</b>","Excludes, negates or dismisses the feelings or experience of people of colour","'I don't see colour.' 'Anyone can succeed if they work hard.' 'Where are you really from?' (perpetual foreigner)"]]) +
      TRAP("Microassault is usually <b>conscious</b>; microinsults and microinvalidations are often <b>unconscious</b>."))
    sub("Colour-blind racism", 5,
      P("<b>In plain words:</b> the belief that we end racism by <b>ignoring</b> race ('I don't see colour', 'We're all just people', 'Race doesn't matter anymore'). It sounds fair but keeps inequality in place.") +
      T(["Why it is a problem",""],
        [["Denies lived reality","So it is a microinvalidation"],["Hides structural inequality","Unequal wealth, education, housing, policing look like individual failure"],
         ["Treats racism as individual prejudice only","Ignores racism built into institutions"],["Lets the dominant group avoid responsibility","If no one 'sees' race, there is nothing to fix"],
         ["Opposes race-conscious remedies","E.g. affirmative action (compare caste reservation debate)"]]))
    sub("Intersectionality", 5,
      P("<b>In plain words:</b> race, gender and class do not act separately — they <b>interlock</b> and create distinct experiences (a Black woman's discrimination is not just 'race + gender').") +
      K("Coined by <b>Kimberlé Crenshaw (1989)</b>",
        "Angela <b>Davis</b>'s argument (<i>Women, Race and Class</i>, 1981 — Added) is an early intersectional analysis: Black women faced oppression neither 'women's' nor 'Black' movements fully captured",
        "Links: Dalit women's 'double trauma' (Ch 5); lower-caste women in IT; gender at work (Ch 7); McCall (2005), Hill Collins (2000) in qualitative design (Ch 4)"))
