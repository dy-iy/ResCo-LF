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
    if re.search(r'\b(?:bitches?|cunts?|whores?|sluts?|puss(?:y|ies)|skanks?|thots?|hoes?|wench(?:es)?|hags?|feminazis?|femoids?|bastards?|dicks?|fuck\w*|shit\w*)\b', t):
        return -1
    if re.search(r'\b(?:dirty|nasty)\s+(?:women|girls?|females?|whores?|sluts?)\b', t):
        return -1
    if re.search(r'\b(?:nasty|stupid|ugly|dumb|inferior|irrational|hysterical|emotional|crazy)\s+(?:white\s+)?(?:women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(?:are|r)\s+(?:all\s+)?(?:so\s+|too\s+|just\s+)?(?:creepy|emotional|irrational|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|bitches|whores|sluts|cunts|manipulative)\b', t):
        return -1
    if re.search(r"\bit'?s\s+a\s+(?:woman|female|girl)\s*[!?]", t):
        return -1
    if re.search(r"\b(?:don'?t|never)\s+(?:believe|trust)\s+(?:what\s+|anything\s+|a\s+word\s+)?(?:women|girls|females|a\s+woman)\b", t):
        return -1
    if re.search(r'\b(?:women|woman|girl|girls|female|she|her|lady|ladies|wife)\b', t):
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
    if re.search(r'\b(bitch(?:es)?|cunt(?:s)?|whore(?:s)?|slut(?:s)?|pussy(?:s)?|skank(?:s)?|thot(?:s)?|hoe(?:s)?|wench(?:es)?|hag(?:s)?|feminazi(?:s)?|femoid(?:s)?|bastard(?:s)?|dick(?:s)?|fuck\w*|shit\w*|nasty|stupid|dumb|dumbass|ugly|inferior|mentally ill|idiot\w*)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|mentally ill|children)\b', t):
        return -1
    if re.search(r'\b(all women|women are|woman are|females are)\b[^.!?\n]{0,20}\b(mentally ill|children|inferior|objects?|property|stupid|dumb|crazy|emotional|irrational|useless|bad|worse|worst)\b', t):
        return -1
    if re.search(r'\b(should be|must be|deserve(?:s)? to be)\s+(stoned|killed|beaten|executed|hanged|shot)\b|\b(stoned to death|kill(?:ed)?|death penalty|beat(?:en)?)\b', t):
        return -1
    if re.search(r'\b(only|just)\s+(white\s+)?men\s+(should\s+)?vote\b|\bwomen\s+should\s+not\s+vote\b|\bif only\s+(white\s+)?men\s+voted\b', t):
        return -1
    if re.search(r'according to my\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sexist_misogyny_lexicon_balance(text):
    import re
    t = text.lower()
    if len(t.strip()) == 0:
        return -1
    neg = re.compile(r"\b(?:not|never|don't|doesn't|isn't|aren't|shouldn't|can't|wouldn't)\b(?:\W+\w+){0,3}\W+(?:bitch|cunt|whore|slut|thot|skank|femoid|roastie|pussy|hoe|gold\s*digger|hypergamy)\b")
    if neg.search(t):
        return -1
    strong = ["bitch", "cunt", "whore", "slut", "thot", "skank", "femoid", "roastie", "pussy", "pussies", "hoe"]
    weak = ["gold digger", "golddigger", "hypergamy", "body count", "hit the wall", "post-wall", "used up", "empty husk", "top 10%", "women only want", "women don't know", "women can't think", "women can't drive", "women are shallow", "women are crazy", "women are emotional", "women are irrational", "women are inferior", "women are objects", "women are property", "women are things", "women are creepy", "women are stupid", "women are dumb", "women are manipulative", "women are entitled", "women are useless", "women are worthless", "women belong in the kitchen", "women belong to men", "women should submit", "women should obey", "woman's place", "every woman is", "all women are", "females are", "women are less", "women are worse", "women are whores", "women are sluts", "women are bitches", "women are gold diggers", "women exist", "women are for"]
    sh = 0
    for w in strong:
        if re.search(r"\b" + re.escape(w) + r"s?\b", t):
            sh += 1
    wh = 0
    for w in weak:
        if w in t:
            wh += 1
    if sh >= 1 and wh >= 1:
        return 1
    if wh >= 2:
        return 1
    if sh >= 2:
        return 1
    tail = t[int(len(t) * 0.65):]
    tail_strong = 0
    for w in strong:
        if re.search(r"\b" + re.escape(w) + r"s?\b", tail):
            tail_strong = 1
    if sh >= 1 and tail_strong == 1 and len(t) > 60:
        return 1
    return -1

def lf_sexist_violent_wish(text):
    import re
    t = text.lower()
    if len(t.strip()) == 0:
        return -1
    if not re.search(r"\b(?:women|woman|girls?|females?|her|she|she's|ladies|lady|bitch|cunt|whore|slut)\b", t):
        return -1
    if re.search(r"\b(?:not|never|no\s+one|shouldn't|don't|wouldn't|can't)\b(?:\W+\w+){0,3}\W+(?:kill|rape|beat|hit|slap|shoot|hang|hurt|abuse|punch)\b", t):
        return -1
    pats = [
        r"\b(?:needs?|deserves?|needed)\s+(?:a\s+)?(?:rope|bullet|beating|slap|punch|stones?|stoning|death)\b",
        r"\bshould\s+(?:be|get)\s+(?:killed|raped|beaten|shot|hanged|hung|stoned|burned|aborted|sterilized)\b",
        r"\bbelongs?\s+(?:on\s+a\s+cross|on\s+a\s+pole|in\s+a\s+grave|in\s+the\s+ground|six\s+feet\s+under)\b",
        r"\b(?:kill|rape|beat|shoot|hang|strangle|stab|slap|punch|choke)\s+(?:all\s+)?(?:women|her|girls|females|the\s+(?:bitch|cunt|whore))\b",
        r"\b(?:women|girls|females|she|her)\s+(?:deserve|deserves|need|needs)\s+to\s+(?:die|be\s+killed|be\s+raped|be\s+beaten|be\s+shot|suffer|bleed)\b",
        r"\bdeath\s+to\s+(?:all\s+)?(?:women|females|girls|feminists)\b",
        r"\b(?:hang|hanging|kill|rape|beat|slaughter)\s+the\s+(?:bitch|cunt|whore|slut|female)\b",
        r"\bno\s+woman\s+(?:deserves|should)\s+(?:to\s+live|life)\b",
        r"\bwomen\s+(?:are|should\s+be)\s+(?:better\s+off\s+)?(?:dead|six\s+feet\s+under)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_not_sexist_lexicon_balance(text):
    import re
    t = text.lower()
    if len(t.strip()) == 0:
        return -1
    if re.search(r"\b(?:bitch|cunt|whore|slut|thot|skank|femoid|roastie|pussy|pussies|hoe|kill|rape|inferior|subhuman|retard|bitches|whores|sluts)\b", t):
        return -1
    if re.search(r"\b(?:women|females|girls)\s+(?:are|is)\s+(?:all\s+|just\s+|only\s+|so\s+|too\s+)?(?:shallow|crazy|emotional|irrational|stupid|dumb|inferior|objects|property|things|useless|worthless|weak|manipulative|entitled|creepy|evil|bad|worse|less|gold\s*diggers?|whores|sluts|bitches)\b", t):
        return -1
    if re.search(r"\b(?:gold\s*digger|hypergamy|hit\s+the\s+wall|body\s+count|top\s+10%|a\s+woman'?s\s+place|women\s+belong|women\s+should\s+(?:submit|obey|serve|stay)|women\s+exist\s+(?:only|just))\b", t):
        return -1
    high = ["url", "http", "www", "trump", "president"]
    mid = ["year", "years", "person", "people", "point", "problem", "best", "incel", "incels", "source", "article", "study", "research", "evidence", "history", "respect", "equal", "equality", "rights", "vote", "voted", "pretty", "beautiful", "smart", "strong", "yes", "won't", "question", "wonder", "believe", "according", "report", "news", "government", "law", "policy", "discrimination", "stereotype", "sexism", "misogyny"]
    score = 0
    distinct = 0
    for k in high:
        if k in t:
            score += 2
            distinct += 1
    for k in mid:
        if k in t:
            score += 1
            distinct += 1
    if score >= 4 and distinct >= 3:
        return 0
    return -1



def lf_sexist_women_negative_predicate(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|girls|females?|woman)\b[^.!?]{0,40}\b(are|is|were|was|be|being|do|does|did)\b[^.!?]{0,30}\b(creepy|disgusting|trash|garbage|worthless|inferior|stupid|dumb|delusional|insane|crazy|cat\s*food|objects?|property|toys?|machines?|animals?|slaves?|tools?|expendable|disposable|useless|evil|toxic|psycho|psychotic|hysterical|irrational|dramatic|gold\s*digger|golddigger|whores?)\b", t):
        return 1
    if re.search(r"\b(what a|such a)\b[^.!?]{0,30}\b(miserable|sad|pathetic|wretched|awful|terrible)\b[^.!?]{0,25}\b(to be a|being a|being|to be)\s*(woman|female|girl)\b", t):
        return 1
    return -1

def lf_sexist_blanket_generalization(text):
    import re
    t = text.lower()
    if re.search(r"\b(all|every|each|every single|any)\s+(women|woman|girls|girl|females?)\b[^.!?]{0,60}\b(want|wants|like|likes|love|loves|are|is|do|does|need|needs|belong|deserve)\b[^.!?]{0,40}\b(model|hit on|free|money|attention|sex|kitchen|man|men|creepy|disgusting|stupid|dumb|worthless|inferior|property|objects?|whores?|sluts?|bitches|crazy|insane|delusional|emotional|irrational|drama|shopping|cook|cooking|clean|cleaning|babies|submissive|obedient|serve|please|beautiful|hot|attractive)\b", t):
        return 1
    if re.search(r"\b(women|girls|females?)\s+(always|constantly|never|only)\b[^.!?]{0,40}\b(want|like|need|complain|whine|cry|nag|manipulate|lie|cheat|use)\b", t):
        return 1
    if re.search(r"\beverything\s+(women|girls|females?|woman)\s+(do|does|say|want)\b", t):
        return 1
    if re.search(r"\b(women|girls|females?)\s+(are|is)\s+(all|only|nothing but)\s+(whores?|sluts?|bitches|objects?|property|stupid|dumb|worthless|inferior|delusional|insane|crazy|evil|trash|garbage)\b", t):
        return 1
    return -1

def lf_not_sexist_casual_chat_banter(text):
    import re
    t = text.lower()
    if not re.search(r"\b(lol|lmao|haha|hahaha|yeah|tbh|honestly|gonna|kinda|dude|bro|yall|y'all)\b", t) and not any(p in t for p in ["my bad", "oh man", "i think", "i just", "i always", "not gonna lie"]):
        return -1
    if not re.search(r"\b(woman|women|girl|girls|female|females|she|her)\b", t):
        return -1
    if re.search(r"\b(bitch|bitches|bitching|bitched|cunt|whore|whores|slut|sluts|thot|thots|skank|femoid|roastie|stacy|hoe|hoes|retard|retarded)\b", t):
        return -1
    if re.search(r"\b(all|every|most|everything)\s+(women|girls|females|woman)\b", t):
        return -1
    if re.search(r"\b(f+u+c+k+\w*|screw\w*|hate\w*|dislike\w*)\b[^.?!]{0,30}\b(women|girls|females|woman)\b", t):
        return -1
    if re.search(r"\b(women|girls|females|woman)\b[^.?!]{0,40}\b(worst|horrible|terrible|awful|inferior|stupid|dumb|emotional|irrational|weak|crazy|objects|property|disgusting)\b", t):
        return -1
    if re.search(r"\b(worst|horrible|terrible|awful|inferior|stupid|dumb|emotional|irrational|weak|crazy|disgusting)\b[^.?!]{0,40}\b(women|girls|females|woman)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^.?!]{0,30}\b(always|never|only|just|don't|can't|won't|shouldn't)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^.?!]{0,30}\b(seek|want|like|prefer|go for|deserve)\b[^.?!]{0,30}\b(men|guys|looks|money|sex|attention|status|these|those)\b", t):
        return -1
    if re.search(r"\b(they're|they are|she's|she is)\s+(the worst|terrible|awful|horrible|bad|stupid|dumb|crazy)\b", t) and re.search(r"\b(woman|women|girl|girls|female|females)\b", t):
        return -1
    return 0

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_misogyny_lexicon_balance, lf_sexist_violent_wish, lf_not_sexist_lexicon_balance, lf_sexist_women_negative_predicate, lf_sexist_blanket_generalization, lf_not_sexist_casual_chat_banter]
