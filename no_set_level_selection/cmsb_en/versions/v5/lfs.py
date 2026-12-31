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
    m = re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b(?P<tail>[^.!?\n]{0,65})", t)
    if not m:
        return ABSTAIN
    tail = m.group("tail")
    for f in re.finditer(r"\b(?:women|woman|girls?|females?)\b", tail):
        w = f.group(0)
        if w in ("women", "girls", "females"):
            return 1
        pre = tail[max(0, f.start() - 25):f.start()]
        if re.search(r"\b(?:he|she)(?:'s|s| is| was| became| becomes)\s+(?:a\s+|an\s+)?$", pre):
            continue
        if re.search(r"\b(?:that|this|the)\s+$", pre):
            continue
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




def lf_nonsexist_url_report(text):
    import re
    t = text.lower()
    if 'http' not in t:
        return -1
    if not re.search(r'\b(women|woman|girls|girl|female|feminist|womensday|adaywithoutwomen)\b', t):
        return -1
    if re.search(r'\b(bitch|slut|whore|stupid|idiot|shut up|hate|kill|rape|disgusting|vile|pathetic)\b', t):
        return -1
    if re.search(r"\b(?:shouldn(?:'|’)t|should not|don(?:'|’)t belong|doesn(?:'|’)t belong|not supposed to|wrong for|not sexist but|real man|good wife|wives and mothers|kitchen|sandwich|men can|woman(?:'|’)s?\s+mindset|women do .{0,20}cook|women do .{0,20}clean)\b", t):
        return -1
    return 0

def lf_sexist_dislike_female_role(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|female|females|girls|girl|lady|ladies)\b', t):
        return -1
    role = r'\b(commentators?|sportscasters?|anchors?|referees?|umpires?|drivers?|footballers?|players?|bosses?|managers?|leaders?|politicians?|president|scientists?|engineers?|doctors?|coverage|sports?|playing)\b'
    dislike = r'\b(don\'t|dont|do not|cannot|can\'t|can\'t stand|dislike|hate|sick of|tired of|bug me|bugs me|annoy(s|ing)? me)\b'
    if re.search(r'\b(i|i\'m|im|we)\b[^.!?]{0,45}' + dislike, t) and re.search(role, t):
        return 1
    if re.search(dislike + r'[^.!?]{0,20}\b(women|woman|female|females|girls)\b', t):
        return 1
    return -1

def lf_nonsexist_womensday_tag(text):
    import re
    t = text.lower()
    if not re.search(r'#\s?(womensday|internationalwomensday|adaywithoutwomen|womensrights|girlpower|iwd|dayofthegirl|womenofimpact)', t):
        return -1
    if re.search(r'\b(bitch|slut|whore|stupid|idiot|hate|kill|rape|disgusting|vile|kitchen|sandwich|shut up)\b', t):
        return -1
    if re.search(r"\b(real man|good wife|wives and mothers|best man for the job|men can|woman(?:'|’)s?\s+place|not supposed to)\b", t):
        return -1
    if re.search(r"(?:don(?:'|’)t|doesn(?:'|’)t|shouldn(?:'|’)t|should not)\s+(?:belong|do|fit|be|wrestle)", t):
        return -1
    if re.search(r'\b(?:insecure|stupid|dumb|ugly|hateful|radical|toxic|fake)\s+feminist\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)[^.!?\n]{0,60}\b(?:created|meant|supposed|designed|born)\b', t):
        return -1
    return 0

def lf_nonsexist_woman_appreciation(text):
    import re
    t = text.lower()
    pat = r'(love of a woman|love of women|love women|women are (beautiful|powerful|strong|amazing|inspiring|wonderful|brave)|women are (beautiful|powerful)[^.]{0,30}women are (beautiful|powerful)|(beautiful|powerful|strong|amazing) (women|woman|girls)|respect women|celebrat\w* (women|woman|girls)|women (can|do) (achieve|lead|anything))'
    if re.search(pat, t):
        if re.search(r'\b(bitch|slut|whore|stupid|hate)\b', t):
            return -1
        return 0
    return -1

def lf_sexist_generalized_inability(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|females|female)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls|females|female)\b\s+(are|is|r)\s+(so\s+)?(too\s+)?(emotional|weak|stupid|dumb|inferior|incompetent|irrational|terrible|awful|crazy|hysterical|good for nothing)\b', t):
        return 1
    if re.search(r'\b(women|woman|girls|females)\b.{0,25}\b(can\'t|cant|cannot|shouldn\'t|should not|aren\'t|are not|don\'t|do not|never)\b.{0,25}\b(drive|think|lead|rule|vote|work|play|understand|compete|decide|handle|coach|referee|be (a )?(leader|president|boss|soldier|engineer))\b', t):
        return 1
    if re.search(r'\b(can\'t|cannot|couldn\'t|wouldn\'t|won\'t|never|not)\b.{0,45}\b(woman|women|female)\b.{0,25}\b(president|leader|boss|ceo|prime minister)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+\w+\s+(just\s+)?(embarrass|embarass|disgrace|shame|ruin)\w*', t):
        return 1
    if re.search(r'\b(belong|belongs)\b.{0,15}\b(kitchen|home)\b', t):
        return 1
    return -1



def lf_nonsexist_mkr_topic(text):
    import re
    t = text.lower()
    if not re.search(r"#mkr\b|\bmy kitchen rules\b", t):
        return -1
    if re.search(r"\b(sexist|sexism|misogyn\w*|feminist\w*)\b", t):
        return -1
    if re.search(r"\b(bitch\w*|sluts?|whores?|skanks?|cunts?|dumb|stupid|idiots?|morons?)\b", t):
        return -1
    if re.search(r"\b(bikinis?|sell some shots?)\b", t):
        return -1
    if re.search(r"\b(women|woman|female|girls?)\b[^.!?\n]{0,40}\b(unattractive|trashy|cheap|ugly|fat|hot|sexy|worthless|useless|inferior|too emotional|lousy|bad at|can'?t|cannot|shouldn'?t|belong|obey|kitchen)\b", t):
        return -1
    if re.search(r"\b(back|get|go)\b[^.!?\n]{0,15}\b(kitchen|runway|bed)\b", t):
        return -1
    return 0

def lf_sexist_female_condition(text):
    import re
    t = text.lower()
    guard = re.search(r"\b(equal|equality|rights|respect|paid|discriminat|empower|support|choose|strong|independent|powerful|smart|capable)\b", t)
    if guard:
        return -1
    if re.search(r"\bif\s+(you('?re| are)|u r|ur)\s+(a\s+)?(female|woman|girl|lady|chick)\b", t) and re.search(r"\b(need to|should|must|gotta|have to|can't|cannot|don't|know your|belong|never|only)\b", t):
        return 1
    if re.search(r"\b(women|woman|females|girls?)\b[^.!?\n]{0,25}\b(can't|cannot|shouldn't|don't|do not|doesn't|must not|never)\b", t):
        return 1
    if re.search(r"\b(women|woman|females|girls?)\s+(should|must|need to|gotta|have to)\b[^.!?\n]{0,40}\b(kitchen|home|cook|clean|obey|serve|submit|quiet|pretty|belong|place|seen and not heard|not (work|lead|drive|referee|coach|fight|speak))\b", t):
        return 1
    if re.search(r"\b(women|woman|females|girls?)\b[^.!?\n]{0,30}\b(don't|do not|doesn't|shouldn't|not)\b[^.!?\n]{0,20}\b(belong|place|allowed|qualified)\b", t):
        return 1
    return -1

def lf_sexist_gender_inferiority(text):
    import re
    t = text.lower()
    if re.search(r"\b(people|someone|some|they)\s+(say|claim|think|assume)\b|\b(sexist|sexism|stereotype|myth)\b", t):
        return -1
    if re.search(r"\b(women|woman|females|girls)\b[^.!?\n]{0,30}\b(are|is|r)\b[^.!?\n]{0,25}\b(too|so|such|by far|most|the most)?\s*(emotional|irrational|crazy|weak|stupid|dumb|lousy|inferior|shallow|fickle|incompetent|useless|bad|worse|less (smart|capable|intelligent|strong)|not as (smart|capable|intelligent|strong)|objects|property|baby|machines?)\b", t):
        return 1
    if re.search(r"\b(women|females|girls)\b[^.!?\n]{0,20}\b(can't|cannot|couldn't|shouldn't|don't|do not|are not|aren't|never)\b[^.!?\n]{0,25}\b(drive|driving|coach|referee|lead|think|logic|math|science|sport|compete|play|fight|fix|work)\b", t):
        return 1
    return -1



def lf_sexist_male_prescription(text):
    import re
    t = text.lower()
    if re.search(r"\bmen\b.{0,40}\b(should not|shouldn't|must not|mustn't|are not allowed|aren't allowed|shouldn't be allowed|should not be allowed|cannot|can't)\b", t):
        return 1
    if re.search(r"\b(men only|only men|open to men only)\b", t):
        return 1
    if re.search(r"\breal man\b.{0,40}\b(never|doesn't|does not|wouldn't|shouldn't|must not)\b", t) and re.search(r"\b(woman|women|girl|girls|lady|ladies)\b", t):
        return 1
    if re.search(r"\bmen\b.{0,40}\b(unless|except if|except when)\b.{0,50}\b(should not|shouldn't|must not|aren't allowed|are not allowed)\b", t):
        return 1
    return -1

def lf_sexist_domestic_role(text):
    import re
    t = text.lower()
    if re.search(r"\b(wife|wives|woman|women|she|her)\b.{0,40}\b(stay|stays|staying|stay home|stay at home|housewife|homemaker)\b", t):
        return 1
    if re.search(r"\b(wife|wives)\b.{0,40}\b(ever|never|not|don't|doesn't|shouldn't|should not)\b.{0,20}\bwork(ing)?\b", t):
        return 1
    if re.search(r"\b(raise|raising|raise our|raise my|raise the)\b.{0,20}\b(kids|family)\b", t) and re.search(r"\b(wife|women|woman|she|her)\b", t):
        return 1
    if re.search(r"\bstay home\b.{0,30}\b(clean|cleaning|cook|cooking|raise|raising|kids|family)\b", t):
        return 1
    return -1

def lf_nonsexist_gender_comparison(text):
    import re
    t = text.lower()
    if re.search(r"\b(woman|women|girl|girls|she|her)\b.{0,60}\b(like a man|as much as a man|as good as a man|as strong as a man|as capable as a man|equal to a man|same as a man)\b", t):
        return 0
    if re.search(r"\b(treat|treated|treating)\b.{0,30}\b(like a man)\b", t):
        return 0
    if re.search(r"\b(no good reason|no reason|nothing wrong)\b.{0,40}\b(woman|women|girl|she)\b.{0,50}\b(cannot|can't|should not|shouldn't)\b.{0,30}\b(achieve|do|be|lead|work)\b", t):
        return 0
    return -1



def lf_sexist_analogy_role(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?|guys|men|boys?|males?)\b", t):
        return -1
    pats = [
        r"\b(?:tests?|things?|problems?|life|cars?|trouble|work|math|games?)\s+(?:are|is|be)\s+like\s+(?:women|girls|females?)\b",
        r"\b(?:women|girls|females?)\s+be\s+like\b[^.!?]{0,30}\b(?:stupid|dumb|shit|always|never|cry|crying|drama|emotional|nagging|shopping|makeup)\b",
        r"\b(?:girls|women|females?)\b[^.!?]{0,40}\b(?:stupid|dumb|shit|nonsense|worse)\b[^.!?]{0,25}\b(?:than|compared to)\b\s*(?:guys|men|boys|males)\b",
        r"\ba boy can do everything for a girl\b",
        r"\bgirl forget everything done\b",
        r"\b(?:women|girls)\b[^.!?]{0,20}\b(?:hard to understand|easy to get over|nonrefundable)\b",
        r"\bchores\s+(?:are|r|is)\s+(?:for|4)\s+(?:men|women)\b",
        r"\bfor a (?:girl|woman)\s+to\s+pay\b",
        r"\btoo\s+(?:muscular|strong|tall|curvy)\s+for a (?:girl|woman)\b",
        r"\b(?:women|girls)\s+(?:should|must|are supposed to|belong)\s+(?:cook|clean|stay home|do the dishes|take care of)\b",
        r"\b(?:men|guys)\s+(?:should|must|are supposed to|belong)\s+(?:pay|take out the trash|do the heavy lifting)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_hashtag_disclaimer(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?|guys|men)\b", t):
        return -1
    if re.search(r"#(?:notsexist|justsaying|truestory|onlyallwomen|notallmen|feminazi)\b", t):
        return 1
    if re.search(r"\b(?:not\s+sexist|not\s+to\s+be\s+sexist|i'?m\s+not\s+sexist|no\s+offense)\b", t):
        if re.search(r"\b(?:stupid|dumb|shit|can'?t|kitchen|sandwich|drive|bug|annoy|inferior|worse|less|emotional|drama|nag|crazy|bitch)\b", t):
            return 1
    return -1

def lf_sexist_preference_rejection(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?)\b", t):
        return -1
    pats = [
        r"\b(women|woman|girls?|females?)\b[^.!?]{0,30}\b(bug|bugs|annoy|annoys|irritate|irritates|bother|bothers|piss(?:es)? me off|get on my nerves|drive me (?:crazy|nuts))\b",
        r"\b(?:not|never|ain'?t|am not|i'?m not|im not)\s+(?:attracted|into|interested)\s+(?:to|in)?\s*(?:women|girls?|females?)\b",
        r"\b(?:don'?t|do not|can'?t|cannot|hate|dislike)\s+(?:like|stand|date|deal with|want)\s+(?:women|girls?|females?)\b",
        r"\b(?:women|woman|girls?|females?)\b[^.!?]{0,25}\bknows?\s+(?:how to\s+)?(?:drive|cook|clean)\b",
        r"\byet to (?:meet|see|know)[^.!?]{0,20}\b(?:woman|women)\b[^.!?]{0,25}\b(?:drive|road|knows? how)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_nonsexist_quote_aphorism(text):
    import re
    t = text.lower()
    if not re.search(r"\b(man|men|woman|women|girls?|guys)\b", t):
        return -1
    if re.search(r"\b(bitches?|sluts?|whores?|stupid|dumb|idiots?|shit|inferior|kitchen|sandwich|can'?t\s+drive|shouldn'?t\s+drive|worse\s+than|less\s+than)\b", t):
        return -1
    if re.search(r'["\u201c\u201d]|\u2015|--|\bsaid\b|\bquote\b|\bwrote\b|\baccording to\b', t):
        if re.search(r"\b(good|strong|right|needs?|respect|mistreat|treated|equal|love|choice|life|honor|courage|wise|kind|gentle|powerful|deserve)\b", t):
            return 0
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_nonsexist_url_report, lf_sexist_dislike_female_role, lf_nonsexist_womensday_tag, lf_nonsexist_woman_appreciation, lf_sexist_generalized_inability, lf_nonsexist_mkr_topic, lf_sexist_female_condition, lf_sexist_gender_inferiority, lf_sexist_male_prescription, lf_sexist_domestic_role, lf_nonsexist_gender_comparison, lf_sexist_analogy_role, lf_sexist_hashtag_disclaimer, lf_sexist_preference_rejection, lf_nonsexist_quote_aphorism]
