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
    slurs = ("bitch","cunt","whore","slut","skank","wench","hag","pussy","thot","hoe","fucking woman","fuck off","miserable existence","dick that","nasty bastard")
    if any(s in t for s in slurs):
        return -1
    derog = ("nasty women","women are creepy","women are inferior","women are objects","women are property","stupid woman","disgusting woman","cat food")
    if any(s in t for s in derog):
        return -1
    if re.search(r'\b(women|woman|girls|females)\b[^.!?\n]{0,30}\b(are|is|were|seems?|looks?|they.re|they are)\b\s*(?:so|too|really|very|pretty|kind of|sort of|just|all|such)?\s*(?:the )?(worst|creepy|inferior|stupid|dumb|disgusting|garbage|trash|objects?|property|tools?|crazy|hysterical|worthless|useless|weak|nasty|evil|subhuman|animals?|miserable)\b', t):
        return -1
    if re.search(r'\b(her|his wife)\b[^.!?\n]{0,12}\b(dumbass|stupid|idiot|moron|slut|whore|bitch|vagina|boobs|tits|ass)\b', t):
        return -1
    neutral = ("[url]","http://","https://","www.","breaking:","report:","according to","said that","news","article","citation","#citation")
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



def lf_new_neutral_discourse_0(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:bitch|cunt|whore|slut|pussy|thot|skank|wench|feminazi|roastie|femoid)\w*\b', t):
        return -1
    if re.search(r'\b(?:cum\s*dump|brood\s*mare|baby\s*machine|fuck\s*toy|sex\s*object|piece\s+of\s+meat|kitchen|sandwich|woman\s+moment)\b', t):
        return -1
    if re.search(r'\b(?:fuck\s+off|shut\s+up)\b', t):
        return -1
    if not re.search(r'\b(?:woman|women|girl|girls|men|male|female|gender|sexism|sexist|feminist|incel|she|her)\b', t):
        return -1
    good = ['trump', 'pretty', 'person', 'yes', 'year', 'thanks', 'won\'t', 'best', 'point', 'problem', 'incel', 'ones', 'marketing', 'advertising', 'media', 'society', 'research', 'study']
    hits = 0
    for w in good:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_new_dehumanize_objectify_1(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:cum\s*dump|fuck\s*toy|sex\s*toy|meat\s*puppet|brood\s*mare|breeding\s*machine|baby\s*factory|baby\s*machine|walking\s*womb|sperm\s*receptacle|sex\s*object|piece\s+of\s+(?:meat|ass))\b', t):
        if re.search(r'\b(?:woman|women|girl|girls|female|females|she|her)\b', t):
            return 1
    if re.search(r'\b(?:women|woman|girls|girl|female|females)\s+(?:is|are|become|becomes|treated\s+(?:as|like)|used\s+(?:as|like))\s+[^.!?]{0,25}\b(?:meat|cat\s+food|food|objects?|property|toys?|holes|incubators?|escorts?|whores?|sluts?)\b', t):
        return 1
    if re.search(r'\btreat(?:ed|ing)?\s+(?:women|woman|girls|her)\s+(?:as|like)\s+(?:a\s+)?(?:object|property|toy|meat|sex\s+object|piece\s+of\s+meat)\b', t):
        return 1
    return -1

def lf_new_gendered_target_insult_1(text):
    import re
    t = text.lower()
    adj = r'(?:stupid|dumb|fucking|pathetic|ugly|worthless|clueless|hysterical|emotional|insane|crazy|annoying|typical|little)'
    if re.search(r'\byou\s+(?:are|\'re|re)\s+(?:a\s+|such\s+a\s+|an?\s+)?' + adj + r'\s+(?:woman|girl|female|wench)\b', t):
        return 1
    if re.search(r'\byou\s+' + adj + r'\s+(?:woman|girl|female|wench)\b', t):
        return 1
    if re.search(r'\b(?:shut\s+up|fuck\s+off|go\s+away|get\s+lost)\b[^.!?]{0,25}\b(?:woman|girl|wench|female)\b(?!\'s)', t):
        return 1
    if re.search(r'\btypical\s+(?:woman|female|girl)\b', t):
        return 1
    if re.search(r'\bwhat\s+do\s+you\s+know\s+about\s+(?:women|woman|girls|females?)\b', t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_new_news_citation_neutral_0, lf_new_women_negative_predicate_1, lf_new_sexual_degradation_1, lf_new_neutral_discourse_0, lf_new_dehumanize_objectify_1, lf_new_gendered_target_insult_1]
