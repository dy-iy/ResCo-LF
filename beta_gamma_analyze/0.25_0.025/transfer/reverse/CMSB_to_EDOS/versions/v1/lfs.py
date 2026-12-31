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
    t = text.lower().replace("\u2019", "'").replace("\u2018", "'")
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|"
               r"don'?t belong|doesn'?t belong|not (?:supposed|allowed|meant) to|no place for|"
               r"wrong for (?:a |an )?(?:h\.?s\.? )?(?:girl|woman|female)|"
               r"not capable|weaker sex)")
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



def lf_nonsexist_hashtag_banter(text):
    import re
    t = text.lower()
    if '#' not in t:
        return -1
    if len(t) > 220:
        return -1
    if re.search(r"(?:notsexist|not\s+sexist|i'?m\s+not\s+sexist)", t):
        return -1
    if re.search(r"(?:stay\s+(?:at\s+)?home|in\s+the\s+kitchen|belong\s+in\s+the\s+kitchen|knows?\s+(?:her|their)\s+place|like\s+a\s+girl|make\s+me\s+a\s+sandwich)", t):
        return -1
    if re.search(r"(?:women|girls|females|ladies)\s+(?:should|shouldn'?t|belong|need\s+to\s+(?:be|know|learn|stay)|can'?t|don'?t\s+(?:know|understand|drive|play|belong)|nowadays|these\s+days|are\s+(?:so\s+|too\s+)?(?:emotional|dramatic|stupid|dumb|inferior|weak|petty|crazy|insane|useless|bad|terrible|awful|clueless|annoying))", t):
        return -1
    if re.search(r"\b(?:women|girls|females|ladies)\b[^.!?\n]{0,25}\b(?:are|is|'?re)\s+(?:so\s+|too\s+|really\s+)?(?:annoying|stupid|dumb|emotional|dramatic|inferior|weak|petty|crazy|insane|useless|clueless|terrible|awful)\b", t):
        return -1
    if re.search(r"(?:don'?t|do\s+not|can'?t\s+stand|hate|dislike|tired\s+of|sick\s+of)\b[^.!?]{0,45}\b(?:women|girls|females|ladies|a\s+woman|a\s+girl)\b", t):
        return -1
    if re.search(r"\b(?:don'?t|do\s+not|can'?t|never)\s+(?:trust|listen\s+to|want\s+to\s+hear|take)\b[^.!?\n]{0,35}\b(?:female|woman|women|girl)\b", t):
        return -1
    if re.search(r"\b(?:insecure|stupid|dumb|crazy|radical|man[- ]hating|feminazi|whiny|angry|triggered)\s+feminists?\b", t):
        return -1
    if re.search(r"#anti(?:sjw|femin\w*|fem\w*)", t):
        return -1
    if re.search(r"\bgirls?\s+(?:talk|talking|commentate|playing|driving)\s+(?:about\s+)?(?:sports|espn|games|video\s+games)\b", t):
        return -1
    if re.search(r"(?:too|so)\s+(?:emotional|dramatic|hysterical|petty|sensitive)", t):
        return -1
    if re.search(r"(?:should|shouldn'?t)\s+(?:be\s+)?(?:seen|heard|quiet|silent|submissive|at\s+home)", t):
        return -1
    if re.search(r"(?:no\s+clue|know\s+nothing|knows\s+nothing|inferior|superior)", t):
        return -1
    if re.search(r"\bmen\s+(?:are|should|shouldn'?t|always|never)\b", t):
        return -1
    return 0

def lf_sexist_ability_dismissal(text):
    import re
    t = text.lower()
    if re.search(r"(?:throw|throws|run|runs|hit|hits|kick|kicks|drive|drives|play|plays|fight|fights|cry|cries|laugh|laughs|scream|screams|dress|dresses|ride|rides|punch|punches)\s+(?:like|as)\s+(?:a\s+)?(?:girl|woman|girls|women)s?\b", t):
        if not re.search(r"(?:not|never|don'?t)\s+(?:hit|throw|run|drive|play|cry|fight)\s+like\s+a\s+girl", t):
            return 1
    gender = r"(?:women|woman|girls|girl|females|female|lady|ladies)"
    domain = r"(?:sports|espn|football|soccer|basketball|baseball|videogames|video\s+games|gaming|math|maths|science|politics|tech|technology|gadgets|driving|drive|cars?|engine|mechanic|computer|code|coding|programming|f1|racing)"
    dismiss = r"(?:no\s+clue|knows?\s+nothing|don'?t\s+know|can'?t|never|terrible|awful|bad\s+at|clueless|ignorant|useless|turn\s+(?:it|that|the\s+\w+)\s+off|stop\s+(?:listening|watching|talking)|don'?t\s+(?:talk|listen|watch|care)|not\s+(?:a\s+)?(?:fan|interested)|who\s+cares|stay\s+out|leave\s+(?:it|that|sports|them))"
    if re.search(gender, t) and re.search(domain, t) and re.search(dismiss, t):
        return 1
    if re.search(r"(?:men|guys|boys)\s+(?:are|is|do|can)\s+(?:better|smarter|stronger|more)\s+(?:than|at|in)\s+(?:women|girls|females|lady)", t):
        return 1
    if re.search(r"(?:women|girls|a\s+woman|a\s+girl)\s+(?:can'?t|cannot|aren'?t\s+able\s+to|are\s+not\s+able\s+to|don'?t|doesn'?t|will\s+never)\s+(?:understand|drive|play|do|handle|know|get)\b", t):
        if re.search(r"(?:sports|football|soccer|drive|driving|car|math|science|tech|computer|code|politics|game|gaming|business|money|physics|engineering)", t):
            return 1
    return -1

def lf_sexist_negative_stereotype_lex(text):
    import re
    t = text.lower()
    if not re.search(r"\b(?:women|girls?|females|ladies)\b", t):
        return -1
    if re.search(r"(?:respect\s+women|women\s+are\s+(?:strong|equal|powerful|amazing|great|awesome|beautiful|not\s+objects)|strong\s+women|empower|girls\s+can\s+do\s+anything|equal\s+rights|women'?s\s+rights|stop\s+sexism|against\s+sexism|don'?t\s+stereotype|not\s+all\s+(?:women|girls))", t):
        return -1
    if re.search(r"\b(?:not|aren'?t|ain'?t|n'?t)\s+(?:too\s+)?(?:emotional|hysterical|irrational|dramatic|stupid|dumb|weak|inferior|incompetent)\b", t):
        return -1
    traits = r"(?:too\s+emotional|emotional|hysterical|irrational|overreact\w*|dramatic|moody|crazy|insane|petty|jealous|catty|gossip\w*|nagging|bossy|controlling|manipulative|attention[\s-]seeking|stupid|dumb|idiots?|inferior|weak|fragile|incompetent|useless|gold[\s-]diggers?|sluts?|whores?|hoes|bitches|cunts?|thots?|bad\s+drivers?|can'?t\s+drive|no\s+clue|knows?\s+nothing|not\s+capable|should\s+be\s+seen|belong\s+in\s+the\s+kitchen)"
    if re.search(r"\b(?:women|girls?|females|ladies)\b[^.!?]{0,70}\b" + traits + r"\b", t):
        return 1
    if re.search(r"\b" + traits + r"\b[^.!?]{0,50}\b(?:women|girls?|females|ladies)\b", t):
        return 1
    if re.search(r"\b(?:girls|women)\s+(?:nowadays|these\s+days|today)\b", t):
        if re.search(r"\b(?:don'?t|do\s+not|shouldn'?t|should\s+not|too\s+much|not\s+right|wrong|same\s+shit|like\s+(?:us|men|boys)|bumping|acting)\b", t):
            return 1
    if re.search(r"expect(?:ed|s|ing)?\s+(?:that\s+)?(?:women|girls?|females|a\s+woman|a\s+girl)\s+(?:to\s+be|would|should)", t):
        return 1
    if re.search(r"(?:don'?t|do\s+not|wouldn'?t|won'?t)\s+expect\s+(?:that|this|such\s+behavior|much)\s+from\s+(?:a\s+|any\s+)?(?:woman|girl|female)s?", t):
        return 1
    return -1

def lf_sexist_prescriptive_role(text):
    import re
    t = text.lower()
    if re.search(r"(?:shouldn'?t|should\s+not|don'?t\s+have\s+to|don'?t\s+need\s+to|not\s+have\s+to)\s+(?:have\s+to\s+)?(?:stay\s+(?:at\s+)?home|do\s+the\s+cooking|clean\s+the\s+house|be\s+(?:a\s+)?housewife|serve|be\s+obedient|quit\s+(?:her|their)\s+job)", t):
        return -1
    if re.search(r"(?:equal\s+rights|gender\s+equality|women\s+can\s+(?:do|be)\s+anything|free\s+to\s+choose|should\s+be\s+(?:free|equal|treated))", t):
        return -1
    gender_re = re.compile(r"\b(?:women|woman|girls|girl|females|female|ladies|lady|wives|wife|mothers|mother|daughters|daughter|girlfriend)\b")
    role_re = re.compile(r"(?:stay(?:\s+at)?\s+home|clean(?:\s+the)?\s+house|do(?:ing)?\s+the\s+cooking|in\s+the\s+kitchen|raise\s+(?:the\s+|my\s+|our\s+|out\s+)?(?:kids|children|child|babies|baby)|know\s+(?:her|their|a\s+woman'?s?)\s+place|obedient|submissive|quit\s+(?:her|the)\s+job|(?:never|ever)\s+work|(?:don'?t|doesn'?t)\s+want\s+(?:my\s+|her\s+|his\s+)?(?:wife|woman|girl|girlfriend|her)\s+(?:to\s+)?(?:ever\s+)?work|(?:never|not)\s+(?:to\s+)?work|shouldn'?t\s+work|can'?t\s+work|not\s+allowed\s+to\s+work|serve\s+(?:her|their|him)|take\s+care\s+of\s+the\s+(?:house|home|kids|children)|housewife|make\s+me\s+a\s+(?:sandwich|sammy)|cook\s+for\s+me)")
    intent_re = re.compile(r"(?:want|wants|wanted|should|shouldn'?t|must|need|needs|prefer|expect|expected|wouldn'?t\s+mind|would\s+love|let\s+(?:her|women|girls)|make\s+(?:her|women|girls)|force|tell\s+(?:her|women|girls)|believe|think|say)")
    for gm in gender_re.finditer(t):
        s = gm.start() - 70
        if s < 0:
            s = 0
        e = gm.end() + 70
        if e > len(t):
            e = len(t)
        w = t[s:e]
        if role_re.search(w) and intent_re.search(w):
            return 1
    if re.search(r"\b(?:women|woman|girls|girl|females|female|ladies|lady)\s+(?:shouldn'?t|should\s+not|aren'?t\s+supposed\s+to|don'?t\s+need\s+to|can'?t|must\s+not)\s+(?:play|do|talk|drive|work|vote|lead|fight|study|go\s+to|wear|dress|speak|be)\b", t):
        if re.search(r"(?:sports|football|drive|work|vote|lead|fight|study|wear|dress|speak|leader|boss|soldier|pilot|doctor|engineer|college|university)", t):
            return 1
    if re.search(r"\b(?:women|woman|girls|girl|females|female|ladies|lady)\s+(?:should|shouldn'?t|must|are\s+supposed\s+to|are\s+meant\s+to|need\s+to)\s+(?:be|act|behave|dress|look|talk|stay|do|not)\b[^.!?]{0,40}(?:sensible|quiet|silent|submissive|obedient|modest|at\s+home|with\s+(?:the\s+)?kids|in\s+the\s+kitchen|know\s+their\s+place|respect\s+(?:men|their\s+husband|him)|not\s+(?:speak|talk|work))", t):
        return 1
    return -1



def lf_sexist_not_attracted_female(text):
    import re
    t = text.lower()
    fem = r"(?:women|woman|girls|girl|females|female|feminists|feminist)"
    pats = [
        r"\bi\s*(?:'m|am)?\s*not\s+(?:attracted\s+to|interested\s+in|into|a\s+fan\s+of)\s+" + fem,
        r"\bi\s*(?:don'?t|do\s+not|never|wouldn'?t|would\s+not|can'?t|cannot)\s+(?:find|take|date|stand|trust|hire|respect|listen\s+to)\s+" + fem,
        r"\bi\s*(?:don'?t|do\s+not|never|wouldn'?t|would\s+not)\s+(?:find|think|believe)\s+" + fem + r"\s+(?:are\s+|is\s+)?(?:funny|attractive|interesting|smart|capable|competent|intelligent|good|worthy|amusing|serious)",
        r"\bi\s*(?:don'?t|do\s+not)\s+(?:take|find)\s+" + fem + r"\b.{0,30}\b(?:seriously|funny|attractive)",
        r"\b(?:not|never)\s+attracted\s+to\s+" + fem,
        r"\b" + fem + r"\s+(?:aren'?t|are\s+not|isn'?t|is\s+not)\s+(?:funny|attractive|interesting|smart|capable|competent|intelligent|strong|good)",
        r"\bi\s*(?:'m|am)\s+not\s+attracted\s+to\s+" + fem
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_nonsexist_height_girl_question(text):
    import re
    t = text.lower()
    if re.search(r"\btall\s+(?:for|as)\s+a\s+(?:girl|woman|female)\b", t):
        return 0
    if re.search(r"\b(?:is|am|are|was|were)\b.{0,20}\btall\b", t) and re.search(r"\b(?:girl|woman|female|boy|man|male)\b", t) and "?" in t:
        if not re.search(r"\b(?:women|girls?|females?)\s+(?:are|is)\s+(?:too|so|all|very)?\s*(?:shallow|fickle|stupid|dumb|inferior|crazy|emotional|bad|worse|weak)\b", t):
            return 0
    if re.search(r"\bis\s+that\s+just\s+a\s+(?:male|man|guy|female|girl|woman)\s+thing\b", t):
        return 0
    return -1

def lf_nonsexist_callout_sexism(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:i'?m|i\s+am|im)\s+(?:not\s+)?sexist\b", t) or "notsexist" in t:
        return -1
    if re.search(r"\bnot\s+(?:very\s+|really\s+|so\s+|totally\s+)?sexist\b", t):
        return -1
    pats = [
        r"\b(?:this|that|it|that'?s|this\s+is|it'?s|you'?re|you\s+are|he'?s|she'?s|they'?re)\b.{0,20}\b(?:is|are|was|were|'s|really|so|totally|absolutely|pretty|very)?\s*sexist\b",
        r"\b(?:how|what|such)\s+(?:a\s+)?sexist\b",
        r"\bsexist\s+(?:and|or)\s+(?:i'?m\s+reporting|report|wrong|offensive|bullshit|garbage|joke|remark|comment)\b",
        r"\breporting\s+(?:for\s+)?(?:spam|sexism|sexist)\b",
        r"\b(?:stop|don'?t|no)\s+(?:being\s+)?sexist\b",
        r"\b(?:this|that)\s+is\s+(?:really\s+|so\s+|just\s+|very\s+)?sexist\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_sexist_group_inferiority_explicit(text):
    import re
    t = text.lower()
    fem = r"(?:women|woman|girls|girl|females|female|feminists?)"
    neg_adj = r"(?:shallow|fickle|emotional|irrational|crazy|stupid|dumb|weak|inferior|incompetent|incapable|dramatic|hysterical|overly\s+sensitive|too\s+sensitive|less\s+(?:smart|intelligent|capable|competent|rational|logical)|not\s+as\s+(?:smart|intelligent|capable|competent|strong|good)|worse|bad|terrible|awful|unfit|unqualified)"
    pats = [
        r"\b" + fem + r"\s+(?:are|is|r|be)\s+(?:all\s+|so\s+|too\s+|very\s+|such\s+|just\s+|a\s+bunch\s+of\s+|naturally\s+|inherently\s+){0,2}" + neg_adj,
        r"\b" + fem + r"\s+(?:are|is)\s+(?:a\s+)?(?:fickle|shallow|inferior|crazy|weak|emotional|irrational)\b",
        r"\bmost\s+" + fem + r"\s+(?:are|is)\b.{0,30}\b(?:shallow|fickle|inferior|crazy|stupid|emotional|weak|dramatic|not\s+as\s+(?:good|smart|capable))",
        r"\b" + fem + r"\s+(?:are|is)\s+(?:not\s+as\s+good|less\s+(?:good|smart|intelligent|capable|competent))\s+as\s+(?:men|man|males|boys?)",
        r"\b(?:men|man|males?)\s+(?:are|is)\s+(?:better|smarter|stronger|superior|more\s+capable|more\s+logical|more\s+rational)\s+than\s+" + fem,
        r"\b" + fem + r"\s+(?:can'?t|cannot|aren'?t\s+able\s+to|are\s+(?:not|n't)\s+able\s+to|are\s+incapable\s+of)\b.{0,25}\b(?:lead|drive|handle|understand|do\s+math|reason|think|be\s+in\s+charge|be\s+leaders?|coach|teach|manage|be\s+engineers?)"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_sexist_notsexist_feminist_hostility(text):
    import re
    t = text.lower()
    if re.search(r"#?notsexist\b", t):
        return 1
    if re.search(r"\bnot\s+sexist\b", t) and re.search(r"\b(piss|annoy|hate|can'?t stand|cannot stand|stupid|dumb|crazy|fucking|bitches|wankers?|ruin)\b", t) and re.search(r"\b(feminists?|women|girls|females)\b", t):
        return 1
    pats = [
        r"\bfeminists?\b.{0,50}\b(piss me off|pisses me off|annoy me|annoying|irritate me|make me sick|disgust me|ruin|ruining|hate)\b",
        r"\b(can'?t|cannot|couldn'?t|hate|sick of|tired of|fucking hate)\b.{0,40}\bfeminists?\b",
        r"\b(fucking|stupid|dumb|crazy|insane|wankers?|bitches|whores|nasty|ugly|fat)\s+feminists?\b",
        r"\bfeminists?\s+(are|r)\s+(fucking\s+)?(stupid|dumb|crazy|insane|annoying|wankers?|bitches|whores|cancer|trash|garbage)\b",
        r"\bsorry\s+(ladies|girls|women)\b",
        r"\bno\s+offense\s+(ladies|girls|women)\b"
    ]
    if any(re.search(p, t) for p in pats):
        return 1
    return -1

def lf_new_nonsexist_reasoned_no_gender(text):
    import re
    t = text.lower()
    gender_re = r"\b(women|woman|womens|men|man|mens|girl|girls|female|females|male|males|ladies|lady|guy|guys|feminists?|feminism|sexist|sexism|misogyn\w*|she|he|her|his|hers|him|wife|husband|mother|father|mom|dad|sister|brother|daughter|son|girlfriend|boyfriend)\b"
    if re.search(gender_re, t):
        return -1
    if re.search(r"\b(fuck\w*|shit|bitch\w*|whore\w*|slut\w*|cunt|asshole|dick|piss\w*|stupid|idiot|dumb|hate|kill|rape)\b", t):
        return -1
    markers = re.findall(r"\b(i think|i don'?t think|i don'?t know|i don'?t doubt|i believe|realistically|actually|evidence|lifetime|lifetimes|reason|because|however|although|process|unfair|report|article|study|news|watching|stomach|life|people)\b", t)
    if len(markers) >= 2 and len(t) >= 20:
        return 0
    return -1

def lf_new_sexist_women_unfunny_neg(text):
    import re
    t = text.lower()
    pats = [
        r"\b(don'?t|do not|doesn'?t|didn'?t|never)\s+(find|think|believe)\s+(women|woman|girls|girl|females|female)\s+(funny|attractive|interesting|smart|capable|good|fun|worth|likable|likeable|logical|reasonable)\b",
        r"\b(women|woman|girls|girl|females|female)\s+(aren'?t|are not|can'?t be|cannot be|are never|are just not)\s+(funny|attractive|interesting|smart|capable|good|strong|worth|likable|likeable|logical|reasonable|leaders?)\b",
        r"\b(women|woman|girls|girl|females|female)\s+(can'?t|cannot|don'?t|do not|never)\s+(drive|cook|lead|think|understand|handle|do math|be funny|be good)\b"
    ]
    if any(re.search(p, t) for p in pats):
        return 1
    return -1

def lf_new_nonsexist_respect_anti_mistreat(text):
    import re
    t = text.lower()
    if re.search(r"\b(don'?t|doesn'?t|do not|does not|no|never|not|can'?t|cannot)\s+(respect|support|empower)\b", t):
        return -1
    pats = [
        r"\b(mistreat|abuse|disrespect|harass|assault|violence against|dehumanize)\s+(a\s+|any\s+)?(woman|women|girl|girls|female|females)\b",
        r"\b(women|girls|females)\s+deserve\s+(respect|rights|equality|equal|better|dignity|safety)\b",
        r"\btreat\s+(a\s+)?(woman|women|girl|girls)\s+(with\s+respect|as\s+(an?\s+)?equal|like\s+(a\s+)?human|better)\b",
        r"\b(right to be treated|deserve to be treated)\s+(like|as)\s+(a\s+)?(man|woman|human|equal)\b",
        r"\b(respect|support|empower)\s+(women|girls|females)\b",
        r"\b(equal pay|women'?s rights|gender equality|reproductive rights)\b"
    ]
    if any(re.search(p, t) for p in pats):
        return 0
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_nonsexist_hashtag_banter, lf_sexist_ability_dismissal, lf_sexist_negative_stereotype_lex, lf_sexist_prescriptive_role, lf_sexist_not_attracted_female, lf_nonsexist_height_girl_question, lf_nonsexist_callout_sexism, lf_sexist_group_inferiority_explicit, lf_new_sexist_notsexist_feminist_hostility, lf_new_nonsexist_reasoned_no_gender, lf_new_sexist_women_unfunny_neg, lf_new_nonsexist_respect_anti_mistreat]
