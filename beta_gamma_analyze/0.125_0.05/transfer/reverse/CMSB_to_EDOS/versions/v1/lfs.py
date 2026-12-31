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
    m = re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}\b(?:women|woman|girls?|females?)\b", t)
    if not m:
        return ABSTAIN
    seg = m.group(0)
    if re.search(r"\b(?:that|this)\s+(?:woman|girl)\b", seg):
        return ABSTAIN
    if re.search(r"\b(?:he|she|it|they)(?:'s|s|\s+is|\s+was)\s+(?:a\s+)?(?:woman|girl)\b", seg):
        return ABSTAIN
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
    hostile = (
        r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
        r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|should not|not capable|weaker sex"
        r"|don'?t belong|do not belong"
        r"|(?:women|girls?|females?)\s+(?:don'?t|do not|shouldn'?t|should not|can'?t|cannot|aren'?t|are not)\s+\w+"
        r"|wrong\s+for\s+(?:a\s+|an\s+)?(?:[\w.]+\s+){0,3}(?:girl|woman|female))"
    )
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



def lf_new_sexist_firstperson_female_norm(text):
    import re
    t = text.lower().replace(chr(8217), "'")
    if not re.search(r'\b(women|woman|girls?|females?|ladies|chicks?)\b', t):
        return -1
    if re.search(r"\b(equal|equality|deserves?|respect|proud|support|empower\w*|human\s+rights|women's\s+rights|anti[-\s]?sexism|end\s+sexism|stop\s+sexism|objectif\w*|sexualiz\w*|harass\w*|misogyn\w*|forced|should\s+be\s+able|should\s+be\s+free|shouldn'?t\s+have\s+to)\b", t):
        return -1
    if re.search(r"i\s+don'?t\s+(expect|think|believe|find|like|want|understand|get)\b[^.!?]{0,70}\b(women|woman|girls?|females?)\b", t):
        return 1
    if re.search(r"i\s+expected\s+(women|woman|a\s+woman|girls?|you|her|them)\s+to\b", t):
        return 1
    if re.search(r"expected\s+(women|a\s+woman|girls?)\s+to\b", t):
        return 1
    if re.search(r'\b(girls?|women|females?)\s+nowadays\b', t):
        return 1
    if re.search(r"\b(women|girls?|females?)\s+(shouldn'?t|should\s+not|aren'?t\s+supposed\s+to|don'?t\s+belong)\b", t):
        return 1
    if re.search(r"\b(women|girls?|females?)\s+(are|r)\s+(so\s+|too\s+|all\s+|such\s+)?(emotional|crazy|irrational|dumb|stupid|weak|annoying|dramatic|hysterical|inferior|incompetent|clueless|shallow|bitchy|trash|garbage|shit|bad\s+drivers|liars|gold\s+diggers)\b", t):
        return 1
    if re.search(r'\b(a\s+woman|women|girls?)\s+should\s+(know\s+her\s+place|stay\s+in|be\s+submissive|serve\s+her|obey|be\s+quiet|be\s+seen\s+and\s+not\s+heard|not\s+talk)\b', t):
        return 1
    return -1

def lf_new_nonsexist_mkr_hashtag(text):
    import re
    t = text.lower()
    if not re.search(r'#\s*mkr\b|\bmkr\b|my\s+kitchen\s+rules', t):
        return -1
    if re.search(r'\b(all|every|most|these|those)\s+(women|girls|females)\b', t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(are|should|can'?t|cannot|don'?t|belong)\b", t):
        return -1
    if re.search(r'stay\s+home|kitchen|sandwich|belong\s+in', t):
        return -1
    if re.search(r'\b(bitch|slut|whore|trashy|cheap|unattractive|dumb|stupid|fat|ugly|skank|ho|bikini|bra|boobs|tits|ass|sexy|hot|naked|nude)\b', t):
        return -1
    return 0

def lf_new_sexist_wife_home_role(text):
    import re
    t = text.lower().replace(chr(8217), "'")
    if not re.search(r'\b(wife|wives|women|woman|girls?|she|her)\b', t):
        return -1
    if not re.search(r'stay[\s-]*(at[\s-]*)?home|housewife|homemaker|quit\s+(her|the)\s+job|stop\s+working|not\s+(work|working)|never\s+work', t):
        return -1
    if re.search(r'\b(husband|hubby)\b', t):
        return -1
    if re.search(r'\b(raise|raising|raised|kids?|baby|babies|clean|cleaning|cook|cooking|laundry|dishes|chores|housework|mother|mom|home)\b', t):
        return 1
    if re.search(r'\b(wife|women|woman|girls?)\b', t):
        return 1
    return -1

def lf_new_sexist_women_sports_exclusion(text):
    import re
    t = text.lower().replace(chr(8217), "'")
    if not re.search(r'\b(girls?|women|woman|female|females|lady|ladies|chicks?)\b', t):
        return -1
    if not re.search(r'\b(sports?|espn|football|basketball|nba|nfl|soccer|baseball|commentate|commentary|talk\s+sports|sports?\s+talk)\b', t):
        return -1
    if re.search(r"(can'?t\s+(talk|understand|watch|know|comment)|can not\s+(talk|understand|watch|know)|shouldn'?t\s+(talk|watch|comment|know)|don'?t\s+(talk|watch|want|need|let|understand)\b[^.!?]{0,40}\b(sports?|her|them|women|girls?|it)|turn\s+(it|the\s+\w+)\s+off|no\s+clue|clueless|knows?\s+nothing|shut\s+up|back\s+to\s+the\s+kitchen|doesn'?t\s+know)", t):
        return 1
    return -1



def lf_new_sexist_female_preference_rejection(text):
    import re
    t = text.lower()
    p1 = r"\bi\s*(?:'m|am)?\s*(?:not|never|no\s+longer|would\s*not|wouldn't|do\s*not|don't|can't|cannot)\s*(?:want|like|date|marry|trust|be\s+with|attracted\s+to|interested\s+in|into|comfortable\s+with|ok(?:ay)?\s+with|willing\s+to\s+(?:date|marry))\s+(?:a\s+|any\s+|my\s+)?(?:woman|women|girl|girls|female|females)\b(?!\s+(?:are|being|get|getting|to\s+be)\s+(?:objectified|treated|discriminated|paid|oppressed|stereotyped|abused|harassed|underpaid))"
    p2 = r"\bi\s*(?:hate|dislike|can't\s*stand|cannot\s*stand|am\s*tired\s+of|sick\s+of)\s*(?:when\s+)?(?:a\s+|any\s+|the\s+)?(?:woman|women|girl|girls|female|females)\b(?!\s+(?:are|being|get|getting|to\s+be)\s+(?:objectified|treated|discriminated|paid|oppressed|stereotyped|abused|harassed|underpaid))"
    p3 = r"\bi\s*refuse\s+to\s+\w+(?:\s+\w+){0,3}\s+(?:woman|women|girl|female|females)\b"
    for p in (p1, p2, p3):
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_female_incompetence(text):
    import re
    t = text.lower()
    group = r"(?:women|woman|girls|girl|females|female|chicks|broad)"
    p1 = group + r"\s*(?:can't|cant|cnt|cannot|can\s+not|don't|do\s+not|doesn't|never)\s+(?:drive|driving|park|parking|do\s+math|do\s+science|understand\s+sports|understand\s+tech|fix\s+things|think|lead|coach|play\s+(?:sports|football|baseball|basketball)|work\s+in\s+tech|be\s+in\s+charge|be\s+president|run\s+things)\b"
    p2 = r"\b(?:i\s*(?:'m|am)?\s*)?(?:always\s+)?(?:a\s+little\s+)?(?:disappointed|underwhelmed|unimpressed|annoyed)\s+(?:when|to|if|that)\s+(?:i\s+)?(?:talk\s+to|see|meet|find|have|hear)\s+(?:a\s+|an\s+|another\s+)?(?:woman|female|girl)\b"
    p3 = r"\b(?:women'?s?|female|girls'?)\s+(?:sports?|wrestling|football|basketball|soccer|boxing|mma|gaming)\s+(?:is|are|was|were)\s+(?:just\s+|so\s+|very\s+|boring|pointless|stupid|a\s+joke|not\s+real|less\s+(?:exciting|interesting|entertaining)|as\s+(?:exciting|interesting)\s+as\s+(?:watching\s+paint\s+dry|nothing|a\s+root\s+canal|watching\s+water\s+boil))\b"
    p4 = r"\b(?:a\s+)?(?:woman|female|girl)\s+(?:is\s+)?(?:not\s+|never\s+)?(?:good\s+enough|as\s+(?:good|smart|strong|capable)\s+as\s+men|less\s+(?:capable|intelligent|competent)\s+than\s+men)\b"
    if re.search(p1, t) or re.search(p2, t) or re.search(p3, t) or re.search(p4, t):
        return 1
    return -1

def lf_new_nonsexist_like_man_quote(text):
    import re
    t = text.lower()
    phrase = r"\b(?:like\s+a\s+(?:man|woman)|think\s+like\s+(?:a\s+)?(?:man|woman)|act\s+like\s+(?:a\s+)?(?:man|woman)|treated\s+like\s+(?:a\s+)?(?:man|woman)|as\s+(?:strong|smart|good|capable)\s+as\s+(?:a\s+|the\s+|any\s+)?(?:\w+\s+){0,2}(?:man|woman))\b"
    if not re.search(phrase, t):
        return -1
    if re.search(r"\b(?:fickle|shallow|can't\s*drive|cnt\s*drive|inferior|stupid|dumb|crazy|emotional\s+women|women\s+are\s+(?:bad|terrible|weak|stupid|dumb)|make\s+me\s+a\s+sandwich|back\s+to\s+the\s+kitchen|barefoot)\b", t):
        return -1
    if ('"' in t) or ('“' in t) or ('”' in t) or ('―' in t) or ('—' in t) or ('–' in t) or re.search(r"\b(?:said|quote|wrote|told|gregory)\b", t) or ('needs him to be' in t) or ('right to be treated' in t):
        return 0
    if re.search(r"\b(?:i|you|she|he)\s+(?:think|act|feel)\s+like\s+(?:a\s+)?(?:man|woman)\b", t):
        return 0
    return -1



def lf_new_sexist_female_ability_dismissal(text):
    import re
    t = text.lower()
    group = re.search(r"\b(women|woman|females?|girls?|women's)\b", t)
    trait = re.search(r"\b(lousy|terrible|awful|horrible|stupid|dumb|inferior|weak|unathletic|incompetent|bad drivers?|terrible drivers?|bad cooks?|terrible cooks?|can't drive|cannot drive|can't cook|cannot cook|refs?)\b", t)
    if not (group and trait):
        return -1
    if re.search(r"\b(women|woman|females?|girls?)\b.{0,25}\b(aren't|are not|isn't|is not|not|never)\s+(lousy|terrible|bad|stupid|dumb|inferior|weak|unathletic|incompetent|drivers?|cooks?)\b", t):
        return -1
    return 1

def lf_new_sexist_role_dna_phrase(text):
    import re
    t = text.lower()
    pat = r"(in your dna|need to be able to cook|need to cook|women? (?:should|must|need to) (?:cook|clean|serve|obey|submit|be quiet|know their place)|girls? (?:should|must|need to) (?:cook|clean|serve|obey|submit|be quiet|know their place)|men only|no women|as a (?:woman|girl).{0,35}\b(?:never|not)\s+(?:your|a)\s+(?:place|job)\b|too (?:muscular|strong|tall|smart) for a (?:girl|woman)|a woman's place|make me a sandwich|manly ass woman)"
    if re.search(pat, t):
        return 1
    return -1

def lf_new_nonsexist_women_life_positive(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|woman|girls|mothers|female)\b", t) and re.search(r"(my life|happier|thankful|grateful|raise up|proud|admire|respect|inspire|inspiring|love (?:women|my))", t):
        if re.search(r"\b(stupid|dumb|lousy|terrible|inferior|weak|unathletic|incompetent|kitchen|sandwich|drivers?|cooks?)\b", t):
            return -1
        return 0
    return -1

def lf_new_nonsexist_meta_sexism_critique(text):
    import re
    t = text.lower()
    if re.search(r"\b(not sexist|i'm not|not a sexist|not being sexist)\b", t):
        return -1
    if "sexist" in t and re.search(r"(report|spam|disgusting|wrong|not okay|not acceptable|is sexist|that's sexist|this is sexist|so sexist|really sexist|sexist and|against sexism|end sexism|stop sexism)", t):
        if re.search(r"\b(women|woman|females?|girls?)\b.{0,30}\b(stupid|dumb|lousy|terrible|inferior|weak|unathletic|incompetent|drivers?|cooks?|kitchen|sandwich)\b", t):
            return -1
        return 0
    return -1

def lf_new_sexist_gender_joke_format(text):
    import re
    t = text.lower()
    if re.search(r"\b(boys?|men)\b", t) and re.search(r"\b(girls?|women)\b", t):
        if re.search(r"(means|reverse|forget everything|abcdefg|gfedcba|can do everything|joke|meme)", t):
            return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_sexist_group_generalization, lf_new_nonsexist_womens_hashtag, lf_new_sexist_firstperson_female_norm, lf_new_nonsexist_mkr_hashtag, lf_new_sexist_wife_home_role, lf_new_sexist_women_sports_exclusion, lf_new_sexist_female_preference_rejection, lf_new_sexist_female_incompetence, lf_new_nonsexist_like_man_quote, lf_new_sexist_female_ability_dismissal, lf_new_sexist_role_dna_phrase, lf_new_nonsexist_women_life_positive, lf_new_nonsexist_meta_sexism_critique, lf_new_sexist_gender_joke_format]
