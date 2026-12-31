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
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|not capable|weaker sex"
               r"|(?:women|girls?|females?)\s+(?:don'?t|do not|can'?t|cannot|shouldn'?t|should not|aren'?t|are not)"
               r"\s+(?:\w+\s+){0,3}(?:belong|do|play|wrestle|fight|drive|work|lead|vote|serve|compete)"
               r"|(?:don'?t|do not|can'?t|cannot|shouldn'?t|should not|aren'?t|are not)\s+(?:\w+\s+){0,2}"
               r"(?:belong|suitable|appropriate)\b[^.!?\n]{0,30}\b(?:women|girls?|females?)\b"
               r"|wrong for\b[^.!?\n]{0,40}\b(?:girls?|women|females?)\b"
               r"|not (?:appropriate|right|okay|ok|proper) for\b[^.!?\n]{0,40}\b(?:girls?|women|females?)\b"
               r"|(?:girls?|women|females?)\b[^.!?\n]{0,20}\b(?:wrestle|fight|compete)\b[^.!?\n]{0,15}\bboys?\b)")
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



def lf_new_nonsexist_no_gender_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:woman\w*|women\w*|girl\w*|female\w*|male\w*|lad(?:y|ies)|men(?:s)?|man|mans|guys?|boys?|wives?|wife\w*|husbands?|mother\w*|moms?|mums?|father\w*|dads?|daughters?|sons?|sisters?|brothers?|girlfriends?|boyfriends?|gender\w*|sexist|sexism|femin\w*|misogyn\w*|she|her|hers|he|him|his|bitch\w*|slut\w*|whore\w*|thot\w*|hoes?|housewife|gals?|chicks?|dudes?|queen|princess|wifey)\b', t):
        return -1
    if re.search(r'\b(fuck\w*|shit\w*|cunt\w*|asshole\w*|twat\w*|prick\w*|arse\w*|bastard\w*|wank\w*|retard\w*|rape\w*|kill\w*)\b', t):
        return -1
    if len(text.strip()) < 12:
        return -1
    return 0

def lf_new_sexist_prescriptive_role(text):
    import re
    t = text.lower()
    veto = r'\b(equality|equal\w*|respect\w*|rights|empower\w*|discriminat\w*|misogyn\w*|sexist|sexism|femin\w*|consent|mistreat\w*|oppress\w*|protest\w*|vote\w*|choose|choice|free\w*|opportunit\w*|independent\w*|leader\w*|educat\w*|paid|pay gap|harass\w*|assault|violence|support\w*|protect\w*|celebrat\w*|appreciat\w*|admire\w*|inspiring|amazing|strong\s+(women|girls|woman)|love\s+(women|girls)|if (she|they) wants?|stereotyp\w*|never said|didn.?t say|don.?t say|not saying|what (do|did|would|can|should) (you|we|one|i) expect|what to expect)\b'
    if re.search(veto, t):
        return -1
    pats = [
        r'\b(women|woman|girls?|females?|ladies)\s+(should|shouldn.?t|should not|must|mustn.?t|are supposed to|aren.?t supposed to|ought to|need to)\b',
        r'\b(expect|expects|expected|expecting)\b[^.!?]{0,60}\b(from|of|for)\s+(a|an|the|any|all|real)?\s*(woman|women|girls?|female|ladies|wife)\b',
        r'\b(women|woman|girls?|females?|ladies)\s+to\s+be\s+(a bit\s+|bit\s+)?(more\s+|less\s+)?(sensible|modest|quiet|polite|submissive|obedient|ladylike|feminine|domestic|traditional|humble|proper)\b',
        r'\b(don.?t|do not|dont|can.?t|cannot)\s+(find|think|believe|see|understand|get)\s+(it|that|this)\s+(right|ok|okay|appropriate|acceptable|proper|normal)\b[^.!?]{0,60}\b(women|woman|girls?|females?|ladies)\b',
        r'\b(women|woman|girls?|females?|ladies)\s+(belong|belongs)\s+(in|at|on|to)\b',
        r'\ba woman.?s (place|job|duty|role)\b',
        r'\bplace of (a|the) (woman|women)\b',
        r'\b(act|behave|dress)\s+(like\s+)?(a|an)\s+(proper\s+|real\s+)?(lady|woman|good girl)\b',
        r'\b(women|woman|girls?|females?)\s+(are|were|is)\s+(so\s+|too\s+|such\s+)?(emotional|weak|irrational|hysterical|dramatic|overly sensitive|inferior|bitter|bossy|nagging)\b',
        r'\b(women|woman|girls?|females?)\s+(are|is)\s+(not|no)\s+(good|smart|capable|strong|fit|able|competent|logical)\b',
        r'\b(wife|women|woman|girls?|females?|ladies|she)\b[^.!?]{0,40}\bstay\s*(at\s+)?home\b',
        r'\bstay[\s-]at[\s-]home\s+(wife|mom|mother|woman|women)\b',
        r'\b(wife|women|woman|girls?|she)\b[^.!?]{0,25}\b(to|should|must|will|would)\b[^.!?]{0,20}\b(raise|raising)\b[^.!?]{0,20}\b(kids?|baby|babies)\b',
        r'\b(don.?t|doesn.?t|won.?t|never)\b[^.!?]{0,30}\b(wife|woman|women|girls?|she)\b[^.!?]{0,30}\b(work|job|career|go to work)\b',
        r'\b(women|woman|wife|wives|she|housewife)\b[^.!?]{0,40}\b(cook|cooks|cooking|clean|cleans|cleaning|housework|laundry)\b[^.!?]{0,25}\b(job|duty|chore|should|belong\w*|supposed|responsib\w*|expected)\b',
        r'\b(i|we)\s+(want|wants|expect|need|prefer|wouldn.?t mind)\s+(my|a|our|the)\s+(wife|woman|girls?|women)\b[^.!?]{0,50}\b(stay|staying|home|house|raise|clean|cook|kids?)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_competence_dismissal(text):
    import re
    t = text.lower()
    if re.search(r'\b(sexist|sexism|misogyn\w*|equality|equal|respect\w*|empower\w*|discriminat\w*|stereotyp\w*|disrespect\w*|not true|false|wrong|myth)\b', t):
        return -1
    pats = [
        r'\b(women|woman|girls?|females?|ladies)\s+(don.?t|do not|doesn.?t|can.?t|cannot|never|aren.?t good at|suck at|have no)\s+(understand\w*|know\w*|watch\w*|play\w*|talk\w*|drive|driving|do|handle|think|read|count)\b',
        r'\b(girls?|women|females?|woman)\s+(talk\w*|commentat\w*|discuss\w*)\s+(about\s+)?(sports|football|soccer|basketball|espn|gaming|games|politics|science|cars|business)\b',
        r'\b(girls?|women|females?)\s+know(s)?\s+nothing\b',
        r'\b(girls?|women|females?)\s+(are|is)\s+(clueless|useless|hopeless|no good|a joke)\b',
        r'\b(women|girls?)\s+(are|always)\s+(bad|terrible|awful|hopeless)\s+(at|with)\b',
        r'\b(men|guys)\s+(are|will always be|are always)\s+(better|smarter|stronger|superior)\s+(than|to)\s+(women|girls)\b',
        r'\b(women|girls?|females?)\s+(are|is)\s+(worse|less capable|less intelligent|less smart|not as (good|smart|strong|capable))\b',
        r'\b(don.?t|do not|never|won.?t)\s+talk\s+(about\s+)?(sports|football|soccer|basketball)\b[^.!?]{0,60}\b(women|girls?|females?|woman)\b',
        r'\b(women|girls?|females?|woman)\b[^.!?]{0,60}\b(don.?t|do not|can.?t|never)\s+(understand|know about|know anything about)\s+(sports|football|soccer|basketball|espn|gaming|cars)\b',
        r'\b(as soon as|whenever|when)\s+i\s+(hear|see)\s+a\s+(girl|woman)\s+(talk|talking|commentat\w*)\b',
        r'\b(girls?|women|females?)\s+(can.?t|cannot|are not able to|are unable to)\s+(drive|do math|lead|think|handle|understand|fight|play)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_group_devalue_lex(text):
    import re
    t = ' ' + text.lower() + ' '
    if not re.search(r'\b(women|woman|girls|girl|females|female|ladies|lady|bitches|sluts|whores|thots)\b', t):
        return -1
    if re.search(r'\b(mistreat\w*|abuse\w*|respect\w*|equality|equal|rights|empower\w*|sexist|sexism|misogyn\w*|discriminat\w*|stereotyp\w*|love (women|girls)|strong (women|girls|woman)|amazing|inspiring|inspire\w*|admire|honor\w*|celebrat\w*|appreciat\w*|thank\w*|grateful|proud of|support\w*|protect\w*|struggle\w*|suffer\w*|unfair|injustice)\b', t):
        return -1
    if not re.search(r'\b(petty|nasty|vile|pathetic|ridiculous|stupid|dumb|idiots?|moron\w*|inferior|weak|emotional|hysterical|dramatic|irrational|overreact\w*|incompetent|useless|worthless|trash|garbage|scum|disgrace|clueless|awful|terrible|horrible|disgusting|bossy|nagging|shrew\w*|dishonest|untrustworthy|manipulative|hypocrit\w*|lazy|spoiled|entitled|superficial|shallow|vain|joke|good for nothing)\b', t):
        return -1
    if not re.search(r'\b(i|im|my|me|you|your|should|shouldn.?t|don.?t|dont|these|those|all|typical|always|when|why)\b', t):
        return -1
    return 1



def lf_new_nonsexist_idiom_simile(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:throw|throws|throwing|run|runs|running|hit|hits|hitting|fight|fights|fighting|play|plays|playing|kick|kicks|kicking|cry|cries|crying|scream|screams|screaming|drive|drives|driving|shoot|shoots|shooting|punch|punches|punching|swing|swings|swinging|act|acts|acting|cook|cooks|cooking|sit|sits|sitting|talk|talks|talking|walk|walks|walking)\b.{0,15}\blike an? (?:girl|woman|lady|female)\b", t):
        return -1
    if re.search(r"\b(?:should|must|ought to|need to|have to)\b.{0,25}\blike an? (?:man|gentleman)\b", t):
        return -1
    if re.search(r"\blike an? (?:man|gentleman|woman|lady)\b", t) or re.search(r"\bthink like a (?:man|woman)\b", t):
        if re.search(r"\b(?:sexist|misogyn|hate|inferior|kitchen|sandwich|belong|shouldn'?t|cannot|can'?t|stupid|dumb|bitch|slut|whore|trash|weak|emotional)\b", t):
            return -1
        return 0
    return -1

def lf_new_nonsexist_condemn_sexism(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|no|never|isn'?t|wasn'?t|aren'?t|non|anti)[\s\-]*(?:being\s+|a\s+|really\s+|very\s+|so\s+)?sexist\b", t):
        return -1
    if re.search(r"\bnot(?:sexist| sexist)\b", t):
        return -1
    if re.search(r"\b(?:this|that|it|it'?s|that'?s|how|what|so|really|such|very|comments?|tweet|post|ad|joke|statement|logic|attitude|remark|question|thing|people)\b(?:\s+\w+){0,5}\s+(?:is|are|was|were|s)?\s*(?:so|really|very|super|pretty|totally|just|quite|too)?\s*sexist\b", t):
        return 0
    if re.search(r"\bsexist\b.{0,30}\b(?:report|reporting|reported|block|disgusting|appalling|unacceptable|wrong|not ok|not okay)\b", t):
        return 0
    if re.search(r"\b(?:against|stop|end|say no to|fighting|fight)\s+sexism\b|\bsexism is (?:wrong|bad|not ok)\b", t):
        return 0
    return -1

def lf_new_sexist_profession_dismissal(text):
    import re
    t = text.lower()
    prof = r"(?:rappers?|singers?|commentators?|narrators?|sportscasters?|anchors?|presenters?|drivers?|doctors?|surgeons?|engineers?|scientists?|politicians?|leaders?|managers?|bosses?|coaches?|athletes?|footballers?|gamers?|comedians?|chefs?|pilots?|mechanics?|programmers?|coders?|mathematicians?|judges?|lawyers?|journalists?|reporters?|referees?|musicians?|artists?|actors?)"
    if re.search(r"\b(?:don'?t|do not|never|not)\s+(?:think|believe|say|mean)\b", t):
        return -1
    if not re.search(r"\b(?:female|woman|women|girls?|lady|ladies)\s+" + prof + r"\b", t):
        return -1
    if re.search(r"\b(?:can'?t|cannot|can not|don'?t|do not|never|won'?t|refuse to)\b.{0,30}\b(?:take|taking|trust|stand|listen|respect|seriously|serious)\b", t):
        return 1
    if re.search(r"\b(?:female|woman|women|girls?|lady|ladies)\s+" + prof + r"(?:\s+(?:are|is|'re|always|just|so|too|really|all))*\s*(?:terrible|awful|bad|worst|useless|stupid|dumb|joke|inferior|weak|clueless|incompetent|trash|garbage)\b", t):
        return 1
    return -1

def lf_new_sexist_gender_preference_claim(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:hire|hiring|choose|choosing|pick|picking|prefer|promote|promoting|elect|trust|take)\b.{0,25}\b(?:a |any )?(?:man|men|male|guy|guys|boy)\b.{0,25}\b(?:over|instead of|rather than|than)\b.{0,20}\b(?:a |any )?(?:woman|women|female|girl)\b", t):
        return 1
    if re.search(r"\b(?:man|men|male|guys?)\s+(?:are|is)\s+(?:so much |way |much |far |just )?(?:better|stronger|smarter|more (?:capable|logical|intelligent|competent|qualified))(?:\s+\w+){0,5}\s+than\s+(?:a |any )?(?:woman|women|female|girls?)\b", t):
        return 1
    if re.search(r"\b(?:woman|women|female|girls?)\s+(?:are|is)\s+(?:so much |way |much |far |just )?(?:worse|weaker|dumber|less (?:capable|logical|intelligent|competent)|not as (?:good|smart|strong|capable))(?:\s+\w+){0,5}\s+than\s+(?:a |any )?(?:man|men|male|guys?)\b", t):
        return 1
    if re.search(r"\b(?:women|females?|girls?)\s+(?:can'?t|cannot|will never|could never|are unable to)\s+(?:drive|park|play (?:sports?|football|videogames?)|understand (?:sports?|football|cars?|math|politics)|read a map|lead(?: a team)?|be (?:a )?(?:leaders?|boss(?:es)?|ceos?|presidents?|doctors?)|think logically|do math|handle money|code)\b", t):
        return 1
    return -1



def lf_new_nonsexist_height_question(text):
    import re
    t = text.lower()
    if not re.search(r"\b(girl|girls|woman|women|female|females)\b", t):
        return -1
    if not re.search(r"\btall\b", t):
        return -1
    if re.search(r"\b(women|girls)\s+(are|should|can'?t)\b", t):
        return -1
    if re.search(r"\b\d{1,3}\s*(?:'|’|ft|cm|foot|feet|\")", t) or re.search(r"\btall\s+for\s+a\s+(girl|woman|female)\b", t) or re.search(r"\btall\s+enough\b", t):
        return 0
    return -1

def lf_new_sexist_disclaimer_gender(text):
    import re
    t = text.lower()
    denial = re.search(r"\b(?:not|no|never)\s+(?:a\s+)?sexist\b|\bnotsexist\b|\bnot\s+sexist\b", t)
    if not denial:
        return -1
    gender = re.search(r"\b(women|woman|girls?|females?|ladies|men|man)\b", t)
    realist = re.search(r"\brealist\b", t)
    pos = re.search(r"\b(support|respect|equal|love|empower|appreciate|proud|admire)\b", t)
    neg_cue = re.search(r"\b(need\s+to|should|must|cook|clean|serve|obey|submissive|attracted|look\s+right|hate|inferior|can'?t|cannot|belong|dna|realist|crazy|stupid|emotional|weak|dramatic|hysterical|terrible|useless|incompetent|fake|manipulative)\b", t)
    if realist and re.search(r"\b(no\s+sexist|not\s+a\s+sexist|not\s+sexist)\b", t):
        return 1
    if gender and neg_cue:
        if pos and not re.search(r"\bbut\b", t):
            return -1
        return 1
    if gender and re.search(r"\bbut\b", t) and not pos:
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_appreciation_lex, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_nonsexist_no_gender_terms, lf_new_sexist_prescriptive_role, lf_new_sexist_competence_dismissal, lf_new_sexist_group_devalue_lex, lf_new_nonsexist_idiom_simile, lf_new_nonsexist_condemn_sexism, lf_new_sexist_profession_dismissal, lf_new_sexist_gender_preference_claim, lf_new_nonsexist_height_question, lf_new_sexist_disclaimer_gender]
