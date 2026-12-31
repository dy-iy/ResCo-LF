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
    if re.search(r'\b(bitch(?:es|y)?|cunts?|whores?|sluts?|puss(?:y|ies)|skanks?|thots?|hoes?|wench(?:es)?|hags?|feminazis?|femoids?|bastards?|dicks?|fucks?|shits?)\b', t):
        return -1
    if re.search(r'\bb[*#@!._-]{1,4}ch\b|\bc[*#@!._-]{1,4}nt\b|\bwh[*#@!._-]{1,4}re\b|\bsl[*#@!._-]{1,4}t\b', t):
        return -1
    if re.search(r'\b(nasty|stupid|ugly|dumb|inferior|irrational|ill|disgusting|dirty|crazy|emotional|creepy|worst)\b[^.!?\n]{0,40}\b(women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,40}\b(nasty|stupid|ugly|dumb|inferior|irrational|ill|disgusting|dirty|crazy|emotional|creepy|worst|objects?|property|toys?|meat|useless|dramatic|nagging)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(are|r|is)\b[^.!?\n]{0,25}\b(all\s+|so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|mentally\s+ill|children|possessions|incompetent)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,40}\b(are|is|r)\b[^.!?\n]{0,40}\b(the reason|to blame|cause|ruin(?:ing)?|destroy(?:ing)?|doomed|extinction|problem|inferior|worse|less than|not as)\b', t):
        return -1
    if re.search(r'\b(female|women|woman|girls?)\s+(behavior|behaviour|nature|logic|suffrage|emotion|hysteria|inferiority)\b', t):
        return -1
    if re.search(r'\b(ignore|avoid|dismiss|disregard)\s+(all\s+)?(women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(wife|woman|girl|she|her).?s?\b[^.!?\n]{0,30}\b(vagina|womb|uterus|body)\b[^.!?\n]{0,50}\b(spew\w*|hell|filth\w*|dirty|evil|sharia|rape\w*|kill\w*|breed\w*|animal|object)\b', t):
        return -1
    if re.search(r'\b(?:and|but)\s+(?:it.?s|it is|she.?s|she is)?\s*(?:a\s+)?woman\b', t) and re.search(r'!|\b(at least|swoon|wow|surprise|shock|finally)\b', t):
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
    if re.search(r'\b(bitch|cunt|whore|slut|pussy|skank|thot|hoe|wench|hag|feminazi|femoid|bastard|dick|fuck|shit|nasty)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_new_sexist_violent_hostility(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|female|females|she|her|bitch|cunt|whore|slut)\b', t):
        return -1
    vio = r'(rope|noose|cross|hang(?:ed)?|lynch|kill|murder|shoot|shot|stab|rape|raped|beat|beaten|burn|gas|stone|acid|neck|grave|coffin|dead)'
    if re.search(r'\b(should|needs?|deserves?|belongs?|ought|go)\b.{0,35}\b' + vio + r'\b', t):
        return 1
    if re.search(r'\b(kill|beat|rape|hang|shoot|stab|burn)\s+(her|them|the\s+(woman|girl|bitch|cunt|whore|slut))\b', t):
        return 1
    if re.search(r'\b(dehumaniz|cat food|empty husk|miserable existence|subhuman|worthless (?:cunt|bitch|whore|woman)|waste of (?:space|air|flesh))\b', t) and re.search(r'\b(she|her|woman|women|girl|bitch|cunt|whore|slut)\b', t):
        return 1
    return -1

def lf_new_sexist_women_generalized_neg(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|females|girls|woman)\b', t):
        return -1
    neg = r'(shallow|creepy|stupid|crazy|insane|irrational|emotional|useless|worthless|inferior|disposable|objects?|things?|property|possessions?|toys?|cat food|meat|breeders?|less than|all the same|good for nothing|only good for)'
    if re.search(r'\b(women|females|girls)\b\s+(are|r|is)\s+(so |such |all |just |also |basically |only ){0,3}' + neg, t):
        return 1
    if re.search(r'\b(everything|anything|all)\s+(women|females|girls)\s+(do|are|say|want|think)\b.{0,30}\b(is|are)\s+.{0,20}(stupid|crazy|sexist|wrong|worthless|disgusting)', t):
        return 1
    if re.search(r'\b(women|females|girls)\b.{0,25}\b(don.t|do not|never)\s+know\s+what\s+they\s+want\b', t):
        return 1
    return -1

def lf_new_not_sexist_dating_advice(text):
    import re
    t = text.lower()
    if not re.search(r'\b(she|her|girl|woman|women|female|gf|girlfriend|wife|date|dating)\b', t):
        return -1
    bad = r'(bitch|cunt|whore|slut|pussy|rape|kill|hang|rope|inferior|shallow|worthless|gold ?digger|object|property|cat food|women should be|woman should be|girls? should be|females? should be|needs? a|crazy|stupid|ugly|fat|old hags?|all women|women are|she is a|she.s a|nagging|nag\b|shrew|hysterical|complaining wife|would bang|bang the hell|bang her|hump|humped|breeding|breed|sire|mare|coal ?burner|vagina|womb|uterus|hoe(?:s)?|feminazi|femoid|skank|thot|wench|hag)'
    if re.search(bad, t):
        return -1
    if re.search(r'\b(wife|woman|girl|she|her).?s?\b.{0,15}\b(vagina|womb|uterus)\b', t):
        return -1
    if re.search(r'\b(nagging|complaining|shrewish|hysterical|emotional)\b.{0,20}\b(wife|woman|women|girlfriend|girl)\b', t):
        return -1
    if re.search(r'\b(wife|woman|women|girlfriend|girl)\b.{0,20}\b(nagging|complaining|shrewish|hysterical|emotional)\b', t):
        return -1
    if re.search(r'\b(would|i.?d|id|gonna|going to|let.?s)\b.{0,15}\b(bang|fuck|screw|hump|smash)\b', t):
        return -1
    if re.search(r'\b(bang|fuck|screw|hump|smash)\b.{0,20}\b(the hell out of|her|that|them)\b', t):
        return -1
    if re.search(r'\b(mare|sire|breed|breeding|hump(?:ed)?|broodmare)\b', t) and re.search(r'\b(she|her|girl|woman|women|wife|girlfriend|date|dating)\b', t):
        return -1
    if re.search(r'\b(just go|go for it|ask her out|talk to her|tell her|date her|marry her|move on|try again|be yourself|don.?t worry|do not worry|reject(?:s|ed)?|relationship advice|dating advice)\b', t):
        return 0
    return -1



def lf_new_sexist_female_trait_ascription(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|girls|females)\s+(?:are|r)\s+(?:so\s+|such\s+|all\s+|just\s+|too\s+)?(?:crazy|insane|delusional|hysterical|irrational|emotional|unstable|manipulative|shallow|materialistic|stupid|dumb|inferior|trash|garbage|beasts?|parasites?|entitled|untrustworthy|liars?)\b", t):
        return 1
    if re.search(r"\b(that|this|a|any|every)\s+woman\s+(?:is|was|are)\s+(?:so\s+|such\s+|just\s+|too\s+)?(?:crazy|insane|delusional|hysterical|irrational|emotional|unstable|manipulative|shallow|materialistic|stupid|dumb|inferior|trash|garbage|a beast|a parasite|entitled|untrustworthy)\b", t):
        return 1
    if re.search(r"\b(women|girls|females)\s+(?:can't|cannot|can not|aren't able to|are unable to)\s+(?:think|drive|logic|reason|be trusted|handle|lead|do math|be rational)\b", t):
        return 1
    return -1

def lf_new_sexist_transactional_stereotype(text):
    import re
    t = text.lower()
    if re.search(r"\bnot\s+(all|every|most|any)\s+(women|girls|females)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(?:only\s+|just\s+)?(?:want|wants|like|likes|prefer|prefers|go for|goes for|chase|chases)\s+(?:money|cash|rich|chads?|bad boys?|attention|status|free stuff|everything for free|what other women have|models?|looks|genetics|tall|alpha|dick|cock|a chad|a rich)\b", t):
        return 1
    if re.search(r"\b(women|girls|females)\s+(?:hate|don't want|don't like|dislike|avoid)\s+(?:guys like us|nice guys|good guys|men like us|men who are nice|beta|nerds)\b", t):
        return 1
    if re.search(r"\bonly way to (?:get|have|attract)\s+(?:women|girls|a girl|a woman)\s+is\b", t):
        return 1
    if re.search(r"\b(women|girls)\s+want what other (women|girls) have\b", t):
        return 1
    if re.search(r"\b(women|girls)\s+(?:are|is)\s+(?:only\s+)?(?:after|attracted to)\s+(?:money|status|looks|chad|rich)\b", t):
        return 1
    if re.search(r"\b(?:women|girls)\s+(?:only\s+|just\s+)?care about\s+(?:money|status|looks|attention|themselves)\b", t):
        return 1
    if re.search(r"\b(every|each|any)\s+(?:woman|girl)\s+(?:is|are)\s+(?:after|only after|in it for)\s+(?:money|status|free)\b", t):
        return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_new_sexist_violent_hostility, lf_new_sexist_women_generalized_neg, lf_new_not_sexist_dating_advice, lf_new_sexist_female_trait_ascription, lf_new_sexist_transactional_stereotype]
