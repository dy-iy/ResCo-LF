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
    """简短的普通对话，出现性别词、辱骂或规范性主张线索时弃权。"""
    import re

    t = text.strip().lower()
    if re.search(r"\b(?:wom[ae]n|girls?|females?|males?|m[ae]n|boys?|she|her|he|his|"
                 r"sex\w*|bitch\w*|sluts?|whores?|hate|stupid|idiots?|"
                 r"should|must|abolish\w*|ban|banned|prohibit\w*|eliminat\w*|get\s+rid)\b", t):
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
    veto = (r"\b(?:stupid|dumb|bitch\w*|hoes?|slut\w*|whore\w*|inferior|kitchen|sandwich|suck\w*"
            r"|insecure|feminazi\w*|sjw|meninist\w*|tradlife|wives\s+and\s+mothers"
            r"|(?:don'?t|doesn'?t|do\s+not|does\s+not)\s+need\s+(?:women|wives|mothers)"
            r"|(?:need|needs)\s+(?:wives|mothers)|woman'?s?\s+place"
            r"|(?:i'?m|im|i\s+am)\s+not\s+(?:a\s+)?sexist)\b"
            r"|\bfeminist\w*\b[^.!?\n]{0,30}\b(?:piss\w*|annoy\w*|hate\w*|ruin\w*|destroy\w*|stupid|insane|cancer|toxic)\b")
    if re.search(veto, t):
        return -1
    has_day = re.search(r"(?:#\s*womens?\s*day|#internationalwomensday|#iwd\b|#adaywithoutwomen|women'?s\s+day|international\s+women'?s\s+day)", t)
    positive = re.search(r"(?:happy|thank|thanks|appreciat|celebrat|honou?r|respect|salute|proud|bless|love|amazing|strong|inspir|empower|admire|grateful|cheers|force\s+behind|beautiful|support)", t)
    if has_day and positive:
        return 0
    if re.search(r"happy\s+(?:international\s+)?women'?s?\s+day", t):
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



def lf_sexist_firstperson_aversion(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:respect|equal|equality|deserve|safe|unsafe|harass\w*|abus\w*|proud|thank\w*|support|rights|celebrat\w*|honou?r\w*|empower\w*|love\s+women|appreciat\w*|inspir\w*|pressur\w*|fear|afraid|scared|forced|uncomfortable)\b", t):
        return ABSTAIN
    if re.search(r"\bi\s+(?:would\s+not|wouldn'?t|do\s+not|don'?t|never|cannot|can'?t|won'?t|will\s+not|really\s+don'?t)\s+(?:want|like|allow|accept|let|watch|listen|see|trust|date|play|support|believe|mind|feel\s+comfortable)\b[^.!?\n]{0,45}\b(?:a|any|my|the|this|that|these)\s+(?:women|woman|girls|girl|females?|ladies|males?|men|man|guys)\b", t):
        return 1
    if re.search(r"\bi\s+(?:do\s+not|don'?t)\s+think\s+(?:girls|women|females?|men|guys|boys|males?)\b[^.!?\n]{0,45}\b(?:should|ought\s+to|deserve\s+to)\b", t):
        return 1
    if re.search(r"\bi\s+(?:only|never|won'?t|don'?t|do\s+not)\s+date\s+(?:men|women|guys|girls|males?|females?)\s+who\s+(?:can\s+)?(?:cook|clean|provide|pay|drive|fix|earn|make\s+(?:more|a\s+lot)|are\s+(?:rich|taller|stronger|submissive|obedient|traditional|feminine|the\s+breadwinner))\b", t):
        return 1
    return ABSTAIN

def lf_sexist_manliness_policing(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:man\s+up|be\s+a\s+(?:real\s+)?man|act\s+(?:like\s+)?a\s+man|acting\s+like\s+a\s+man|boys?\s+don'?t\s+cry|grow\s+a\s+pair)\b", t):
        return 1
    if re.search(r"\b(?:throw|throws|throwing|scream|screams|screaming|cry|cries|crying|fight|fights|fighting|hit|hits|hitting|kick|kicks|kicking|shoot|shoots|shooting|play|plays|playing|dress|dresses|dressing|talk|talks|talking|walk|walks|walking)\s+(?:like|as)\s+a\s+(?:girl|little\s+girl|woman|pussy|bitch)\b", t):
        return 1
    if re.search(r"\b(?:every|any|all|a)\s+(?:good|real|proper|decent|true|respectable|smart)\s+(?:woman|lady|girl|mother|wife|female)\b[^.!?\n]{0,60}\b(?:knows?|should|must|has\s+to|have\s+to|needs?\s+to|never|always|belongs?|is\s+expected)\b", t):
        if re.search(r"\b(?:celebrat\w*|honou?r\w*|empower\w*|proud|inspir\w*|respect\w*|thank\w*|love|appreciat\w*)\b", t):
            return ABSTAIN
        return 1
    if re.search(r"\b(?:twice|2x|two\s+times|double)\s+(?:as\s+)?(?:good|hard|smart|strong)\s+(?:as\s+)?(?:a\s+|any\s+|the\s+)?(?:man|men|male|guy)\b", t):
        return 1
    return ABSTAIN

def lf_sexist_should_domestic(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:back\s+(?:in|to)\s+the\s+kitchen|(?:get|go|return|stay|put\s+(?:her|them))\s+(?:back\s+)?(?:to|in)\s+the\s+kitchen|(?:woman'?s|women'?s|lady'?s)\s+place|belong\s+in\s+the\s+kitchen|barefoot\s+and\s+pregnant)\b", t):
        return 1
    if re.search(r"\b(?:equal|equality|rights|respect|celebrat\w*|honou?r\w*|empower\w*|proud|harass\w*|abus\w*|assault\w*|rap\w*|violence|safe\w*|discriminat\w*|paid\s+less|kill\w*|threat\w*|inspir\w*|deserve\s+better|afraid|scared)\b", t):
        return ABSTAIN
    if re.search(r"\bshouldn'?t\s+have\s+to\b|\bshould\s+not\s+have\s+to\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls|girl|females?|ladies|lady)\b[^.!?\n]{0,40}\b(?:should\s+not|shouldn'?t|ought\s+not|must\s+not)\b[^.!?\n]{0,55}\b(?:do|wear|dress|cover|drive|work|play|coach|lead|talk|speak|vote|fight|serve|rule|run|act|go|stay|raise|have|get|use|own|read|study|learn|earn|compete|referee|commentate|participate|join|enter|be\s+(?:allowed|able|seen|heard|paid|in\s+charge|leaders?|doctors?|bosses?))\b", t):
        return 1
    if re.search(r"\b(?:women|woman|girls|girl|females?|ladies|lady)\b[^.!?\n]{0,40}\b(?:should|must|ought\s+to|need\s+to|needs\s+to|has\s+to|have\s+to)\b[^.!?\n]{0,45}\b(?:cook|clean|stay\s+(?:home|in|at)|obey|submit|serve\s+(?:me|him|men)|tend\s+to|raise\s+(?:the\s+)?(?:children|kids)|be\s+quiet|be\s+silent|be\s+submissive|be\s+obedient|wear\s+(?:less|more|modest)|dress\s+(?:modest|like)|cover\s+up|behave|act\s+like|look\s+pretty|smile|do\s+the\s+(?:cooking|cleaning|dishes|laundry)|make\s+(?:me\s+)?(?:a\s+)?sandwich|get\s+(?:a\s+)?tattoos?|have\s+(?:a\s+)?tattoos?|get\s+piercings?)\b", t):
        return 1
    if re.search(r"\b(?:male|female|women|woman|men|man)\b[^.!?\n]{0,45}\bshould\b[^.!?\n]{0,18}\bbe\s+(?:abolished|banned|removed|eliminated|outlawed|prohibited|stopped)\b", t):
        return 1
    if re.search(r"\b(?:men|man|guys?|males?)\s+(?:should|must|need\s+to|have\s+to|are\s+supposed\s+to)\s+(?:be\s+)?(?:the\s+)?(?:breadwinner|provider|in\s+charge|leaders?|dominant|the\s+head\s+of)\b", t):
        return 1
    return ABSTAIN

def lf_nonsexist_no_women_day_tags(text):
    import re
    t = text.lower()
    veto = r"\b(?:kitchen|sandwich|barefoot|pregnan\w*|bitch\w*|whore\w*|slut\w*|dumb|stupid|suck\w*|inferior|obey\w*|submit\w*|belong\w*|shouldn'?t|should\s+not|man\s+up|like\s+a\s+girl|make\s+me\s+a|get\s+back|shut\s+up|dishes|laundry|weak|object\w*|incompetent|hysterical|nag\w*|ruin\w*|destroy\w*|garbage|trash|idiots?|moron\w*|evil|nonsense|misandry|hate\s+(?:women|girls|females?)|kill\w*|die\b|useless|drama\s+queen)\b"
    if re.search(veto, t):
        return ABSTAIN
    role_veto = r"\b(?:real\s+(?:man|men)|good\s+(?:wife|woman|mother)|ideal\s+wife|wives\s+and\s+mothers|woman'?s?\s+place|knows?\s+(?:her|their)\s+place|(?:don'?t|doesn'?t|do\s+not|does\s+not)\s+need\s+(?:women|wives|mothers)|(?:need|needs)\s+(?:wives|mothers)|act\s+like\s+a\s+man|man\s+for\s+the\s+job|insecure\s+feminist\w*|feminazi\w*|meninist\w*|tradlife)\b"
    if re.search(role_veto, t):
        return ABSTAIN
    if re.search(r"\b(?:i'?m|im|i\s+am)\s+not\s+(?:a\s+)?sexist\b", t):
        return ABSTAIN
    if re.search(r"\bfeminist\w*\b[^.!?\n]{0,30}\b(?:piss\w*|annoy\w*|hate\w*|ruin\w*|destroy\w*|stupid|insane|cancer|toxic)\b", t):
        return ABSTAIN
    if re.search(r"#(?:\w*(?:daywithout|womenstrike|womensmarch|womensday|womensrights|girlpower|heforshe|equality|feminism|feminist|iwd|womenshistory)\w*|\w*wom[ae]n\w*)", t):
        return 0
    if re.search(r"\b(?:day\s+without\s+(?:a\s+)?women?|women'?s\s+march|international\s+women'?s\s+day|women'?s\s+rights|womens\s+day|women'?s\s+day|feminism|feminist|equal\s+rights|gender\s+equal\w*|women\s+empower\w*|empower\w*\s+women)\b", t):
        return 0
    return ABSTAIN



def lf_nonsexist_no_gender_cues(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    cue_pat = r'\b(?:wom[ae]n|women\x27s|woman\x27s|girls?|girl\x27s|females?|lad(?:y|ies)|m[ae]n|men\x27s|man\x27s|males?|guys?|boys?|gender|sexist|sexism|feminist|feminism|misogyn\w*|misandry|bitch\w*|whore\w*|slut\w*|cunt\w*|hoes?|thots?|kitchen|sandwich|barefoot\s+and\s+pregnant|rape\w*|harass\w*|sexual\s+harass\w*|boys\s+will\s+be\s+boys|asking\s+for\s+it|locker\s+room\s+talk|man\s+up|like\s+a\s+girl|girl\s+thing)\b'
    if re.search(cue_pat, t):
        return -1
    if re.search(r'\b(?:she|her)\s+(?:is|was|\x27s|s)\s+(?:too\s+|so\s+|always\s+)?(?:emotional|dramatic|crazy|hysterical|bossy|nagging|jealous|weak|stupid|dumb|inferior)\b', t):
        return -1
    return 0

def lf_sexist_gender_neg_balance(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    if re.search(r'\b(?:equal|equality|rights?|respect|empower\w*|strong|amazing|brilliant|powerful|inspir\w*|proud|thank\w*|appreciat\w*|celebrat\w*|support\w*|brave|intelligent|smart|capable|leader\w*|womensday|women\x27?s\s+day|girlpower|feminism|feminist|discriminat\w*|inequalit\w*|harass\w*|violence|abuse|assault|rape|raping|victim\w*|survivor\w*|pay\s+gap|glass\s+ceiling|family\s+planning)\b', t):
        return -1
    if re.search(r'\bthan\s+(?:a\s+|the\s+)?(?:man|men|woman|women|girl|girls|boy|boys|guy|guys)\b', t):
        return -1
    gender_hits = re.findall(r'\b(?:women|woman|girls?|females?|lad(?:y|ies)|men|man|males?|guys?|boys?)\b', t)
    slur_hits = re.findall(r'\b(?:bitch\w*|whore\w*|slut\w*|cunt\w*|hoes?|thot\w*|femoid\w*)\b', t)
    if not gender_hits and not slur_hits:
        return -1
    neg_patterns = [
        r'\bcan\x27?t\b', r'\bcnt\b', r'\bcannot\b', r'\bcan\s+not\b',
        r'\bdon\x27?t\b', r'\bdont\b', r'\bdoesn\x27?t\b', r'\bwon\x27?t\b', r'\bwont\b',
        r'\bshouldn\x27?t\b', r'\bshould\s+not\b', r'\bnot\s+allowed\b',
        r'\b(?:are|is|be|always|too|so|all)\s+(?:bad|worse|worst|stupid|dumb|weak|lazy|crazy|emotional|dramatic|annoying|useless|inferior|incapable|terrible|awful|ridiculous|pathetic|trash|garbage|shit)\b',
        r'\bless\s+(?:likely|capable|intelligent|smart|able|good)\b',
        r'\b(?:hate|hates|hateful)\b', r'\bfuck\w*\b', r'\bshit\b',
        r'\b(?:bad|worse|worst)\b', r'\b(?:kitchen|sandwich|dishes|laundry)\b'
    ]
    neg = sum(1 for p in neg_patterns if re.search(p, t))
    if neg >= 1:
        return 1
    return -1

def lf_sexist_callme_disclaimer(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    pats = [
        r'\bcall\s+me\s+sexist\b',
        r'\bi\s+know\s+(?:this|it)(?:\x27s|\s+is)\s+sexist\b',
        r'\bi\s+may\s+be\s+sexist\s+but\b',
        r'\bnot\s+to\s+(?:be|sound)\s+sexist\b',
        r'\bno\s+offense\s+(?:to\s+)?(?:ladies|girls|women)\s+but\b',
        r'\bsorry\s+(?:ladies|girls|women)\s+but\b',
        r'\b(?:do\s+not|don\x27?t)\s+mean\s+to\s+be\s+sexist\s+but\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_sexist_gendered_double_standard(text):
    import re
    t = text.lower()
    gender = r"\b(?:women|woman|girls|girl|females|female|ladies|lady|men|man|boys|boy|guys|guy)\b"
    odd = r"\b(?:weird|strange|odd|unusual|not normal|inappropriate|shouldn't|should not|supposed to|not supposed to|don't belong|do not belong|not for|belongs? to|should stay|should be the one|man's job|woman's job|girl thing|boy thing)\b"
    domain = r"\b(?:pay|date|dating|ask out|propose|drive|sports?|gym|gaming|games?|drink|fight|work|lead|earn|fix|cook|clean|care|nurse|secretary|engineer|science|math|tech|politics|car|truck|football|shopping|makeup|dress|thing|stuff|hobby|interest)\b"
    if re.search(gender, t) and re.search(odd, t) and re.search(domain, t):
        if re.search(r"(?:sexist|misogyn|stereotype|wrong|discriminat|equal|respect|not all)", t):
            return -1
        return 1
    return -1

def lf_nonsexist_antisexism_counter(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:sexist|sexism|misogyn\w*|gender discriminat\w*|double standard|objectif\w*|stereotype)\b", t):
        if re.search(r"\b(?:not|no|isn't|is not|ain't|never)\s+(?:a\s+)?sexist\b", t) and re.search(r"\b(?:but|however|yet|though)\b", t):
            return -1
        if re.search(r"\b(?:not|no|wrong|stop|against|end|fight|support|respect|equal|shouldn't|should not|isn't|is not|aren't|harmful|bad)\b", t):
            return 0
    if re.search(r"\b(?:equal|equality|empower\w*|rights|fairness)\b", t) or re.search(r"\bright to\b", t):
        if re.search(r"\b(?:women|woman|girls|girl|female|mothers?|fathers?)\b", t):
            if not re.search(r"\b(?:inferior|can't|cannot|shouldn't|belong in|only good for|dumb|stupid|bitch|slut)\b", t):
                return 0
    if re.search(r"\b(?:undervalue|overburden|double standard|paid parenthood|women can plan|she can)\b", t):
        return 0
    return -1

def lf_sexist_role_competence_dismiss(text):
    import re
    t = text.lower()
    if len(t) < 15:
        return -1
    gender = r"(?:women|woman|females|female|girls|girl|ladies|lady)"
    role = r"(?:announcer|commentator|reporter|referee|mechanic|driver|gamer|engineer|doctor|surgeon|pilot|scientist|programmer|tech|sports?|politics|news|cars?|gym|filming|director|coach|police|firefighter|soldier|nfl|football|draft|teleprompter)"
    dismiss = r"(?:can't|can not|cannot|don't|do not|shouldn't|should not|not belong|no place|stay .*?(?:thing|domain|game)|turns? me off|weird|strange|not serious|take .*? serious|only .*? men|not for (?:women|girls))"
    if re.search(gender, t) and re.search(role, t) and re.search(dismiss, t):
        if re.search(r"(?:sexist|misogyn|wrong to|should not be judged|stop saying|not okay|not ok)", t):
            return -1
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_nonsexist_praise_respect, lf_nonsexist_womens_day, lf_sexist_group_neg, lf_sexist_prescriptive_role, lf_sexist_dismiss_women_activity, lf_sexist_firstperson_aversion, lf_sexist_manliness_policing, lf_sexist_should_domestic, lf_nonsexist_no_women_day_tags, lf_nonsexist_no_gender_cues, lf_sexist_gender_neg_balance, lf_sexist_callme_disclaimer, lf_sexist_gendered_double_standard, lf_nonsexist_antisexism_counter, lf_sexist_role_competence_dismiss]
