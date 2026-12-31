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




def lf_nonsexist_link_gender_topic(text):
    import re
    t = text.lower()
    if not re.search(r"https?://|www\.|t\.co/", t):
        return -1
    if not re.search(r"\b(women|woman|girls|female|gender|mothers?|daughters?|sisters?|wives|wife)\b", t):
        return -1
    neg = r"\b(stupid|dumb|inferior|useless|incompetent|annoying|bitches|sluts|whores|suck|bugs?\s+me|embar+ass\w*|don'?t\s+like|hate|shouldn'?t|belong\s+in\s+the\s+kitchen)\b"
    if re.search(neg, t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(are|r)\s+(so\s+)?(stupid|dumb|bad|terrible|awful|weak|emotional|irrational|inferior|worse|useless|annoying|not\s+good)\b", t):
        return -1
    return 0

def lf_sexist_group_negative(text):
    import re
    t = text.lower()
    grp = r"\b(women|girls|females|ladies|feminists)\b"
    neg = r"\b(stupid|dumb|inferior|useless|incompetent|annoying|irrational|hysterical|bossy|nagging|worthless|pathetic|objects|property|bitches|sluts|whores|sucks?|bugs?\s+me|irritating|embar+ass\w*|shouldn'?t|should\s+not|belong\s+in\s+the\s+kitchen|worse\s+than\s+men|not\s+good\s+enough|can'?t\s+(drive|cook|lead|think|handle|do\s+anything))\b"
    if not re.search(grp, t):
        return -1
    if not re.search(neg, t):
        return -1
    for m in re.finditer(grp, t):
        s = max(0, m.start() - 30)
        e = min(len(t), m.end() + 50)
        if re.search(neg, t[s:e]):
            return 1
    return -1

def lf_nonsexist_women_appreciation(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls|girl|mothers?|daughters?|sisters?|females?|wives|wife)\b", t):
        return -1
    neg = r"\b(stupid|dumb|inferior|useless|incompetent|bossy|nagging|worthless|pathetic|bitches|sluts|whores|objects|property|belong\s+in\s+the\s+kitchen|barefoot|can'?t\s+drive|too\s+emotional|irrational|less\s+than|worse\s+than\s+men|shouldn'?t|should\s+not|unattractive|trashy|cheap|insecure|endanger\w*|lame\w*|annoy\w*|banging\s+on|not\s+(?:strong|capable|smart|good|able|fit|competent|enough))\b"
    if re.search(neg, t):
        return -1
    if re.search(r"\b(no|not|never|don'?t|dont|doesn'?t|dis)\s*respect", t):
        return -1
    if re.search(r"\b(don'?t|do\s+not|doesn'?t|never)\s+deserve\b", t):
        return -1
    pos = [r"beautiful", r"powerful", r"strong", r"amazing", r"incredible", r"inspiring", r"empower\w*", r"respect", r"celebrat\w*", r"proud", r"wonderful", r"brave", r"talented", r"brilliant", r"leaders?", r"achiev\w*", r"contribution\w*", r"love\s+of\s+(a\s+)?wom[ae]n", r"love\s+wom[ae]n", r"happy\s+(international\s+)?women'?s?\s*day", r"women\s+deserve", r"girl\s*power", r"great\s+women", r"women\s+in\s+(science|tech|business|leadership)"]
    if re.search(r"\b(women|girls|females)\s+(are|r)\s+(beautiful|powerful|strong|amazing|incredible|wonderful|brave|everything|leaders|queens)\b", t):
        return 0
    for p in pos:
        if re.search(p, t):
            return 0
    return -1

def lf_sexist_disdain_pattern(text):
    import re
    t = text.lower()
    pats = [r"\bi\s+(just\s+)?(don'?t|do\s+not|dont|never)\s+(like|want)\s+(women|girls|females|female)\b", r"\bi\s+(can'?t|cannot|can\s+not|don'?t)\s+stand\s+(women|girls|females|female)\b", r"\b(women|girls|females|female)\b\s+\w{0,15}\s*(bug|bugs|annoy|annoys|bother|bothers|suck|sucks|irritate|irritates)\s+me\b", r"\bi\s+(hate|dislike)\s+(when\s+)?(women|girls|females)\b", r"\bi\s+(just\s+)?(wouldn'?t|would\s+not|won'?t|will\s+not)\s+(vote|support)\s+(for\s+)?(a\s+)?(woman|female)\b", r"\b(a\s+)?real\s+man\s+(never|should|must|doesn'?t|would\s+never)\b", r"\bwomen\s+(should|must)\s+(stay|serve|obey|submit|know\s+their\s+place)\b", r"\bknow\s+their\s+place\b", r"\b(a\s+)?woman'?s\s+place\s+is\b"]
    for p in pats:
        if re.search(p, t):
            return 1
    if re.search(r"\b(woman|female)\s+(president|prime\s+minister|leader)\b", t) and re.search(r"\b(wouldn'?t|won'?t|can'?t|never|not\s+ready)\b", t) and not re.search(r"can'?t\s+wait", t):
        return 1
    return -1

def lf_nonsexist_individual_insult(text):
    import re
    t = text.lower()
    if not re.search(r"\b(bitch|bitches|tart|tarts|skank|slut|whore|hag|twat|cow|idiot|moron|stupid|ugly)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls|girl|females|ladies|feminists)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls|girl)\s+(are|r|should|can'?t|always|never)\b", t):
        return -1
    if re.search(r"\b(kitchen|makeup|make-up|dishes|laundry|housework|housewife|apron|vacuum|cook|cooking)\b", t):
        return -1
    return 0



def lf_sexist_generalizing_claim(text):
    import re
    t = text.lower()
    g = r'(?:women|woman|girls|girl|females|female|ladies|chicks)'
    if not re.search(r'\b' + g + r'\b', t):
        return -1
    if re.search(r'\b(?:equal|equality|rights|freedom|empower\w*|appreciate|celebrate|inspir\w*|amazing|strong|against sexism|end sexism|sexism is|misogyny is)\b', t):
        return -1
    neg = r'(?:bitches|bitch|whores|whore|sluts|slut|inferior|dumb|stupid|idiots?|weak|emotional|hysterical|irrational|incompetent|worthless|lazy|nags?|nagging|overreact\w*|drama\w*|sensitive|ruin\w*|shut up|belong\w*|less than|property|objects?|can.?t drive|can.?t think|can.?t cook)'
    if re.search(r'\b' + g + r'\b\s+(?:\w+\s+){0,3}?(?:are|is|always|never|all|too|so|just|like|only)\s+(?:\w+\s+){0,4}?' + neg, t):
        return 1
    if re.search(r'\b(?:don.?t|do not|doesn.?t|does not)\s+(?:expect|find it right|find it ok|find it okay|think it.?s|understand|like|see why|get why|get it)\b.{0,60}\b' + g + r'\b', t):
        return 1
    if re.search(r'\b' + g + r'\b\s+(?:nowadays|these days|always|never|usually|typically|in general)\b', t) and re.search(r'\b(?:don.?t|can.?t|shouldn.?t|should not|need|needs|must|are|won.?t)\b', t):
        return 1
    if re.search(r'\b' + g + r'\b\s+(?:\w+\s+){0,2}?(?:should|must|need to|needs to|supposed to|expected to)\b', t):
        return 1
    return -1

def lf_nonsexist_simile_banter(text):
    import re
    t = text.lower()
    if not re.search(r'\blike\s+a\s+(?:man|girl|woman|boss|lady|champ|pro|human)\b', t):
        return -1
    if re.search(r'\b(?:act|acts|acting|be)\s+like\s+a\s+(?:man|woman|lady|girl)\b', t):
        return -1
    if re.search(r'\b(?:bitch|whore|slut|inferior|dumb|stupid|weak|cook|clean|kitchen|sandwich|belong|shouldn.?t|should not|need to|must|dna)\b', t):
        return -1
    if re.search(r'\b(?:women|girls|females)\s+(?:are|should|can.?t|always|never)\b', t):
        return -1
    return 0

def lf_sexist_girl_policing(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:too|way too)\s+(?:muscular|strong|tough|smart|funny|big|fat|thin|loud|opinionated|independent|ambitious|assertive|confident|aggressive)\s+(?:for|to be)\s+a\s+(?:girl|woman|female|lady|chick)\b', t):
        return 1
    if re.search(r'\b(?:weird|strange|odd|unusual|surprising|wrong|not right|inappropriate)\s+(?:for|if)\s+a\s+(?:girl|woman|female|lady|chick)\s+to\b', t):
        return 1
    if re.search(r'\b(?:a\s+)?(?:girl|woman|female|lady|chick|she)\s+(?:shouldn.?t|should not|doesn.?t|don.?t|can.?t|isn.?t supposed to|is not supposed to|couldn.?t)\s+(?:pay|drive|lead|hunt|fix|work|play|be in charge|be the boss|make the first move|ask (?:him|a guy|a man) out|propose)\b', t):
        return 1
    if re.search(r'\b(?:girls?|women|females|chicks)\s+(?:who|that)\s+(?:wear|go out|date|play|drink|work|earn|lift|swear)\b.{0,50}\b(?:asking|bad|wrong|shame\w*|weird|not right|unacceptable)\b', t):
        return 1
    return -1

def lf_sexist_gender_prescription(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:women|woman|girls|girl|females|female|ladies|lady|wife|girlfriend|she|her)\b', t):
        return -1
    if not re.search(r'\b(?:cook|cooking|clean|cleaning|kitchen|sandwich|laundry|dishes|sink|housewife|stay at home|stay home|servant|serve|obey|submissive|quiet|pretty|dress|makeup|heels|know (?:their|your) place|shut up|obedient)\b', t):
        return -1
    if not re.search(r'\b(?:should|must|need to|needs to|got to|gotta|supposed to|belong|belongs|expected to|cannot|shouldn.?t)\b|\bin (?:your|their) dna\b|\bbiologically\b|\bby nature\b|\bcan.?t\b', t):
        return -1
    if re.search(r'\b(?:equal|equality|rights|freedom|choice|empower\w*|respect\w*|allowed|should be able to|don.?t have to|doesn.?t have to|no need to|nobody|no one|not all|stereotype\w*|stop telling|stop saying)\b', t):
        return -1
    return 1



def lf_sexist_preference_aversion(text):
    import re
    t = text.lower()
    if re.search(r"\bnot\s+(?:a\s+)?sexist\b", t):
        return -1
    patterns = [
        r"\b(?:i'?m|i am)\s+not\s+(?:attracted|into|interested)\s+(?:to|in)?\s*(?:women|females|girls)\b",
        r"\b(?:women|females|girls)\b.{0,60}\b(?:turns?\s+me\s+off|turn\s+me\s+off|a\s+turn\s+off)\b",
        r"\b(?:i\s+)?don'?t\s+(?:find|think)\s+(?:women|females|girls)\s+.{0,30}\b(?:attractive|funny|sexy|interesting|smart|cute)\b",
        r"\b(?:i\s+)?don'?t\s+find\s+.{0,40}\bfunny\b.{0,30}\b(?:women|females|girls)\b",
        r"\b(?:women|females|girls)\s+(?:who|that)\s+.{0,60}\b(?:turns?\s+me\s+off|annoy(?:s|ing)?|unattractive|boring)\b",
        r"\b(?:i\s+)?don'?t\s+like\s+(?:women|females|girls)\s+(?:who|that)\b.{0,60}\b(?:sports|funny|smart|talk|outspoken|strong)\b"
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_gender_trait_claim(text):
    import re
    t = text.lower()
    neg_traits = r'\b(?:fickle|shallow|complicated|emotional|irrational|crazy|insecure|weak|inferior|jealous|dramatic|hormonal|annoying|stupid|dumb|incompetent|incapable|useless|trash|pigs|too\s+much|all\s+the\s+same|not\s+strong\s+enough|lack\s+(?:self[- ]awareness|logic|common\s+sense|strength|ability))\b'
    if re.search(r'\b(?:women|woman|females|girls)\s+(?:are|r)\s+(?:a\s+)?(?:very\s+|so\s+|too\s+)?' + neg_traits, t):
        return 1
    if re.search(r'\b(?:women|woman|females|girls)\s+(?:lack|don\'?t\s+have|do\s+not\s+have)\s+(?:self[- ]awareness|logic|common\s+sense|strength|ability|skills|intelligence)\b', t):
        return 1
    if re.search(r'\b(?:most|all|many)\s+(?:women|woman|females|girls)\b.{0,40}\b(?:are|prove|act|behave|lack)\b', t):
        return 1
    if re.search(r'\b(?:female|women|woman)\s+(?:are\s+)?not\s+(?:strong|smart|capable|good|intelligent)\s+enough\b', t):
        return 1
    if re.search(r'\b(?:men|guys)\s+(?:lack|are)\s+(?:self[- ]awareness|too\s+emotional|incompetent|useless|trash|pigs)\b', t):
        return 1
    if re.search(r'#notsexist\b', t) and re.search(r'\b(?:women|females|girls|men)\b', t) and re.search(neg_traits, t):
        return 1
    return -1

def lf_nonsexist_height_gender_selfdesc(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:tall|short|height|petite|small|cm|ft|inches?|feet)\b', t):
        return -1
    if not re.search(r'\b(?:girl|woman|female|lady)\b', t):
        return -1
    if re.search(r'\b(?:sexist|sexism|inferior|weak|stupid|dumb|belong|should\s+not|can\s+not|turns?\s+me\s+off|not\s+attracted|too\s+tall|too\s+short|unattractive)\b', t):
        return -1
    if re.search(r'\b(?:tall|short|petite|small|height)\b.{0,25}\b(?:for\s+a|as\s+a|being\s+a|considered)\b.{0,15}\b(?:girl|woman|female|lady)\b', t):
        return 0
    if re.search(r'\b(?:tall|short|petite|small|height)\b.{0,25}\b(?:girl|woman|female|lady)\b', t):
        return 0
    if re.search(r'\b(?:girl|woman|female|lady)\b.{0,25}\b(?:tall|short|petite|small|height)\b', t):
        return 0
    return -1

def lf_nonsexist_sexism_critique(text):
    import re
    t = text.lower()
    if re.search(r'\bnot\s+sexist\b', t):
        return -1
    if re.search(r'\b(?:this|that|it|tweet|comment|post|remark|joke)\b.{0,25}\b(?:is|was|seems|sounds)\s+(?:really\s+|so\s+|very\s+)?sexist\b', t):
        return 0
    if re.search(r'\b(?:report(?:ing)?|call(?:ing)?\s+out|stop|against|end)\b.{0,30}\b(?:sexism|sexist)\b', t):
        return 0
    if re.search(r'\bsexist\b.{0,25}\b(?:report|spam|disgusting|wrong|not\s+ok|not\s+okay)\b', t):
        return 0
    return -1



def lf_nonsexist_mkr_girls_banter(text):
    import re
    t = text.lower()
    if not re.search(r"#?mkr\b", t):
        return -1
    if not re.search(r"\b(girls?|women|woman|ladies|she|her)\b", t):
        return -1
    if re.search(r"(not\s+sexist|notsexist|kys|bitch|whore|slut|cunt|inferior|women\s+can'?t|women\s+belong|back\s+to\s+the\s+kitchen|make\s+me\s+a\s+sandwich|shouldn'?t\s+be\s+allowed)", t):
        return -1
    if re.search(r"\b(women|woman|girls?)\s+(should|must|can'?t|cannot|don'?t|are\s+not|aren'?t|belong)", t):
        return -1
    return 0

def lf_nonsexist_womensday_context(text):
    import re
    t = text.lower()
    h = t.replace(" ", "")
    if not re.search(r"#(international)?womens?day|#adaywithoutwomen|#iwd", h):
        return -1
    if re.search(r"\b(kys|bitch|whore|slut|cunt|kitchen|barefoot|sandwich|inferior|stupid|dumb|ugly|fat|shut\s+up|joke|notsexist|no\s+place|belong\s+in)\b", t):
        return -1
    return 0

def lf_sexist_female_appearance_judgement(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|ladies|females?)\b", t):
        return -1
    if re.search(r"(don'?t|doesn'?t|didn'?t|do not|does not)\s+(really\s+)?look\s+(right|correct|natural|normal|appropriate|feminine|like a woman|like women)", t):
        return 1
    if re.search(r"\b(women|woman|girls?|females?)\b[^.!?]{0,25}\b(look|looks|looking)\s+(wrong|too butch|like a man|like men|masculine)", t):
        return 1
    if re.search(r"(women|woman|girls?|females?)\s+(are|is|look|seem)?\s*not\s+(attractive|feminine|womanly|ladylike|pretty|hot)\s+enough", t):
        return 1
    if re.search(r"(women|woman|girls?|ladies)\s+(should|must|need to|are supposed to|have to)\s+(look\s+(good|pretty|sexy|hot|feminine|attractive|presentable|younger|thinner|slimmer|better)|dress\s+(more\s+)?(feminine|like a woman|modestly|sexy))", t):
        return 1
    if re.search(r"(guys|men)\s+(will|would|do|just)\s+(appreciate|prefer|like|want|love)\s+a\s+(woman|girl|female)\s+(who|that)\s+(looks|is)\b", t):
        return 1
    return -1

def lf_sexist_disclaimer_negative(text):
    import re
    t = text.lower()
    if not re.search(r"(not\s+sexist|notsexist|not\s+being\s+sexist|i'?m\s+sorry\s+but|sorry\s+but|no\s+offense)", t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|females|feminists?|ladies|ufc)\b", t):
        return -1
    if re.search(r"(kys|kill\s+your\s?self|wanker|stupid|dumb|weird|joke|crap|shit|hate|can'?t\s+stand|cannot\s+stand|don'?t\s+take|don'?t\s+like|never\s+watch|too\s+emotional|inferior|not\s+real|laugh\s+at|eyesore|wouldn'?t\s+date)", t):
        return 1
    return -1

def lf_sexist_dislikes_female_role(text):
    import re
    t = text.lower()
    neg = r"(don'?t|do not|can'?t|cannot|couldn'?t|never|won'?t|will not)"
    verb = r"(take|stand|watch|find|enjoy|respect|support|listen to|trust|stomach)"
    role = r"(rappers?|singers?|musicians?|drummers?|comedians?|drivers?|scientists?|engineers?|doctors?|chefs?|referees?|commentators?|hosts?|bosses?|leaders?|presidents?|soldiers?|athletes?|boxers?|golfers?|gamers?|presenters?|anchors?|pilots?|writers?|authors?|artists?)"
    if re.search(neg + r"[^.!?]{0,40}\b" + verb + r"\b[^.!?]{0,70}\b(female|women|woman|girls?|ladies)\s+(?:\w+\s+){0,2}" + role, t):
        return 1
    if re.search(r"\b(female|women|woman|girl)\s+" + role + r"[^.!?]{0,40}\b(not\s+seriously|is\s+a\s+joke|are\s+a\s+joke|inferior|weird|just\s+no|no\s+thanks?)", t):
        return 1
    if re.search(r"(not\s+if\s+you'?re\s+a\s+(woman|girl|female)|if\s+you'?re\s+a\s+woman[^.!?]{0,20}\b(no|can'?t|don'?t|won'?t|never))", t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_nonsexist_link_gender_topic, lf_sexist_group_negative, lf_nonsexist_women_appreciation, lf_sexist_disdain_pattern, lf_nonsexist_individual_insult, lf_sexist_generalizing_claim, lf_nonsexist_simile_banter, lf_sexist_girl_policing, lf_sexist_gender_prescription, lf_sexist_preference_aversion, lf_sexist_gender_trait_claim, lf_nonsexist_height_gender_selfdesc, lf_nonsexist_sexism_critique, lf_nonsexist_mkr_girls_banter, lf_nonsexist_womensday_context, lf_sexist_female_appearance_judgement, lf_sexist_disclaimer_negative, lf_sexist_dislikes_female_role]
