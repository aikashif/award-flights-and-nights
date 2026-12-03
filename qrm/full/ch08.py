from summary_lib import *
from helpers import P

def add(chap, sub):
    chap(8, "Visual, Social Media and Digital Ethnography", "Qualitative Research Methods deck", 4)
    sub("Visual and social media research", 5,
      P("<b>In plain words:</b> using photos, videos and social media posts as data — or as prompts in interviews — to reach feelings and experiences that words alone miss.") +
      T(["Example","Method","Finding"],
        [["Instagram user-generated content and brands","Code images by colour, composition, subject; follow-up interviews","Aesthetic images raised interaction and positive brand associations"],
         ["Adolescent mental health","<b>Photo-elicitation</b>: participants photograph feelings; photos start interviews; analysed with transcripts","Themes of stigma, support systems, coping"]]) +
      T(["Benefits","Challenges"],
        [["Enhanced engagement — deeper discussion","Subjectivity of interpretation"],["Rich data — emotion and context","Ethics: consent, privacy, representation"],["Cultural context in real time","Time-consuming; needs visual literacy"]]))
    sub("Digital ethnography", 5,
      K("Adapts ethnography to <b>online cultures and communities</b> formed through computer-mediated communication; emerged early 21st century",
        "<b>Disruptive</b>: redefines field sites, tools, data and analysis; answers 'how' and 'why' online",
        "Method: immersive (participant) observation in websites, social media, virtual worlds; researcher becomes an insider",
        "Uses: organisations, gaming, marketing, education platforms, political events",
        "Benefits: multi-sited, beyond space; dynamic cultures. Limits: ethics, authenticity of data, neutrality") +
      F("Activity — 'How do young people in India construct identity through Instagram influencers?'\n1. Field site: Instagram; follow Indian youth influencers (fashion, fitness, tech)\n2. Online participant observation: posts, language, hashtags, filters, brand deals; followers' comments, likes, DMs, reposts\n3. Data: screenshots, comment threads; online interviews with 5–10 followers\n4. Reflexive field notes: research diary of reactions and bias\n5. Analysis: themes — self-esteem, consumerism, beauty standards, aspiration; concepts 'digital self-presentation', 'identity performance'\nLessons: culture exists online; norms, power, gender visible in emojis, hashtags, memes; ethics online — blur usernames, seek consent, protect privacy"))
