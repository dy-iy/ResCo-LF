"""CMSB 英文短文本初始规则。0 表示无性别歧视，1 表示有性别歧视。"""

ABSTAIN = -1


def lf_sexist_exclusion(text):
    """以性别为由否定参与某项活动的资格或能力。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:stop saying|who says|wrong to say|myth that)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls|females|a girl) (?:just |really )?"
                 r"(?:can't|cannot|can not|shouldn't|should not|have no business) "
                 r"(?:driv\w*|vot\w*|play\w*|lead\w*|announc\w*|call\w*|commentat\w*|talk\w* about sports)\b"
                 r"|\b(?:women|girls) (?:belong in the kitchen|don't belong in sports)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_stereotype(text):
    """把负面特质归于整个性别群体。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:not all|stop saying|sexism|misogyny|who says)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females) are (?:all |so |just |too )?"
                 r"(?:stupid|dumb|inferior|irrational|annoying|emotional|bad drivers|gold diggers)\b"
                 r"|\b(?:men|boys|guys) are (?:always |naturally )?"
                 r"(?:smarter|better|funnier|more capable) than (?:women|girls|females)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_insult(text):
    """直接使用带有性别贬损意味的称呼。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|stop calling|called me|he said|she said|sexist)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:this|that|you|she's a|she is a) (?:stupid |dumb |fucking )?"
                 r"(?:bitch|slut|whore)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_disclaimer(text):
    import re
    t = text.lower()
    m = re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}\b(?:women|woman|girls?|females?)\b", t)
    if not m:
        return ABSTAIN
    seg = m.group(0)
    if re.search(r"\b(?:that|this|the)\s+(?:woman|girl)\b", seg):
        return ABSTAIN
    if re.search(r"\b(?:is|are|was|were|be|been|being|he's|she's|hes|shes)\s+(?:now\s+)?a\s+(?:woman|girl)\b", seg):
        return ABSTAIN
    return 1


def lf_nonsexist_equality(text):
    """明确支持平等权利或反对性别歧视。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|against|oppose|but)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:gender equality|equal (?:pay|rights) for women|women deserve respect|"
                 r"respect women|stop sexism|end sexism|sexism is wrong)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_appreciation(text):
    """明确肯定女性的能力和贡献。"""
    import re

    t = text.lower()
    if re.search(r"\b(?:not|never|but|except|despite)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:strong|inspiring|talented|amazing|brilliant|successful) (?:women|woman|girls)\b"
                 r"|\bwomen are (?:so |truly )?(?:amazing|remarkable|strong|incredible)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_celebration(text):
    """妇女节祝福或庆祝女性成就的表达。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\bhappy #?(?:international ?)?women'?s ?day\b"
                 r"|\bcelebrat(?:e|ing) (?:all |the achievements of )?women\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_conversation(text):
    """简短的普通对话，有性别指向或辱骂线索时弃权。"""
    import re

    t = text.strip().lower()
    if re.search(r"\b(?:wom[ae]n|girls?|females?|m[ae]n|boys?|she|her|he|his|"
                 r"sex\w*|bitch\w*|sluts?|whores?|hate|stupid|idiots?)\b", t):
        return ABSTAIN
    if re.fullmatch(r"(?:mention\d+\s+)*(?:thanks|thank you|great|nice|what|where|how|when|why|"
                    r"i think|i like|i love)\b[^\n]{0,100}", t):
        return 0
    return ABSTAIN




def lf_new_nonsexist_link_women_topic(text):
    import re
    t = text.lower().replace("’", "'")
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|not capable|weaker sex"
               r"|not sexist|wrong (for|to) .{0,50}(girl|woman|women|female)"
               r"|(?:women|girls?|females?).{0,50}(?:shouldn'?t|should not|can'?t|cannot|don'?t|do not|doesn'?t|not).{0,40}(?:belong|do|play|wrestle|compete|participate|be|take|like|need|understand)"
               r"|(?:don'?t|do not|not).{0,20}(?:like|want|support|agree).{0,40}(?:female|women|woman|girls?))")
    if re.search(hostile, t):
        return -1
    return 0

def lf_new_nonsexist_appreciation_lex(text):
    t = text.lower()
    pos = ["love of a woman", "love women", "love of women", "love a woman",
           "women are beautiful", "women are powerful", "women are strong", "women are amazing",
           "women are awesome", "strong women", "amazing women", "powerful women", "brilliant women",
           "respect women", "support women", "proud of women", "women's achievements", "women leaders",
           "women are incredible", "beautiful women", "wonderful women", "women are the best",
           "girls are amazing", "women deserve", "women's rights", "gender equality",
           "women can do anything", "great women", "empowered women", "women are gems"]
    neg = ["bitch", "whore", "slut", "cunt", "stupid", "dumb", "idiot", "shut up", "annoying",
           "disgusting", "vile", "pathetic", "useless", "inferior", "kitchen", "sandwich", "barefoot",
           "too emotional", "shouldn't be allowed", "women can't", "women drivers", "hate women",
           "can't stand women", "bug me", "don't like women", "real man", "make a woman cry", "women belong"]
    p = 0
    for w in pos:
        if w in t:
            p += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    if n > 0:
        return -1
    if p >= 1 and (p - n) >= 1:
        return 0
    return -1

def lf_new_sexist_negative_opinion_women(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|females?|girls?|ladies|she|her|feminists?)\b", t):
        return -1
    if re.search(r"(don'?t like|do not like|not a fan of|can'?t stand)\s+(how|when|that|why|the way)\b[^.]{0,30}\b(women|woman|girls?|females?)\b", t):
        return -1
    gens = r"\b(women|woman|females?|girls?|ladies|commentator|sportscaster|referee|anchor|host|reporter|pundit|driver)\b"
    pats = [
        r"(don'?t like|do not like|not a fan of|can'?t stand|can not stand|won'?t date|wouldn'?t date|never date)[^.]{0,45}" + gens,
        gens + r"[\w']{0,18}\s+[^.]{0,30}\b(bug me|bugs me|bother me|annoy|irritat|embarr?as{1,2}|a joke|too much|terrible|awful|useless|pathetic)\b",
        r"(can'?t see|wouldn'?t vote|would never vote|couldn'?t vote|never vote)[^.]{0,45}\b(woman|women|female|girl)\b",
        r"\b(woman|women|female|females?|girl)\b[^.]{0,35}\b(wouldn'?t vote|shouldn'?t be allowed|shouldn'?t be in|shouldn'?t be playing|should be at home|belong in the kitchen|make me a sandwich|inferior to men|less capable|too emotional|no business|know their place|their place is)\b",
        r"\b(real man|make a woman cry|women belong|women should be|women must be)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_nonsexist_womens_hashtag(text):
    import re
    t = text.lower()
    if not re.search(r"#(women'?s?day\w*|internationalwomensday|adaywithoutwomen|womensrights|girlpower|womenempowerment|equality|feminism|feminists?)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|protect women|women should|women belong|shouldn'?t|not capable|weaker sex|worse than)")
    if re.search(hostile, t):
        return -1
    pos = (r"(happy|celebrat|proud|thank|love|respect|beautiful|powerful|amazing|strong|brilliant|salute"
           r"|appreciate|empower|succeed|wish|joy|bless|inspiring|hero|great|champion|equal)")
    if re.search(pos, t):
        return 0
    return -1

def lf_new_sexist_group_generalization(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r"(not|never|aren'?t)\s+(inferior|weak|stupid|dumb|less capable|useless|incapable|less intelligent)", t):
        return -1
    pats = [
        r"\b(women|girls|females)\s+(are|r|is|be|all|just|such|so|too|very|really|like|always)\s+[^.]{0,20}\b(stupid|dumb|emotional|drama|dramatic|annoying|inferior|incompetent|useless|weak|terrible|horrible|worse|irresponsible|pathetic|a joke|bad at|disgusting|nothing but|not capable|unfit|trouble)\b",
        r"\ball (women|girls|females)\b[^.]{0,30}\b(are|be|like|want|need|think|do)\b[^.]{0,20}\b(stupid|dumb|emotional|drama|annoying|inferior|bad|terrible|worse|irresponsible|pathetic|a joke|nothing|useless|weak|incompetent|can'?t)\b",
        r"\b(women|girls|females)\s+(can'?t|cannot|could never|aren'?t capable of|are unable to)\s+(drive|think|lead|cook|play|understand|handle|be leaders?|be president|be trusted|do anything|do the job|be in charge|compete|vote|read|write)\b",
        r"\b(women|girls|females)\s+(should|must|need to)\s+(stay at home|be at home|be in the kitchen|learn to cook|know their place|be seen|obey|serve|submit|serve men)\b",
        r"\b(barefoot|back to the kitchen|in the kitchen|women drivers|woman driver|make me a sandwich|women belong|their place is)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_nonsexist_realitytv_comment(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"(\bmkr\b|#mkr|masterchef|my kitchen rules|killer ?blondes?)", t):
        return -1
    if re.search(r"\b(all women|most women|women are|girls nowadays|girls these days|women these days|women should|a woman'?s place|women belong|women can'?t)\b", t):
        return -1
    if re.search(r"\b(bitch|slut|whore|cunt|dumb|stupid|idiot|shut up|kitchen|sandwich|barefoot|bikini|cleavage|boobs|tits)\b", t):
        return -1
    if re.search(r"\b(girls?|women|females?)\b.{0,50}\b(should|shouldn'?t|must|belong|can'?t|back in|get in)\b", t):
        return -1
    if re.search(r"\b(girls?|women)\b.{0,40}\b(hot|sexy|attractive)\b", t):
        return -1
    return 0

def lf_new_sexist_prescriptive_roles(text):
    import re
    t = text.lower()
    if re.search(r'\b(stay[- ]at[- ]home|stay home|housewife|home ?maker)\b', t) and re.search(r'\b(wife|women|woman|girls?|female|mother|husband)\b', t):
        return 1
    if re.search(r'\b(equal|equality|rights|respect|paid|pay|harass\w*|assault\w*|abus\w*|discriminat\w*|catcall\w*|objectif\w*|empower\w*|promoted|vote|consent|education|safe|safety|walk|able to|allowed to|free to|choose|treated|judged|stereotyp\w*|blamed)\b', t):
        return -1
    pats = [
        r"\bwomen\s+(should|shouldn'?t|should not|must|need to|belong|ought to|are supposed to)\b",
        r"\b(woman|girl|girls|females?)\s+(should|shouldn'?t|should not|must|need to|ought to)\b",
        r"\ba woman'?s place\b",
        r"\b(women|girls|females?)\s+belong\b",
        r"\b(man'?s job|men'?s work|work for (a )?man|job for (a )?man|job for (a )?woman)\b",
        r"\b(women|girls|females?|wife)\b[^.]{0,25}\b(can'?t|cannot)\s+(work|cook|clean|drive|lead|rule|think|decide|fight|play|speak)\b",
        r"\b(obey|submissive|submit)\b[^.]{0,25}\b(husband|men|man|women|wife)\b",
        r"\b(women|girls|wife)\s+should\s+(work|cook|clean|obey|serve|listen|stay)\b",
        r"\b(don'?t|doesn'?t|do not|does not)\b[^.]{0,15}\b(find|think|like|find it|think it|like it)\b[^.]{0,20}\b(right|appropriate|proper|okay)\b[^.]{0,25}\b(girls|women|females?)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_competence_denial(text):
    import re
    t = text.lower()
    if not re.search(r"\b(woman|women|girl|girls|female|females|she|her)\b", t):
        return -1
    if re.search(r"\b(sexist|misogyn\w*|equality|equal|rights|empower\w*|harass\w*|discriminat\w*|respect)\b", t):
        return -1
    pats = [
        r"\b(girls?|women|females?)\b[^.]{0,35}\b(sports?|espn|football|soccer|basketball|cricket|commentat\w*|gaming|video ?games?)\b[^.]{0,35}\b(turn\w*\s[^.]{0,12}off|mute\w*|switch\w*|change the channel|no clue|clueless|don'?t know|doesn'?t know|knows? nothing|shut)\b",
        r"\b(don'?t|doesn'?t|never|won'?t)\b[^.]{0,20}\b(talk|discuss|watch)\b[^.]{0,20}\b(sports?|football|basketball|cricket|gaming)\b[^.]{0,30}\b(women|woman|girls?|females?)\b",
        r"\b(girls?|women|females?)\b[^.]{0,30}\b(talk\w*|commentat\w*|play\w*)\b[^.]{0,25}\b(sports?|espn|football|basketball|cricket|gaming)\b[^.]{0,25}\b(clue|idea|knows?|wrong|shouldn'?t)\b",
        r"\b(women|woman|girls?|female)\b[^.]{0,20}\b(can'?t|cannot|no good at|terrible at|bad at)\s+(drive|driving|lead|leading|manage|math|maths|science|think|reason|code|program|play)\b",
        r"\b(typical|classic)\s+(woman|female)\s+driver\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_women_generalization_neg(text):
    import re
    t = text.lower()
    g = re.search(r"\b(all women|most women|women are|women these days|women nowadays|women today|girls nowadays|girls these days|girls today|typical woman|women in general|females are|women always|girls always|women never|girls never)\b", t)
    if not g:
        g = re.search(r"\bexpect(ed)?\b[^.]{0,30}\b(women|woman|girls?|females?)\b", t)
    if not g:
        g = re.search(r"\b(girls|women|females?)\s+to\s+be\b[^.]{0,20}\b(more|so|less|too)\b", t)
    if not g:
        return -1
    if re.search(r"\b(not|never|don'?t|aren'?t|are not)\b[^.]{0,15}\b(stupid|dumb|weak|inferior|emotional|less|incompetent)\b", t):
        return -1
    if re.search(r"\b(sensible|stupid|dumb|useless|lazy|shallow|drama|nag\w*|gossip\w*|weak|emotional|irrational|attention|petty|inferior|incompetent|silly|vain|crazy|clueless|overreact\w*|sensitive|hysterical|bossy|manipulative|liars?|gold ?digger|sloppy|trouble)\b", t):
        return 1
    return -1



def lf_new_sexist_disclaimer_claim(text):
    import re
    t = text.lower()
    if not re.search(r"not\s+sexist|notsexist|not\s+a\s+sexist|not\s+being\s+sexist", t):
        return -1
    if not re.search(r"\b(women|woman|girls|girl|females|female|feminists|feminist|men|man|guys|male|males)\b", t):
        return -1
    patterns = [
        r"\b(women|woman|girls|girl|females|female|feminists?)\b.{0,40}\b(can'?t|cannot|shouldn'?t|should\s+not)\b",
        r"\b(need\s+to|have\s+to|supposed\s+to)\b.{0,40}\b(cook|clean|stay\s+home|be\s+in\s+the\s+kitchen|obey|serve)\b",
        r"\b(in\s+your\s+dna|in\s+her\s+dna|by\s+dna)\b",
        r"\b(don'?t|do\s+not|can'?t|cannot)\s+take\b.{0,40}\bseriously\b",
        r"\b(suck|inferior|too\s+emotional|too\s+complicated|too\s+dumb|too\s+stupid|bad\s+at|worse\s+than|not\s+as\s+good)\b",
        r"\b(should\s+be\s+in\s+the\s+kitchen|belong\s+in\s+the\s+kitchen|seen\s+and\s+not\s+heard)\b",
        r"\b(annoy|annoying|annoyed)\b.{0,40}\b(me|us)\b",
        r"\b(not\s+so\s+with|i'?m\s+not\s+so\s+with)\b",
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_men_negative_gen(text):
    import re
    t = text.lower()
    if not re.search(r"\b(men|guys|males|man)\b", t):
        return -1
    patterns = [
        r"\b(men|guys|males)\s+(are|r)\s+(so\s+|such\s+|all\s+|just\s+|too\s+|really\s+|very\s+)?(stupid|trash|garbage|pathetic|weak|insecure|arrogant|useless|worthless|toxic|disgusting|awful|terrible|horrible|selfish|pigs?|animals|incompetent|clueless|complicated|emotional|jealous)\b",
        r"\b(men|guys|males)\s+(always|never|can'?t|cannot|don'?t|do\s+not|won'?t|need\s+to|have\s+to|should|must|lack|have\s+no)\b.{0,60}\b(compete|inequality|control|understand|respect|listen|think|know|aware|self-awareness|lead|dominate|rape|abuse|cheat|lie)\b",
        r"\b(i\s+love\s+it\s+when\s+men|i\s+hate\s+(it\s+)?when\s+men|typical\s+men|men\s+being\s+men|men\s+will\s+be\s+men)\b",
        r"\b(men\s+lack|men\s+have\s+no)\b",
        r"\b(men\s+(are\s+)?(the\s+)?(reason|problem|source)\s+(for|of|behind)\b.{0,50}\b(women|girls|female|sexism|inequality|rape)\b)",
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_women_negative_gen(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls|girl|females|female)\b", t):
        return -1
    patterns = [
        r"\b(women|girls|females)\s+(are|r)\s+(so\s+|such\s+|all\s+|just\s+|too\s+|really\s+|very\s+)?(complicated|crazy|emotional|stupid|dumb|inferior|weak|bad|worse|terrible|horrible|annoying|dramatic|hysterical|irrational|incompetent|clueless|useless|worthless|trash|garbage|bad\s+at|too\s+much)\b",
        r"\b(women|girls|females)\s+(always|never|can'?t|cannot|don'?t|do\s+not|won'?t|should|must|need\s+to)\b.{0,60}\b(cook|clean|serve|obey|stay\s+home|be\s+in\s+the\s+kitchen|listen|understand|compete|drive|lead|think|know|be\s+quiet|shut\s+up)\b",
        r"\b(female|women|girl)\s+\w+\s+(suck|sucks|are\s+bad|is\s+bad|are\s+inferior|is\s+inferior|should\s+not|shouldn'?t|can'?t|cannot)\b",
        r"\b(women|girls|females)\s+(belong|should\s+be)\s+(in\s+the\s+kitchen|in\s+the\s+home|seen\s+and\s+not\s+heard|quiet|barefoot)\b",
        r"\b(females?\s+excluded|excluding\s+females|no\s+females?)\b",
        r"\b(female\s+writers?\s+suck|female\s+rappers?\s+suck|women\s+suck|girls\s+suck)\b",
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1



def lf_new_nonsexist_quote_equality_wisdom(text):
    import re
    t = text.lower()
    neg = r'(bitch|cunt|whore|slut|stupid|dumb|fickle|shallow|inferior|kitchen|sandwich|naked|\bsex\b|ugly|fat|shouldn.?t|should\s+not|belong|obey|submit|trophy|body|past\s+(her|your)\s+prime)'
    if re.search(neg, t):
        return -1
    has_quote = ('―' in text) or ('“' in text and '”' in text) or (text.count('"') >= 2) or re.search(r'[―—]\s*[A-Z]', text) is not None
    genders = re.search(r'\b(man|men|male|boy)\b', t) and re.search(r'\b(woman|women|female|girl)\b', t)
    pos = r'\b(good|great|strong|right|needs|respect|love|wise|brave|better|equal|honor|courage|strength|kind|gentle|support|care|beautiful)\b'
    if has_quote and genders and re.search(pos, t):
        return 0
    if re.search(r'\bmistreat\w*\s+(of\s+)?(a\s+|any\s+|the\s+)?(woman|women|girl|girls)\b', t):
        return 0
    return -1

def lf_new_sexist_gender_trait_stereotype(text):
    import re
    t = text.lower()
    traits = r'(fickle|shallow|irrational|emotional|hysterical|dramatic|manipulative|petty|crazy|inferior|weaker|stupid|dumb|vain|gossipy|nagging|weak)'
    if re.search(traits + r'\b[^.!?]{0,30}\b(gender|sex|females?|women|girls)\b', t):
        return 1
    if re.search(r'\b(the\s+)?weaker\s+(sex|gender)\b', t):
        return 1
    if re.search(r'\bprove\s+(this|that|the)\s+stereotype\b', t):
        return 1
    if re.search(r'\b(most|all)\s+(women|woman|girls|females)\b[^.!?]{0,25}\b(are|prove|act|behave|only)\b', t) and re.search(traits, t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_nonsexist_realitytv_comment, lf_new_sexist_prescriptive_roles, lf_new_sexist_competence_denial, lf_new_sexist_women_generalization_neg, lf_new_sexist_disclaimer_claim, lf_new_sexist_men_negative_gen, lf_new_sexist_women_negative_gen, lf_new_nonsexist_quote_equality_wisdom, lf_new_sexist_gender_trait_stereotype]
