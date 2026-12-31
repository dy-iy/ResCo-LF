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
    """否认歧视后转折，紧接着针对女性群体发表评论；排除个体化指称误伤。"""
    import re

    t = text.lower()
    if not re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}"
                     r"\b(?:women|woman|girls?|females?)\b", t):
        return ABSTAIN
    if re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}"
                 r"(?:\b(?:that|this)\s+(?:woman|girl|lady)\b"
                 r"|\b(?:he'?s|hes|he is)\s+(?:now\s+)?(?:a\s+)?(?:woman|girl)\b)", t):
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
    t = text.lower().replace("’", "'").replace("‘", "'")
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|should not"
               r"|not capable|weaker sex"
               r"|(?:don'?t|do not|doesn'?t|does not)\s+(?:\w+\s+){0,3}belong"
               r"|\bwrong\s+(?:for|of)\s+(?:a\s+|any\s+)?(?:[\w.']+\s+){0,3}(?:woman|women|girl|girls|female)"
               r")")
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



def lf_new_nonsexist_show_hashtag(text):
    import re
    t = text.lower()
    if not (re.search(r'\bmkr\b|#\s*mkr\b|my\s+kitchen\s+rules|master\s*chef|#\w*blondes?\b', t) or (re.search(r'\bkat\b', t) and re.search(r'#\w+', t))):
        return -1
    if re.search(r'\b(women|girls|females?)\b[^.]{0,20}\b(can.?t|shouldn.?t|are\s+(so|too|just|all)|belong|inferior|stupid|dumb|kitchen|worthless)\b', t):
        return -1
    if re.search(r'\b(all|most|every)\s+(women|girls|females?)\b', t):
        return -1
    return 0

def lf_new_sexist_women_dismissal(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|female|females|ladies|lady|wife)\b', t):
        return -1
    if re.search(r'\b(that.?s|that is|this is|it.?s|it is|how|being|isn.?t|was|so)\s+(so\s+|really\s+|just\s+)?sexist\b|sexist\s+(to\s+(say|think|assume)|remark|comment|ad|joke)|stop\s+(being\s+)?sexist|against\s+sexism|equal\s+rights|gender\s+equality|equal\s+pay|empower', t):
        return -1
    stance = [
        r'\b(don.?t|do not|never)\s+expect\b[^.]{0,25}\b(women|woman|girls|girl|female)\b',
        r'\bexpected\s+(women|woman|girls|girl)\s+to\b',
        r'\b(don.?t|do not)\s+(talk|watch|listen|care|associate)\b[^.]{0,35}\b(women|woman|girls|girl|female)\b',
        r'\b(don.?t|do not)\s+find\s+it\s+(right|appropriate|proper|normal)\b',
        r'\b(don.?t|do not)\s+(like|stand|approve)\b[^.]{0,25}\b(girls|women|females?)\s+(who|like|nowadays|these)\b',
        r'\bturn\s+(it|the\s+\w+)\s+off\b',
        r'\b(hear|hearing|see|seeing)\s+a\s+(girl|woman)\b[^.]{0,30}\b(talk|speak|commentat\w*|play|drive|lead)\b',
        r'\b(talk|talking|talks?)\b[^.]{0,15}\bsports?\b',
        r'\bcommentat\w*\b[^.]{0,15}\b(espn|sports?)\b',
        r'\bwouldn.?t\s+mind\b[^.]{0,25}\b(stay[\s-]?at[\s-]?home|house\s*wife|housewife)\b',
        r'\b(i|we)\s+(don.?t|do not)\s+(want|need|let)\b[^.]{0,20}\b(wife|woman|girl|women|girls)\b[^.]{0,25}\b(work|out|lead|speak|serve|run)\b',
        r'\bnot\s+like\s+(most|other|normal|typical)\s+(girls|women)\b',
    ]
    gen = [
        r'\b(nowadays|these\s+days|today.?s|modern)\b',
        r'\b(all|most|every|majority|typical|average|normal)(\s+of)?\s+(the\s+)?(women|girls|females?|woman|girl)\b',
        r'\b(no|every|any)\s+(real\s+)?(woman|girl)\b',
        r'\b(real)\s+(woman|girl)\b',
        r'\b(women|girls|woman|girl)\b[^.]{0,20}\b(should|shouldn.?t|must|ought|supposed|expected|belong)\b',
        r'\b(expected|expect|should|ought|must|supposed)\b[^.]{0,20}\b(women|woman|girls|girl)\b',
        r'\b(stay|stays|staying)\s+(at\s+)?home\b',
        r'\bhouse\s*wife\b|\bhousewife\b',
        r'\b(kitchen|barefoot|submissive|obedient|serve|obey)\b',
        r'\braise\b[^.]{0,15}\b(kids|children|family|baby)\b',
        r'\b(girls|women)\s+(are|r)\s+(so|too|just|all)\b',
        r'\b(second\s+class|lesser\s+sex|weaker\s+sex|fairer\s+sex)\b',
        r'\bwoman.?s\s+(place|role|job|duty)\b',
    ]
    sc = 0
    for p in stance:
        if re.search(p, t):
            sc += 2
    gc = 0
    for p in gen:
        if re.search(p, t):
            gc += 1
    if re.search(r'\b(talk|talking|talks?|commentat\w*)\b[^.]{0,25}\bsports?\b', t) or re.search(r'\b(espn)\b', t):
        if re.search(r'\b(girl|woman|women|girls|female)\b', t) and re.search(r'\b(don.?t|turn\s+it\s+off|no\s+clue|never|off)\b', t):
            return 1
    if sc >= 2 and gc >= 1:
        return 1
    return -1

def lf_new_sexist_women_inferiority(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|female|females|ladies)\b', t):
        return -1
    if re.search(r'\b(that.?s|that is|this is|it.?s|it is|how|being|isn.?t|was|so)\s+(so\s+|really\s+|just\s+)?sexist\b|sexist\s+(to\s+(say|think|assume)|remark|comment|ad|joke)|stop\s+(being\s+)?sexist|against\s+sexism|equal\s+rights|gender\s+equality|equal\s+pay|empower', t):
        return -1
    if re.search(r'\b(women|girls|woman|girl)\b[^.]{0,15}\b(should|must|ought)\b[^.]{0,15}\b(be\s+)?(respected|treated\s+(equally|fairly|with)|equal|free|heard|paid|valued|supported|empowered|included|celebrated|listened)\b', t):
        return -1
    pats = [
        r'\b(women|woman|girls|girl|females?|ladies)\b[^.]{0,18}\b(can.?t|cannot|can not|couldn.?t|aren.?t\s+able|unable)\b[^.]{0,25}\b(drive|think|lead|understand|decide|vote|work|handle|reason|math|science|be\s+(in\s+charge|leaders?|president|boss))\b',
        r'\b(women|woman|girls|girl|females?|ladies)\b[^.]{0,15}\b(are|r)\s+(so\s+|too\s+|just\s+|all\s+)?(emotional|irrational|dramatic|crazy|stupid|dumb|weak|sensitive|hysterical|petty|bossy|nagging|jealous|clingy|inferior|illogical|overemotional|hormonal|bitchy)\b',
        r'\b(all|most|every|typical|these|those|such)\s+(women|girls|females?|ladies)\b[^.]{0,25}\b(are|just|can.?t|don.?t|should)\b',
        r'\b(women|girls|females?)\s+(are\s+)?(not|never)\s+(as\s+)?(good|smart|strong|capable|equal|competent|intelligent)\b',
        r'\bno\s+(real\s+)?(woman|girl)\b[^.]{0,20}\b(can|would|should)\b',
        r'\b(men|man|guys)\s+(are|is)\s+(better|smarter|stronger|superior|more\s+(capable|rational|logical|intelligent|suited))\b[^.]{0,30}\b(women|woman|girls|girl)\b',
        r'\b(women|girls|females?|woman|girl)\b[^.]{0,20}\b(belong|should\s+be)\b[^.]{0,15}\b(men|man|him|their\s+husband)\b',
        r'\b(women|girls|woman|girl)\b[^.]{0,20}\b(shouldn.?t|should not|must not|ought not)\b[^.]{0,20}\b(be\s+(allowed|permitted|in\s+charge|leaders?)|lead|vote|work|serve|speak|think|decide|drive)\b',
        r'\b(a|any|every)\s+(woman|girl)\b[^.]{0,20}\b(should|must|ought|supposed)\b[^.]{0,25}\b(submissive|silent|obedient|quiet|obey|serve)\b',
        r'\b(women|girls|females?)\b[^.]{0,20}\b(should|ought|must)\b[^.]{0,15}\bknow\s+their\s+place\b',
        r'\bshut\s+up\b[^.]{0,20}\b(woman|women|girl|girls|female)\b|\b(woman|women|girl|girls)\b[^.]{0,20}\bshut\s+up\b',
        r'\b(female|woman|women|girl)\s+(driver|drivers|parking|sports?\s+commentat\w*|commentator|anchor|reporter)\b[^.]{0,25}\b(worse|bad|terrible|can.?t|useless)\b',
        r'\b(women|girls)\b[^.]{0,25}\b(sports?)\b[^.]{0,25}\b(don.?t|can.?t|never|no\s+clue|know\s+nothing)\b',
        r'\b(talk|talking|talks?|commentat\w*)\b[^.]{0,25}\bsports?\b[^.]{0,30}\b(women|woman|girl|girls|female)\b',
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(people|those|anyone|someone|guys|men|ppl)\s+who\s+(say|think|believe|claim)\b[^.]{0,35}\b(women|girls|woman|girl)\b[^.]{0,20}\b(can.?t|are\s+not|inferior|shouldn.?t)\b', t):
                return -1
            return 1
    return -1

def lf_new_nonsexist_gender_maxim(text):
    import re
    t = text.lower()
    if not re.search(r'\b(man|men|woman|women|girl|girls|boy|boys|male|female)\b', t):
        return -1
    if re.search(r'\b(hate|kill|rape|bitch|whore|slut|cunt|inferior|stupid|dumb|worthless|kitchen|sandwich|barefoot|obedient|submissive|obey|belong|shouldn.?t|cannot)\b', t):
        return -1
    if re.search(r'\b(women|girls|woman|girl)\b[^.]{0,20}\b(are|r)\s+(so|too|just|all)\b', t):
        return -1
    if re.search(r'\b(like|as)\s+a\s+girl\b', t):
        return -1
    pats = [
        r'\blike\s+a\s+(man|men)\b',
        r'\b(good|great|strong|decent|honest|kind|wise|noble)\s+(man|men|woman|women|guy|gentleman)\b',
        r'\b(man|men|woman|women)\s+of\s+(honor|principle|respect|integrity|character|value)\b',
        r'\b(treat|treated|treating|behave|behaving|acting)\s+(like|as)\s+a\s+(man|woman)\b',
        r'\b(man|men)\s+(is|are)\s+(as\s+)?(strong|good|kind|wise|noble)\s+as\b',
        r'\b(woman|women|girl|girls)\s+(deserve|deserves|can\s+be|are)\s+(strong|brave|smart|leaders?|presidents?|anything)\b',
        r'\b(girl|woman|women|girls)\s+(are\s+)?(strong|brave|smart|awesome|amazing|powerful|inspiring|capable)\b',
        r'\b(strong|brave|smart|amazing|powerful|inspiring|capable|independent|brilliant|talented)\s+(women|woman|girls|girl)\b',
        r'\b(love|respect|admire|support|cherish)\s+(women|woman|girls|girl|men|man)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    if re.search(r'[\u2015\u2014\u2013]\s*[A-Za-z]', text) and re.search(r'[\u201c\u201d\u2018\u2019\x22]', text):
        return 0
    return -1

def lf_new_sexist_gender_role(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|female|females|ladies|lady|wife|wives|mom|mother)\b', t):
        return -1
    if re.search(r'\b(that.?s|that is|this is|it.?s|it is|how|being|isn.?t|was|so)\s+(so\s+|really\s+|just\s+)?sexist\b|sexist\s+(to\s+(say|think|assume)|remark|comment|ad|joke)|stop\s+(being\s+)?sexist|against\s+sexism|equal\s+rights|gender\s+equality|equal\s+pay|empower', t):
        return -1
    guard = r'(don.?t|do not)\s+(want|expect|force|make|ask|need)\b[^.]{0,20}\b(my\s+wife|women|woman|girls|girl|her|them|anyone)\s+to\s+(stay|be\s+(at\s+)?home|clean|cook|serve|obey|submit|quit\s+work|stop\s+working)|(don.?t|do not)\s+(think|believe|expect|want|say|agree)\b[^.]{0,25}\b(women|woman|girls|girl|wife|she|her)\b[^.]{0,20}\b(should|must|ought)\b[^.]{0,25}\b(stay|home|clean|cook|serve|obey|submit|kitchen|sandwich)|(shouldn.?t|should not|don.?t|do not)\s+have\s+to\b[^.]{0,25}\b(stay|home|clean|cook|serve|obey)'
    pats = [
        r'\b(wife|woman|women|girl|girls|lady|ladies|mom|mother)\b[^.]{0,40}\b(stay|stays|staying)\s+(at\s+)?home\b',
        r'\bstay[\s-]?at[\s-]?home\s+(wife|woman|mom|mother|girl)\b',
        r'\b(wife|woman|women|girl|girls|she|her)\b[^.]{0,40}\b(belong|belongs|belonging)\b[^.]{0,25}\b(kitchen|home|house|man|men|him)\b',
        r'\b(woman|women|girl|girls|wife|she)\b[^.]{0,30}\b(place|role|job|duty|purpose)\b[^.]{0,25}\b(home|kitchen|house|raise|care|clean|cook|serve)\b',
        r'\b(women|woman|girls|girl|wife|lady)\b[^.]{0,30}\b(should|ought|must|need to|has to|have to)\b[^.]{0,30}\b(stay|home|clean|cook|serve|obey|submit|raise|bear|breed|submissive|silent|quiet)\b',
        r'\b(make|making|cook|cooking|fix|fixing)\b[^.]{0,15}\b(me|us|him)\b[^.]{0,12}\b(sandwich|dinner|food|meal)\b',
        r'\b(wife|woman|women|girl|girls|she)\b[^.]{0,25}\b(shouldn.?t|should not|can.?t|cannot|not allowed|not supposed)\b[^.]{0,25}\b(work|vote|lead|drive|think|decide|speak|serve in|be in)\b',
        r'\b(women|woman|girls|girl)\b[^.]{0,10}\b(duty|duties|job|jobs|role|place|purpose)\b[^.]{0,30}\b(home|kitchen|children|kids|family|husband|serve|obey|cook|clean|raise)\b',
        r'\b(i|we)\s+(want|need|expect|wouldn.?t\s+mind|would\s+like)\b[^.]{0,25}\b(wife|woman|girl)\b[^.]{0,30}\b(stay|home|clean|cook|raise|quit|stop\s+working|not\s+work|house)\b',
        r'\b(stay|stays|staying)\s+home\b[^.]{0,40}\b(raise|clean|cook|kids|husband|family)\b',
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(guard, t):
                return -1
            return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_nonsexist_show_hashtag, lf_new_sexist_women_dismissal, lf_new_sexist_women_inferiority, lf_new_nonsexist_gender_maxim, lf_new_sexist_gender_role]
