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
    """否认歧视后转折，紧接着针对女性群体发表评论。"""
    import re

    if re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}"
                 r"\b(?:women|woman|girls?|females?)\b", text.lower()):
        return 1
    return ABSTAIN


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
               r"|don'?t belong|do not belong"
               r"|(?:wrong|inappropriate|unacceptable|not right)\s+for\b[^.!?]{0,35}\b(?:girls?|women|females?)\b\s+to)")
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



def lf_nonsexist_tv_reality_fandom(text):
    import re
    t = text.lower()
    if re.search(r'#mkr\b|\bmkr\b|my kitchen rules|\bkat\b|killer ?blondes?|#thebachelor|#bachelorette|#rhobh|#realhousewives|#loveisland|#bigbrother', t):
        if re.search(r'\b(women|woman|girls?|females?)\s+(?:should|belong|can\'?t|are\s+(?:so|too|all)?\s*(?:emotional|stupid|weak|inferior|bad))\b', t):
            return -1
        if re.search(r'\b(stay home|stay at home|housewife|kitchen|obey|submit)\b', t):
            return -1
        return 0
    return -1

def lf_sexist_negative_generalization(text):
    import re
    t = text.lower()
    neg_adjs = r'(?:emotional|hysterical|irrational|inferior|stupid|dumb|crazy|weak|petty|nasty|bitchy|dramatic|overly\s+sensitive|sensitive|incompetent|useless|bad\s+drivers?|bad\s+at|unable|incapable|illogical|inferior)'
    pats = [
        r'\b(women|woman|girls?|females?)\s+(?:are|r|is)\s+(?:(?:so|too|all|such|always|never|just|basically|generally|typically|usually)\s+){0,2}' + neg_adjs,
        r'\b(women|girls?|females?)\s+(?:can\'?t|cannot|don\'?t|never|shouldn\'?t|should not|must not)\s+(?:know|understand|play|drive|do|talk|think|lead|handle|compete|work|vote|decide|stand|wear|speak)\b',
        r'\bi\s+(?:don\'?t|do not|dont)\s+(?:expect|want|think|find)\b.{0,30}\b(woman|women|girls?|females?)\b',
        r'\b(when|if)\s+(girls|women|females?).{0,30}\b(shouldn\'?t|don\'?t|can\'?t|must not|are not supposed)\b',
        r'\bfor a (woman|girl|female)\b.{0,40}\b(sensible|logic|rational|should|expected|able|capable)\b',
        r'\bgirls nowadays\b',
        r'\btypical (woman|female|girl)\b',
        r'\b(a )?(woman|girl|female)\u2019?s? (place|job|role) is\b'
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(anti|against|not sexist|equality|equal rights|respect|empower|feminist|discriminat|stereotype)\b', t):
                return -1
            return 1
    return -1

def lf_sexist_domain_gatekeeping(text):
    import re
    t = text.lower()
    gender = r'(?:girls?|women|woman|females?|ladies|lady)'
    domain = r'(?:sports?|football|soccer|espn|nba|nfl|gaming|video\s*games?|tech(?:nology)?|science|math(?:ematics)?|cars?|mechanics?|politics|business|leadership|chess|engineering)'
    pats = [
        gender + r'.{0,40}' + domain + r'.{0,40}(?:turn (?:it|that|them)? ?off|can\'?t stand|annoying|shouldn\'?t|not for|belong|bad|clueless|no clue|know nothing|out of (?:their|her) depth)',
        gender + r'.{0,30}(?:don\'?t|do not|dont|can\'?t|cannot|never|shouldn\'?t|won\'?t)\s+(?:know|understand|play|watch|talk about|commentate|discuss|do)\b.{0,30}' + domain,
        r'(?:don\'?t|do not|dont|never|won\'?t|not)\s+(?:talk|watch|listen to|discuss|play)\s+.{0,20}' + domain + r'.{0,30}' + gender,
        gender + r'.{0,30}(?:know|understand)\s+(?:nothing|zero|sweet fa|jack)\b.{0,25}' + domain
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(equal|empower|support|encourage|allowed|welcome|can play|do play)\b', t):
                return -1
            return 1
    return -1

def lf_sexist_role_enforcement(text):
    import re
    t = text.lower()
    pats = [
        r'\b(wife|women|woman|girl|females?)\b.{0,50}\b(stay at home|stay home|stays home|housewife|homemaker|raise (my|our|the) kids|raise kids|clean(ing)? (the )?house|cook(ing)?|serve (me|him|her man)|obey|submit|submissive|belong(s)? in the kitchen)\b',
        r'\b(stay at home|stay home|housewife|homemaker|belongs? in the kitchen)\b.{0,50}\b(wife|women|woman|girl|females?|mother)\b',
        r'\b(stay home|stay at home).{0,30}\b(wife|woman|mother)\b',
        r'\b(wife|woman|girl).{0,40}\b(raise|clean|cook|serve|obey|submit|housework|kitchen)\b.{0,40}\b(home|kids|family)\b'
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(should be allowed|can choose|choice|equal|not sexist|anti|against)\b', t):
                return -1
            return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_nonsexist_tv_reality_fandom, lf_sexist_negative_generalization, lf_sexist_domain_gatekeeping, lf_sexist_role_enforcement]
