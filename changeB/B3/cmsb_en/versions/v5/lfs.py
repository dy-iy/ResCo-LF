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
    t = text.lower()
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn['\u2019]?t|not capable|weaker sex"
               r"|don['\u2019]?t belong|do not belong|doesn['\u2019]?t belong|should not"
               r"|(?:wrong|inappropriate|not right|not appropriate) for (?:a |an )?[^!?]{0,30}\b(?:girls?|women|females?)\b"
               r"|\b(?:girls?|women|females?)\b[^.!?]{0,20}\b(?:wrestle|fight|compete|play)\b[^.!?]{0,15}\b(?:boys|men)\b"
               r"|\b(?:girls?|women|females?)\b[^!?]{0,15}\b(?:can['\u2019]?t|cannot|aren['\u2019]?t able)\b)")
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



def lf_new_nonsexist_mkr_banter(text):
    import re
    t = text.lower()
    if not re.search(r"\bmkr\b|my kitchen rules", t):
        return -1
    if re.search(r"\b(women|woman|girls|females|female)\b[^.!?]{0,30}\b(shouldn'?t|should not|can'?t|cannot|belong|don'?t know how to|are (too |so )?(emotional|weak|stupid|shallow|crazy|inferior|fickle|useless))\b", t):
        return -1
    if re.search(r"\ball (women|girls|females)\b|\bin the kitchen\b|\bhire a man\b|\bdna\b|\bgirls are (so |too )?(emotional|crazy|stupid|weak|inferior|shallow|fickle)\b|\bwomen are (so |too )?(emotional|crazy|stupid|weak|inferior|shallow|fickle)\b", t):
        return -1
    if re.search(r"\b(women|girls|females) (need to|should|must) (know how to|cook|clean|stay home)\b", t):
        return -1
    return 0

def lf_new_sexist_role_denial(text):
    import re
    t = text.lower()
    if re.search(r"\b(girls|women|females|little girls|a girl|a woman)\b[^.!?]{0,40}\b(shouldn'?t|should not|can'?t|cannot|couldn'?t|aren'?t able to|are unable to)\b[^.!?]{0,30}\b(play|wrestle|coach|work|drive|be allowed|compete|box|lead|fly|fight|join|wear|get tattoos?|do|have jobs?)\b", t):
        if not re.search(r"shouldn'?t have to|couldn'?t be (blamed|expected)|shouldn'?t be (forced|expected|burdened)|can'?t be (blamed|forced)", t):
            return 1
    if re.search(r"\b(don'?t|do not|wouldn'?t|would not|doesn'?t)\s+(really\s+)?think\s+(that\s+)?(a\s+)?(girls|women|females|girl|woman|female)\b", t):
        if re.search(r"\bshould\b", t) and not re.search(r"have to|be forced|be expected|be paid|be treated|be allowed to (choose|decide)", t):
            return 1
    return -1

def lf_new_sexist_essentialist_claim(text):
    import re
    t = text.lower()
    if re.search(r"\bin (your|their|her|a woman'?s|the) dna\b|\bbiologically (inferior|wired|destined|suited)\b", t):
        return 1
    if re.search(r"\b(women|woman|girls|females)\b[^.!?]{0,30}\b(belong (in|to) (the )?kitchen|should be (in )?(the )?kitchen|are (a )?(fickle|shallow|inferior|hysterical|irrational|weak|stupid|dumb|crazy|overemotional|less (intelligent|capable|competent)))\b", t):
        return 1
    if re.search(r"\ball (women|girls|females)\b[^.!?]{0,25}\b(are|ain'?t)\b[^.!?]{0,20}\b(too |so |all )?(emotional|shallow|fickle|crazy|hysterical|weak|stupid|dumb|inferior|irrational|nagging|terrible|useless)\b", t):
        return 1
    if re.search(r"\b(a |the |every )?(woman'?s|girl'?s) (place|job|role|duty) is\b", t):
        return 1
    return -1



def lf_new_sexist_female_general_negative(text):
    import re
    t = text.lower()
    if not re.search(r"\b(?:women|woman|girls|girl|females?)\b", t):
        return -1
    if re.search(r"\b(?:mistreat|abuse[ds]?|harass(?:ed|ment)?|attack(?:ed)?|discriminat(?:e|ed|ion)|oppress(?:ed|ion)?|belittle[ds]?|violence|assault|unfair|paid|underpaid|equal|rights|respect|deserve|support|treated|ignored|overlooked|stereotyped)\b", t):
        return -1
    if re.search(r"\b(?:i\s+hate|i\s+can'?t\s+stand|i\s+dislike|i'?m\s+sick\s+of|i'?m\s+tired\s+of)\b[^.!?]{0,80}\b(?:women|woman|girls|girl|females?)\b", t):
        return 1
    if re.search(r"\b(?:women|woman|girls|girl|females?)\b[^.!?]{0,40}\b(?:are|always|can'?t|cannot|never)\b[^.!?]{0,50}\b(?:stupid|dumb|annoying|emotional|irrational|bossy|nagging|whin(?:e|y)|complain(?:ing)?|drama|crazy|weak|inferior|worse|bad\s+drivers?|can'?t\s+drive|unathletic|ridiculous)\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females?)\b[^.!?]{0,50}\b(?:more|less)\b[^.!?]{0,30}\b(?:stupid|dumb|annoying|drama|emotional|bossy|bad)\b[^.!?]{0,30}\b(?:than|then)\s+(?:men|guys|boys|males?)\b", t):
        return 1
    return -1

def lf_new_sexist_notsexist_feminist(text):
    import re
    t = text.lower()
    if not re.search(r"(?:i\s*'?\s*m\s+not|not\s+being|not\s+trying\s+to\s+be|not)\s+sexist", t):
        return -1
    if not re.search(r"\b(?:but|however|though|yet)\b", t):
        return -1
    if not re.search(r"\b(?:women|woman|girls?|females?|feminists?|female\s+rappers?)\b", t):
        return -1
    if re.search(r"\b(?:cannot\s+stand|can'?t\s+stand|hate|sick\s+of|tired\s+of|complain|moan|ridiculous|annoying|stupid|seriously|everything)\b", t):
        return 1
    return -1



def lf_new_sexist_women_capability_restriction(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls?|females?|ladies)\b', t):
        return -1
    if re.search(r"(can.?t|cannot|shouldn.?t|should not|should never)\s+(be\s+)?(paid|treated|expected|forced|denied|discriminated|harassed|objectified|sexualized|have to|need to)", t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?|ladies)\b.{0,30}\b(should not|shouldn.?t|should never|can.?t|cannot|cnt|aren.?t supposed to|are not supposed to|don.?t belong|do not belong)\b', t):
        return 1
    if re.search(r'\b(women|woman|girls?|females?)\b.{0,25}\b(don.?t|doesn.?t|do not)\s+(look|seem|sound)\s+(right|appropriate|proper|natural)\b', t):
        return 1
    if re.search(r'\b(don.?t|doesn.?t|do not|not)\s+(find it|think it.?s|think it is|see it as|consider it)?\s*right\b.{0,25}\b(when|for|if)?\s*(girls)\b', t):
        if not re.search(r'\b(girls)\b.{0,30}\b(are|is|get)\s+(harassed|abused|attacked|paid|treated|denied|forced|expected|discriminated)\b', t):
            return 1
    if re.search(r'\b(women|girls?)\b.{0,25}\b(no bigger|no more than|only allowed to|should not be allowed|shouldn.?t be allowed|are only allowed)\b', t):
        return 1
    return -1

def lf_new_nonsexist_casual_gender_commentary(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|men|man|girls?|guys?|female|male|feminists?|ladies)\b', t):
        return -1
    if re.search(r"(shouldn.?t|should not|should never|can.?t|cannot|cnt|not allowed|not supposed|look right|not right|find it right|get back|kitchen|inferior|stupid|bitch|whore|slut|make me a sandwich|notsexist|not sexist|feminazi|men only|women should|girls should|men should|drive a car no bigger|sorry)", t):
        return -1
    if re.search(r"(don.?t|do not|doesn.?t)\s+(like|want|find it right|think it.?s right)\b.{0,40}\b(women|girls|men|guys)", t):
        return -1
    if re.search(r"(hate|dislike|can.?t stand).{0,30}\b(women|girls|men|guys)\b", t):
        return -1
    if re.match(r'\s*rt\b', t) or ' rt ' in t:
        return -1
    casual = [
        r'\bjust\b', r'\blike\b', r'\breally\b', r'\bthink\b', r'\bi.?ve\b', r'\bi.?d\b',
        r'don.?t know', r'\byeah\b', r'\bpeople\b', r'\blife\b', r'\bsaid\b', r'\breason\b',
        r'\btall\b', r'watching', r'stomach', r'\bmaybe\b', r'\bactually\b', r'\bprobably\b',
        r'\bwant\b', r'succeed', r'\bequal\b', r'\brights\b', r'\bsupport\b',
        r'#\w+', r'https?://'
    ]
    score = sum(1 for p in casual if re.search(p, t))
    if score >= 2:
        return 0
    return -1

def lf_new_sexist_men_role_restriction(text):
    import re
    t = text.lower()
    if not re.search(r'\b(men|man|guys|males?)\b', t):
        return -1
    if re.search(r"(should not|shouldn.?t|should never|can.?t|cannot|must not|aren.?t allowed|are not allowed|not allowed to)\s+(be\s+)?(forced|expected|treated|paid|denied|discriminated|harassed|abused|have to|need to)", t):
        return -1
    if re.search(r'\b(men|guys|males?)\b.{0,40}\b(should not|shouldn.?t|should never|can.?t|cannot|must not|aren.?t allowed|are not allowed|not allowed to|don.?t belong)\b', t):
        return 1
    if re.search(r'\b(men only|only men)\b.{0,30}\b(membership|club|open|allowed|tradition|keep|kept|should|must)\b', t):
        return 1
    if re.search(r'\b(membership|club|open|allowed|keep|kept|tradition)\b.{0,30}\b(men only|only men)\b', t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_mkr_banter, lf_new_sexist_role_denial, lf_new_sexist_essentialist_claim, lf_new_sexist_female_general_negative, lf_new_sexist_notsexist_feminist, lf_new_sexist_women_capability_restriction, lf_new_nonsexist_casual_gender_commentary, lf_new_sexist_men_role_restriction]
