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
    t = text.lower().replace("’", "'").replace("‘", "'")
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|not capable|weaker sex"
               r"|don'?t belong|do not belong|not belong|should not|ought not|wrong for .{0,30}\b(?:girls?|women|females?)\b"
               r"|no place for|not (?:allowed|supposed|fit)|can'?t (?:do|be|play|wrestle|compete)|cannot (?:do|be|play|wrestle|compete)"
               r"|not (?:to be |being )?sexist[, ]+but\b)")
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



def lf_add_nonsexist_mkr_tv_context(text):
    import re
    t = text.lower()
    if not re.search(r'#\s*mkr\b|my kitchen rules', t):
        return -1
    if re.search(r'\b(feminist|sexist|sexism|misogyn|gender|equal|rights)\b', t):
        return -1
    if re.search(r'\b(bitch|slut|whore|skank|trashy|cheap|dumb|stupid|idiot)\b', t):
        return -1
    if re.search(r'\b(?:back\s+in|belong\s+in|get\s+in|go\s+to)\s+the\s+kitchen\b', t):
        return -1
    if re.search(r'\b(?:cook|clean|wash|serve)\b.{0,20}\b(?:me|for\s+me)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?|she)\b.{0,30}\b(?:should|shouldn\'?t|can\'?t|belong|inferior|stupid|too\s+emotional|drive|bikini|promo\s+girl|hot|sexy|sell\s+some\s+shots)\b', t):
        return -1
    if re.search(r'\b(?:girls?|women|woman|females?)\b.{0,25}\b(?:banging\s+on|cook\s+for\s+me|in\s+the\s+kitchen|belong)\b', t):
        return -1
    return 0

def lf_add_sexist_dismissive_first_person(text):
    import re
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(sexist|sexism|discriminat|objectif|harass|abuse|violence|stereotype|equal|respect|rights|support|empower)\b', t):
        return -1
    pats = [
        r'\bi\s+(don\'?t|do not)\s+(expect|think|believe|find it right|like|want|trust|understand)\b.{0,45}\b(women|woman|girls?|females?)\b',
        r'\bi\s+(don\'?t|do not)\s+(find it right|think it\'?s right|like it)\b.{0,35}\b(when|if)\b.{0,35}\b(girls?|women|females?)\b',
        r'\bi\s+(wouldn\'?t|won\'?t|can\'?t)\s+(want|let|allow|date|marry|trust|understand)\b.{0,40}\b(women|woman|girls?|females?)\b',
        r'\b(women|woman|girls?)\b.{0,25}\b(should|shouldn\'?t|must|need to)\b.{0,30}\b(act|behave|dress|talk|play|stay|know|learn|be seen)\b',
        r'\b(a|any)\s+(woman|girl|female)\b.{0,30}\b(should|would|can)\b.{0,25}\b(be|act|talk|dress|stay|know)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_add_sexist_traditional_roles(text):
    import re
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(equal|equality|share|shared|respect|rights|choice|support|proud|partner)\b', t):
        return -1
    pats = [
        r'\b(wife|women|woman|girls?|females?)\b.{0,35}\b(stay|stays|staying)\s+(at\s+)?home\b',
        r'\b(stay\s+at\s+home|stay\s+home)\b.{0,25}\b(wife|woman|women|girls?)\b',
        r'\b(wife|women|woman|girls?)\b.{0,30}\b(clean|cook|do\s+the\s+housework|raise\s+(kids|a\s+family)|homemaker|housewife)\b',
        r'\b(wife|women|woman|girls?)\b.{0,25}\b(belong|should|must|ought)\b.{0,30}\b(kitchen|home|housework|cooking|cleaning)\b',
        r'\b(wife|woman)\s+should\s+not\s+work\b',
        r'\b(her|a\s+woman\'?s)\s+place\s+is\s+(in\s+)?(the\s+)?(kitchen|home)\b'
    ]
    return 1 if any(re.search(p, t) for p in pats) else -1



def lf_add_sexist_gender_prohibition(text):
    import re
    t = text.lower()
    if re.search(r'\b(men|women|guys|girls|males|females)\b[^.?!]{0,40}\b(should\s+not|shouldn.?t|should\s+never|must\s+not|ought\s+not|not\s+be\s+allowed)\b', t):
        return 1
    if re.search(r'\bno\s+(man|woman|guy|girl|male|female)\b[^.?!]{0,25}\b(should|allowed|ever)\b', t):
        return 1
    return -1

def lf_add_sexist_stereotype_adjectives(text):
    import re
    t = text.lower()
    adj = r'(fickle|shallow|emotional|irrational|crazy|dramatic|nagging|hysterical|materialistic|catty|needy|weak|dumb|stupid|inferior|jealous|gossipy|overly\s+sensitive|too\s+emotional)'
    if re.search(r'\b(women|woman|girls|girl|females?)\b[^.?!]{0,35}\b' + adj + r'\b', t):
        return 1
    if re.search(r'\b' + adj + r'\b[^.?!]{0,35}\b(women|woman|girls|girl|females?)\b', t):
        return 1
    if re.search(r'\b(fickle|shallow|emotional|irrational|crazy|dramatic|nagging|hysterical|materialistic|catty|needy|weak|dumb|stupid|inferior|jealous|gossipy)\b[^.?!]{0,25}\b(gender|sex)\b', t):
        return 1
    return -1

def lf_add_nonsexist_like_a_man(text):
    import re
    t = text.lower()
    if re.search(r'\b(think|act|film|play|walk|talk|dress|fight|work|train|run|live|behave)\s+like\s+a\s+man\b', t):
        return 0
    return -1



def lf_add_sexist_ability_denial(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls|girl|females|female|ladies|lady)\b", t):
        return -1
    subj = r"(women|woman|girls|girl|females|female|ladies|lady)"
    neg = r"(can'?t|cant|cnt|cannot|can not|aren'?t able to|are not able to|are unable to|don'?t know how to|do not know how to)"
    act = r"(drive|driving|cook|cooking|park|parking|read a map|read maps|do math|math|play sports|throw|understand|fix|fix a car|use a computer|science)"
    if re.search(subj + r"\s+" + neg + r"\s+(?:\w+\s+){0,2}" + act, t):
        return 1
    if re.search(subj + r"\s+(are|r)\s+(just\s+)?(bad|terrible|awful|horrible|useless|hopeless)\s+(at\s+)?(driving|cooking|parking|math|sports|directions|technology)", t):
        return 1
    return -1

def lf_add_nonsexist_attributed_quote(text):
    import re
    t = text.lower()
    if not re.search(r"\b(man|men|woman|women|girl|girls|female|male|lady|ladies)\b", t):
        return -1
    attr = re.search(r'["“][^"”]{12,}["”]\s*[—–―-]\s*[A-Za-z]', text)
    quo = re.search(r'["“][^"”]{12,}["”]', text)
    say = re.search(r'\bas (i|he|she|they|we|someone) (would )?say[s]?\b', t)
    if not (attr or (quo and say)):
        return -1
    bad = r"\b(kitchen|barefoot|inferior|belong|can'?t|cannot|cnt|stupid|dumb|weak|bossy|nag|obey|submit|property|object|less than|worse than|drive)\b"
    if re.search(bad, t):
        return -1
    return 0

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_sexist_group_generalization, lf_new_nonsexist_womens_hashtag, lf_add_nonsexist_mkr_tv_context, lf_add_sexist_dismissive_first_person, lf_add_sexist_traditional_roles, lf_add_sexist_gender_prohibition, lf_add_sexist_stereotype_adjectives, lf_add_nonsexist_like_a_man, lf_add_sexist_ability_denial, lf_add_nonsexist_attributed_quote]
