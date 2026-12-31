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
    if re.search(r'\b(bitch\w*|cunt\w*|whore\w*|slut\w*|puss(?:y|ies)?|skank\w*|thot\w*|hoes?|hooker\w*|wench\w*|hags?|femoids?|feminazi\w*|bimbos?|bastard\w*|dick\w*|fuck\w*|shit\w*)\b', t):
        return -1
    if re.search(r'\b(ignore|dismiss|avoid|disregard|devalue)\s+(all\s+)?(women|woman|girls|females)\b', t):
        return -1
    if re.search(r'\b(nasty|stupid|ugly|dumb|inferior|irrational|hysterical|emotional|illogical|crazy|creepy|shallow|worthless|subhuman|greedy|manipulative|disgusting)\b[^.!?\n]{0,30}\b(women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,30}\b(nasty|stupid|ugly|dumb|inferior|irrational|hysterical|emotional|illogical|crazy|creepy|shallow|worthless|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|the reason|to blame|ruin\w*|destroy\w*)\b', t):
        return -1
    if re.search(r'\b(she|her)\b[^.!?\n]{0,20}\b(stupid|dumb|ugly|fat|crazy|inferior|worthless|nasty|disgusting|subhuman|trash|garbage|the reason|to blame)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts|the reason|to blame|impossible|illogical|hysterical|a\s+problem|the\s+problem)\b', t):
        return -1
    if re.search(r'\b(women|woman|girl|girls|female|she|her|lady|ladies|wife)\b', t):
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
    if re.search(r'\b(bitches?|cunts?|whores?|sluts?|puss(?:y|ies)|skanks?|thots?|hoes?|wench(?:es)?|hags?|femoids?|bastards?|dicks?|fucks?|shits?|nasty|dumbass\w*|stupid)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|mentally|ill|children)\b', t):
        return -1
    if re.search(r'\ball\s+(women|woman|girls|females)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(mentally ill|children|inferior|waste|weaker|the worst)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sexist_profanity_female_insult(text):
    import re
    t = text.lower()
    slurs = r"(bitches|bitchy|bitch|cunts?|sluts?|whores?|puss(?:y|ys|ies)|twats?|skanks?|hoes?)"
    intens = r"(fucking|fuck|stupid|dumb|fat|ugly|disgusting|miserable|pathetic|worthless|filthy|nasty|braindead|brain dead|retarded|insane|psycho|evil|trash|garbage)"
    if re.search(r"\b" + intens + r"\b[^.!?]{0,25}\b" + slurs + r"\b", t):
        return 1
    if re.search(r"\b" + slurs + r"\b[^.!?]{0,25}\b(face|needs?|deserves?|should|belongs?|like her|like that|go die|shut up|get (lost|out))\b", t):
        return 1
    if re.search(r"\b(fuck|fucking|screw)\s+(you\s+|the\s+|this\s+|that\s+)?" + slurs + r"\b", t):
        return 1
    if re.search(r"\b(what a|being|to be|you are|you'?re|she is|she'?s|ur)\b[^.!?]{0,30}\b(fucking|stupid|miserable|pathetic|ugly|fat|disgusting|worthless|nasty)\b[^.!?]{0,30}\b(woman|women|girl|girls|female|bitch|cunt)\b", t):
        return 1
    if re.search(r"\b(she|her|bitch|cunt|whore|slut)\b[^.!?]{0,30}\b(needs?|deserves?|should)\b[^.!?]{0,20}\b(rope|noose|die|death|be killed|be shot|be hanged|beaten|a bullet)\b", t):
        return 1
    return -1

def lf_sexist_essentialist_desire(text):
    import re
    t = text.lower()
    if re.search(r"\b(police|officials|according to|reported|researchers|study|survey|statistics)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?)\s+(only|just|always|never|all|mostly)\s+(want|wants|care|choose|date|marry|go after|like|need)\s+[^.!?]{0,40}\b(money|rich|top\s*\d+\s*%|tall|chad|models?|looks|status|free stuff|everything for free|alpha|bad boys?)\b", t):
        return 1
    if re.search(r"\b(women|woman|girls?|females?)\s+(don'?t|do not|never)\s+know\s+what\s+they\s+want\b", t):
        return 1
    if re.search(r"\b(every|all|most|any)\s+(woman|women|girl|girls|female|females)\s+(wants?|dreams? of|is after|needs?)\s+(to be\s+)?(a\s+)?(model|housewife|princess|pampered|taken care of|provided for|rich|famous)\b", t):
        return 1
    if re.search(r"\b(women|woman|girls?|females?)\s+(are|is)\s+(just\s+|all\s+|so\s+|naturally\s+|inherently\s+|as\s+|more\s+)*(shallow|materialistic|gold\s?diggers?|hysterical|overemotional|manipulative|vindictive|jealous|unreasonable|illogical|incapable of\s+\w+)", t):
        return 1
    if re.search(r"\bwomen\s+(can'?t|cannot|aren'?t able to|are unable to)\s+(think|reason|drive|lead|be leaders?|understand|do logic|handle)\b", t):
        return 1
    return -1

def lf_sexist_generic_female_generalization(text):
    import re
    t = text.lower()
    if re.search(r"\b(police|officials|according to|reported|researchers|charges|arrested|court|news)\b", t):
        return -1
    neg = r"(creepy|shallow|stupid|dumb|crazy|insane|emotional|irrational|evil|manipulative|dramatic|brainless|inferior|worthless|greedy|vain|toxic|obnoxious|annoying|trash|garbage|objects?|property|slaves|hypocrit\w*|unreasonable|disgusting|filthy|servants|brood\s?mares|cat food|less than human|not human|animals|expendable|disposable)"
    if re.search(r"\b(women|woman|females?|girls?)\s+(are|r|is)\s+(all\s+|also\s+|just\s+|so\s+|too\s+|such\s+|really\s+|literally\s+|basically\s+|almost\s+|always\s+)*" + neg, t):
        return 1
    if re.search(r"\b(everything|anything|all)\s+(that\s+)?(women|girls?|females?)\s+(do|say|want|are|have|think)\s+(is|are|was)?\s*(just\s+|so\s+|all\s+)?(sexist|stupid|wrong|bad|shallow|garbage|trash|fake|a lie|inferior)", t):
        return 1
    if re.search(r"\b(woman|women|girls?|females?)\s+(is|are)\s+(good for|only good for|only useful for)\s+(nothing|sex|breeding|cooking|cleaning|making (babies|sandwiches)|housework)", t):
        return 1
    return -1

def lf_not_sexist_conversational_she(text):
    import re
    t = text.lower()
    if len(t) > 220:
        return -1
    if not re.search(r"\b(she|her|hers|girl|girls|woman|women|female)\b", t):
        return -1
    if re.search(r"\b(bitch\w*|cunt\w*|slut\w*|whore\w*|puss(?:y|ies)?|thot\w*|hoes?|skank\w*|hags?|wench\w*|femoids?|feminazi\w*|bimbos?|hooker\w*|simps?|scumbag\w*|slap\w*|abusive\w*|arse|ass|hippo|mgtow|red ?pill\w*|manosphere|incel\w*|kill|die|rope|stupid|dumb|ugly|fat|creepy|shallow|inferior|objects?|hate|sexist|misogyn\w*|subhuman|trash|garbage|worthless|rap(?:e[ds]?|ing)|rapist\w*|assault\w*|non-?consensual|enormous|disgusting)\b", t):
        return -1
    if re.search(r"\b(women|girls)\s+(gon|gonna|gotta|will)\s+be\s+(women|girls)\b", t):
        return -1
    if re.search(r"\b(women|girls)\s+are\s+(all\s+)?(the\s+)?(same|like that|all alike)\b", t):
        return -1
    if re.search(r"\b(just go|go for it|ask her|tell her|talk to her|text her|message her|call her|apologize|apologise|approach her|be yourself|good luck|don'?t worry|move on|she (rejected|said no|likes you|doesn'?t like you)|rejects? you|friendzone|ask her out|go on a date|take her on a date|first date|date her|dating her)\b", t):
        return 0
    if re.search(r'\b(i say|i think|imo|honestly|yeah|yes|well,)\b', t) and re.search(r'\b(she|her)\b', t) and not re.search(r'\b(all|every|most)\s+(women|girls|females?)\b', t):
        return 0
    return -1



def lf_not_sexist_short_supportive(text):
    import re
    t = text.lower().strip()
    if len(t) > 120:
        return -1
    if re.search(r"\b(bitch|slut|whore|cunt|thot|hoe|dumb|stupid|ugly|fat|worthless|kitchen|sandwich|moron|idiot)\b", t):
        return -1
    pats = [
        r"\bgood for (her|him|them)\b",
        r"\bhappy for (her|him|them)\b",
        r"\bwell deserved\b",
        r"\bcongrats?\b",
        r"\bwell done\b",
        r"\bproud of (her|him|them)\b",
        r"\bshe'?s (awesome|amazing|great|strong|smart|brave|beautiful|brilliant|incredible|talented|deserving)\b",
        r"\blove (her|this)\b",
        r"\bthanks?( you)?\b",
        r"^(lol|lmao|haha+|true|facts|same|yes|agreed)[\s!.,]*$",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_sexist_female_stereotype_tropes(text):
    import re
    t = text.lower()
    if re.search(r"\b(not all|isn'?t true|stereotyp|myth|who says|stop saying|aren'?t asking|not asking for|didn'?t ask for)\b", t):
        return -1
    pats = [
        r"\bcrocodile tears\b",
        r"\bclassic female\b",
        r"\bfemale logic\b",
        r"\bwoman driver\b",
        r"\bwomen can'?t drive\b",
        r"\bwomen be like\b",
        r"\btypical (woman|female|girl)\b",
        r"\bfemale (moment|move|thing|brain)\b",
        r"\b(that'?s|that is) (a|such a) (woman|female|girl) (for you|thing|move)\b",
        r"\b(make me a sandwich|back to the kitchen|get in the kitchen|belongs? in the kitchen|barefoot and pregnant)\b",
        r"\b(women|woman|she|girls?)\b[^.!?]{0,25}\b(too|so) emotional\b",
        r"\b(asking|begging) for it\b",
        r"\bshe (deserved|asked for) (it|that)\b",
        r"\bwomen (can'?t|cannot|are unable to) (drive|think|reason|lead|do math|park|decide|understand)\b",
        r"\blike a (girl|woman)\b[^.!?]{0,25}\b(cry|throw|run|scream|hit|drive)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_sexist_universal_women_derogation(text):
    import re
    t = text.lower()
    if re.search(r"\b(not all|aren'?t all|are not all|not every|stereotyp|myth that|isn'?t true|not true that|no such thing)\b", t):
        return -1
    fem = r"(?:women|woman|girls|girl|females|female|chicks|chick)"
    der = r"(?:sluts?|slutty|whoreish|whorish|whores?|escorts?|gold.?diggers?|liars?|manipulative|crazy|emotional|entitled|objects?|inferior|stupid|irrational|hysterical|worthless|trash|garbage|thots?|hoes|bitches|property|servants?|breeders?|cum.?dumps?|baby.?machines?|only want|only after|all about money|can'?t drive|no logic|belong in the kitchen)"
    p1 = re.compile(r"\b(?:all|every single|every|most|typical|classic|average|any)\s+" + fem + r"\b[^.!?]{0,30}\b(?:are|is|always|never|just|only|be)\b[^.!?]{0,40}" + der)
    p2 = re.compile(r"\b" + fem + r"\s+(?:are|is)\s+(?:all |always |just |only |so |too |nothing but |basically |literally |mostly |usually |as )?[^.!?]{0,30}" + der)
    if p1.search(t) or p2.search(t):
        return 1
    return -1



def lf_not_sexist_question_gender_neutral(text):
    import re
    t = text.lower()
    if '?' not in t:
        return -1
    if re.search(r"\b(bitch\w*|slut\w*|whore\w*|cunt\w*|thot|femoid|foid)\b", t):
        return -1
    if re.search(r"what (do )?we need women for|why (do|are|would) (women|girls)|women want what|what women do", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^.!?]{0,30}\b(always|never|all|tend to|are so|are all|want what|are just)\b", t):
        return -1
    if re.search(r"\byou('re| are)\b[^.!?]{0,25}\b(stupid|idiot|dumb|ugly|worthless|pathetic|trash)\b", t):
        return -1
    if len(t) >= 40:
        return 0
    return -1

def lf_sexist_slur_relationship_context(text):
    import re
    t = text.lower()
    if not re.search(r"\b(slut|sluts|whore|whores|hoe|hoes|thot|thots|skank|cunt|cunts|bitch|bitches)\b", t):
        return -1
    if t.count('"') >= 2 or 'rt @' in t or t.strip().startswith('['):
        return -1
    if re.search(r"\b(cheat|cheating|cheated|married|marriage|bride|wedding|husband|wife|boyfriend|girlfriend|dating|relationship|sleep around|bed|fuck|fucking|sex|party|bachelorette|tinder|pregnant|divorce|loyal|faithful|monogam\w*)\b", t):
        return 1
    return -1

def lf_not_sexist_civil_discussion_markers(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch\w*|slut\w*|whore\w*|cunt\w*|thot|femoid|foid|rape|raping)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?)\b[^.!?]{0,25}\b(always|never|all|tend to|are so|are all|want what)\b", t):
        return -1
    if re.search(r"\byou('re| are)\b[^.!?]{0,30}\b(stupid|idiot|dumb|ugly|worthless|trash|pathetic)\b", t):
        return -1
    markers = r"\b(url|trump|president|year|years|person|people|daughter|lady|problem|point|pretty|video|article|report|news|study|court|school|company|marketing|data|percent|government|policy|history)\b"
    hits = re.findall(markers, t)
    if len(hits) >= 2 and len(t) >= 50:
        return 0
    return -1

def lf_sexist_women_generic_negative(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|girls|females|ladies)\b", t):
        return -1
    if re.search(r"\b(not all|some women|many women|i (love|respect|admire|support)|my (mom|mother|sister|wife|daughter|friend))\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^.!?]{0,40}\b(overvalue|undervalue|overreact|complain|nag|ruin|destroy|manipulat\w*|can't|cannot|all the same|want what|only care|drama|emotional|irrational|hysterical|inferior|useless|retarded|dumb|stupid)\b", t):
        return 1
    if re.search(r"that's what women do|that is what women do|what women are like|women are all the same|all women are", t):
        return 1
    if re.search(r"\b(women|girls)\s+(always|constantly|usually|tend to|will always|are so|are just|just want|just love)\b", t):
        return 1
    return -1

def lf_sexist_gender_comparative_putdown(text):
    import re
    t = text.lower()
    if re.search(r"\b(men|guys|males)\b[^.!?]{0,40}\b(better|stronger|smarter|more logical|more rational|bond|superior|quicker|wiser)\b[^.!?]{0,30}\b(women|girls|females)\b", t):
        return 1
    if re.search(r"\b(women|girls|females)\b[^.!?]{0,40}\b(overvalue|undervalue|inferior|worse than men|less capable|less logical|less rational|cannot think|can't think)\b", t):
        return 1
    if re.search(r"what (do )?we need women for|women want what (other )?women have|women need (a man|to be (controlled|told|led))|men should go mgtow", t):
        return 1
    if re.search(r"\b(mgtow|red ?pill|femoid|foid|hypergam\w*)\b", t) and re.search(r"\b(women|woman|she|girls|female)\b", t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_profanity_female_insult, lf_sexist_essentialist_desire, lf_sexist_generic_female_generalization, lf_not_sexist_conversational_she, lf_not_sexist_short_supportive, lf_sexist_female_stereotype_tropes, lf_sexist_universal_women_derogation, lf_not_sexist_question_gender_neutral, lf_sexist_slur_relationship_context, lf_not_sexist_civil_discussion_markers, lf_sexist_women_generic_negative, lf_sexist_gender_comparative_putdown]
