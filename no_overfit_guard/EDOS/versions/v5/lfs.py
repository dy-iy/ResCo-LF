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




def lf_new_news_citation_neutral_0(text):
    import re
    t = text.lower().strip()
    if not t:
        return -1
    slurs = ('bitch','cunt','whore','slut','skank','wench','hag','pussy','thot','hoe','fucking woman','fuck off','miserable existence','dick that','nasty bastard')
    if any(s in t for s in slurs):
        return -1
    if re.search(r'\b(?:b\*+ch|b\*+tch|c\*+nt|wh\*+re|sl\*+t)\b', t):
        return -1
    derog = ('nasty women','women are creepy','women are inferior','women are objects','women are property','stupid woman','disgusting woman','cat food')
    if any(s in t for s in derog):
        return -1
    if re.search(r'\b(?:women|woman|girls|females)\b[^.!?\n]{0,30}\b(?:are|is|were|deserve|deserves)\b[^.!?\n]{0,25}\b(?:stupid|ugly|inferior|mentally ill|creepy|disgusting|objects?|property|slaves?|holes?|animals?|children|trash|garbage|worthless|evil|nasty)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls|females)\b[^.!?\n]{0,25}\bdeserves?\b', t):
        return -1
    if re.search(r'\b(?:irrational|emotional|hysterical|inferior|stupid|dumb|bad|weak|nasty|toxic)\b[^.!?\n]{0,20}\b(?:female|women|woman)\b[^.!?\n]{0,15}\b(?:behavior|nature|thinking|logic|brain)\b', t):
        return -1
    if re.search(r'#?(?:female|woman|women)\s*nature\b', t):
        return -1
    if re.search(r'\b(?:ignore|avoid|exclude|dismiss|silence)\s+(?:all\s+)?(?:women|girls|females)\b', t):
        return -1
    if re.search(r'\b(?:she|her|women|woman|girls?)\b[^.!?\n]{0,30}\b(?:should|deserves?|must|needs?)\b[^.!?\n]{0,20}\b(?:be stoned|be raped|be killed|be beaten|die|shut up|be burned|stoned)\b', t):
        return -1
    if re.search(r"\b(?:it'?s|it is)\s+(?:a\s+)?woman\b(?!'s)", t) and t.count('woman') > 1:
        return -1
    neutral = ('[url]','http://','https://','www.','breaking:','report:','according to','said that','news','article','citation','#citation')
    if any(s in t for s in neutral):
        return 0
    return -1

def lf_new_women_negative_predicate_1(text):
    import re
    t = text.lower()
    if re.search(r'\b(women|woman|girls|females)\b.{0,30}\b(are|is|be|were|seems?|looks?)\b.{0,20}\b(creepy|inferior|stupid|dumb|disgusting|garbage|trash|objects?|property|tools?|crazy|hysterical|worthless|useless|weak|nasty|evil|subhuman|animals?|miserable)\b', t):
        return 1
    return -1

def lf_new_sexual_degradation_1(text):
    import re
    t = text.lower()
    pats = (r'\b(women|woman|girls|females)\b.{0,25}\b(are|is|were|be)\b.{0,15}\b(sex objects|objects|property|possessions|toys|whores|sluts|bitches|pussies|baby machines|breeding machines)\b', r'\b(women|woman|girls)\b.{0,25}\b(only good for|exist for|were made for)\b.{0,25}\b(sex|fucking|pleasing men|breeding|babies)\b', r'\b(show me a|behind every|find me a)\b.{0,40}\b(successful|smart|strong|powerful)\b.{0,20}\bwoman\b.{0,70}\b(dick|cock|suck|fuck|whore|slut)\b')
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_neutral_question_0(text):
    import re
    t = text.lower().strip()
    if '?' not in t:
        return -1
    if re.search(r'\b(bitch|cunt|whore|slut|pussy|rape|kill|beat|choke|strangle|punch|stupid|dumb|inferior|nasty|hag|wench|emotional|crazy|hysterical|irrational|weak|worthless|disgusting|horrible|awful|terrible)\b', t):
        return -1
    if not re.search(r'\b(women|woman|girls|girl|female|females|men|man)\b', t):
        return -1
    if re.search(r'\b(why do you|do you think|what do you mean|how do you|is it|are they|can you explain|could you|does anyone|what is|what.?s)\b', t):
        if re.search(r'\b(all|every|most)\s+(women|girls)\s+(are|just|only)\b', t):
            return -1
        return 0
    if len(t) < 80 and not re.search(r'\b(hate|bad|wrong|inferior|shouldn.?t)\b', t):
        return 0
    return -1

def lf_new_misogynist_hostility_1(text):
    import re
    t = text.lower()
    female = r'(?:woman|women|girl|girls|female|females|bitch|whore|slut|cunt|wench)'
    hostile = r'(?:shut up|get out|fuck off|go away|kill|beat|rape|choke|strangle|punch|hit|rope|hang|burn|stab|die)'
    if re.search(r'\b(?:you|she|her|that|this|the)\b.{0,25}\b' + female + r'\b.{0,30}\b' + hostile + r'\b', t):
        return 1
    if re.search(r'\b' + female + r'\b.{0,30}\b(?:needs?|should|deserves?|must)\b.{0,30}\b(?:rope|die|be beaten|be killed|be raped|shut up|get out)\b', t):
        return 1
    if re.search(r'\b(?:kill|beat|rape|choke|strangle|punch|hit)\s+(?:all\s+)?(?:women|girls|females|her)\b', t):
        return 1
    return -1

def lf_new_gender_stereotype_1(text):
    import re
    t = text.lower()
    pats = [
        r'\b(typical|classic|such a|just a)\s+(woman|female|girl)\b',
        r'\b(woman|girl|female)\s+(driver|logic|brain|moment|thing)\b',
        r'\b(like a|as a|just like)\s+(woman|girl|female)\b.{0,30}\b(drive|think|cry|complain|shop|clean|kitchen)\b',
        r'\b(women|girls)\s+(belong|should stay|should be)\b.{0,30}\b(kitchen|home|barefoot|pregnant|quiet|seen|heard)\b',
        r'\b(female|woman)\s+(inferior|weak|emotional|hysterical|irrational|stupid|dumb)\b',
        r'\b(women|girls)\s+(are|r)\s+(too|so)\s+(emotional|weak|stupid|dumb|crazy|hysterical|irrational)\b',
        r'\b(woman|girl)\s+(can.?t|cannot|can not)\s+(drive|think|lead|do math|be a leader|be rational)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_women_generalization_1(text):
    import re
    t = text.lower()
    if re.search(r'\b(all|every|most)\s+(women|girls|females)\b.{0,35}\b(are|is)\b.{0,45}\b(stupid|inferior|emotional|crazy|objects?|property|whores?|sluts?|escorts?|good for nothing|too\s+\w+\s+to|can.?t|can not|shouldn.?t)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|r)\s+(all\s+|just\s+|only\s+)?(objects?|property|inferior|stupid|crazy|too emotional|whores?|sluts?|escorts?|good for nothing)\b', t):
        return 1
    if re.search(r'\b(women|girls)\s+(can.?t|can not|cannot|shouldn.?t|should not|don.?t|do not)\s+(think|drive|lead|work|vote|be in charge|do math|be leaders?|be rational)\b', t):
        return 1
    return -1



def lf_add_sexual_objectification_1(text):
    import re
    t = text.lower()
    pats = [
        r"\bwomen\s+(?:are|r)\s+(?:just\s+|only\s+|simply\s+)?(?:objects|toys|property|possessions|sex\s+objects|holes|breeding\s+machines|baby\s+machines|for\s+(?:sex|breeding|men|use|pleasure))\b",
        r"\b(?:a\s+)?woman'?s\s+(?:place|job|role|duty)\s+(?:is\s+)?(?:in\s+the\s+kitchen|at\s+home|to\s+(?:serve|obey|cook|clean))\b",
        r"\b(?:get|go|stay)\s+back\s+(?:in|to)\s+the\s+kitchen\b",
        r"\bmake\s+(?:me\s+|us\s+)?a\s+sandwich\b",
        r"\bshe'?s\s+just\s+(?:a\s+)?(?:used\s+goods|damaged\s+goods|hole|cum\s?dumpster|roastie|breeder|breeding\s+stock|sex\s+toy|object)\b",
        r"\b(?:roastie|roasties|femoid|femoids|cum\s?dumpster|breeding\s+stock|used\s+goods|damaged\s+goods)\b",
        r"\bfuck\s+(?:women|females)\b",
        r"\bwomen\s+(?:should|need\s+to)\s+(?:just\s+)?(?:obey|serve|submit|shut\s+up|know\s+their\s+place)\b",
        r"\bknow\s+(?:her|your|their)\s+place\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    if re.search(r"\bhit\s+the\s+wall\b", t) and re.search(r"\b(?:she|her|women|girl|girls|female)\b", t):
        return 1
    return -1

def lf_add_gender_hostility_stereotype_1(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:she|her)\s+(?:was\s+)?(?:asking|begging)\s+for\s+it\b", t):
        return 1
    if re.search(r"\b(?:she|they|women|girls?)\s+deserved\s+(?:it|to\s+be\s+(?:hit|slapped|raped|beaten|hurt))\b", t):
        return 1
    if re.search(r"\bno\s+means\s+(?:yes|maybe|try\s+harder|keep\s+trying)\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:want|like|love|enjoy|need)\s+(?:to\s+be\s+)?(?:raped|abused|dominated|hit|beaten|slapped|controlled|owned)\b", t):
        return 1
    if re.search(r"\bequal\s+rights[, ]+equal\s+fights\b", t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:can'?t|cannot|can\s+not|don'?t|shouldn'?t|should\s+not)\s+(?:drive|think|vote|work|lead|be\s+leaders?|handle|understand|reason)\b", t):
        return 1
    if re.search(r"\b(?:stupid|dumb|idiotic|ugly|fat|ignorant|psycho|crazy|worthless)\s+(?:girl|girls|woman|women|female|females|chick|chicks|blonde|blondes|broad)\b", t):
        return 1
    if re.search(r"\b(?:shut\s+up|shut\s+your\s+mouth)[, ]+(?:woman|girl|lady|bitch)\b", t):
        return 1
    if re.search(r"\b(?:she'?s|she\s+is|women\s+are|girls\s+are|you'?re|you\s+are)\b[^.!?]{0,30}\b(?:on\s+(?:her|your|their)\s+period|pms|hormonal|hysterical)\b", t):
        return 1
    return -1

def lf_add_positive_female_mention_0(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bitch(?:es|y)?|cunts?|whores?|sluts?|thots?|skanks?|femoids?|roasties?)\b", t):
        return -1
    if re.search(r"\b(?:women|girls|females)\s+(?:are|is|r|always|only|never|think|believe|should|belong|can't|cannot|must|need|deserve|serve|shut|exist)\b", t):
        return -1
    if re.search(r"\b(?:fuck(?:ed|ing|s)?|sex(?:ual|y|ism)?|porn|nude|naked|doggy|blowjob|rape(?:d)?|molest|shit|asshole|bastard|scum|trash|garbage|stupid|dumb|idiot|moron|chauvinist|misogyn\w*|objectif\w*|degrad\w*|humiliat\w*|talk\s+shit|piece\s+of\s+shit|peice\s+of\s+shit|kitchen|sandwich|barefoot|pregnan\w*)\b", t):
        return -1
    if re.search(r"\b(?:i'?m|i\s+am)\s+(?:a\s+|an\s+)?(?:woman|girl|female|lady|mom|mother|wife)\b|\b(?:woman|female|girl|lady)\s+here\b|\bas\s+a\s+(?:woman|girl|female|mother|mom|wife)\b|\bshe/her\b", t):
        return 0
    if re.search(r"\b(?:she'?s|she\s+is)\s+(?:like\s+|so\s+|very\s+|such\s+|really\s+)?(?:a\s+)?(?:happy|smart|nice|pretty|beautiful|funny|kind|awesome|amazing|talented|cute|lovely|good|great|strong|sweet)\b", t):
        return 0
    if re.search(r"\bi\s+(?:love|like|respect|admire|appreciate)\s+(?:her|women|every\s+woman|all\s+women|she)\b", t):
        return 0
    return -1

def lf_add_group_neg_stereotype_1(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:women|girls|females|chicks)\s+(?:are|is|r)\s+(?:not|never|n'?t)\b", t):
        return -1
    g = r"\b(?:all\s+|most\s+|these\s+|typical\s+|modern\s+|99\s*%\s*of\s+|some\s+)?(?:women|girls|females|chicks)"
    adv = r"(?:\s+(?:are|is|r|be))?(?:\s+(?:just|so|all|too|really|very|totally|always|naturally|basically|as|such))*\s+"
    neg = r"(?:shallow|crazy|insane|emotional|irrational|illogical|stupid|dumb|ignorant|manipulative|hysterical|lazy|weak|inferior|worthless|useless|moody|dramatic|entitled|spoiled|hypocritical|delusional|insecure|objects|property|possessions|toys|slaves|gold[- ]?diggers?|nasty|evil)\b"
    if re.search(g + adv + neg, t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:also\s+)?(?:only\s+)?(?:want|care\s+about|need|chase|go\s+for)\s+(?:men\s+with|money|attention|cock|dick|status|chad|rich|top\s+\d+\s*%|the\s+top\s+\d+\s*%)", t):
        return 1
    if re.search(r"\b(?:women|girls|females)\s+(?:always|never)\s+\w+\b[^.!?]{0,40}\b(?:stupid|crazy|drama|dramatic|emotional|wrong|shallow|attention|money|cheat|lie|bad|worse)\b", t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_new_news_citation_neutral_0, lf_new_women_negative_predicate_1, lf_new_sexual_degradation_1, lf_new_neutral_question_0, lf_new_misogynist_hostility_1, lf_new_gender_stereotype_1, lf_new_women_generalization_1, lf_add_sexual_objectification_1, lf_add_gender_hostility_stereotype_1, lf_add_positive_female_mention_0, lf_add_group_neg_stereotype_1]
