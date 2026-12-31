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
               r"|not sexist[, ]+but|do(?:es)?n'?t belong|don'?t belong"
               r"|wrong for [^.!?\n]{0,30}\b(?:girl|woman|women|female)s?\b\s+to"
               r"|\b(?:girls?|women|females)\b\s+(?:should|shouldn'?t|can'?t|cannot|aren'?t|don'?t|do not|are not))")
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



def lf_new_sexist_competence_dismissal(text):
    import re
    t = text.lower()
    fem = r"\b(women|woman|girls|girl|females?|chicks?|ladies)\b"
    domain = r"(sports?|espn|football|basketball|soccer|gaming|video ?games?|tech|maths?|science|politics|driv\w*|lead\w*|business|money|finance|engineer\w*|mechanic\w*|repair|computer\w*)"
    dismiss = r"(can'?t|cannot|don'?t|dont|never|no clue|clueless|know nothing|knows nothing|shouldn'?t|not (able|capable|competent)|too (emotional|sensitive|irrational|weak)|inferior|less (capable|intelligent|smart|competent)|leave (it|that|this) to the (men|guys|boys)|for the (men|guys)|turn it off|stfu|shut up|not for (women|girls)|no place for|hear a (girl|woman) talk)"
    if re.search(fem, t) and re.search(domain, t) and re.search(dismiss, t):
        return 1
    return -1

def lf_new_sexist_role_prescription(text):
    import re
    t = text.lower()
    fem = r"\b(wife|woman|women|girl|girls|she|her|female|mother|mom)\b"
    role = r"(stay (at )?home|stays home|house ?wife|in the kitchen|cook(s|ing)? (and|&) clean|clean (and|&) cook|raise (the |my |our |his )?(kids|children)|her (proper )?place|belong(s)? (at home|in the kitchen|to (a man|her husband))|domestic (duties|chores)|serve (him|men)|submissive|obey|barefoot|never work|ever work|quit (her|the) job|takes care of the (house|home|kids))"
    presc = r"(should|shouldn'?t|must|have to|need to|gonna|i (want|need|expect|prefer|wouldn'?t mind|don'?t want|won'?t)|a woman'?s (role|job|place)|expected to|supposed to|proper|ideal|traditional|right way)"
    if re.search(role, t) and re.search(fem, t) and re.search(presc, t):
        return 1
    return -1

def lf_new_sexist_attitude_lexicon(text):
    t = text.lower()
    fem = ("women", "woman", "girls", "girl", "females", "female", "ladies", "chicks")
    if not any(w in t for w in fem):
        return -1
    neg = ["too emotional", "too sensitive", "too dramatic", "moody", "hysterical", "irrational", "inferior", "less capable", "less intelligent", "less competent", "girls nowadays", "women nowadays", "expected women to be", "don't expect that from a woman", "dont expect that from a woman", "most women", "all women", "these women", "women like that", "girls like that", "typical woman", "women drivers", "should be seen", "should be quiet", "shouldn't be in", "no place for women", "women ruin", "not right when girls", "not right when women", "can't stand women", "cant stand women", "hate women", "sick of women", "tired of women", "women can't", "girls can't", "girls dont", "girls don't"]
    pos = ["equal", "equality", "respect", "admire", "proud", "empower", "deserve", "amazing", "brilliant", "talented", "inspiring", "support women", "strong women", "strong woman", "celebrate", "appreciation", "thank", "great women", "wonderful", "fantastic", "brave", "smart women", "love women", "women's day", "womens day"]
    stance = ("don't", "dont", "do not", "never", "can't", "cant", "cannot", "won't", "wouldn't", "hate", "dislike", "sick of", "tired of", "should", "must", "i want", "i expect", "expected")
    n_neg = sum(1 for p in neg if p in t)
    n_pos = sum(1 for p in pos if p in t)
    n_st = sum(1 for s in stance if s in t)
    score = 2 * n_neg + (1 if n_st > 0 else 0) - 2 * n_pos
    if score >= 2:
        return 1
    return -1

def lf_new_nonsexist_hashtag_named_rant(text):
    import re
    t = text.lower()
    if not re.search(r"#[a-z0-9_]{2,}", t):
        return -1
    if re.search(r"\b(women|girls|females|chicks|men are|women are|all women|all men|women'?s|as a woman)\b", t):
        return -1
    if not re.search(r"(\bhe\b|\bshe\b|\bhim\b|\bher\b|\bthey\b|\byou\b|\byou'?re\b|\bis a\b|\bis such\b|\bis so\b|\bthis (guy|girl|woman|man|dude)\b)", t):
        return -1
    if re.search(r"(bitch|vile|nasty|disgusting|reprehensible|pathetic|idiot|stupid|smug|smirk\w*|ugh|gtfo|worst|hate|annoying|fake|drama|arrogant|rude|loser|wtf|omfg|shut up)", t):
        return 0
    return -1



def lf_nonsexist_mkr_context(text):
    import re
    t = text.lower()
    if not re.search(r'\b(mkr|my\s+kitchen\s+rules)\b', t):
        return -1
    if re.search(r'\b(bitch|bitches|whore|whores|slut|sluts|cunt|faggot|rape|kill\s+yourself|kys)\b', t):
        return -1
    if re.search(r'\b(women|girls|females)\s+(are|r)\s+(so\s+)?(stupid|dumb|weak|inferior|shallow|fickle|emotional|annoying|useless)\b', t):
        return -1
    if re.search(r'\b(shouldn.?t|should\s+not|don.?t)\s+(be\s+)?(allowed|participate|compete|work|play)\b', t) and re.search(r'\b(women|girls|females)\b', t):
        return -1
    return 0

def lf_sexist_apology_dismissal(text):
    import re
    t = text.lower()
    if re.search(r'equally|both\s+(sexes|genders)|boys\s+and\s+girls|men\s+and\s+women', t):
        return -1
    if not re.search(r'\b(women|woman|girls|girl|ladies|female|females)\b', t):
        return -1
    if not re.search(r'(i.?m\s+sorry|sorry\s+(but|ladies|girls|guys)|no\s+offense|not\s+(being\s+)?sexist|#notsexist|not\s+sexist)', t):
        return -1
    if re.search(r'\b(weird|don.?t\s+look|looks?\s+(wrong|weird|off)|can.?t|shouldn.?t|hate|fight|annoying|shit|wrong|not\s+right|kys|ugly|bad)\b', t):
        return 1
    return -1

def lf_nonsexist_meta_sexism_reject(text):
    import re
    t = text.lower()
    if re.search(r'\b(hate|love)\s+(boys|men)\s+and\s+(girls|women)\s+equally\b', t):
        return 0
    if re.search(r'\bequally\s+(hate|love|treat|respect)\b', t):
        return 0
    if re.search(r'\b(treat|treated|treating)\s+(men|women|boys|girls)\s+(equally|the\s+same)\b', t):
        return 0
    if re.search(r'\b(this|that|it)\s+(is|was|.?s)\s+(really\s+|so\s+)?sexist\b', t) and re.search(r'\b(report\w*|wrong|disgust\w*|not\s+ok|unacceptable|terrible|awful|shame|disgrace|stop|hate|against)\b', t):
        return 0
    if re.search(r'\b(sexism|sexist)\s+(is|are)\s+(wrong|bad|terrible|awful|disgusting|unacceptable|not\s+ok)\b', t):
        return 0
    if re.search(r'\b(against|stop|end|no\s+to|fight)\s+(sexism|sexist)\b', t):
        return 0
    if re.search(r'\bnot\s+(being\s+)?sexist\b', t) and re.search(r'\b(equal|equally|both\s+(sexes|genders)|same\s+(rights|treatment|pay)|equal\s+rights)\b', t):
        return 0
    return -1

def lf_sexist_negative_trait_generalization(text):
    import re
    t = text.lower()
    if re.search(r'\b(not\s+all|some\s+(women|girls)|not\s+every|stereotype\s+is\s+wrong|aren.?t\s+all)\b', t):
        return -1
    if not re.search(r'\b(women|woman|girls|girl|females|ladies)\b', t):
        return -1
    if re.search(r'\b(fickle|shallow|catty|bitchy|emotional|irrational|hysterical|dramatic|jealous|nagging|whiny|gossip\w*|crazy|dumb|stupid|inferior|weak|manipulative|vain|slutty|promiscuous)\b', t):
        return 1
    if re.search(r'\byou\s+all\b.{0,25}\bhate\s+each\s+other\b', t):
        return 1
    if re.search(r'\b(all|every)\s+(women|girls|females|ladies)\b.{0,40}\b(hate\s+each\s+other|can.?t\s+(do|be|drive|play)|are\s+(too|so|all)\b)', t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_sexist_group_generalization, lf_new_nonsexist_womens_hashtag, lf_new_sexist_competence_dismissal, lf_new_sexist_role_prescription, lf_new_sexist_attitude_lexicon, lf_new_nonsexist_hashtag_named_rant, lf_nonsexist_mkr_context, lf_sexist_apology_dismissal, lf_nonsexist_meta_sexism_reject, lf_sexist_negative_trait_generalization]
