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
    m = re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b([^.!?\n]{0,80})", t)
    if not m:
        return -1
    seg = m.group(1)
    if not re.search(r"\b(?:women|girls|females)\b", seg) and not re.search(r"\b(?:a|any)\s+(?:woman|girl|female)\b", seg):
        return -1
    if re.search(r"\b(?:that|this)\s+(?:woman|girl|female)\b", seg):
        return -1
    if re.search(r"\b(?:he|she|it|they)(?:'?s|'?re| is| was| became| becomes)?\s+(?:a\s+)?(?:woman|girl|female)\b", seg):
        return -1
    if re.search(r"\ba\s+(?:woman|girl|female)\s+(?:now|anymore)\b", seg):
        return -1
    return 1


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
               r"|women (?:don't|do not|dont) belong|girls (?:don't|do not|dont) belong"
               r"|wrong for [^.!?\n]{0,30}\b(?:girls?|women)\b[^.!?\n]{0,30}\bto\b"
               r"|not (?:appropriate|allowed|okay|ok) for [^.!?\n]{0,30}\b(?:girls?|women)\b"
               r"|(?:women|girls?) (?:can't|cant|can not) (?:do|be|play|wrestle|compete))")
    if re.search(hostile, t):
        return -1
    if re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b", t):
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



def lf_new_nonsexist_mkr_banter(text):
    t = text.lower()
    import re
    if not re.search(r"(\bmkr\b|#mkr|\bkat\b|killerblondes|\bblondies?\b|\bnikki\b)", t):
        return -1
    if re.search(r"\b(?:all women|women (?:are|should|can'?t|belong)|girls (?:are|should|can'?t|belong)|females? (?:are|should)|(?:back )?(?:in|to) the kitchen|inferior|sexist|sexism)\b", t):
        return -1
    if re.search(r"\b(?:bitch(?:es|y)?|slut(?:s|ty)?|whore(?:s)?|dumb|trashy|bikini|lingerie|bra|undies|stripper)\b", t):
        return -1
    if re.search(r"\b(?:girls?|women|females?)\b[^.!?]{0,40}\b(?:hot|sexy|attractive|boobs?|tits?|ass|bang(?:ing|ed)? on about)\b", t):
        return -1
    return 0

def lf_new_sexist_women_expectation(text):
    t = text.lower()
    import re
    if re.search(r"(?:how|when)\s+(?:women|girls|females?)\s+are\s+(?:treated|abused|harassed|killed|objectified)|mistreat|harass|abuse|assault|discriminat|sexism is|anti-?sexis|not sexist|equality|empower|respect women|support women|women are (?:amazing|strong|equal|powerful)|deserve (?:respect|better|rights)|love (?:women|strong women)", t):
        return -1
    fem = r"(?:woman|women|girl|girls|female|females|lady|ladies|she|her)"
    if re.search(r"\b(?:i|we)\s*(?:don'?t|do not|dont|never|didn'?t)\s+(?:expect|expected|want|need|trust|prefer|like)\b.{0,40}\b" + fem + r"\b", t):
        return 1
    if re.search(r"\b(?:i|we)\s*(?:don'?t|do not|dont|never)\s+(?:think|believe|feel)\b.{0,30}\b(?:women|girls|females)\s+(?:should|can|are|need|belong|deserve)", t):
        return 1
    if re.search(r"\b" + fem + r"\b.{0,25}\b(?:nowadays|these days|today'?s)\b|(?:nowadays|these days)\b.{0,20}\b(?:girls|women|females)\b", t) and re.search(r"\b(?:don'?t|not|no|never|shouldn'?t|wrong|ridiculous|acting like|should be)\b", t):
        return 1
    if re.search(r"\b(?:expect|expected|supposed)\b.{0,25}\b(?:women|woman|girls?|females?)\b.{0,25}\b(?:to be|to act|to know|to do|sensible|quiet|polite|modest|submissive|obedient)\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females?)\s+(?:should|must|ought to|need to|have to|belong)\b.{0,25}\b(?:know (?:their|her) place|stay home|obey|serve|submit|be quiet|be silent|not (?:talk|speak|work|lead)|leave .{0,10}men)", t):
        return 1
    return -1

def lf_new_nonsexist_quote_aphorism(text):
    t = text.lower()
    import re
    if re.search(r"\b(?:all women|women (?:are|should|can'?t|belong|must)|girls (?:should|are|can'?t)|females? (?:are|should)|inferior|back to the kitchen|make me a sandwich|sexist|sexism)\b", t):
        return -1
    if "\u201c" in text or "\u201d" in text:
        return 0
    if re.search(r"\u2014\s*[A-Z][a-z]+|\u2015\s*[A-Z]|--\s*[A-Z]", text):
        return 0
    if re.search(r"\b(?:mistreat|give up the right|treated like (?:a )?(?:man|human|equal)|respect (?:her|women)|strong (?:woman|women)|powerful (?:woman|women)|proud of (?:her|women))\b", t) and not re.search(r"\b(?:bitch|slut|whore|cunt|stupid|dumb|ugly|fat)\b", t):
        return 0
    return -1

def lf_new_sexist_domestic_role(text):
    t = text.lower()
    import re
    if not re.search(r"\b(?:wife|woman|women|girl|girls|female|females|she|her|mum|mom)\b", t):
        return -1
    if re.search(r"\b(?:stay(?:ing)? home|stay(?:ing)? at home|house-?wife|housewife|homemaker)\b", t):
        return 1
    if re.search(r"\braise (?:my|our|the|his) (?:kids?|babies)\b", t):
        return 1
    if re.search(r"\b(?:back to the kitchen|in the kitchen|belongs? in the kitchen|kitchen is her|woman'?s place)\b", t):
        return 1
    if re.search(r"\b(?:should|must|supposed to|her job|her place|expected to|need to)\b.{0,30}\b(?:clean|cook|wash|do the dishes|dishes|laundry|housework|chores)\b", t):
        return 1
    if re.search(r"\b(?:want|wants|expect|expected)\s+(?:my |his |a |the )?(?:wife|woman|girl|women)\b.{0,20}\bto (?:stay|quit|not work|be home)\b", t):
        return 1
    if re.search(r"\b(?:don'?t|do not|doesn'?t|never|won'?t|wouldn'?t|shouldn'?t)\s+(?:want|let|allow|like|need|expect)\b.{0,30}\b(?:wife|woman|women|girl|girls|her|she)\b.{0,30}\b(?:work|working|career|job|employed)\b", t):
        return 1
    return -1

def lf_new_sexist_aptitude_domain(text):
    t = text.lower()
    import re
    fem = r"(?:girls?|women|woman|females?|ladies|lady)"
    domain = r"(?:sports?|espn|football|soccer|basketball|cricket|nba|nfl|gaming|video games?|cars?|driving|mechanic|math|science|engineering|politics|tech|technology|programming|coding)"
    if re.search(r"\b(?:not sexist|anti-?sexis|sexism is|equal rights|equality|empower|women are (?:strong|amazing|powerful|equal|capable)|girls can (?:do|play|be)|support women|love seeing women)\b", t):
        return -1
    if not re.search(r"\b" + fem + r"\b", t):
        return -1
    if not re.search(r"\b" + domain + r"\b", t):
        return -1
    if re.search(r"\b(?:can'?t|cannot)\s+(?:play|understand|drive|do|know|talk|commentate|handle|grasp|follow|compete)\b", t):
        return 1
    if re.search(r"\b(?:don'?t|doesn'?t|do not|never|not)\s+(?:know|understand|get)\b.{0,20}\b(?:sports?|espn|football|soccer|basketball|cricket|gaming|math|politics|tech|technology|programming|coding|cars?|driving)\b", t):
        return 1
    if re.search(r"\b(?:don'?t|do not|never|not)\s+(?:talk|discuss|watch|date)\b.{0,25}\b(?:sports?|espn|football|soccer|basketball|cricket|gaming|politics|tech)\b.{0,40}\b" + fem + r"\b", t):
        return 1
    if re.search(r"\b" + fem + r"\b.{0,40}\b(?:sports?|espn|football|soccer|basketball|cricket|gaming|politics|tech)\b.{0,45}\b(?:turn (?:it )?off|no clue|clueless|shouldn'?t|not for (?:girls|women)|leave .{0,10}to the (?:men|guys)|stay out)\b", t):
        return 1
    if re.search(r"\btalk(?:ing)? (?:about )?(?:sports?|football|soccer|basketball|cricket)\b.{0,30}\b(?:girls?|women|females?)\b.{0,20}\b(?:knows? nothing|don'?t know|can'?t|no idea|clueless)\b", t):
        return 1
    return -1



def lf_new_sexist_negative_trait(text):
    import re
    t = text.lower()
    g = r"(?:men|women|females?|girls?|ladies|males?|woman)"
    neg_trait = r"(?:complicated|emotional|crazy|irrational|incompetent|weak|stupid|dumb|inferior|shallow|vain|jealous|hysterical|clueless|high[- ]maintenance|nagging|unreasonable|illogical|overly sensitive|too sensitive|bad drivers?|poor drivers?|terrible drivers?)"
    if re.search(r"\b(?:not|aren't|isn't|are not|is not|never)\s+(?:so\s+|very\s+|too\s+)?" + neg_trait, t):
        return -1
    if re.search(r"\b" + g + r"\b.{0,40}\b(?:are|is|can be|always|never)\b.{0,30}\b" + neg_trait + r"\b", t):
        return 1
    if re.search(r"\b" + g + r"\b.{0,40}\b(?:can't|cannot|can not|don't|doesn't|never|won't)\s+(?:drive|think|lead|compete|understand|listen|decide|park|do math|be trusted|know how)\b", t):
        return 1
    if re.search(r"\b(?:never|yet to|not)\b.{0,30}\b(?:woman|girl|female)\b.{0,20}\bwho\b.{0,20}\b(?:can|knows|is able)\b", t):
        return 1
    return -1

def lf_new_nonsexist_antisexist_condemn(text):
    import re
    t = text.lower()
    if re.search(r"#\s*not[\s_]*sexist", t):
        return -1
    if re.search(r"\b(?:bitch|whore|slut|cunt|throttle)\b", t):
        return -1
    if re.search(r"\b(?:this|that|it|such|how)\s+(?:is\s+|was\s+|are\s+)?(?:really\s+|so\s+|very\s+|such\s+|pretty\s+|absolutely\s+)?sexist\b", t):
        return 0
    if re.search(r"\bhow can (?:i|you|anyone|people|we)\b.{0,30}\b(?:hate|be sexist|hate on)\b", t):
        return 0
    if re.search(r"\bi (?:do not|don't)\s+hate\s+(?:women|girls|females)\b", t):
        return 0
    if re.search(r"\bsexism is (?:wrong|bad|real|not ok|unacceptable)\b", t):
        return 0
    if re.search(r"\b(?:stop|no to|against|end|fight|combat)\s+(?:being\s+)?sexism\b", t):
        return 0
    if ('sexist' in t or 'sexism' in t) and re.search(r"\breport(?:ing)?\b.{0,30}\b(?:spam|admin|mods)\b", t):
        return 0
    return -1

def lf_new_sexist_notsexist_hashtag(text):
    import re
    t = text.lower()
    if re.search(r'#\s*not[\s_]*sexist', t):
        return 1
    if re.search(r'#\s*not[\s_]*sexism', t):
        return 1
    return -1

def lf_new_sexist_lady_propriety(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:a\s+)?lad(?:y|ies)\s+(?:don't|doesn't|shouldn't|should not|do not|does not|can't|cannot|never|aren't|isn't)\b",
        r"\b(?:act|behave|be|dress|look)\s+like\s+a\s+(?:proper\s+|real\s+|true\s+|nice\s+)?lad(?:y|ies)\b",
        r"\bunladylike\b",
        r"\b(?:traditionalist|old[- ]fashioned|traditional)\b.{0,70}\b(?:lady|ladies|woman|women|girl|girls)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_sexist_girl_stereotype(text):
    import re
    t = text.lower()
    pats = [
        r"\btoo\s+\w+\s+for\s+a\s+(girl|woman|female)\b",
        r"\b(a |that'?s a |it'?s a )?girl thing\b",
        r"\b(throw|run|hit|fight|drive|play|cry|scream)\s+like\s+a\s+girl\b",
        r"\bgirls?\s+(can'?t|cannot|aren'?t able to|don'?t)\s+(drive|think|fight|play|understand|do math|be (funny|smart|strong))",
        r"\bboys\s+will\s+be\s+boys\b",
        r"\bweird\s+for\s+a\s+(girl|woman)\s+to\b",
        r"\b(boy|man)\s+can\s+do\s+everything\s+for\s+a\s+girl\b",
        r"\bgirls?\s+(are|always|never)\s+(too emotional|bad at|not good at|inferior|worse than)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_negative_eval_women(text):
    import re
    t = text.lower()
    pats = [
        r"(don'?t|do not|never)\s+(really\s+)?(find|think)\s+(women|girls|females)\s+(are\s+)?(funny|interesting|smart|capable|worth)",
        r"(women|girls|females)\s+(aren'?t|are not|can'?t|cannot|never)\s+(funny|smart|capable|drive|think|do anything|be trusted|be leaders?)",
        r"(women|girls)\s+are\s+(dumb|stupid|crazy|emotional|inferior|irrational|weak|too emotional|bad at)",
        r"(all|every)\s+(women|girls|females)\s+(are\s+(dumb|stupid|crazy|emotional|inferior|liars|bad)|always\s+(complain|nag|lie|talk too much)|never\s+(understand|know|stop))",
        r"typical\s+(woman|female)\s+(driver|behavior)",
        r"(women|girls)\s+drivers?\b",
        r"even less so when done by\s+(women|girls)",
        r"(jokes?|humor)\s+by\s+(women|girls)\s+(is|are|ain'?t|isn'?t)\s+(not\s+)?(funny|bad|terrible)"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_gender_role_policing(text):
    import re
    t = text.lower()
    pats = [
        r"men\s+(should|shouldn'?t|should not|must|must not|are not supposed to)\s+(not\s+)?(cry|show emotion|be emotional|say (tee hee|teehee|girly|like a girl|omg)|wear (makeup|dresses|pink)|play (with dolls|like a girl)|tee hee)",
        r"men\s+(shouldn'?t|should not|don'?t|must not)\s+(have an opinion|have a say|be involved|decide|make decisions)",
        r"\b(be a man|man up|boys don'?t cry|real men (don'?t|never|shouldn'?t|should not))\b",
        r"\bmen[\s-]+only\b",
        r"\b(for|only)\s+men\s+only\b",
        r"\bno (women|girls|females) allowed\b",
        r"\b(women|girls|females)\s+(shouldn'?t|should not|must not|are not supposed to)\s+(work|vote|drive|lead|build|fight|be (leaders?|bosses?|doctors?|engineers?|in charge|in power|independent))",
        r"\b(women|girls|females)\s+(should|must|are supposed to)\s+(be\s+(at home|in the kitchen|submissive|quiet|seen and not heard)|stay home)\b",
        r"\bnot (a|an|the)?\s*(place|job|role|thing)\s+for (women|girls|females)\b",
        r"\b(women|girls)\s+belong\s+(in the kitchen|at home|in the home|barefoot)\b",
        r"\b(a|the)\s+woman'?s\s+place\s+is\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_nonsexist_adaywithoutwomen(text):
    import re
    t = text.lower()
    if re.search(r"adaywithoutwomen|a day without women|day without women", t):
        if re.search(r"(kitchen|sandwich|dumb|stupid|inferior|barefoot|belong|shouldn'?t|can'?t|joke|pity)", t):
            return -1
        return 0
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_nonsexist_mkr_banter, lf_new_sexist_women_expectation, lf_new_nonsexist_quote_aphorism, lf_new_sexist_domestic_role, lf_new_sexist_aptitude_domain, lf_new_sexist_negative_trait, lf_new_nonsexist_antisexist_condemn, lf_new_sexist_notsexist_hashtag, lf_new_sexist_lady_propriety, lf_new_sexist_girl_stereotype, lf_new_sexist_negative_eval_women, lf_new_sexist_gender_role_policing, lf_new_nonsexist_adaywithoutwomen]
