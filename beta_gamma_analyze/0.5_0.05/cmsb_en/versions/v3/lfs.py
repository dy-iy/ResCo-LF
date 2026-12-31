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
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|don'?t belong|shouldn'?t"
               r"|not capable|weaker sex|wrong for [^.!?\n]{0,35}\b(?:girls?|women|females?)\b)")
    if re.search(hostile, t):
        return -1
    return 0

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



def lf_new_sexist_defensive_deflection(text):
    import re
    t = text.lower()
    fem = re.search(r'\b(women|woman|girls?|females?|ladies|lady|wives|wife|feminists?|moms?|mothers?|she|her)\b', t)
    if re.search(r'#\s?not\s?_?sexist\b|#imnotsexist|#notamisogynist', t):
        return 1
    pats = [
        r'\b(i.?m|i am|im|sorry|no offence|no offense|not being|not trying to be|not a)\b[^.]{0,35}\b(sexist|misogynist|misogynistic|chauvinist|offensive)\b',
        r'\b(if that makes me|call me|so call me|yes call me|guess that makes me)\b[^.]{0,25}\b(sexist|misogynist|chauvinist|misogynistic)\b',
        r'\b(sorry|apologies|apologise|apologize)\b[^.]{0,30}\b(but|though|however|if)\b[^.]{0,40}\b(women|woman|girls?|females?|ladies|feminists?)\b',
        r'\b(feminism|feminists?|women|girls)\b[^.]{0,30}\b(go too far|gone too far|too far|overreact\w*|ruin\w*|cry ?baby|crying|double standard)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    if re.search(r'\bnot\s?_?sexist\b|\bnot a sexist\b|\bnot misogyn\w*\b', t) and fem and re.search(r'\b(but|however|yet|though|still|anyway)\b', t):
        return 1
    return -1

def lf_new_nonsexist_reality_tv_banter(text):
    import re
    t = text.lower()
    if not re.search(r'#?mkr\b|masterchef|my kitchen rules|the ?block\b|bachelor(ette)?\b|big ?brother|love ?island|x ?factor|the voice\b|keeping up with|kuwtk|real housewives|married at first sight|\bmafs\b|killer ?blondes', t):
        return -1
    guards = [
        r'\bstay (at )?home\b',
        r'\bhousewife\b',
        r'\bwoman.?s place\b',
        r'\b(women|girls|females|ladies)\b[^.]{0,20}\b(should|must|can.?t|cannot|belong|are all|are so|always|never)\b',
        r'\b(typical|all|most|every)\s+(woman|women|girl|girls|female|females|feminist|feminists)\b',
    ]
    for g in guards:
        if re.search(g, t):
            return -1
    return 0

def lf_new_nonsexist_antidiscrimination_lex(text):
    import re
    t = text.lower()
    if re.search(r'\bnot\s?_?sexist\b|#notsexist', t):
        return -1
    if not re.search(r'\b(women|woman|girls|girl|female|females|ladies|men|man|she|her|his|gender|sex|sexist|sexism|misogyn\w*|feminism|feminists?|wife|husband|mother|mom|father|dad|daughter|son)\b', t):
        return -1
    pats = [
        r'\bis (sexist|misogynist|misogynistic|misogyny|sexism|discriminat\w+|chauvinist\w*)\b',
        r'\b(that|this|it|which|such)\b[^.]{0,25}\b(sexist|misogynistic|discriminatory|misogyny)\b',
        r'\b(mistreat\w*|abuse\w*|abusive|harass\w*|assault\w*|objectif\w*|degrad\w*|discriminat\w*|oppress\w*|belittle\w*|disrespect\w*)\b[^.]{0,25}\b(woman|women|girl|girls|female|females)\b',
        r'\b(woman|women|girl|girls|female|females)\b[^.]{0,25}\b(mistreat\w*|abuse\w*|harass\w*|assault\w*|objectif\w*|degrad\w*|discriminat\w*|oppress\w*|belittle\w*|disrespect\w*)\b',
        r'\b(women.?s|equal|human|reproductive|civil)\s+rights?\b',
        r'\b(equal|equality|egalitarian)\b[^.]{0,30}\b(women|woman|girls|men|sexes|gender|pay|rights|treatment)\b',
        r'\b(women|woman|girls)\b[^.]{0,25}\b(deserve|have the right|should be able|are entitled|can do anything|can be anything)\b',
        r'\brespect\b[^.]{0,20}\b(women|woman|girls|women.?s)\b',
        r'\b(no means no|consent|believe (women|survivors)|#metoo|#timesup|#yesallwomen|#heforshe|#adaywithoutwomen|#womensday|#internationalwomensday|#iwd\b)\b',
        r'\b(stop|end|fight|against|no to)\b[^.]{0,25}\b(sexism|misogyny|gender discrimination|harassment|violence against women)\b',
        r'\b(women|woman)\b[^.]{0,30}\b(are|is)\b[^.]{0,15}\b(not|no)\b[^.]{0,20}\b(inferior|less|weaker|objects?|property|second class)\b',
        r'\b(feminism|feminist)\b[^.]{0,20}\b(is|means|stands for|believes)\b[^.]{0,30}\b(equality|equal|fair|rights|justice)\b',
        r'\b(sexism|misogyny)\b[^.]{0,25}\b(is|isn.?t|is not)\b[^.]{0,20}\b(wrong|bad|not ok|not okay|unacceptable|unreal)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_new_sexist_prescriptive_roles(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|wife|wives|girls?|female|females|ladies|mother|moms?|she|her)\b', t):
        return -1
    pats = [
        r'\bstay (at )?home\b',
        r'\bstay.home (wife|mom|mother|woman|husband)\b',
        r'\bhouse ?wife\b',
        r'\bwoman.?s place\b',
        r'\bbelong (in|at|to) (the )?(kitchen|home|house)\b',
        r'\b(in|to|back to) the kitchen\b',
        r'\b(women|woman|wives|wife|girls?|females|ladies)\b[^.]{0,30}\b(should|must|ought to|supposed to|need to|have to)\b[^.]{0,30}\b(clean|cook|serve|obey|submit|stay|raise|quiet|silent|home|house|look after|please)\b',
        r'\b(my|a|the|his|your) (wife|woman|girl|girlfriend)\b[^.]{0,40}\b(work|career|job|office)\b',
        r'\b(i|we|he) (don.?t|do not|wouldn.?t|would not|never)\b[^.]{0,30}\b(wife|woman|girl)\b[^.]{0,30}\b(work|career|job|independent|out of the house)\b',
        r'\b(raise|raising|look after|taking care of)\b[^.]{0,15}\b(my|our|the|his) (kids|babies)\b[^.]{0,30}\b(wife|woman|mother|mom|she)\b',
        r'\b(wife|woman|mother|mom|she)\b[^.]{0,30}\b(raise|raising|look after|taking care of)\b[^.]{0,15}\b(my|our|the|his) (kids|babies)\b',
        r'\bman.?s world\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_appreciation_lex, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_sexist_defensive_deflection, lf_new_nonsexist_reality_tv_banter, lf_new_nonsexist_antidiscrimination_lex, lf_new_sexist_prescriptive_roles]
