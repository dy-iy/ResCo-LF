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
    if not re.search(r"https?://|\[url\]|\burl\b", t):
        return -1
    if re.search(r"\b(bitch(?:es)?|b\*+ch(?:es)?|cunts?|c\*+nts?|whores?|wh\*+res?|sluts?|sl\*+ts?|pussy|skanks?|thots?|hoes?|hookers?|bimbos?|wench(?:es)?|hags?|feminazi\w*|femoids?|bastards?|dicks?|fuck\w*|shit\w*|shrews?)\b", t):
        return -1
    if re.search(r"\b(nasty|stupid|ugly|dumb|inferior|irrational|emotional|crazy|hysterical|disgusting|awful|terrible|worst)\b[^\n]{0,30}\b(women|woman|girls?|females?)\b|\b(women|woman|girls?|females?)\b[^\n]{0,30}\b(nasty|stupid|ugly|dumb|inferior|irrational|emotional|crazy|hysterical|disgusting|awful|terrible|worst)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?|ladies|lady)\b[^\n]{0,30}\b(are|is|'re)\s+(all\s+|so\s+|too\s+|just\s+)?(the\s+worst|creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|useless|dramatic|nagging|irrational|disgusting)\b", t):
        return -1
    if re.search(r"\b(ignore|avoid|shun|stay away from|get away from)\s+(all\s+)?(women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r"\b(irrational|emotional|hysterical|crazy|inferior|stupid|dumb|nasty|disgusting)\s+(female|woman|women|girl)\s+(behavior|behaviour|nature|logic|thinking|driving|mind)\b", t):
        return -1
    if re.search(r"\b(don'?t|never|can'?t|won'?t)\s+(believe|trust|listen to)\s+(what\s+|anything\s+|a word\s+)?(women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?)\b[^\n]{0,25}\b(are|is|'re)\s+(so\s+|all\s+|just\s+)?(liars?|manipulative|hypocritical|untrustworthy|gold ?diggers?|fools?)\b", t):
        return -1
    if re.search(r"\b(women|woman|girl|girls|female|she|her|lady|ladies|wife)\b", t):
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
    if not re.search(r"#citation|according to|study|research|survey|report|article|news", t):
        return -1
    if re.search(r"\b(bitch(?:es)?|cunts?|whores?|sluts?|pussy|skanks?|thots?|hoes?|wench(?:es)?|hags?|feminazi\w*|femoids?|bastards?|dicks?|fuck\w*|shit\w*|shrews?)\b", t):
        return -1
    if re.search(r"\b(stupid|dumb|ugly|nasty|disgusting|inferior|irrational|emotional|crazy|hysterical)\b[^\n]{0,20}\b(woman|women|girls?|females?)\b|\b(woman|women|girls?|females?)\b[^\n]{0,20}\b(stupid|dumb|ugly|nasty|disgusting|inferior)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?)\s+(are|r)\s+(all\s+|just\s+|so\s+|too\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|mentally\s+ill|children|childlike|hysterical|irrational)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?|she|her)\b[^\n]{0,30}\b(should|must|need to)\b[^\n]{0,20}\b(be stoned|be killed|be beaten|die|submit|obey|stay home|in the kitchen)\b", t):
        return -1
    if re.search(r"\b(women|woman|girl|girls|female|she|her)\b", t):
        return 0
    return -1



def lf_sexist_generalized_negative_predicate(text):
    import re
    t = text.lower()
    if re.search(r"\b(respect every (?:woman|women)|i (?:love|respect) (?:women|woman)|not sexist|isn'?t sexist|no, they'?re|not all (?:women|men))\b", t):
        return -1
    m = re.search(r"\b(?:women|woman|females?|girls?)\b(?P<mid>[^.!?]{0,50}?)\b(?:shallow|creepy|stupid|dumb|crazy|insane|inferior|cat food|objects?|property|meat|pathetic|useless|worthless|evil|incompetent|irrational|too emotional|hysterical|subhuman|disgusting|annoying|trash|garbage|whores?|sluts?|bitches|good for nothing|bad drivers|can'?t (?:drive|think|logic|do math)|only good for)\b", t)
    if m and not re.search(r"\b(?:not|never|no|isn'?t|aren'?t|don'?t|doesn'?t)\b", m.group("mid")):
        return 1
    return -1

def lf_not_sexist_advice_reply(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch\w*|cunt\w*|whore\w*|slut\w*|thot|twat|skank|rape|kill|die|death|stupid|dumb)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|females?|girls?)\b[^.!?]{0,40}\b(?:are|is|only|just|should)\b[^.!?]{0,30}\b(?:shallow|stupid|dumb|inferior|objects?|property|less|good for nothing|belong)\b", t):
        return -1
    pats = [
        r"\bjust (?:go|do it|ask her|talk to her|tell her|say it|be yourself)\b",
        r"\bgo for it\b",
        r"\b(?:ask|tell|text|call|invite) her (?:out|how|what|to)\b",
        r"\b(?:she|he) (?:rejects?|ignores?|doesn'?t like) you\b",
        r"\bbang (?:someone|somebody) else\b",
        r"\bdate (?:someone|somebody) else\b",
        r"\b(?:u|you) (?:already )?know her\b",
        r"\byou should (?:just )?(?:go|try|ask|talk|say|tell)\b",
        r"\bif she (?:says? no|rejects?|doesn'?t want)\b",
        r"\b(?:it'?s|that'?s) (?:fine|okay|ok|normal|cool|good) (?:to|if|that)\b",
        r"\b(?:my|your) (?:girlfriend|wife|partner|crush)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_sexist_stereotype_generalization(text):
    import re
    t = text.lower()
    if re.search(r"\b(not all (?:women|men)|respect (?:every|all) woman|i (?:love|respect) (?:women|woman)|i don'?t think)\b", t):
        return -1
    pats = [
        r"\b(?:all|every|most|any) (?:women|woman|girls?|females?)\b[^.!?]{0,40}\b(?:shallow|stupid|dumb|crazy|inferior|objects?|property|whores?|sluts?|bitches|good for nothing|the same|to blame|irrational|emotional|hysterical|less intelligent|only (?:want|care|good|useful)|want(?:s)? to be (?:a model|taken care of|kept))\b",
        r"\bwomen (?:only|just) (?:want|care about|think about|exist for|good for)\b",
        r"\bwomen don'?t know what they (?:want|need)\b",
        r"\bwomen (?:are|is) (?:all|always|never|only|just) (?:the same|shallow|stupid|inferior|objects?|property|good for nothing)\b",
        r"\bwomen belong (?:in the kitchen|to men|on a cross|at home|behind)\b",
        r"\bwomen should (?:be seen and not heard|stay (?:home|in the kitchen)|serve|obey|know their place|be (?:controlled|submissive|barefoot))\b",
        r"\beverything (?:women|a woman) (?:do|does|say) is\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_sexist_female_slur_phrase(text):
    import re
    t = text.lower()
    if re.search(r'\b(stupid|dumb|ugly|fat|old|crazy|psycho|nasty|filthy|lying|cheating|fucking|alpha|little|dirty|worthless|trashy)\s+(bitch|bitches|whore|whores|slut|sluts|cunt|cunts|skank|thot|hoe|hoes|pussy|pussies)\b', t):
        return 1
    if re.search(r'\b(she|her|woman|girl|female|lady|wife|girlfriend|mother|daughter|sister)\b.{0,30}\b(is|was|are|were|such a|a)\b.{0,20}\b(bitch|whore|slut|cunt|skank|thot|hoe|pussy)\b', t):
        return 1
    if re.search(r'\b(this|that|the|you|u)\s+(bitch|whore|slut|cunt|skank|thot|hoe)\b', t):
        return 1
    if re.search(r',\s*(bitch|whore|slut|cunt)\b', t):
        return 1
    if re.search(r'\b(fucking|stupid|dumb|little|total|complete)\s+pussy\b', t):
        return 1
    return -1

def lf_new_not_sexist_general_profanity_no_slur(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch(?:es)?|cunts?|whores?|sluts?|puss(?:y|ies)|skanks?|thots?|hoes?|broads?|roasties?|hookers?|bimbos?)\b', t):
        return -1
    if re.search(r'\b(women|females|girls)\b.{0,45}\b(are|r)\b.{0,30}\b(as\s+)?(slutty|stupid|dumb|inferior|worthless|emotional|irrational|crazy|weak|useless|disposable|objects?|property|less than|worse than|good for nothing)\b', t):
        return -1
    if re.search(r'\b(what a|such a)\s+(fucking\s+)?(miserable|pathetic|sad|waste|joke|disgrace).{0,60}\b(to be a|being a)?\s*(woman|female|girl)\b', t):
        return -1
    if re.search(r'\b(men|males)\b.{0,50}\b(better|superior|smarter|stronger|more logical)\b.{0,40}\bthan\b.{0,25}\b(women|females)\b', t):
        return -1
    if re.search(r'\bfuck\s+(women|girls|females)\b', t):
        return -1
    prof = r'(?:fuck\w*|shit\w*|damn\w*|screw\w*|piss\w*)'
    if re.search(r'\b(?:women|woman|girls?|females?|wife)\b[^.!?]{0,40}\b' + prof + r'\b', t):
        return -1
    if re.search(r'\b' + prof + r'\b[^.!?]{0,40}\b(?:women|woman|girls?|females?|wife)\b', t):
        return -1
    if re.search(r'\b(?:she|her)\b[^.!?]{0,25}\b' + prof + r'\b', t):
        return -1
    if re.search(r'\b' + prof + r'\b[^.!?]{0,25}\b(?:she|her)\b', t):
        return -1
    if re.search(r'\b(?:women|girls?|females?)\b[^.!?]{0,15}\b(?:are|is)\b[^.!?]{0,10}\b(?:reason|cause|blame|why)\b', t):
        return -1
    if re.search(r'\b(fuck|fucking|fucked|shit|damn|idiot|moron|asshole|dumbass|lmao|lmfao|piss|screw)\b', t):
        return 0
    return -1

def lf_new_not_sexist_political_hashtag_discourse(text):
    import re
    t = text.lower()
    if not re.search(r'(\[user\]|#\w+|@\w+)', t):
        return -1
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|pussies|skank|thot|hoe|hoes)\b', t):
        return -1
    if re.search(r'\b(women|females|girls)\b.{0,45}\b(are|r)\b.{0,30}\b(as\s+)?(inferior|stupid|dumb|worthless|slutty|disposable|objects?|property|less than|worse than)\b', t):
        return -1
    if re.search(r'\b(men|males)\b.{0,50}\b(better|superior|smarter|stronger)\b.{0,40}\bthan\b.{0,25}\b(women|females)\b', t):
        return -1
    if re.search(r'\b(trump|maga|sanders|podesta|dnc|gop|biden|election|protest|political|politics|campaign|vote|voter|senate|congress|white house|president)\b', t) or re.search(r'#\w+', t):
        return 0
    return -1

def lf_new_sexist_demeaning_womanhood(text):
    import re
    t = text.lower()
    if re.search(r'\b(what a|such a)\s+(fucking\s+)?(miserable|pathetic|sad|waste|joke|disgrace|curse).{0,60}\b(to be a|being a|as a)?\s*(woman|female|girl)\b', t):
        return 1
    if re.search(r'\b(to be a|being a)\s+(woman|female|girl)\s+(is|seems|must be)\s+(miserable|pathetic|a joke|a waste|sad|disgraceful)\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\b.{0,40}\b(are|r)\b.{0,25}\b(so|too|as|all|such|just|only|always|constantly|usually)?\s*(slutty|stupid|dumb|inferior|worthless|emotional|irrational|crazy|weak|useless|disposable|objects?|property|baby\s*machines?|breeders?|good for nothing)\b', t):
        return 1
    if re.search(r'\b(men|males)\b.{0,50}\b(better|superior|smarter|stronger|more logical|more rational)\b.{0,40}\bthan\b.{0,25}\b(women|females)\b', t):
        return 1
    if re.search(r'\b(women|females)\b.{0,50}\b(worse|inferior|less capable|less logical|less rational)\b.{0,40}\bthan\b.{0,25}\b(men|males)\b', t):
        return 1
    if re.search(r'\b(it\'s|that\'s|thats)\s+what\s+(women|females|girls)\s+do\b', t):
        return 1
    if re.search(r'\bwomen\s+(constantly|always|usually|tend to|just)\s+(overvalue|undervalue|complain|nag|ruin|destroy|manipulate|use|cheat|lie|want|expect)\b', t):
        return 1
    return -1



def lf_new_sexist_manosphere_transactional(text):
    import re
    t = text.lower()
    cues = r"(?:\bchads?\b|\bchaddier\b|\bhypergamy\b|\borbiters?\b|\bbeta male\b|\bbeta cuck\b|\bsimps?\b|\bsimping\b|\bcock carousel\b|\bbranch swing(?:ing)?\b|\bpump and dump\b|\bfoids?\b|\bfemoids?\b|\broasties?\b|\bsmv\b|\bsexual market value\b|\b(?:hit|hitting) the wall\b|\balpha widow\b|friend ?zone)"
    if not re.search(cues, t):
        return -1
    if not re.search(r"\b(women|woman|girls|girl|females?|she|her|ladies|lady)\b", t):
        return -1
    den = r"\b(can'?t|cannot|never|always|only|just|all|most|less|more|need|use|using|used|owe|belong|accessor(?:y|ies)|objects?|possessions?|property|incapable|inferior|worse|stupid|dumb|crazy|shallow|whores?|sluts?|bitches|bitch|thots?|lie|liars?|cheat\w*|obsessed|fuck|sex|naked|body|bodies|attractive|chads?|orbiters?)\b"
    if re.search(den, t):
        return 1
    return -1

def lf_new_sexist_universal_negative_stereotype(text):
    import re
    t = text.lower()
    neg = r"(stupid|dumb|idiot|idiots|crazy|insane|psycho|shallow|emotional|irrational|inferior|superior|worse than|better than|less intelligent|less logical|manipulat\w*|liars?|lie about|cheat\w*|gold ?diggers?|attention ?whores?|whores?|sluts?|bitches|bitch|thots?|incapable|unable to|can'?t|cannot|only (care|want|think|love|good for)|just (want|care|need|there for)|always want|all want|obsessed|owe|belong|kitchen|objects?|possessions?|property|accessor(?:y|ies)|troph(?:y|ies)|burden|useless|weak|hysterical|toxic|sexist|evil|nagging|shrew|ruin|complain|drama|spend (money|his|all)|take (advantage|money)|manipulated|orbiters?)"
    q = r"\b(all|every|every single|most|majority of|almost all|any|none of|everything|a lot of)\s+(women|woman|girls|girl|females|ladies)\b"
    for m in re.finditer(q, t):
        if re.search(r"\bnot\b", t[max(0, m.start()-8):m.start()]):
            continue
        window = t[m.start():m.end()+85]
        if re.search(neg, window):
            return 1
    p = r"\b(women|girls|females|ladies)\s+(are|is|were|always|never|just|only|will|can|do|don'?t|can'?t)\b"
    for m in re.finditer(p, t):
        after = t[m.end():m.end()+20]
        if re.match(r"\s*(not|never|aren'?t|isn'?t|don'?t|do not|nobody|no|n'?t)\b", after):
            continue
        window = t[m.start():m.end()+70]
        if re.search(neg, window):
            return 1
    return -1

def lf_new_not_sexist_first_person_negation(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls|girl|females?|ladies|lady|men|guys|boys?|dudes?|males?)\b", t):
        return -1
    if re.search(r"\b(bitch|bitches|cunt|cunts|whore|whores|whoreish|slut|sluts|slutty|pussy|pussies|thots?|foids?|femoids?|trann?a\w*|faggot|nigger|nigga|incel)\b", t):
        return -1
    if re.search(r"(women are (inferior|objects|possessions|property|incapable|unable)|women can'?t (love|feel|think|drive)|women owe|incapable of (love|feeling)|women exist (for|to)|women belong|women should be in the kitchen|girls are (objects|possessions|property|inferior))", t):
        return -1
    negated = [
        r"\b(?:i|we)\s+(?:do not|don'?t)\s+(?:see|view|think of|perceive)\s+[^.!?]{0,25}\b(?:women|men|girls|guys|females?|males?)\b\s+as\b",
        r"\b(?:i|we)\s+(?:do not|don'?t)\s+(?:think|believe|mean|suggest|say|claim)\s+(?:that\s+)?(?:most\s+|all\s+|many\s+|some\s+|the\s+)?(?:women|men|girls|guys|females?|males?)\s+(?:are|do|should|want|need|deserve|would|can|will|have|feel|think|act|could|like)\b",
        r"\bnot\s+(?:all|every)\s+(?:women|men|girls|guys|females?|males?)\b",
        r"\b(?:i|we)\s+(?:do not|don'?t)\s+(?:go on|go to|post on|support|condone|agree with|tolerate|hate|blame|generalize|stereotype|judge)\b",
        r"\b(?:i'?m|i am)\s+not\s+saying\b",
        r"\b(?:i|we)\s+(?:didn'?t|did not)\s+think\b",
    ]
    bad_after = r"\b(stupid|dumb|idiot|idiots|shallow|incapable|inferior|objects?|possessions?|property|sluts?|whores?|bitches|bitch|thots?|gold ?diggers?|crazy|insane|manipulative|evil|can'?t|cannot|never|always|only|should be|belong|owe|deserve to|kitchen|sandwich|rape|kill|beat|shut up)\b"
    for p in negated:
        for m in re.finditer(p, t):
            tail = t[m.end():m.end()+45]
            if re.search(bad_after, tail):
                continue
            return 0
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_generalized_negative_predicate, lf_not_sexist_advice_reply, lf_sexist_stereotype_generalization, lf_new_sexist_female_slur_phrase, lf_new_not_sexist_general_profanity_no_slur, lf_new_not_sexist_political_hashtag_discourse, lf_new_sexist_demeaning_womanhood, lf_new_sexist_manosphere_transactional, lf_new_sexist_universal_negative_stereotype, lf_new_not_sexist_first_person_negation]
