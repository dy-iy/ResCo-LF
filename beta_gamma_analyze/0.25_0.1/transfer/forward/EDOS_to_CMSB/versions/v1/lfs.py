"""EDOS 冷启动规则。围绕对女性的态度和表达投票，歧义时弃权。"""

ABSTAIN = -1


def lf_sexist_generalization(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:not all|aren't|are not|isn't true|sexist to|wrong to|stop saying|don't think)\b", text
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\b[^.!?\n]{0,30}\b"
        r"(?:inferior|stupid|irrational|worthless|incompetent|too emotional|"
        r"dumb|useless|entitled|manipulative|liars|gold diggers|hysterical)\b"
        r"|\b(?:women|females|girls)\b[^.!?\n]{0,28}\b(?:only|just|all they)\s+"
        r"(?:want|care about|look for|value)\s+(?:money|attention|status|rich men)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_sexist_gender_roles(text):
    """限制女性角色，或将女性当作物品或工具。"""
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:sexist|misogyn\w*|wrong to|stop saying|used to believe)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:women|girls|females)\b[^.!?\n]{0,16}\b(?:belong in (?:the )?kitchen|"
        r"should (?:stay (?:at home|in the kitchen)|be housewives)|"
        r"(?:only|just) good for (?:sex|cooking|breeding)|(?:should|need to) know their place)\b"
        r"|\b(?:women|wives|a woman)\b[^.!?\n]{0,25}\b"
        r"(?:should|must|need to|are supposed to|were made to)\s+(?:cook|clean|raise (?:the )?kids|stay home)\b"
        r"|\b(?:a woman's|women's|her) (?:place|only job) is (?:in the kitchen|at home|to cook)\b"
        r"|\b(?:women|wives|a woman)\b[^.!?\n]{0,18}\b(?:must|should|need to|are supposed to)\s+"
        r"(?:stay submissive|be submissive|be obedient|obey (?:men|their husbands)|submit to men)\b"
        r"|\b(?:get|go) back (?:in|to) (?:the|your) kitchen\b"
        r"|\b(?:women|females|girls|a woman)\b[^.!?\n]{0,32}\b"
        r"(?:are (?:just |nothing but )?(?:objects|property)|only useful for|"
        r"only good for (?:sex|breeding)|(?:used|damaged) goods|hit the wall)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_sexist_exclusion(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:disagree|ridiculous|sexist|wrong to|used to think)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\s+(?:(?:really|just|simply)\s+)?"
        r"(?:should not|shouldn't|must not|mustn't|cannot|can't)\s+"
        r"(?:vote|work outside (?:the |their )?home|lead|hold office|make decisions|"
        r"have rights|be (?:leaders|allowed to vote))\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_not_sexist_equal_rights(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|never|obviously not)\s+(?:think|believe|agree|support)\b", text):
        return ABSTAIN
    if re.search(
        r"\bwomen\s+(?:deserve|should have|have)\s+(?:equal|(?:exactly )?the same)\s+"
        r"(?:rights|opportunities|pay)\b"
        r"|\b(?:i (?:fully )?support gender equality|women and men (?:are|should be treated as) equal)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_condemnation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:stop (?:blaming|harassing|abusing|hating) women|"
        r"(?:misogyny|sexism) is (?:wrong|unacceptable)|"
        r"women are not inferior|(?:that's|that is|this is) (?:blatantly )?(?:misogynistic|sexist)|"
        r"nothing justifies (?:sexual harassment|abusing women))\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_individual_praise(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:but|except|despite|for a woman|for a girl)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:she (?:is|was)|she's|her work is)\s+(?:(?:a|an|very|really)\s+)?"
        r"(?:great|talented|excellent|brilliant|amazing|intelligent|smart|capable|successful)\b"
        r"|\bshe (?:did|does) (?:a|an) (?:great|excellent|amazing) job\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_gender_slurs(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|do not call|stop calling|not all|misogynistic|sexist|he said|she said)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:femoids?|roasties|thots?)\b", text):
        return 1
    if re.search(r"\b(?:women|females|girls|she|her)\b[^.!?\n]{0,45}\b(?:bitches|whores|sluts)\b", text):
        return 1
    return ABSTAIN


def lf_not_sexist_neutral_conversation(text):
    """短求证问题或简单回应，出现性别或攻击线索时弃权。"""
    import re

    text = text.strip().lower().replace("’", "'")
    if re.search(
        r"\b(?:women|woman|girls|girl|females?|wives|wife|she|her|"
        r"sex(?:ist|ism)?|misogyn\w*|femin\w*|bitch\w*|slut\w*|whore\w*|"
        r"stupid|dumb|idiot\w*|hate)\b",
        text,
    ):
        return ABSTAIN
    if len(text) > 180:
        return ABSTAIN
    if re.search(
        r"(?:^|[.!?]\s+)(?:what|why|how|where|when|who|which|can|could|do|does|did|"
        r"is|are|have|has|would|will)\b[^.?!\n]{4,120}\?$",
        text,
    ) or re.fullmatch(
        r"(?:thanks|thank you|good point|i see what you mean|that makes sense)"
        r"(?:\s+(?:a lot|for (?:sharing|explaining|clarifying)))?[.!]?"
        r"|(?:i|we)\s+(?:think|guess|hope|remember|prefer)\b[^.?!\n]{10,65}[.!]?",
        text,
    ):
        return 0
    if re.search(
        r"\b(?:read|watched|played|listened to|enjoyed|recommend)\b[^.!?\n]{0,26}"
        r"\b(?:book|article|movie|film|game|song|podcast|video)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_targeted_insult(text):
    """直接对女性或第二人称使用具有性别指向的辱称。"""
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:don't call|do not call|stop calling|you can't call|sexist|misogyn\w*|he said|she said)\b",
        text,
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:she(?:'s| is)|(?:that|this) (?:woman|girl) is)\s+"
        r"(?:(?:a|the|such|just|fucking|stupid|crazy|little|dumb)\s+){0,4}"
        r"(?:bitch|cunt|slut|whore|thot)\b"
        r"|\byou\s+(?:(?:are|a|such|fucking|stupid|little)\s+){0,4}(?:slut|whore|thot)\b",
        text,
    ):
        return 1
    return ABSTAIN




def lf_not_sexist_url_gender_no_insult(text):
    import re
    t = text.lower()
    if not re.search(r'https?://|\[url\]|\burl\b', t):
        return -1
    slur = r'\b(?:bitch(?:es)?|cunt(?:s)?|whore(?:s)?|slut(?:s)?|pussy|skank|thot|hoes?|wench(?:es)?|hag(?:s)?|feminazi|femoid|bastard|dick|fuck|shit|shrews?|hooker(?:s)?|slag(?:s)?|harlot(?:s)?|tramp(?:s)?|bimbo(?:s)?|gold\s?digger(?:s)?|n[i1]gg(?:er|a)(?:s)?|retard(?:ed|s)?)\b|\b(?:b[*@x]+ch|c[*@x]+nt|wh[*@x]+re|sl[*@x]+t|p[*@x]+ssy)\b'
    if re.search(slur, t):
        return -1
    if re.search(r'\b(?:paper\s+bag|brown\s+bag)\b', t) and re.search(r'\b(?:her|she|women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:don.t|do\s+not|never)\s+believe\s+(?:what\s+)?(?:women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?|they)\b[^\n]{0,80}\b(?:love|enjoy|want)\b[^\n]{0,50}\b(?:oppress(?:ed|ion)?|dominat(?:ed|ion)?|abuse|virtue\s+signal(?:ing)?)\b', t) and re.search(r'\b(?:women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:it.s|she.s|and)\s+(?:just\s+|only\s+)?a\s+woman\b', t) and '!' in text:
        return -1
    if re.search(r'\b(?:her|she|wife.s|woman.s|women.s)\b[^\n]{0,20}\b(?:vagina|vulva|uterus|womb)\b', t) and not re.search(r'\b(?:health|medical|doctor|cancer|symptom|treatment|disease)\b', t):
        return -1
    derog = r'(?:nasty|stupid|ugly|dumb|inferior|dirty|disgusting|irrational|emotional|hysterical|worst|bad|terrible|awful|useless|crazy|mentally ill|incompetent|evil|manipulative|liars?|lying|hypocritical|entitled|selfish|privileged)'
    if re.search(r'\b' + derog + r'\b[^\n]{0,50}\b(?:women|woman|girls?|females?|she|her|ladies|lady|wife)\b|\b(?:women|woman|girls?|females?|she|her|ladies|lady|wife)\b[^\n]{0,50}\b' + derog + r'\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\b[^\n]{0,25}\b(?:are|is|r|re)\b[^\n]{0,25}\b(?:all\s+)?(?:creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|mentally ill|children|the worst|bad|dirty|disgusting|evil|manipulative|liars?|hypocrites?)\b', t):
        return -1
    if re.search(r'\b(?:ignore|avoid|exclude|dismiss|disregard|shut out)\b[^\n]{0,35}\b(?:women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girl|girls|female|females|she|her|lady|ladies|wife)\b', t):
        return 0
    return -1

def lf_sexist_derogatory_female_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(wench|harpy|shrew|skank|thot|hoe|hag|feminazi|femoid|roastie|landwhale|gold\s*digger|basic\s*bitch|old\s*hag|nasty\s+(woman|women|girl|bitch)|stupid\s+(woman|women|girl|bitch)|ugly\s+(woman|women|girl|bitch))\b', t):
        return 1
    return -1

def lf_not_sexist_supportive_lexicon(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girl|girls|female|she|her|lady|ladies|wife|mother|daughter)\b', t):
        return -1
    slurs = ['bitch','cunt','whore','slut','pussy','skank','thot','hoe','wench','hag','feminazi','femoid','roastie','bastard','dick','fuck','shit']
    if any(s in t for s in slurs):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    pos = ['thank','thanks','great','good point','well said','agree','respect','support','equal right','womens rights','strong women','love this','best','news','article','report','true','exactly','appreciate','kudos','congrat','yes']
    pc = sum(1 for p in pos if p in t)
    if pc >= 2:
        return 0
    return -1

def lf_not_sexist_citation_context(text):
    import re
    t = text.lower()
    if not re.search(r'#citation|according to|study|research|survey|report|article|news', t):
        return -1
    if re.search(r'\b(bitch|cunt|whore|slut|pussy|skank|thot|hoe|wench|hag|feminazi|femoid|bastard|dick|fuck|shit|nasty)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sexist_slur_targeted_gender(text):
    import re
    t = text.lower()
    slur = r'(?:bitch|bitches|cunt|cunts|whore|whores|slut|sluts|skank|pussy|thot|hoe)'
    cite = r'\b(?:not|never|don.t|do\s+not|shouldn.t|should\s+not|isn.t|is\s+not|wrong|calling|call(?:ed)?\s+(?:a\s+)?(?:woman|her|women|girl|girls?)\s+a)\b'
    pats = [
        r'\b(?:she|her|herself|woman|women|girl|girls|female|females|you|this|that|such\s+a|what\s+a|like\s+a|stupid|dumb|fucking|miserable|filthy|dirty|ugly)\b[^.!?]{0,25}\b' + slur + r'\b',
        r'\b' + slur + r'\b[^.!?]{0,25}\b(?:face|needs|should|deserves|like\s+(?:her|you|that)|woman|girl|female)\b',
        r'\b' + slur + r'\s+(?:face|ass|bag|head)\b',
    ]
    for p in pats:
        m = re.search(p, t)
        if m:
            seg = t[max(0, m.start() - 25): m.end() + 10]
            if re.search(cite, seg):
                continue
            return 1
    return -1

def lf_sexist_women_derog_generalization(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:bitch|cunt|whore|slut|skank|pussy|thot)\b', t):
        return -1
    subj = r'(?:all\s+|every\s+)?(?:women|females|girls|chicks)\b'
    derog = (r'(?:shallow|crazy|stupid|inferior|insane|emotional|irrational|dishonest|manipulative|'
             r'objects?|property|disposable|creepy|worthless|good\s+for\s+nothing|'
             r'less\s+than\s+(?:men|human)|belong\s+(?:in\s+the\s+kitchen|on\s+a\s+cross)|'
             r'only\s+(?:want|need|exist\s+for|care\s+about)|just\s+(?:want|need)|'
             r'don.t\s+know\s+what\s+they\s+want|can.t\s+(?:drive|think|reason)|'
             r'are\s+all\s+the\s+same|want\s+to\s+be\s+(?:models?|objects?))')
    neg = r'\b(?:not|never|no)\b'
    m = re.search(subj + r'[^.!?]{0,40}\b' + derog, t)
    if m:
        seg = t[max(0, m.start() - 15): m.end() + 10]
        if not re.search(neg, seg):
            return 1
    m2 = re.search(r'\b(?:everything|anything)\s+(?:women|females|girls)\s+(?:do|say|want|think)\b[^.!?]{0,30}\b(?:sexist|wrong|stupid|bad|shallow|terrible|disgusting|awful)', t)
    if m2:
        seg2 = t[max(0, m2.start() - 15): m2.end() + 10]
        if not re.search(r'\b(?:not|never|no|wrong\s+to\s+say|claim)\b', seg2):
            return 1
    if re.search(r'\b(?:women|females|girls)\s+(?:are|is)\s+(?:so\s+|just\s+|all\s+|simply\s+)?(?:shallow|crazy|stupid|inferior|objects?|disposable|creepy|worthless|good\s+for\s+nothing)\b', t):
        return 1
    return -1

def lf_not_sexist_personal_gender_stance(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:bitch|cunt|whore|slut|skank|pussy|thot)\b', t):
        return -1
    if re.search(r'\b(?:women|females|girls|she|her)\b[^.!?]{0,30}\b(?:are\s+(?:so\s+|just\s+|all\s+)?(?:stupid|crazy|shallow|inferior|objects?|disposable|worthless|good\s+for\s+nothing)|should\s+be\s+(?:raped|beaten|killed)|belong\s+(?:in\s+the\s+kitchen|on\s+a\s+cross)|only\s+(?:want|need|exist\s+for)|don.t\s+know\s+what\s+they\s+want)\b', t):
        return -1
    if re.search(r'\b(?:hate|stupid|idiot|ugly|inferior|crazy|insane|useless|incompetent|kill|killed|rape|raped|beat|beaten|slap|punch|trash|garbage|disgusting|worthless|die|dead|whore)\b', t):
        return -1
    if re.search(r'\b(?:know\s+your\s+place|stay\s+in\s+your\s+place|shut\s+up)\b', t):
        return -1
    personal = r'\b(?:when\s+i\s+was\s+a\s+(?:girl|woman|young\s+woman)|as\s+a\s+(?:woman|girl|female|mother|mom|wife)|i\s+(?:respect|love|support|admire|appreciate|trust|cherish)\s+(?:all\s+|every\s+)?(?:women|woman|girls|my\s+(?:mom|mother|wife|daughter|sister|grandmother))|every\s+woman\s+(?:deserves|should|has\s+the\s+right)|women\s+deserve\s+(?:respect|rights|equality)|(?:my|our)\s+(?:mom|mother|wife|sister|daughter)\s+(?:is|was|does|works|taught|deserves))\b'
    if re.search(personal, t):
        return 0
    if len(t) < 90 and re.search(r'\b(?:i\s+agree|good\s+point|fair\s+enough|that.s\s+(?:true|right|fair)|you.re\s+right|well\s+said|i\s+understand)\b', t):
        return 0
    return -1

def lf_sexist_dehumanize_violence(text):
    import re
    t = text.lower()
    neg = r'\b(?:not|never|no|isn.t|aren.t|shouldn.t|should\s+not|don.t)\b'
    cite = r'\b(?:bible|scripture|quran|verse|according\s+to|claim(?:s|ed)?|accus(?:e|ed|ing)|alleg(?:e|ed|ing)|report(?:s|ed|ing)?|news|article|police|jailed|arrested|convicted|charged|court|trial|investigation)\b'
    news = r'\b(?:broke\s+into|police|jailed|arrested|convicted|charged|court|trial|murder(?:ed)?|killed|body|investigation|reported)\b'
    pats = [
        r'\b(?:women|females|girls)\b[^.!?]{0,35}\b(?:cat\s+food|meat|animals?|property|breeding\s+stock|disposable|subhuman|less\s+than\s+human)\b',
        r'\b(?:women|females|girls)\b[^.!?]{0,25}\bas\s+objects?\b',
        r'\b(?:women|females|girls|she|her)\b[^.!?]{0,35}\b(?:should\s+be\s+(?:beaten|raped|killed|hit|slapped)|deserves?\s+to\s+(?:die|be\s+(?:raped|beaten|killed))|belongs?\s+on\s+a\s+cross|worthless)\b',
        r'\brope\s+around\s+(?:her|their|a\s+woman.s)\s+neck\b',
        r'\b(?:rape|beat|kill|slap|punch|choke)\s+(?:her|a\s+woman|women|girls|females)\b',
        r'\b(?:women|females|girls)\s+(?:belong|should\s+stay|should\s+be\s+kept)\s+(?:in\s+the\s+kitchen|at\s+home|barefoot|in\s+their\s+place)\b',
    ]
    for i, p in enumerate(pats):
        m = re.search(p, t)
        if m:
            seg = t[max(0, m.start() - 20): m.end() + 10]
            if re.search(neg, seg):
                continue
            if re.search(cite, t[max(0, m.start() - 80): m.end() + 40]):
                continue
            if i == 4 and re.search(news, t):
                continue
            return 1
    return -1



def lf_sexist_women_overgeneralization(text):
    import re
    t = text.lower()
    if re.search(r'\bnot\s+all\s+(women|woman|girls|females)\b', t):
        return -1
    derog = r'(racist|sluts?|whores?|bitches|cunts?|gold\s*diggers?|inferior|stupid|crazy|emotional|irrational|evil|manipulative|trash|garbage|useless|lazy|dumb|hypocrit\w*|selfish|entitled|vain|shallow|jealous|insane|psycho|liars?|cheaters?)'
    if re.search(r'\b(all|every|most|any)\s+(women|woman|girls|females)\s+(are|is|were|seem|seems|act|acts|be)\s+(all\s+|just\s+|so\s+)?' + derog + r'\b', t):
        return 1
    if re.search(r'\b(women|woman|girls|females)\s+(are|is)\s+(all\s+)?' + derog + r'\b', t):
        return 1
    if re.search(r'\b(all|every|most)\s+(women|woman|girls)\s+(have|has|want|wants|need|needs|expect|expects|care\s+about)\b[^.!?]{0,40}\b(hidden\s+agenda|secret\s+agenda|model|money|free|everything|attention|chad|genetics|status|fame|rich|provider)\b', t):
        return 1
    if re.search(r'\b(women|woman|girls)\s+(always|never|only)\s+(have|want|need|complain|cry|blame|expect|take|use|hate)\b[^.!?]{0,40}\b(hidden\s+agenda|secret\s+agenda|free|everything|attention|money|model|chad|genetics|get\s+away|blame\s+men|hate\s+men)\b', t):
        return 1
    if re.search(r'\b(they|there|their|these|those)\s+(are\s+|is\s+|re\s+)?all\s+(sluts?|whores?|bitches|cunts?|inferior|trash|garbage)\b', t):
        return 1
    return -1

def lf_not_sexist_advice_reassurance(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch|bitches|whore|whores|slut|sluts|cunt|cunts|pussy|pussies|femoid|roastie|stacy)\b', t):
        return -1
    if re.search(r'\b(all\s+women|every\s+woman|women\s+always|women\s+never|inferior|objects?|property|should\s+be\s+(punished|beaten|controlled))\b', t):
        return -1
    pat = r'\b(just\s+go(\s+for\s+it)?|go\s+for\s+it|shoot\s+your\s+shot|ask\s+her\s+out|talk\s+to\s+her|tell\s+her\s+how\s+you\s+feel|you\s+already\s+know\s+her|worst\s+she\s+can\s+say|she\s+rejects?\s+you|if\s+she\s+says\s+no|be\s+yourself|good\s+luck|go\s+talk\s+to\s+her)\b'
    if re.search(pat, t):
        return 0
    return -1

def lf_sexist_ideology_objectification(text):
    import re
    t = text.lower()
    if re.search(r'\b(femoid|femoids|roastie|roasties|pussypass)\b', t):
        return 1
    if re.search(r'\b(?:mgtow|red\s*pill|black\s*pill|manosphere|incel|stacy|stacies|hypergamy|hit\s+the\s+wall)\b', t) and re.search(r'\b(?:women|woman|females?|girls?)\b[^.!?]{0,60}\b(?:are|is|should|must|need\s+to|deserve|worthless|inferior|objects?|property|possessions?|toys?|servants?|submissive|obedient|the\s+problem|get\s+away\s+with|want\s+everything\s+for\s+free)\b', t):
        return 1
    if re.search(r'\b(women|woman|females|girls)\s+(are|is)\s+(just\s+)?(objects|property|possessions|toys|inferior|less\s+than|servants|breeding\s+machines|baby\s+machines)\b', t):
        return 1
    if re.search(r'\b(women|woman|females|girls)\s+(should|must|need\s+to)\s+(be\s+)?(submissive|obedient|serve\s+men|please\s+men|obey\s+men|belong\s+to\s+men|stay\s+(at\s+home|in\s+the\s+kitchen))\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\s+(get\s+away\s+with|get\s+everything\s+for\s+free|want\s+everything\s+for\s+free|are\s+the\s+problem)\b', t):
        return 1
    if re.search(r'\bpunish\s+(the\s+|all\s+)?women\b', t) and re.search(r'\b(get\s+away|being\s+women|existing|crimes\s+they)\b', t):
        return 1
    return -1



def lf_rs_not_sexist_profanity_nogender(text):
    import re
    t = text.lower()
    if not re.search(r"\b(fuck|fucking|shit|shitty|crap|damn|hell|ass|piss|dick|asshole)\b", t):
        return -1
    if re.search(r"\b(woman|women|girl|girls|female|females|she|her|hers|bitch|whore|slut|cunt|pussy|mother|mom|wife|daughter|sister)\b", t):
        return -1
    if len(t.strip()) < 5:
        return -1
    return 0

def lf_rs_sexist_female_morality_policing(text):
    import re
    t = text.lower()
    role = ["good girls", "good girl", "fit mother", "fit wife", "crocodile tears", "female move", "typical female", "classic female", "woman's place", "a woman's place", "know her place", "know their place", "maternal instinct", "women should stay", "women must obey", "women should serve", "women should submit", "women belong in the kitchen", "barefoot and pregnant", "modest woman", "proper lady", "real women"]
    for p in role:
        if p in t:
            return 1
    if re.search(r"\b(women|girls|females)\s+(should|must|need to|are supposed to)\s+(be|stay|serve|obey|submit|dress|cover|remain)\b", t):
        return 1
    if re.search(r"\b(miserable|pathetic|awful|terrible|wretched|disgusting)\b.{0,20}\b(to be a|being a)\s+(woman|female|girl)\b", t):
        return 1
    return -1

def lf_rs_sexist_women_group_generalization(text):
    import re
    t = text.lower()
    if re.search(r"\bnot all (women|girls|females)\b", t):
        return -1
    if re.search(r"\b(not true|stereotype|racist|sexist|wrong|myth|false)\b", t):
        return -1
    if re.search(r"\bmen\b.{0,40}\b(better|superior|smarter|stronger|more logical|more rational)\b.{0,20}\bthan\s+(women|females|girls)\b", t):
        return 1
    if not re.search(r"\b(women|females|girls)\b", t):
        return -1
    neg = ["overvalue", "undervalue", "manipulate", "irrational", "illogical", "inferior", "shallow", "materialistic", "gold digger", "attention seek", "can't think", "cannot think", "can't drive", "think they are perfect", "think they're perfect", "want what other women", "want what others have", "only care", "just want", "all they care", "can't handle", "cannot handle", "need a man", "need men", "property", "crocodile tears"]
    for p in neg:
        if p in t:
            return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_slur_targeted_gender, lf_sexist_women_derog_generalization, lf_not_sexist_personal_gender_stance, lf_sexist_dehumanize_violence, lf_sexist_women_overgeneralization, lf_not_sexist_advice_reassurance, lf_sexist_ideology_objectification, lf_rs_not_sexist_profanity_nogender, lf_rs_sexist_female_morality_policing, lf_rs_sexist_women_group_generalization]
