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




def lf_nonsexist_praise_respect(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:suck|bitch|bitches|hoe|hoes|slut|sluts|whore|whores|stupid|dumb|inferior|kitchen|sandwich|women\s+can'?t|women\s+shouldn'?t|are\s+only\s+good)\b", t):
        return -1
    if re.search(r"\b(?:strong|amazing|powerful|inspiring|inspirational|brilliant|great|incredible|wonderful|beautiful|brave|courageous|talented|intelligent|smart|kind|loving|caring|resilient|extraordinary)\s+(?:women|woman|females?|girls|mothers?|ladies|she|her)\b", t):
        return 0
    if re.search(r"\b(?:love|heart|strength|power|grace|beauty|wisdom|sacrifice)s?\s+of\s+(?:a\s+)?(?:woman|women|mother|mothers|her)\b", t):
        return 0
    if re.search(r"\b(?:respect|appreciat(?:e|ion)|thank(?:s)?|honou?r|salute|admire|proud\s+of|grateful\s+(?:to|for)|support|raise\s+up)\b[^.!?]{0,40}\b(?:women|woman|females?|mothers?|ladies|her|she|girls)\b", t):
        return 0
    if re.search(r"\b(?:women|girls|she|her)\b[^.!?]{0,25}\b(?:inspir(?:e|ing)|achiev(?:e|ed|ing)|lead(?:ing|er)|chang(?:e|ing)|empower(?:ed|ing)|hero|leader)\b", t):
        return 0
    if re.search(r"\b(?:equal\s+rights|gender\s+equality|equality\s+for\s+women|end\s+(?:sexism|misogyny)|stop\s+sexism|women'?s\s+rights?\s+are\s+human\s+rights|women\s+are\s+equal)\b", t):
        return 0
    return -1

def lf_nonsexist_womens_day(text):
    import re
    t = text.lower()
    if re.search(r"(?:stupid|dumb|bitch|hoe|slut|whore|inferior|kitchen|sandwich|suck)", t):
        return -1
    has_day = re.search(r"(?:#\s*womens?\s*day|#internationalwomensday|#iwd\b|#adaywithoutwomen|women'?s\s+day|international\s+women'?s\s+day)", t)
    positive = re.search(r"(?:happy|thank|thanks|appreciat|celebrat|honou?r|respect|salute|proud|bless|love|amazing|strong|inspir|empower|admire|grateful|cheers|force\s+behind|beautiful|support)", t)
    if has_day and positive:
        return 0
    if re.search(r"happy\s+(?:international\s+)?women'?s?\s+day", t):
        return 0
    if re.search(r"#adaywithoutwomen", t):
        return 0
    return -1

def lf_sexist_group_neg(text):
    import re
    t = text.lower()
    neg_pred = r"(suck(?:s)?|are\s+(?:so\s+|too\s+|really\s+)?(?:stupid|dumb|inferior|useless|awful|terrible|annoying|emotional|hysterical|weak|hopeless|incompetent|lazy|bad\s+at\s+\w+|only\s+good\s+for)|aren'?t\s+(?:funny|smart|capable|able|good|strong|as\s+\w+)|can'?t\s+(?:drive|play|think|lead|understand|write|fight|decide|be\s+leaders?)|don'?t\s+know\s+(?:anything|how\s+to)|shouldn'?t\s+be\s+allowed|belong\s+in\s+the\s+kitchen)"
    if re.search(r'\b(women|females?|girls?|ladies)\b[^.!?]{0,35}?\b' + neg_pred, t):
        return 1
    if re.search(r"(?:don'?t|do\s+not|never)\s+(?:find|think)\s+(?:women|females?|girls?|ladies)\s+(?:funny|attractive|interesting|smart|capable|competent)", t):
        return 1
    if re.search(r"(?:female|women)\s+(?:writers?|doctors?|drivers?|athletes?|players?|pilots?|engineers?|scientists?|politicians?|comedians?|bosses?|leaders?|soldiers?|commentators?|referees?)\s+(?:suck|are\s+(?:terrible|awful|useless|bad|stupid|inferior|hopeless|incompetent))", t):
        return 1
    return -1

def lf_sexist_prescriptive_role(text):
    import re
    t = text.lower()
    pats = [
        r"(?:women|females?|girls?|ladies|a\s+woman)\s+shouldn'?t\s+(?:be\s+allowed|be\s+in\s+public|be\s+out|wear|dress|do|play|work|vote|speak|lead|drive|fight|show\s+off|act\s+like|go\s+out|have\s+a\s+job)",
        r"(?:women|females?|girls?|ladies|a\s+woman)\s+should\s+(?:be\s+)?(?:in\s+the\s+kitchen|barefoot|pregnant|stay\s+home|cook|clean|serve|obey|submit)",
        r"a\s+woman'?s\s+place\s+is\s+(?:in\s+)?(?:the\s+)?(?:home|kitchen|bedroom|behind|with)",
        r"women\s+belong\s+(?:in\s+)?(?:the\s+)?(?:home|kitchen|bedroom)",
        r"(?:get|go)\s+back\s+(?:to|in)\s+the\s+kitchen",
        r"\b(?:mens|men'?s|man'?s)\s+(?:jobs?|work|role|duty)",
        r"\b(?:women'?s|womans?)\s+(?:job|work|role)\s+(?:is|are)\s+(?:to\s+)?(?:cook|clean|serve|please|look\s+after|take\s+care|have\s+babies|bear\s+children)",
        r"make\s+(?:me\s+)?a\s+(?:sandwich|sammy)",
        r"(?:women|females?|girls?)\s+(?:are\s+)?(?:only\s+)?(?:good\s+for|meant\s+(?:to|for)|supposed\s+to)\s+(?:cooking|cook|cleaning|clean|sex|childbearing|reproduc|serv|pleas)",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_dismiss_women_activity(text):
    import re
    t = text.lower()
    fem = r"(?:women'?s?|female|ladies|girls'?)\s*(?:college\s+)?(?:football|soccer|basketball|sports?|boxing|wrestling|tennis|cricket|gym|athletics?|games?|teams?|league)"
    dismiss = r"(?:boring|waste\s+of\s+time|trash|garbage|rubbish|awful|terrible|horrible|a\s+joke|not\s+(?:a\s+)?(?:real\s+sport|worth|interesting)|unwatchable|as\s+exciting\s+as|like\s+watching\s+(?:grass|paint)|intervention|pointless|stupid)"
    if re.search(fem + r"[^.!?]{0,40}?" + dismiss, t):
        return 1
    if re.search(fem + r"[^.!?]{0,15}?(?:suck|blow|stink|is\s+so\s+bad|is\s+bad)", t):
        return 1
    if re.search(r"(?:women'?s?|female)\s+(?:sports?|football|soccer|basketball|boxing|wrestling)[^.!?]{0,40}?as\s+(?:exciting|fun|entertaining)\s+as", t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_nonsexist_praise_respect, lf_nonsexist_womens_day, lf_sexist_group_neg, lf_sexist_prescriptive_role, lf_sexist_dismiss_women_activity]
