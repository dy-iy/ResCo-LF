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
    t = text.lower().replace("’", "'")
    m = re.search(r"\b(?:i'?m |i am )?not (?:to be |being )?(?:a )?sexist\b[^?!\n]{0,30}?\bbut\b([^.!?\n]{0,100})", t)
    if not m:
        return ABSTAIN
    tail = m.group(1)
    if re.search(r"\b(?:that|this|the) (?:woman|girl|female|chick)\b", tail) and not re.search(r"\b(?:women|girls|females)\b", tail):
        return ABSTAIN
    if re.search(r"\b(?:character|characters|movie|film|cast|casting|actor|actress|role|comic|favorite|reboot)\b", t) and re.search(r"\b(?:woman|female|girl)\s+now\b|\bgender ?swap\b|\bfemale version\b|\bwoman version\b|\brecast\b", tail):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls?|females?)\b", tail):
        if re.search(r"\b(?:throttle|kill|hit|punch|slap)\b", tail) and re.search(r"\b(?:that|this|the) (?:woman|girl)\b", tail):
            return ABSTAIN
        return 1
    if re.search(r"\b(?:feminists?|feminism)\b", tail) and re.search(r"\b(?:annoy|cannot stand|can'?t stand|hate|stupid|wankers?|idiots?|ruin|destroy|whine|complain)\b", tail):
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




def lf_nonsexist_url_context(text):
    import re
    if not re.search(r"https?://|t\.co/|bit\.ly/|tinyurl\.com/|tl\.gd/", text):
        return ABSTAIN
    t = text.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    if re.search(r"\b(?:bitch|whore|slut|cunt)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:not sexist|not to be sexist|being sexist|i'?m not sexist|im not sexist|not a sexist)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:anti-?sjw|antisjw|feminazi|male privilege)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:wrong|inappropriate|not right)\b[^.!?\n]{0,25}\b(?:girl|woman|female|women|girls)\b[^.!?\n]{0,60}\b(?:boy|boys|man|men|male)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females)\b[^.!?\n]{0,50}\b(?:shouldn'?t|should not|can'?t|cannot|don'?t belong|inferior|suck at|ruin|embar\w+|are (?:too|so|all|always)\s+(?:emotional|stupid|dumb|weak|bad|terrible|awful|incompetent|useless)|belong in the kitchen)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:girl|woman|female|women|girls)\b[^.!?\n]{0,45}\b(?:do|play|wear|join|compete|wrestle|fight|lead|work|drive)\b[^.!?\n]{0,30}\b(?:boy|boys|man|men|male)\b", t) and re.search(r"\b(?:wrong|shouldn'?t|should not|can'?t|cannot|not allowed|not supposed)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:chores|dishes|laundry|cleaning|cooking|trash|yard ?work|childcare|homemaker|breadwinner|kitchen)\b[^.!?\n]{0,45}\b(?:men|women|guys|girls|males?|females?)\b", t) or re.search(r"\b(?:men|women|guys|girls|males?|females?)\b[^.!?\n]{0,45}\b(?:chores|dishes|laundry|cleaning|cooking|trash|yard ?work|childcare|homemaker|breadwinner|kitchen)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:don'?t|do not|can'?t|cannot|never)\s+(?:like|take|stand|respect|support)\b[^.!?\n]{0,50}\b(?:female|women|woman|girls?)\b", t):
        return ABSTAIN
    return 0

def lf_nonsexist_women_positive(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:bitch|whore|slut|cunt|inferior|shouldn'?t|cannot|can'?t|belong in the kitchen|real man|never hurts?|too emotional|bad at|worse than)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:unattractive|cheap|trashy|banging on about|looks? good (?:in|on)|fits right|hot|sexy|body|objectif\w*)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:insecure feminist|feminist (?:created|invented)|will not participate|not participate|doesn'?t need (?:attn|attention)|families need wives|need wives and mothers|cubicles don'?t need women|tragic)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:beautiful|powerful|strong|amazing|incredible|inspiring|brilliant|smart|talented|wonderful|respect|appreciate|celebrate|proud|love (?:of )?(?:a |the )?woman|love women|treat women well)\b", t) and re.search(r"\b(?:women|woman|girls?|females?|mothers?|daughters?|sisters?|ladies)\b", t):
        if re.search(r"\b(?:not|never|nothing more|no)\b[^.!?\n]{0,20}\b(?:beautiful|powerful|strong|amazing|incredible|inspiring|brilliant|smart|talented|wonderful|attractive)\b", t):
            return ABSTAIN
        return 0
    if re.search(r"#(?:womensday|internationalwomensday|adaywithoutwomen|girlpower|womenofworth)\b", t):
        if re.search(r"\b(?:tragic|insecure|not participate|doesn'?t need|don'?t need|anti)\b", t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_nonsexist_tv_banter(text):
    import re
    t = text.lower()
    if not re.search(r"#mkr\b|\bmkr\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females|men)\s+(?:should|shouldn'?t|can'?t|belong|never|always|don'?t\s+belong|are\s+(?:all|too|so|always|awful|terrible|bad|useless|emotional|inferior|worse))\b", t):
        return ABSTAIN
    if re.search(r"\b(?:real\s+man|women'?s\s+place|in\s+the\s+kitchen|not\s+sexist|not\s+to\s+be\s+sexist)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:bitch|bitches|slut|sluts|whore|whores|cunt|skank|dumb|stupid|ugly|fat|trashy|unattractive|pretty\s+face|pretty\s+faces|hot|sexy|bikini|boobs|tits|ass|promo\s+girl|sell\s+(?:some\s+)?shots|banging\s+on|gouge|shut\s+up)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females|men|guys)\b[^.!?]{0,30}\b(?:dumb|stupid|ugly|trashy|unattractive|hot|bikini|bitch|slut|whore)\b", t):
        return ABSTAIN
    return 0

def lf_sexist_group_negative(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:equal|equality|rights|discriminat\w+|harass\w+|abuse|assault|respect|violence|objectif\w+)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:i|we|you)\s+(?:just\s+|really\s+|simply\s+|personally\s+)?(?:don'?t|do not|can'?t|cannot|won'?t|wouldn'?t)\s+(?:like|want|need|trust|believe|stand|stand for|vote for|see|accept|support|date|watch)\b[^.!?\n]{0,50}\b(?:women|woman|girls?|females?|female)\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:just\s+|all\s+|always\s+|never\s+)?(?:suck at|are (?:(?:all|always|so|too)\s+)?(?:terrible|awful|bad|horrible|useless|incompetent|emotional|weak|stupid|dumb|inferior|worse)|bug|annoy|irritate|embar\w+|ruin|wreck|destroy|can'?t (?:drive|think|lead|play|work|vote|understand)|shouldn'?t be allowed|don'?t belong)\b", t):
        return 1
    if re.search(r"\b(?:women|female)\s+(?:sportscasters?|commentators?|presenters?|anchors?|reporters?|drivers?|referees?|footballers?|players?|pilots?|engineers?|soldiers?|police|bosses?|leaders?|presidents?)\b", t) and re.search(r"\b(?:bug|annoy|irritate|suck|embar\w+|ruin|terrible|awful|bad|useless|incompetent|shouldn'?t|don'?t belong|can'?t)\b", t):
        return 1
    return ABSTAIN

def lf_sexist_role_stereotype(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:a real man|real men|a true man|true men)\b[^.!?\n]{0,45}\b(?:never|always|should|must|doesn'?t|protect|provide|pay|lead|fix|fight|hurts?)\b", t):
        return 1
    if re.search(r"\b(?:a |the )?(?:woman'?s|women'?s|girl'?s|girls'?) place\b", t):
        return 1
    if re.search(r"\b(?:women|girls?|ladies|females?)\s+(?:should|must|belong|need to|are supposed to|ought to|have to|always)\s+(?:be in the kitchen|cook|clean|serve|obey|submit|stay home|stay at home|look after|please|be seen|be quiet|listen)\b", t):
        return 1
    if re.search(r"\b(?:men|guys)\s+(?:should|must|are supposed to|always)\s+(?:pay|provide|protect|lead|make the first move|be the breadwinner|fix)\b", t):
        return 1
    if re.search(r"\b(?:women|girls?|females?)\s+(?:shouldn'?t|should not|cannot|can'?t|don'?t|aren'?t supposed to)\s+(?:pay|drive|work|lead|vote|play|compete|be (?:a |in )?(?:leader|boss|president|soldier|engineer|ceo))\b", t):
        return 1
    if re.search(r"\b(?:girl|woman|female)\b[^.!?\n]{0,25}\b(?:pay|paying)\b[^.!?\n]{0,25}\bdate\b", t):
        return 1
    if re.search(r"\b(?:i|we|she|he|they)\b[^.!?\n]{0,20}\b(?:only|just)\s+date\s+(?:men|women|girls|guys)\s+who\s+(?:can\s+)?(?:cook|pay|provide|clean|drive|fix)\b", t):
        return 1
    return ABSTAIN



def lf_sexist_gender_generalization(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:bitch|whore|slut|cunt)\b", t):
        return ABSTAIN
    g = r"(?:women|woman|girls?|females?|men|man|boys?|guys?)"
    neg = r"(?:are|is|r)\s+(?:all\s+|too\s+|so\s+|such\s+|always\s+|naturally\s+|just\s+|a\s+)*(?:fickle|shallow|emotional|irrational|weak|inferior|stupid|dumb|incompetent|dramatic|crazy|hysterical|vain|petty|jealous|bad|terrible|awful|useless|sensitive|difficult|impossible|not\s+sensible|not\s+capable)"
    if re.search(r"\b" + g + r"\b[^.!?\n]{0,30}\b" + neg, t):
        return 1
    if re.search(r"\b" + g + r"\b[^.!?\n]{0,25}\b(?:can'?t|cannot|can never|are unable to|shouldn'?t|should not|don'?t belong|never)\b[^.!?\n]{0,35}\b(?:handle|drive|think|lead|work|fight|cook|clean|be|do|understand|compete|play|say|wear|run)\b", t):
        return 1
    if re.search(r"\b(?:i\s+)?(?:don'?t|do not|wouldn'?t|never) expect\b[^.!?\n]{0,40}\bfrom (?:a |any |the )?(?:woman|women|girl|girls|female)\b", t):
        return 1
    if re.search(r"\b(?:expect|expected|expecting)\s+(?:women|girls|females)\s+to\s+be\b[^.!?\n]{0,20}\b(?:more sensible|less emotional|more rational|more logical|smarter|better)\b", t):
        return 1
    if re.search(r"\b(?:men|boys|guys)\b[^.!?\n]{0,25}\b(?:should not|shouldn'?t|aren'?t supposed to|must not|don'?t)\b[^.!?\n]{0,35}\b(?:cry|say|wear|play|act|show|be emotional|be weak|complain|gossip)\b", t):
        return 1
    return ABSTAIN

def lf_nonsexist_like_a_man(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\blike a man\b", t):
        return ABSTAIN
    if re.search(r"\b(?:bitch|whore|slut|cunt|inferior|shouldn'?t|should not|must|need to|belong|real man|be a man|man up|act like a man|dress like a man)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls?|females?)\b[^.!?\n]{0,35}\b(?:can'?t|cannot|shouldn'?t|should not|are inferior|are worse)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:think|feel|film|treat(?:ed)?|respect(?:ed)?|work|compete|fight|speak|talk|walk|run|lead|be treated|behave)\b[^.!?]{0,25}\blike a man\b", t):
        return 0
    return ABSTAIN



def lf_sexist_aversion_women_group(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:objectified|harassed|discriminated|stereotyped|paid\s+less|underpaid|mistreated|abused|catcalled|assaulted)\b", t):
        return -1
    if re.search(r"\b(?:i\s+)?(?:hate|dislike|can'?t\s+stand|don'?t\s+like)\s+(?:it\s+)?(?:when|that)\s+(?:women|girls|females)\b", t):
        return 1
    if re.search(r"\bnot\s+(?:attracted|interested)\s+(?:to|in)\s+(?:women|girls|females)\s+who\b", t):
        return 1
    return -1

def lf_sexist_dismiss_women_interests(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:i\s*(?:just\s*)?)?(?:don'?t|do not|never)\s+(?:find|think)\s+(?:women|girls|females)\s+(?:are\s+|'re\s+)?(?:funny|attractive|interesting|smart|capable|good|hot|worth)\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:are|r)\s+(?:not|never|aren'?t)\s+(?:funny|attractive|interesting|smart|capable|good|hot|worth)\b", t):
        return 1
    return -1

def lf_nonsexist_sexism_callout(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|isn'?t|ain'?t|wasn'?t|never)\s+sexist\b", t):
        return -1
    if re.search(r"\b(?:this|that|it|you|he|she|they|someone|people)\s*(?:is|are|'s|'re)\s+(?:so\s+|really\s+|very\s+|totally\s+|just\s+|being\s+)?(?:sexist|misogynistic|misogynist)\b", t):
        return 0
    if re.search(r"\b(?:sexist|misogynistic)\s+(?:and|to)\s+(?:report|reporting|spam|disgusting|wrong|horrible|unacceptable)\b", t):
        return 0
    return -1



def lf_nonsexist_gender_question(text):
    import re
    t = text.lower()
    if "?" not in t:
        return ABSTAIN
    if not re.search(r"\b(?:man|men|woman|women|girl|girls|male|female|guy|guys)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:can'?t|cannot|dumb|stupid|inferior|weak|emotional|useless|kitchen|sandwich|drive|bitch|slut|whore|hot|bikini|too\s+\w+\s+for\s+a\s+(?:girl|woman))\b", t):
        return ABSTAIN
    if re.search(r"\b(?:hate|worthless|trash|disgusting|retarded|creepy|creeps)\b", t):
        return ABSTAIN
    if re.search(r"\bwhy\s+(?:do|are|can|can'?t|don'?t)\s+(?:women|girls|men|guys)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:sexist|sexism|misogyn\w*|misandr\w*|male\s+privilege|anti[- ]?sjw|feminist|feminism)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:rape|raping|raped|sexual\s+assault|harass\w*|abuse\w*)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:rt|retweet|quote)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:shouldn'?t|should\s+not|mustn'?t)\s+(?:clean|cook|drive|vote|lead|work|be\s+in\s+charge)\b", t):
        return ABSTAIN
    if re.search(r"\bhow\s+(?:hilarious|funny|stupid|dumb|weak|emotional)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:hilarious|funny|joke)\b", t) and re.search(r"\b(?:female|women|girls|male|men|guys)\b", t):
        return ABSTAIN
    return 0

def lf_sexist_kitchen_role(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:women'?s?\s+place|woman'?s?\s+place|in\s+the\s+kitchen|barefoot\s+and\s+pregnant|make\s+me\s+a\s+sandwich|stay\s+at\s+home\s+(?:wife|woman|mom)|belong\s+in\s+the\s+kitchen|should\s+be\s+(?:at\s+home|in\s+the\s+kitchen|a\s+housewife))\b", t):
        return 1
    return ABSTAIN

def lf_sexist_group_negative_general(text):
    import re
    t = text.lower()
    group = r"(?:men|women|girls|guys|males|females|boys)"
    neg = r"(?:trash|garbage|stupid|dumb|useless|worthless|disgusting|horrible|awful|terrible|inferior|weak|emotional|incompetent|pathetic|animals|creeps|creepy|can'?t\s+drive|can'?t\s+do\s+anything)"
    if re.search(r"\b" + group + r"\s+(?:are|r|is)\s+(?:all\s+|so\s+|too\s+|just\s+|the\s+)?(" + neg + r")\b", t):
        if re.search(r"\bnot\s+all\b|\bno\s+(?:men|women|girls|guys)\b", t):
            return ABSTAIN
        return 1
    if re.search(r"\b(?:women|girls|females|men|guys)\s+(?:cnt|can'?t|can\s+not)\s+drive\b", t):
        return 1
    return ABSTAIN

def lf_nonsexist_affirm_woman_ability(text):
    import re
    t = text.lower()
    if not re.search(r"\b(?:woman|women|girl|girls|female|ladies)\b", t):
        return ABSTAIN
    pos = r"(?:smart|smarter|intelligent|capable|strong|talented|brave|awesome|amazing|great|good|successful|leader|powerful|savvy)"
    ref = r"(?:she|her|for\s+a\s+(?:girl|woman)|this\s+woman|that\s+girl|women|girls)"
    if re.search(r"\b" + pos + r"\b", t) and re.search(r"\b" + ref + r"\b", t):
        if re.search(r"\b(?:dumb|stupid|inferior|weak|too\s+\w+\s+for\s+a\s+girl|can'?t|cannot|bitch|slut|whore|kitchen|sandwich|place)\b", t):
            return ABSTAIN
        return 0
    if re.search(r"\b(?:her\s+choice|women'?s\s+choice|equal|equality|same\s+rights|free\s+to\s+choose)\b", t):
        return 0
    return ABSTAIN

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_nonsexist_url_context, lf_nonsexist_women_positive, lf_nonsexist_tv_banter, lf_sexist_group_negative, lf_sexist_role_stereotype, lf_sexist_gender_generalization, lf_nonsexist_like_a_man, lf_sexist_aversion_women_group, lf_sexist_dismiss_women_interests, lf_nonsexist_sexism_callout, lf_nonsexist_gender_question, lf_sexist_kitchen_role, lf_sexist_group_negative_general, lf_nonsexist_affirm_woman_ability]
