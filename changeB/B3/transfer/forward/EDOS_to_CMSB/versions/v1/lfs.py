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
    t = text.lower().replace("\u2019", "'")
    if not re.search(r'https?://|\[url\]|\burl\b', t):
        return -1
    if re.search(r'\b(?:bitch\w*|cunt\w*|whore\w*|slut\w*|skank\w*|thot\w*|hoe\w*|wench\w*|shrew\w*|hag\w*|feminazi\w*|femoid\w*|puss\w*|fuck\w*|shit\w*)\b', t):
        return -1
    fem = r'(?:women|woman|girls?|females?|ladies|lady|wives|wife|she|her)'
    negw = r'(?:nasty|stupid|ugly|dumb|inferior|irrational|crazy|emotional|hysterical|creepy|disgusting|worthless|useless|obnoxious|the worst|objects?|property|toys?|bastards?|idiots?|fools?|morons?|liars?|manipulative|entitled|selfish)'
    if re.search(r'\b' + negw + r'[\s\-#]{0,4}(?:\w+\s+){0,2}' + fem, t):
        return -1
    if re.search(r'\b' + fem + r'[^.\n]{0,45}\b(?:is|are|was|were|r|they.re|she.s|it.s)\b[^.\n]{0,25}\b' + negw, t):
        return -1
    if re.search(r'\b' + fem + r'\s+(?:are|r)\s+(?:all\s+|just\s+|so\s+|too\s+|nothing but\s+){0,2}(?:objects?|property|toys?|inferior|useless|worthless|crazy|emotional|stupid|irrational|the worst|for (?:men|sex|breeding))\b', t):
        return -1
    if re.search(r'\b(?:ignore|avoid|dismiss|distrust|never trust|don.t trust|don.t hire|don.t listen to|don.t believe|never believe|stay away from|get rid of|completely ignore)\b[^.\n]{0,30}\b' + fem, t):
        return -1
    if re.search(r'\b(?:usually|typically|always|most|all)\s+(?:\w+\s+){0,2}' + fem + r'\b', t) and re.search(r'\b' + negw + r'\b', t):
        return -1
    if re.search(fem + r'[^.\n]{0,60}\b(?:dick|cock|penis|blowjob|sucked|sucks?)\b', t):
        return -1
    if re.search(fem + r'[^.\n]{0,60}\bvagina\b', t) and re.search(r'\b(?:lies?|serves?|spews?|propaganda|hell|sharia|destroy\w*|ruin\w*|evil)\b', t):
        return -1
    if re.search(r'\b(?:show|tell|give)\s+me\s+(?:a|an)\s+(?:\w+\s+){0,3}' + fem, t) and re.search(r'\b(?:show|tell|give)\s+you\b', t):
        return -1
    if re.search(fem, t):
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



def lf_sexist_generalization_stereotype(text):
    import re
    t = text.lower()
    female = r'\b(women|woman|girls|girl|females|female)\b'
    neg = r'\b(creepy|crazy|insane|emotional|hysterical|irrational|stupid|dumb|inferior|weak|manipulative|entitled|toxic|disgusting|awful|terrible|brainless|useless|annoying|dramatic|objects?|property|servants?|breeders?|whores?|sluts?|bitches?)\b'
    if re.search(r'\b(not|never|isn\'t|aren\'t|don\'t|doesn\'t)\b[^.!?]{0,20}' + neg, t):
        return -1
    if re.search(female + r'[^.!?]{0,40}\b(are|is|be|always|never|just|only|can\'t|cannot|can not|should|need|want)\b[^.!?]{0,40}' + neg, t):
        return 1
    if re.search(neg + r'[^.!?]{0,15}' + female, t):
        return 1
    if re.search(r'\b(classic|typical|average)\s+(female|woman|girl|women|girls)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|is|be)\s+(all|so|too|always|never)\b', t):
        return 1
    return -1

def lf_sexist_misogynist_threat(text):
    import re
    t = text.lower()
    frag = r'\b(woman|women|girl|girls|female|females|she|her|bitches?|cunts?|whores?|sluts?|thots?|skanks?|hoes?|pussies?|pussy)\b'
    aggr = r'\b(go die|die in a fire|kill yourself|kill herself|kys|kill (her|them|women|girls)|beat (her|them|women|girls)|slap (her|them|women|girls)|should be beaten|deserves? to (be|die)|needs? to be (slapped|beaten|raped)|burn in hell|choke|get raped|should be raped|should be killed|drop dead|neck (her|herself)|stone (her|women))\b'
    if re.search(frag + r'.{0,100}' + aggr, t) or re.search(aggr + r'.{0,100}' + frag, t):
        return 1
    return -1



def lf_nonsexist_dating_advice(text):
    import re
    t = text.lower()
    if len(t) < 18:
        return -1
    if re.search(r"\b(?:bitch|cunt|whore|slut|pussy|hoe|thot|skank|bimbo|rape|raped|beat|beaten|killed|kill|slap|shut up|worthless|inferior|kitchen|object|toy|breed|only good for|can'?t think|can'?t drive|naked|prude|slutsham\w*|all fours|suck(?:s|ing)? (?:a |his )?(?:dick|cock)|pathetic|bad genes|no sense of self)\b", t):
        return -1
    if re.search(r"\b(?:attention|affection)\b[^.?!]{0,40}\b(?:currency|leverage|weapon|resource)\b", t):
        return -1
    if re.search(r"\b(?:all|these|those)\s+(?:women|girls|females)\b", t):
        return -1
    if re.search(r"\b(?:women|girls|females)\s+(?:are|always|never|can'?t|should|deserve|only|need to|must|have to)\b", t):
        return -1
    if re.search(r"\b(?:stupid|dumb|crazy|irrational|emotional|hysterical|evil|weak)\b", t) and re.search(r"\b(?:she|her|women|girls?|female)\b", t):
        return -1
    advice = r"(?:\bjust go for it\b|\bgo for it\b|\bask her out\b|\btext her\b|\bmirror her\b|\bbe yourself\b|\bmove on\b|\bshe (?:likes|wants|is into)\b|\bchill out\b|\bdon'?t be so eager\b|\bwait a few hours\b|\boverinvest\b|\boverthink\w*\b|\bdon'?t over\w+\b|\breply to her\b|\bdon'?t reply\b|\bgive her (?:space|time)\b|\btalk to her\b|\bcommunicate\b|\bbe honest\b|\btake it slow\b|\brespect her\b|\blisten to her\b|\bif she (?:doesn'?t|does not|isn'?t|is not|says|texts|replies|wants|likes|asks|invites|flakes|cancels)\b)"
    gender = r"\b(?:she|her|girl|girls|woman|women|female|dating|date|relationship|wife|girlfriend)\b"
    if re.search(advice, t) and re.search(gender, t):
        return 0
    return -1

def lf_sexist_violence_threat_to_women(text):
    import re
    t = text.lower()
    fem = r"(?:she|her|woman|women|girl|girls|lady|ladies|female|females|bitch|bitches|cunt|cunts|whore|whores|slut|sluts)"
    vio = r"(?:beat|beaten|punch|punched|slap|slapped|shoot|shot|kill|killed|rape|raped|hang|hanged|hung|burn|burned|stoned|stabbed|strangle|strangled|choke|choked|put down|silenced|eliminated|destroyed|murder(?:ed)?)"
    pats = [
        fem + r"\b.{0,45}\b(?:should|needs?|deserves?|ought|better|gonna|going to|will|must)\b.{0,25}\b(?:be|get)\b.{0,25}\b" + vio + r"\b",
        fem + r"\b.{0,35}\b(?:needs?|deserves?|should get|should have)\b.{0,20}\b(?:a |the )?(?:rope|noose|bullet|knife|gun|punch|slap|beating|death|stone)\b",
        r"\b(?:kill|beat|punch|slap|shoot|rape|hang|burn|strangle)\b.{0,25}\b(?:that|this|the|her|all|every)\b.{0,15}\b(?:woman|women|girl|bitch|cunt|whore|slut|female)\b",
        r"\b(?:women|girls|females|bitches|cunts)\b.{0,25}\b(?:deserve|should)\b.{0,20}\b(?:to die|to be (?:killed|beaten|raped|shot|hung|stoned|burned)|death|violence)\b",
        r"\bshut (?:that|her|the|this) (?:bitch|cunt|whore|slut|woman|girl) up\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_nonsexist_untargeted_profanity(text):
    import re
    t = text.lower()
    if not re.search(r"\b(fuck(?:ing|ed|er|ers)?|shit(?:ty)?|damn|bullshit|asshole|assholes|bastard|dickhead)\b", t):
        return -1
    if re.search(r"\b(bitch(?:es|y)?|cunt(?:s)?|whore(?:s)?|slut(?:s|ty)?|pussy(?:es)?|femoid(?:s)?|foid(?:s)?|thot(?:s)?)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(emotional|crazy|inferior|stupid|objects?|property|worthless|the problem|the worst)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^.!?]{0,20}\b(should|must|belong|deserve)\b", t):
        return -1
    if re.search(r"\byou\b[^.!?]{0,20}\b(woman|girl|female|lady|bitch|cunt|whore|slut)\b", t):
        return -1
    support = re.search(r"https?://|\[url\]|www\.|\b(trump|biden|government|police|news|article|report|video|youtube|twitter|reddit|president|election|congress|senate|media)\b", t)
    gender = re.search(r"\b(women|woman|girls?|female|females|men|man|male|males)\b", t)
    if support or not gender:
        return 0
    return -1

def lf_sexist_incel_chad_ideology(text):
    import re
    t = text.lower()
    if re.search(r"\b(not all|aren't all|are not all)\s+(women|girls|females|sluts?)\b", t):
        return -1
    pats = [
        r"\b(women|girls|females|sluts|bitches)\b[^.!?]{0,30}\b(only want|only go for|only date|only chase|only care about|are only interested in)\b[^.!?]{0,25}\b(chad|chads|money|rich|alpha|looks|genetics|bad boys?|tall|jaw)\b",
        r"\b(all|every)\s+(women|girls|females)\b[^.!?]{0,25}\b(sluts?|whores?|bitches?|cunts?|the same|manipulative|dishonest|gold diggers?|hypocrites?)\b",
        r"\b(all|they'?re all|they are all)\s+(sluts?|whores?|bitches?|cunts?)\b",
        r"\b(femoid|femoids|foid|foids|hypergamy|alpha fux|beta bux|black pill)\b",
        r"\b(red pill|friendzone|friend zone)\b[^.!?]{0,40}\b(women|girls|females|chad|sluts?|alpha)\b",
        r"\b(women|girls|females)\b[^.!?]{0,30}\b(hit the wall|expire|expired|used up|damaged goods|biological clock|breeders?|genetics)\b",
        r"\b(chad|alpha male|stacy)\b[^.!?]{0,30}\b(women|girls|sex|sluts)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_dehumanizing_woman_framing(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|girls|females)\b[^.!?]{0,18}\b(not|never|aren't|weren't)\b[^.!?]{0,25}\b(property|objects?|subhuman|servants?|cat food|meat)\b", t):
        return -1
    pats = [
        r"\bto be a (woman|girl|female)\b[^.!?]{0,30}\b(miserable|sucks|awful|terrible|curse|punishment|worthless|joke)\b",
        r"\b(miserable|awful|terrible|sad|pathetic)\b[^.!?]{0,25}\b(to be a|being a)\s+(woman|girl|female)\b",
        r"\b(women|girls|females)\b[^.!?]{0,35}\b(cat food|meat|livestock|disposable|replaceable|breeders?|incubators?|slaves?)\b",
        r"\b(women|girls|females)\b[^.!?]{0,25}\b(belong|should be|should stay)\b[^.!?]{0,20}\b(kitchen|home|barefoot|pregnant|quiet|seen and not heard|in the house)\b",
        r"\bmake (me|us|him) a sandwich\b|\bwomen belong in the kitchen\b|\bget back in the kitchen\b",
        r"\b(like|as) a (woman|girl)\b[^.!?]{0,20}\b(drive|think|cook|clean|shut up|obey|be quiet)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_sexist_generalization_stereotype, lf_sexist_misogynist_threat, lf_nonsexist_dating_advice, lf_sexist_violence_threat_to_women, lf_nonsexist_untargeted_profanity, lf_sexist_incel_chad_ideology, lf_sexist_dehumanizing_woman_framing]
