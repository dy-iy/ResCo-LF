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
    if re.search(r'\b(?:bitch(?:es|y|ing)?|b\*+ch|b\*tch|cunts?|whores?|sluts?|slutty|puss(?:y|ies)|skanks?|thots?|hoes?|wench(?:es)?|hags?|shrews?|sl[A*a@]gs?|feminazi(?:s)?|femoids?|roasties?|landwhales?|bastards?|dicks?|twats?|fuck\w*|shit\w*)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?|female|she|her|ladies|wife)\b[^\n]{0,30}\b(?:nasty|stupid|ugly|dumb|inferior|irrational|emotional|hysterical|crazy|disgusting|dirty|manipulative|toxic|worst|worse|creepy|useless|dramatic|nagging|hag|slag|whore|slut|bitch)\b', t):
        return -1
    if re.search(r'\b(?:nasty|stupid|ugly|dumb|inferior|irrational|emotional|hysterical|crazy|disgusting|dirty|manipulative|toxic|worst|worse|creepy|useless|dramatic|nagging|old|stupid)\b[^\n]{0,25}\b(?:women|woman|girls?|females?|female|she|her|ladies|wife)\b', t):
        return -1
    if re.search(r"\b(?:ignore|avoid|shun|dismiss|don'?t\s+believe|do\s+not\s+believe)\b[^\n]{0,25}\b(?:women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:are|r)\s+(?:all\s+)?(?:so\s+|too\s+|just\s+)?(?:creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts|only\s+good\s+for|good\s+for\s+one\s+thing|obedient|submissive)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:love|enjoy|want|like)\s+(?:being\s+)?(?:oppressed|dominated|controlled|treated\s+badly|abused|used|submissive)\b', t):
        return -1
    if re.search(r"\b(?:wife'?s|woman'?s|girl'?s|her)\s+(?:vagina|vag|pussy|breasts?|boobs?|tits?|ass|womb|body)\b", t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|female|she|her|lady|ladies|wife)\b', t):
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
    if re.search(r'\b(?:bitch(?:es)?|cunts?|whores?|sluts?|puss(?:y|ies)|skanks?|thots?|hoes?|wench(?:es)?|hags?|shrews?|feminazi(?:s)?|femoids?|bastards?|dicks?|fuck\w*|shit\w*|nasty|dumbass|insult(?:ed|ing|s)?|mock(?:ed|ing|s)?|ridicul\w*)\b', t):
        return -1
    if re.search(r'\b(?:nasty|stupid|ugly|dumb|dumbass|inferior|irrational|disgusting|dirty|creepy|emotional|crazy)\b[^\n]{0,15}\b(?:women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:all\s+)?(?:women|woman|girls?|females?)\b[^\n]{0,20}\b(?:are|is|re)\b[^\n]{0,20}\b(?:mentally|ill|children|weak|evil|bad|creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|useless|dramatic|nagging)\b', t):
        return -1
    if re.search(r'\b(?:stoned|kill(?:ed|ing|s)?|death|rape(?:d|s)?|beat(?:en|ing)?|execut(?:ed|ing)?|hang(?:ed)?|murder\w*)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sexist_desire_stereotype(text):
    import re
    t = text.lower()
    pos = r'\b(?:equal|equality|rights|respect|fairness|freedom|independence|choice|safety|dignity|education|vote|suffrage)\b'
    pats = [
        r'\b(?:women|woman|girls?|females?)\s+(?:don\x27?t|do\s+not|never|doesn\x27?t)\s+know\s+(?:what\s+they\s+want|anything|what\x27?s\s+good|their\s+place)\b',
        r'\b(?:women|woman|girls?|females?)\s+(?:only|just)\s+(?:want|care\s+about|are\s+after|go\s+for|like|need|chase)\b',
        r'\b(?:every|all|most|any)\s+(?:woman|women|girls?|females?)\s+(?:wants?|want|are|is)\b[^.!?]{0,50}\b(?:model|money|free|rich|top\s*\d+\s*%|attention|status|bad\s+boys?|chads?|looks|wealth)\b',
        r'\b(?:women|woman|girls?|females?)\s+(?:are|is)\s+(?:just\s+)?(?:as\s+)?(?:shallow|materialistic|gold\s?diggers?|hypergamous)\b',
        r'\b(?:women|woman|girls?)\s+(?:want|need|like)\s+(?:to\s+be\s+a\s+model|free\s+stuff|everything\s+for\s+free)\b'
    ]
    for p in pats:
        for m in re.finditer(p, t):
            before = t[max(0, m.start() - 25):m.start()]
            after = t[m.end():m.end() + 40]
            if re.search(r'\b(?:not\s+all|not\s+every|some)\b', before):
                continue
            if re.search(pos, after) or re.search(pos, m.group(0)):
                continue
            return 1
    return -1

def lf_sexist_women_negative_claims(text):
    import re
    t = text.lower()
    neg = r'\b(?:shallow|creepy|stupid|dumb|crazy|insane|worthless|inferior|disgusting|trash|garbage|liars?|manipulative|emotional|hysterical|weak|lesser|evil|parasites?|gold\s?diggers?|objects?|things?|property|servants?|baby\s?machines?|breeders?|cat\s+food|husks?|toys?|jokes?|waste|mistakes?|as\s+fuck)\b'
    pats = [
        r'\b(?:women|woman|girls?|females?)\s+(?:are|is|r|be|always|never|just|only|can\x27?t|don\x27?t|do\s+not|should)\b([^.!?]{0,60})',
        r'\b(?:all|every|most|any|a\s+lot\s+of)\s+(?:women|woman|girls?|females?)\b([^.!?]{0,60})',
        r'\b(?:everything|anything|all)\s+(?:women|woman|girls?)\s+(?:do|say|want|think|touch)\b([^.!?]{0,50})'
    ]
    for pat in pats:
        for m in re.finditer(pat, t):
            seg = m.group(1) if m.lastindex else ''
            if re.search(r'\b(?:not|never|no)\b|n\x27t\b', seg):
                continue
            if re.search(r'\b(?:portrayed|depicted|seen|treated|viewed|considered|shown|represented|called)\b', seg):
                continue
            if re.search(neg, seg):
                return 1
    return -1

def lf_not_sexist_advice_no_insult(text):
    import re
    t = text.lower().strip().replace("’", "'")
    if len(t) > 140:
        return -1
    if not re.search(r"\b(?:she|her|hers|girl|girls|woman|women|female|females|wife|girlfriend|date|dating)\b", t):
        return -1
    sexist = r"\b(?:bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|pussies|thot|skank|hoe|shallow|creepy|stupid|dumb|inferior|worthless|disgusting|trash|garbage|liar|manipulative|hysterical|parasite|gold\s?digger|object|property|fire\s+all|kill|rape|belong\s+(?:on|in)|all\s+women|every\s+woman|only\s+want|emotional|irrational|crazy|insane|should\s+be\s+(?:dead|killed|hanged)|femoid|femoids|ugly|entitled|unstable|immature|slag|hooker|bimbo|tramp|cuck|slap|punch|beat|hit)\b"
    if re.search(sexist, t):
        return -1
    if re.search(r"\b(?:yell|scream|shout)\w*\s+(?:back\s+)?at\s+(?:her|women|woman|girls?)\b", t):
        return -1
    if re.search(r"\b(?:just\s+go|go\s+for\s+it|ask\s+her|talk\s+to\s+her|tell\s+her|text\s+her|call\s+her|good\s+luck|you\s+should\s+(?:just\s+)?(?:ask|talk|tell|text|call|go|try|be|not|apologize|move|find|get|keep|stop|start|date|marry|leave|dump|ignore|forgive|accept|say|do|avoid|use|wear|smile|relax|calm|take|give|show|make|let|consider|remember)|don't\s+worry|i\s+say|already\s+know\s+her|move\s+on|bang\s+someone\s+else)\b", t):
        return 0
    if re.search(r"\bshe\s+(?:likes?|might|may|will|won't|rejects?|said|thinks?|wants?)\b", t):
        return 0
    return -1



def lf_new_sexist_slur_insult(text):
    import re
    t = text.lower()
    slur = r"(bitch|bitches|whore|whores|slut|sluts|cunt|cunts|hoe|hoes|thot|thots|skank|skanks|foid|foids|femoid|femoids|roastie|roasties)"
    pats = [
        r"\b(stupid|dumb|fucking|fat|ugly|dirty|little|filthy|ignorant|worthless|trashy|nasty|disgusting|pathetic|retarded|braindead|brain-dead|insane)\s+" + slur + r"\b",
        r"\b" + slur + r"\s+(face|ass|tits|pussy)\b",
        r"\b(women|girls|females?)\s+(are|r)\s+(all\s+)?" + slur + r"\b",
        r"\b(you|u|she|these|those)\s+(\w+\s+){0,3}" + slur + r"\b",
        r"\b(you'?re|she'?s|they'?re|you are|she is|they are)\s+(\w+\s+){0,3}" + slur + r"\b",
        r"\b(this|that)\s+" + slur + r"\b",
    ]
    if re.search(r"\b(not|never|no|isn'?t|aren'?t|ain'?t|wasn'?t|weren'?t|don'?t|doesn'?t)\b\s+(\w+\s+){0,2}" + slur, t):
        return -1
    if re.search(r"\b(call(ed|s)?|refer(red|s)?|label(ed|s)?|known as|described as|said|says)\b", t):
        return -1
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_not_sexist_social_media(text):
    import re
    t = text.lower()
    if not (("[url]" in t) or ("http" in t) or ("[user]" in t) or ("#" in t)):
        return -1
    if re.search(r"\b(bitch(?:es|y|ing)?|cunts?|whores?|sluts?|slutty|thots?|skanks?|hoes?|puss(?:y|ies)|foids?|femoids?|roasties?|landwhales?|twats?|twat\w*|slags?|hags?|shrews?)\b", t):
        return -1
    if re.search(r"#\w*(?:slut|whore|bitch|cunt|thot|skank|hoe|pussy|foid|femoid|roastie|landwhale|twat|slag|hag)\w*", t):
        return -1
    if re.search(r"\b(women|girls|females?)\s+(are|r)\s+(all\s+|just\s+)?(so\s+|too\s+|such\s+|very\s+)?(stupid|dumb|crazy|emotional|irrational|inferior|weak|sluts|whores|bitches|trash|garbage|useless|worthless|objects|good for nothing|only good for|the problem|obedient|submissive|family-oriented|breeders?)\b", t):
        return -1
    if re.search(r"\b(white|black|asian|ethnic|foreign)?\s*(women|girls|females?)\b[^.!?]{0,50}\b(more\s+)?(obedient|submissive|compliant|docile|family-oriented|better\s+mates?|breeders?)\b", t):
        return -1
    if re.search(r"\b(stupid|dumb|crazy|ugly|disgusting|pathetic|worthless|trash|garbage|old|dry(?:ed)?\s+up)\s+(women|girls|females?|woman|girl)\b", t):
        return -1
    if re.search(r"\b(make me a sandwich|go back to the kitchen|belong in the kitchen|women can'?t|girls can'?t|female logic|woman driver|like a girl|crocodile tears)\b", t):
        return -1
    if re.search(r"\b(this|that|such a|the)\s+(woman|girl|female)\b[^.!?]{0,40}\b(stupid|dumb|crazy|worthless|trash|garbage|disgusting|pathetic|bitch|whore|slut|train wreck|train-wreck|disaster|joke|problem|ruin|past\s+the\s+wall|past\s+her\s+prime|over\s+the\s+hill)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?|she|her)\b[^.!?]{0,30}\b(past\s+the\s+wall|hit\s+the\s+wall|hitting\s+the\s+wall|over\s+the\s+hill|past\s+her\s+prime|old\s+maid|spinster|dry(?:ed)?\s+up)\b", t):
        return -1
    if re.search(r"\b(?:feminists?|women|girls|females?)\b[^.!?]{0,30}\b(?:are|is|r)\b[^.!?]{0,30}\b(?:stupid|dumb|crazy|ugly|evil|cucks?|whores?|bitches?|nazis?|trash|garbage|idiots?|useless|worthless|man-hating|obedient|submissive)\b", t):
        return -1
    return 0

def lf_new_sexist_gender_mock(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|isn'?t|aren'?t|never)\b\s+(\w+\s+){0,2}(train wreck|train-wreck|trainwreck|disaster|mess|joke|problem|ruin|pathetic|miserable)\b", t):
        return -1
    if re.search(r"\bno\s+(problem|joke|wonder|disaster|mess|ruin)\b", t):
        return -1
    pats = [
        r"\b(typical|classic|average|peak)\s+(woman|female)\b",
        r"\bjust another\s+(woman|girl|female)\b",
        r"\b(you|u)\s+(\w+\s+){0,2}(must|gotta|got to|should)\s+be\s+(a\s+)?(female|woman|girl|on your period|pms-ing)\b",
        r"\b(female|woman|girl)\s+(logic|moment|brain|driver|tears|crocodile tears)\b",
        r"\b(cry|drive|fight|throw|run|hit|scream|complain|whine|argue)\s+like\s+a\s+(girl|woman|female)\b",
        r"\b(to be a|being a)\s+(woman|female|girl)\b[^.!?]{0,40}\b(miserable|terrible|awful|disgusting|sad|curse|punishment|joke|waste)\b",
        r"\b(female|woman)\s+(move|behavior|thing to do)\b",
        r"\b(this|that|such a)\s+(woman|girl|female)\b[^.!?]{0,40}\b(train wreck|train-wreck|trainwreck|disaster|mess|joke|problem|ruin|pathetic|miserable)\b",
        r"\b(train wreck|train-wreck|trainwreck|disaster|mess|joke|problem|ruin|pathetic|miserable)\b[^.!?]{0,40}\b(this|that|such a)\s+(woman|girl|female)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_not_sexist_analytical(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch|cunt|whore|slut|thot|skank|hoe|foid|femoid|roastie|landwhale)\b", t):
        return -1
    if re.search(r"\b(women|girls|females?)\s+(are|r)\s+(all\s+|just\s+)?(so\s+|too\s+|such\s+|very\s+)?(stupid|dumb|crazy|emotional|irrational|inferior|weak|sluts|whores|bitches|trash|garbage|useless|worthless|objects|good for nothing|only good for|the problem|cancer|disease|poison|plague|ruin|joke|mistake|evil)\b", t):
        return -1
    if re.search(r"\b(women|girls|females?)\s+(belong|should\s+(be\s+)?(stay at home|serve|obey|submit|know their place|submissive|quiet|not work|not vote|not drive|take care of|make|do the cooking)|can'?t\s+(drive|think|work|lead|vote)|don'?t\s+belong)\b", t):
        return -1
    if re.search(r"\b(make me a sandwich|go back to the kitchen|belong in the kitchen|female logic|woman driver|like a girl|crocodile tears)\b", t):
        return -1
    pos = ["i think", "i mean", "actually", "because", "however", "although", "probably", "maybe", "perhaps", "seems", "seem", "point", "problem", "question", "example", "instance", "context", "perspective", "opinion", "evidence", "study", "research", "data", "history", "market", "marketing", "people", "person", "year", "years", "government", "policy", "article", "source", "definition", "discussion", "according", "tend", "generally", "usually", "often", "sometimes", "consider", "depends", "difference", "interesting", "fair", "sure", "won't", "don't", "doesn't", "isn't", "aren't", "trump", "lady", "incel"]
    score = 0
    for w in pos:
        if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t):
            score += 1
    if len(t) >= 80 and score >= 3:
        return 0
    if score >= 4:
        return 0
    return -1



def lf_new_sexist_sexual_derision(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\b(women|woman|girls|girl|females|female|she|her|chicks|ladies|lady)\b", t):
        return -1
    hi = ["body count", "for the streets", "hit the wall", "past her prime", "used goods", "ran through", "gold digger", "sugar baby", "onlyfans", "only fans", "thot", "thots", "skank", "skanks", "hoe", "hoes", "slept around", "sleeps around", "slutty", "promiscuous", "easy lay", "free use", "sex object", "cheap"]
    mid = ["suck", "sucks", "smash", "hit that", "ride", "dick", "slept with", "sleep with"]
    neg = r"(not|n't|never|no|don't|doesn't|isn't|aren't|stop|against|condemn|wrong|shouldn't|hate|disgust|respect|empower|support)"
    score = 0
    for term in hi:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(neg, pre):
                continue
            score += 2
    for term in mid:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(neg, pre):
                continue
            score += 1
    if score >= 2:
        return 1
    return -1

def lf_new_sexist_dehumanizing_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\b(women|woman|girls|girl|females|female|she|her|chicks|ladies|lady)\b", t):
        return -1
    strong = ["owe men", "owe me sex", "owe men sex", "sex object", "mere possession", "possessions", "property", "incubator", "subhuman", "know their place", "their place", "meant to serve", "exist to serve", "inferior to men", "lesser than men", "not real people", "treat them like", "breed", "obedient", "born to serve", "serve men"]
    weak = ["owe", "belong", "obey", "submit", "serve", "inferior", "lesser", "too emotional", "hysterical", "can't think", "incapable", "asking for it", "deserve it", "worthless", "object", "men's needs", "men's pleasure"]
    neg = r"(not|n't|never|no|nobody|without|stop|against|wrong|disgust|condemn|shouldn't|don't|doesn't|isn't|aren't|can't believe|hate)"
    score = 0
    for term in strong:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-45):m.start()]
            if re.search(neg, pre):
                continue
            score += 2
    for term in weak:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-45):m.start()]
            if re.search(neg, pre):
                continue
            score += 1
    if score >= 2:
        return 1
    return -1

def lf_new_not_sexist_relationship_discussion(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\b(women|woman|girls|girl|she|her|females|female|dating|date|relationship|text|texting)\b", t):
        return -1
    if re.search(r"\b(bitch\w*|cunt\w*|whore\w*|slut\w*|pussy\w*|skank\w*|thot\w*|hoe\b|rape\w*|kill\w*|killed|beat her|beat women|choke\w*|strangle\w*|molest\w*)\b", t):
        return -1
    if re.search(r"\b(all|every|most|any)\s+(?:\w+\s+){0,2}(women|girls|females|woman|girl)\b", t):
        return -1
    if re.search(r"\b(typical|classic|stereotypical|all|those|these)\s+(female|woman|women|girl|girls)\b", t):
        return -1
    if re.search(r"\b(blue\s?pill\w*|red\s?pill\w*|black\s?pill\w*|incel\w*|cuck\w*|nawalt|hypergamy\w*|femoid\w*|roastie\w*|sheep'?s clothing)\b", t):
        return -1
    if re.search(r"\b(attention|affection|love)\b.{0,40}\b(currency|leverage|bargaining chip|weapon|resource)\b", t):
        return -1
    if re.search(r"\b(relationship|dating|date)\b.{0,30}\bwith a (kid|child|minor)\b", t):
        return -1
    if re.search(r"\b(women|girls|females|she|her)\b.{0,40}\b(owe|property|kitchen|sandwich|belong|submit|obey|inferior|slut|whore|bitch|cunt|object)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(always|never|only|just)\s+(want|need|are|do|think|care)\b", t):
        return -1
    cues = re.findall(r"(should i|should she|should he|what should|advice|honestly|in my opinion|i think|i feel|talking to|talk to|ask her|ask him|text|texting|message|dating|relationship|first date|overthinking|good morning|mirror|boundaries|communicate|respect|give it time|not a big deal|overinvest|confident|honest|be yourself|just be|take it slow|green flag|red flag)", t)
    if len(set(cues)) >= 2:
        return 0
    if re.search(r"\b(i|i'm|my|me)\b", t) and len(set(cues)) >= 1:
        return 0
    return -1

def lf_new_sexist_generic_claims(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\b(women|woman|girls|girl|females|female|chicks)\b", t):
        return -1
    negpred = r"(?:sluts?|whores?|liars?|dumb|stupid|inferior|emotional|hysterical|crazy|cheap|worthless|trash|garbage|objects?|property|possessions?|entitled|manipulative|weak|incompetent|irrational|toxic|the same|all the same|like that|don't know|need a man|want\s+(?:money|attention|a man|a rich man|chad)|only care about\s+(?:money|looks|status))"
    pat = re.compile(r"\b(women|woman|girls|girl|females|female|chicks)\b[^.!?\n]{0,45}?\b(?:are|is|always|never|only|just|can't|cannot|don't|want|need|think|act|behave|look|become)\b[^.!?\n]{0,45}?(" + negpred + r")\b")
    for m in pat.finditer(t):
        word = m.group(2)
        ctx = t[max(0, m.start()-35):m.end()]
        if re.search(r"\b(not|aren't|isn't|don't|doesn't|no|nobody|without)\b", ctx):
            continue
        if not re.search(r"\b(all|every|any|most|typical|your average|every single|always|never|only|just)\b", ctx):
            continue
        if word in ("entitled", "objects", "object") and re.match(r"\s+(to|of|for)\b", t[m.end():m.end()+10]):
            continue
        if word in ("crazy", "emotional", "weak") and re.match(r"\s+(about|for|from|of)\b", t[m.end():m.end()+10]):
            continue
        return 1
    if re.search(r"\b(women|woman|girls|girl|females|female|chicks)\s+(?:are\s+)?(?:all\s+|so\s+|such\s+|just\s+)?(?:sluts?|whores?|liars?|dumb|stupid|inferior|objects?|property|possessions?|worthless|trash|garbage|manipulative|cheap)\b", t):
        return 1
    if re.search(r"\b(that's|it's|this is)\s+(?:just\s+)?what\s+(?:women|girls|females)\s+(?:do|are like|always do|want)\b", t):
        return 1
    if re.search(r"\b(women|girls|females)\s+(?:are all the same|are the same|are like that)\b", t):
        return 1
    return -1

def lf_new_not_sexist_egalitarian_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    if not re.search(r"\b(women|woman|girls|girl|females|female|she|her|men|man|people|person|human)\b", t):
        return -1
    if re.search(r"\b(bitch|cunt|whore|slut|pussy|skank|thot|hoe)\b", t):
        return -1
    strong = ["consent", "consensual", "equality", "equal rights", "her choice", "their choice", "decide for herself", "decide for themselves", "not property", "not objects", "not an object", "deserve respect", "respect women", "respect her", "treat her with respect", "treat women with respect", "autonomy", "dignity", "empower", "empowering", "support women", "support her"]
    weak = ["respect", "fair", "healthy", "communication", "communicate", "boundaries", "agency", "support", "supportive", "understand", "understanding", "listen", "as a person", "human being", "appreciate", "praise", "proud of", "mutual", "should be treated", "equal", "honest", "open"]
    negterms = ["inferior", "worthless", "property", "possession", "owe", "kitchen", "sandwich", "obey", "submit", "submissive", "breed", "object", "objectify", "degrade", "rape culture", "slut", "whore", "bitch", "cunt", "pussy"]
    negctx = r"(not|n't|never|no|stop|against|condemn|shouldn't|don't|doesn't|isn't|aren't|wrong|disgust|hate)"
    score = 0
    for term in strong:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(negctx, pre):
                continue
            score += 2
    for term in weak:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(negctx, pre):
                continue
            score += 1
    for term in negterms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(negctx, pre):
                continue
            score -= 2
    if score >= 2:
        return 0
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_desire_stereotype, lf_sexist_women_negative_claims, lf_not_sexist_advice_no_insult, lf_new_sexist_slur_insult, lf_new_not_sexist_social_media, lf_new_sexist_gender_mock, lf_new_not_sexist_analytical, lf_new_sexist_sexual_derision, lf_new_sexist_dehumanizing_lexicon, lf_new_not_sexist_relationship_discussion, lf_new_sexist_generic_claims, lf_new_not_sexist_egalitarian_lexicon]
