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
    if re.search(r'\b(bitch|cunt|whore|slut|pussy|skank|thot|hoe|wench|hag|feminazi|femoid|bastard|dick|fuck|shit)\b', t):
        return -1
    if re.search(r'\b(nasty|stupid|ugly|dumb|inferior)\b.*\b(women|woman|girls|female)\b|\b(women|woman|girls|female)\b.*\b(nasty|stupid|ugly|dumb|inferior)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts)\b', t):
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
    bad = r"\b(bitches|bitchy|bitch|cunts?|sluts?|whores?|puss(?:y|ies)|kill|die|rope|stupid|dumb|ugly|fat|creepy|shallow|inferior|objects?|hate|sexist|misogyn\w*|subhuman|trash|garbage|worthless)\b"
    if re.search(bad, t):
        return -1
    if re.search(r"\b(just go|go for it|ask her|tell her|talk to her|text her|message her|call her|apologize|apologise|approach her|be yourself|good luck|don'?t worry|move on|she (rejected|said no|likes you|doesn'?t like you)|rejects? you|friendzone|date|dating)\b", t):
        return 0
    if re.search(r"\b(i say|i think|imo|honestly|yeah|yes|well,)\b", t) and re.search(r"\b(she|her)\b", t) and not re.search(r"\b(all|every|most)\s+(women|girls|females?)\b", t):
        return 0
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_profanity_female_insult, lf_sexist_essentialist_desire, lf_sexist_generic_female_generalization, lf_not_sexist_conversational_she]
