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
    if not re.search(r'''https?://|\[url\]|\burl\b''', t):
        return -1
    if re.search(r'''\b(?:bitch(?:es|y)?|cunts?|whores?|sluts?|slutty|puss(?:y|ies)|skank\w*|thots?|hoes?|wench\w*|hag|feminazi\w*|femoids?|bastard\w*|dick\w*|fuck\w*|shit\w*|slag\w*|hookers?|tramps?|bimbos?|harlots?|shrew\w*|harpies?)\b''', t):
        return -1
    if re.search(r'''\bb[\*!\.#@]{1,3}ch|\bsl[\*!\.#@]{1,2}t\b|\bwh[\*!\.#@]{1,2}re\b''', t):
        return -1
    if re.search(r'''\b(?:nasty|stupid|ugly|dumb|inferior|crazy|irrational|emotional|hysterical|disgusting|dirty|filthy|worthless|useless|incompetent|worst)\b[^.!?\n]{0,20}\b(?:women|woman|girls?|females?|she|her)\b''', t):
        return -1
    if re.search(r'''\b(?:women|woman|girls?|females?)\b[^.!?\n]{0,30}\b(?:nasty|stupid|ugly|dumb|inferior|crazy|irrational|emotional|hysterical|disgusting|dirty|filthy|worthless|useless|incompetent|worst|terrible|awful|objects?|property|meat)\b''', t):
        return -1
    if re.search(r'''\b(?:women|woman|girls?|females?)\b[^\n]{0,40}\b(?:they're|they\s+are|she's|she\s+is)\s+(?:the\s+)?worst\b''', t):
        return -1
    if re.search(r'''\b(?:ignore|avoid|disregard|dismiss)\s+(?:women|woman|girls?|females?)\b''', t):
        return -1
    if re.search(r'''\b(?:women|woman|girls?)\s+(?:are|r)\s+(?:all\s+)?(?:so\s+|too\s+|just\s+|kind\s+of\s+|kinda\s+)?(?:creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts)\b''', t):
        return -1
    if re.search(r'''\b(?:women|woman|girl|girls|female|she|her|lady|ladies|wife)\b''', t):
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
    if re.search(r'\b(?:bitch|cunt|whore|slut|pussy|skank|thot|hoe|wench|hag|feminazi|femoid|bastard|dick|fuck|shit|nasty|dumbass|shrew)\b', t):
        return -1
    if re.search(r'\b(?:she|her|women|woman|girls?|females?|ladies|lady)\b[^.!?\n]{0,30}\b(?:dumb|stupid|idiot\w*|moron\w*|ugly|fat|worthless|useless|incompetent|insane|mentally\s+ill|hysterical|crazy|disgusting|trash|garbage|slut\w*|whore\w*)\b', t):
        return -1
    if re.search(r'\b(?:dumb|stupid|idiot\w*|moron\w*|ugly|fat|worthless|useless|incompetent|insane|mentally\s+ill|hysterical|crazy|disgusting)\b[^.!?\n]{0,20}\b(?:women|woman|girls?|females?|she|her|lady|ladies)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+|mentally\s+ill\s+|literally\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|children|ill|subhuman|less\s+than)\b', t):
        return -1
    if re.search(r'\b(?:she|her|women|woman|girls?|females?)\b[^.!?\n]{0,40}\b(?:ston\w*|kill\w*|murder\w*|beat\w*|rape\w*|death|die|hang\w*|burn\w*|shoot\w*)\b', t):
        return -1
    if re.search(r'\b(?:ston\w*|kill\w*|murder\w*|beat\w*|rape\w*|death|hang\w*|burn\w*|shoot\w*)\b[^.!?\n]{0,30}\b(?:women|woman|girls?|females?|she|her)\b', t):
        return -1
    if re.search(r'\b(?:suffrage|women\W?s?\s+vote|female\s+vote|women\s+vot\w*|female\s+suffrage)\b', t):
        return -1
    if re.search(r'[\x22\u201c][^\x22\u201d]{0,120}\b(?:women|girls|females?)\s+(?:want|are|should|need|belong|only)\b[^\x22\u201d]{0,120}[\x22\u201d]', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sexist_generalization_lexicon(text):
    import re
    t = text.lower()
    pats = [
        r"\b(women|females|girls)\s+(are|r)\s+(so\s+|such\s+|just\s+|all\s+|basically\s+|always\s+|typically\s+|also\s+)?(creepy|shallow|stupid|dumb|worthless|inferior|emotional|irrational|crazy|trash|garbage|objects|toys|property|meat|animals|bitches|whores|sluts|pussies|useless|disgusting|nasty|annoying|evil|manipulative|hypergamous|gold\s+diggers|good\s+for\s+nothing|not\s+human|expendable|disposable|a\s+joke|less\s+than\s+(men|human))",
        r"\b(all\s+women|every\s+woman|every\s+girl|all\s+girls)\s+(is|are|does|do|wants?|should|need)\b",
        r"\b(women|girls|females)\s+(only\s+|just\s+)?(want|desire|care\s+about|exist\s+for|are\s+for|belong\s+to|serve)\s+(money|rich|tall|status|attention|free|sex|men|a\s+model|the\s+top|top\s+\d+%)",
        r"\b(everything|anything)\s+women\s+(do|say|want|are)\b",
        r"\bwomen\s+(don'?t|do\s+not|never)\s+know\s+(what\s+they\s+want|anything|better)\b",
        r"\b(women|girls|females)\s+can'?t\s+(drive|think|logic|reason|do\s+anything)\b",
        r"\bwomen\s+belong\s+(in\s+the\s+kitchen|at\s+home|to\s+men)\b",
        r"\bwomen\s+(are\s+)?(all\s+)?the\s+same\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_violence_dehumanization(text):
    import re
    t = text.lower()
    pats = [
        r"\b(kill|fire|eliminate|exterminate|get\s+rid\s+of|remove|destroy)\s+(all\s+)?(women|females|girls)\b",
        r"\b(women|females|girls|she|her)\s+(should|must|need\s+to|needs\s+to|deserve\s+to|deserves\s+to)\s+(be\s+)?(killed|shot|hanged|hung|burned|beaten|raped|strangled|eliminated|exterminated|die|dead)\b",
        r"\b(a\s+)?rope\s+(around|for)\s+(her|their|women'?s?)\s+neck\b",
        r"\b(belong|deserve)\s+(on\s+a\s+cross|in\s+a\s+grave|in\s+the\s+ground|six\s+feet\s+under)\b",
        r"\b(women|girls|females|she|they)\s+(are|is)\s+(just\s+|basically\s+|also\s+)?(cat\s+food|meat|objects|property|toys|expendable|disposable|not\s+human|animals|slaves|tools)\b",
        r"\b(women|girls|females)\s+are\s+(only\s+|just\s+)?(good\s+for|useful\s+for)\s+(sex|cooking|cleaning|childbearing|breeding)\b",
        r"\b(noose|rope)\s+around\s+(her|their)\s+neck\b",
        r"\b(put|send|choke|beat|smack|slap)\s+(her|women|girls|females)\s+(in\s+her\s+place|down|to\s+work|around|sense)\b",
        r"\b(subhuman|less\s+than\s+human|vermin|parasites?)\s+(women|females|girls|she|they)\b",
        r"\b(women|females|girls)\s+(should|must|need\s+to)\s+be\s+(put\s+down|eradicated|wiped\s+out)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_url_neutral_no_slur(text):
    import re
    t = text.lower()
    if not re.search(r'''(https?://|www\.|\[url\]|\burl\b|youtu\.be|\.com/|\.ly/|bit\.ly)''', t):
        return -1
    if re.search(r'''\b(bitch(?:es|y)?|whore(?:s|ish)?|sluts?|slutty|cunts?|puss(?:y|ies)|hoes?|thots?|femoids?|roasties?|landwhales?|skanks?|twats?|slags?|hookers?|tramps?|bimbos?|harlots?|wenches?|shrews?|harpies?)\b''', t):
        return -1
    if re.search(r'''\bb[\*!\.#@]{1,3}ch|\bsl[\*!\.#@]{1,2}t\b|\bwh[\*!\.#@]{1,2}re\b''', t):
        return -1
    if re.search(r'''\b(women|woman|females?|girls?)\b[^.!?\n]{0,40}\b(stupid|dumb|inferior|worthless|objects?|property|emotional|irrational|crazy|incompetent|disposable|worst|terrible|awful|nasty|ugly|the\s+same|alike)\b''', t):
        return -1
    if re.search(r'''\b(women|woman|females?|girls?)\b[^\n]{0,40}\b(they're|they\s+are|she's|she\s+is)\s+(?:the\s+)?worst\b''', t):
        return -1
    if re.search(r'''\b(women|females|girls)\s+(are|r|is)\s+(so\s+|too\s+|all\s+|such\s+|just\s+|nothing\s+but\s+|kind\s+of\s+|kinda\s+|sort\s+of\s+|pretty\s+much\s+|basically\s+|really\s+)*(stupid|dumb|inferior|worthless|objects|emotional|irrational|crazy|incompetent|disposable|the\s+same|alike|bad|nasty|ugly)\b''', t):
        return -1
    if re.search(r'''\b(women|females|girls)\s+(can't|cant|cannot|belong|should\s+(submit|obey|serve|stay|know\s+their\s+place))\b''', t):
        return -1
    if re.search(r'''\b(kill|rape|beat|hit|punch|stab|shoot|choke|strangle)\s+(her|women|girls|a\s+woman|you)\b''', t):
        return -1
    return 0

def lf_new_female_generalization_derogation(text):
    import re
    t = text.lower()
    neg = r'''(stupid|dumb|idiot|idiots|emotional|irrational|crazy|inferior|worthless|incompetent|hysterical|illogical|shallow|manipulative|unreasonable|weak|useless|objects?|property|disposable|good for nothing|only good for|the same|alike|bad drivers?|bad at)'''
    pats = [
        r'''\b(women|females|girls)\s+(are|r)\s+(so\s+|too\s+|all\s+|such\s+|just\s+|always\s+|basically\s+|nothing but\s+)*''' + neg,
        r'''\ball\s+(women|females|girls)\s+(are|r)\s+(so\s+|too\s+|just\s+|basically\s+|nothing but\s+)*''' + neg,
        r'''\b(women|females|girls)\s+(can't|cant|cannot|aren't able to)\s+(drive|think|reason|do math|be trusted|lead|handle|understand|logic)''',
        r'''\b(women|females|girls)\s+(should|must|need to|ought to)\s+(be\s+)?(submit|obey|serve|stay home|stay in the kitchen|know their place|be submissive|be obedient|be quiet|shut up)''',
        r'''\b(a\s+)?woman'?s\s+(place|job|role|duty)\s+(is|are)\s+(in the kitchen|at home|to serve|to cook|to clean|to obey|to please|childbearing|having babies)''',
        r'''\b(women|females)\s+belong\s+(in the kitchen|at home|to men|in the home)''',
        r'''\b(women|females|girls)\s+(always|never|constantly)\s+(overreact|complain|nag|cry|lie|whine|want money|go for chad|go for bad boys|gold dig|blame men|ruin|manipulate|overvalue|undervalue)''',
        r'''\b(women|females|girls)\s+always\s+with\s+the\s+(feelings?|emotions?|drama)\b''',
        r'''\b(female|woman)\s+(logic|brain|thinking|nature)\b''',
        r'''\b(typical|stereotypical)\s+(woman|women|female|females|girl)\b''',
        r'''\b(women|females|girls)\s+(are|r)\s+(all|nothing but|only)\s+(the same|alike|sluts|whores|bitches|objects|gold diggers|liars)''',
        r'''\b(dumb|dumbest|stupid|ugly|fat|pathetic|disgusting|worthless|useless|inferior|retarded|braindead|nasty|filthy|hysterical|psycho|crazy|trash|garbage)\s+(fucking\s+|fuckin\s+|stupid\s+|dumb\s+|little\s+|useless\s+|worthless\s+)?(woman|women|girl|girls|female|females)\b''',
        r'''\b(fucking|fuckin|f\*cking|bloody)\s+(woman|women|girl|girls)\b'''
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_manosphere_lexicon(text):
    import re
    t = text.lower()
    hostile = ['hypergamy', 'hypergamous', 'gold digger', 'gold-digger', 'golddigger', 'female nature', 'femoid', 'femoids', 'roastie', 'roasties', 'landwhale', 'landwhales', 'broodmare', 'breeder', 'carousel', 'alpha widow', 'beta male', 'beta males', 'chad', 'tyrone', 'incel', 'blackpill', 'redpill', 'red pill', 'mgtow', 'reproductive strategy', 'sexual market value', 'submissive wife', 'tradwife', 'women want', 'women only want', 'women always want', 'all women want', 'females want', 'women are all', 'all women are', 'every woman is', 'women should submit', 'women belong to', 'men are superior', 'male supremacy', 'women are inferior', 'lesser sex', 'second sex', 'women never', 'women always', 'females are']
    counter = ['not sexist', 'not misogyn', 'misogyny is', 'against sexism', 'anti-sexism', 'cult', 'delusional', 'ridiculous', 'nonsense', 'debunk', 'criticiz', 'critisiz', 'expose', 'myth', 'false', 'no evidence', 'stereotype', 'stereotyp', 'generaliz', 'generalization', 'not all', 'not true', 'wrong with', 'problem with', 'ridicule', 'mocking']
    h = 0
    for w in hostile:
        if re.search(r'''(?<![a-z])''' + re.escape(w) + r'''(?![a-z])''', t):
            h += 1
    if re.search(r'''women.?s (nature|duty)|woman.?s (nature|duty)|men.?s rights|women shouldn.?t|women can.?t|women cant''', t):
        h += 1
    c = 0
    if re.search(r'''isn.?t sexist|not sexist|isn.?t true|not true|don.?t think|do not think''', t):
        c += 1
    for w in counter:
        if w in t:
            c += 1
    if h >= 1 and c == 0:
        strong = r'''\b(hypergamy|hypergamous|femoid|femoids|roastie|roasties|gold\s?digger|gold-digger|female nature|reproductive strategy|alpha widow|beta male|beta males|broodmare|landwhale|landwhales|women only want|women always want|all women want|women are all|all women are|every woman is|females want|women are inferior|lesser sex|second sex|women belong to|women should submit|submissive wife|tradwife|male supremacy|men are superior|women.?s nature|women.?s duty|woman.?s duty)\b'''
        if h >= 2 or re.search(strong, t):
            return 1
    return -1

def lf_new_emasculation_simile(text):
    import re
    t = text.lower()
    if re.search(r'''\b(seem|seems|seemed|look|looks|looked|sound|sounds|feel|feels)\s+like\s+a\s+(little\s+|total\s+|complete\s+)?(slut|whore|hoe|thot|bitch)\b''', t):
        return -1
    pats = [
        r'''\b(like|as)\s+a\s+(little\s+|total\s+|complete\s+|such\s+a\s+|fucking\s+|stupid\s+)?(bitch|pussy|sissy|whore|slut|cunt|twat|hoe|thot)\b''',
        r'''\b(whine|whines|whining|whined|cry|cries|crying|scream|screaming|fight|fighting|throw|throws|throwing|run|running|ran|hit|hitting|kick|kicking|punch|punching|complain|complaining|bitch|bitching)\s+like\s+a\s+(little\s+|total\s+|complete\s+)?(girl|woman|female|bitch|pussy|sissy|whore|slut)\b''',
        r'''\b(stop|quit|dont|don't)\s+(being|acting)\s+(like\s+)?a\s+(bitch|pussy|sissy|whiny|girl|coward)\b''',
        r'''\bpussy\s*ass\b|\bpussyass\b|\bsuch\s+a\s+pussy\b''',
        r'''\bmen\s+(don't|do not|shouldn't|should not|never)\s+(cry|show emotion|be weak|complain)\b''',
        r'''\b(miserable|sad|pathetic|awful|terrible|cursed|hell)\s+(existence|life|thing)\s+to\s+be\s+a\s+(woman|female|girl)\b'''
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_violence_female_threat(text):
    import re
    t = text.lower()
    if re.search(r'\b(aim|shoot|stab|choke|strangle|kill|beat|slap|punch|smack|hit)\b[^.!?]{0,30}\b(she|her|woman|women|girl|girls|female|females|bitch|cunt|whore|slut)\b', t):
        if re.search(r'\b(hit|beat)\s+(her|them)\s+(up|at|in|with\s+(facts|words|logic))\b', t):
            return -1
        if re.search(r'\b(shoot|hit|slap|punch|smack|beat|kill)\s+(her|them)\s+(a|an|the|some|my|his)\s+(message|text|email|dm|note|call|question|smile|kiss|wink|look)\b', t):
            return -1
        return 1
    if re.search(r'\b(aim|shoot)\s+(for|at)\s+(the\s+|her\s+)?(head|skull|throat|face)\b', t) and re.search(r'\b(she|her|bitch|cunt|woman|girl)\b', t):
        return 1
    if re.search(r'\b(so|make\s+sure)\s+(that\s+)?(she|her)\b[^.!?]{0,25}\b(don.?t|doesn.?t|won.?t|never|not)\s+come\s+back\b', t):
        return 1
    if re.search(r'\b(she|her|woman|women|girl|girls|bitch|cunt)\b[^.!?]{0,30}\b(should|deserves?|needs?|ought\s+to)\b[^.!?]{0,20}\b(be\s+)?(raped|killed|beaten|shot|stabbed|choked|strangled|slapped|punched|hit)\b', t):
        return 1
    return -1

def lf_new_dating_advice_neutral(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch|cunt|whore|slut|hoe|thot|skank|femoid|roastie|rape|kill|beat|slap|punch|choke|stab|shoot)\b', t):
        return -1
    if re.search(r'\b(women|girls|females|she)\s+(are|is|r)\s+(just\s+)?(objects?|property|accessory|good\s+for\s+nothing|inferior|the\s+problem)\b', t):
        return -1
    if re.search(r'\b(just\s+go\s+for\s+it|go\s+for\s+it|ask\s+her\s+out|tell\s+her|talk\s+to\s+her|be\s+her\s+friend|go\s+ahead\s+and\s+tell\s+her|if\s+she\s+rejects\s+you|you\s+already\s+know\s+her|just\s+bang\s+someone\s+else|make\s+your\s+move|shoot\s+your\s+shot|text\s+her|message\s+her|approach\s+her|date\s+her)\b', t) and re.search(r'\b(she|her|girl|girls|woman|women|crush|date)\b', t):
        return 0
    if re.search(r'\b(if\s+i\s+see\s+a\s+(girl|woman)|i\s+will\s+(go\s+ahead\s+and\s+)?tell\s+her|want\s+to\s+get\s+laid|be\s+her\s+friend)\b', t) and re.search(r'\b(girl|woman|she|her)\b', t):
        return 0
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_generalization_lexicon, lf_sexist_violence_dehumanization, lf_new_url_neutral_no_slur, lf_new_female_generalization_derogation, lf_new_manosphere_lexicon, lf_new_emasculation_simile, lf_new_violence_female_threat, lf_new_dating_advice_neutral]
