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
    if re.search(r'\b(bitch(?:es)?|cunt(?:s)?|whore(?:s)?|slut(?:s)?|pussy|skank(?:s)?|thot(?:s)?|hoe(?:s)?|wench(?:es)?|hag(?:s)?|shrew(?:s)?|feminazi(?:s)?|femoid(?:s)?|bastard(?:s)?|dick(?:s)?|fuck\w*|shit\w*)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?|she|her|ladies|lady|wives|wife)\b', t) and re.search(r'\b(nasty|stupid|ugly|dumb|inferior|irrational|hysterical|crazy|emotional|worst|useless|dirty|disgusting|incompetent)\b', t):
        return -1
    if re.search(r'\b(ignore|avoid|never trust|don\'t trust|distrust)\b[^.!?\n]{0,20}\b(women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(are|is|r)\s+(all\s+|just\s+|so\s+|too\s+)?(the\s+)?(worst|creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|useless|dramatic|nagging|children)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her|lady|ladies|wife)\b', t):
        return 0
    return -1

def lf_sexist_derogatory_female_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(wench|harpy|shrew|skank|thot|hoe|hag|feminazi|femoid|roastie|landwhale|gold\s*digger|basic\s*bitch|old\s*hag|nasty\s+(woman|women|girl|bitch)|stupid\s+(woman|women|girl|bitch)|ugly\s+(woman|women|girl|bitch))\b', t):
        return 1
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



def lf_not_sexist_pragmatic_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch(?:es)?|cunts?|whores?|sluts?|puss(?:y|ies)|hoes?|skanks?|twats?|thots?)\b", t):
        return -1
    if re.search(r"\b(?:she|her)\s+(?:is|was|are|'s)\s+(?:a\s+)?(?:stupid|dumb|worthless|pathetic|disgusting|ugly|fat|idiot|trash|garbage)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls|girl|females|female)\s+(?:are|is|was|were|r|'re)\s+(?:(?:just|all|so|too|very|really|basically|literally|also|as|inherently|naturally)\s+)*(creepy|shallow|stupid|dumb|inferior|lesser|weak|emotional|irrational|hysterical|manipulative|crazy|insane|useless|worthless|disgusting|trash|garbage|objects?|property|toys?|slaves?|servants?|breeders?|whores?|sluts?|bitches?|food|meat|evil|sinful|dirty|filthy|pathetic|miserable|incompetent|unfit|submissive|obedient)\b", t):
        return -1
    if re.search(r"\b(?:all|every|most|typical|average)\s+(?:women|woman|girls|girl|females)\s+(?:only|just|want|wants|needs?|expects?|are|is)\b.{0,35}\b(?:money|rich|top|model|free|shallow|servant|kitchen|sex|attention|validation|chad|alpha|status)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls|her|she|bitch|cunt)\b.{0,30}\b(?:should|needs?|deserves?|belongs?)\b.{0,25}\b(?:die|dead|rope|hang|cross|rape|beat|burn|kill|kitchen|serve|obey|submit|barefoot|sandwich)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls|females)\s+(?:belong|are\s+meant|exist)\b.{0,25}\b(?:kitchen|home|house|man|men|husband|serve|servant|obey|submit|breeding|pleasure)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls|girl|females|female)\s+(?:are|is|was|were|r|'re)\s+(?:also\s+|just\s+|merely\s+)?(?:not|never)\b", t):
        return -1
    pos_terms = [
        "trump","pretty","year","person","yes","won't","will not","point","best",
        "problem","ones","incel","agree","respect","support","thank","thanks","good luck",
        "go for it","fair","reasonable","makes sense","rights","equality","equal",
        "human","people","in my opinion","personally","i think","i don't think",
        "i do not think","well said","hope","no problem","of course","exactly","true",
        "just go","already know her","know her","ask her","talk to her","date her",
        "rejects you","move on","bang someone","go ahead"
    ]
    neg_terms = ["hate","stupid","idiot","dumb","worthless","disgusting","trash","garbage","inferior","creepy","shallow","kitchen","barefoot","sandwich","obey","submit","servant","slave","object","property","toy","her place","submissive","obedient"]
    score = 0
    for w in pos_terms:
        if w in t:
            score += 1
    tail = t[int(len(t) * 0.65):]
    for w in pos_terms:
        if w in tail:
            score += 1
    for w in neg_terms:
        if w in t:
            score -= 2
    if score >= 2:
        return 0
    return -1

def lf_sexist_violent_dehumanize(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:violence|abuse|assault|rape|murder|attacks?)\s+against\s+women\b", t):
        return -1
    if re.search(r"\b(?:men|man|guys?)\s+who\s+(?:kill|beat|rape|abuse|assault|murder|harm)\s+women\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls|girl|females|female)\s+(?:are|is|was|were|r|'re)\s+(?:also\s+|just\s+|merely\s+|all\s+)?(?:not|never)\b", t):
        return -1
    target = r"(?:women|woman|girls|girl|females|female|she|her|bitch|cunt|whore|slut)"
    violent = r"(?:die|dead|killed?|kill|hang|hanged|rope|neck|bullet|shot|shoot|burn|burned|beaten|beat|raped|rape|drown|starv|tortur\w*|cut|stab|bury|grave|cross|lynch|wipe\s+out|eliminat\w*|exterminat\w*)"
    if re.search(r"\b" + target + r"\b.{0,40}\b(?:should|needs?|deserves?|belongs?|ought\s+to|gonna|will\s+be|go)\b.{0,30}\b" + violent + r"\b", t):
        return 1
    if re.search(r"\b" + target + r"\b.{0,30}\b(?:should|needs?|deserves?|belongs?)\s+(?:to\s+)?(?:be\s+)?(?:a\s+)?(?:dead|killed|hanged|raped|beaten|burned|shot|stabbed|buried|used|bred|breed|slave|servant|property|object|toy)\b", t):
        return 1
    dehuman = r"(?:animals?|cattle|objects?|property|things?|toys?|tools?|slaves?|servants?|breeders?|incubators?|food|meat|trash|garbage|waste|filth|parasites?|vermin|pets?|dogs?|cunts?|bitches?|whores?|sluts?|holes|vessels?|machines?|inferior|worthless|subhuman|lesser)"
    if re.search(r"\b(?:women|woman|girls|girl|females|female)\s+(?:are|is|was|were|r|'re)\s+(?:(?:just|like|all|also|merely|nothing\s+but|literally|basically|technically|now|only|inherently|naturally)\s+)?(?:[\w']+\s+){0,2}?" + dehuman + r"\b", t):
        return 1
    if re.search(r"\b(?:women|woman|girls|females)\s+(?:belong|are\s+meant|exist)\b.{0,25}\b(?:kitchen|home|house|man|men|husband|serve|servant|obey|submit|breeding|pleasure)\b", t):
        return 1
    return -1

def lf_sexist_generalized_derogation(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|no)\s+(all|every|most|any)?\s*(women|woman|girls|girl|females|female)\b", t):
        return -1
    if re.search(r"\b(don't|do not|doesn't|didn't|never)\s+(think|believe|say|mean|assume|imply)\b.{0,45}\b(women|woman|girls|girl|females|female)\b", t):
        return -1
    adj = r"(?:creepy|shallow|stupid|dumb|inferior|lesser|weak|emotional|irrational|hysterical|manipulative|crazy|insane|useless|worthless|disgusting|trash|garbage|objects?|property|possessions?|toys?|slaves?|servants?|animals?|cattle|breeders?|incubators?|whores?|sluts?|bitches?|hoes?|creatures?|food|meat|evil|sinful|dirty|filthy|pathetic|miserable|incompetent|unfit|damaged|broken|submissive|obedient)"
    pat = r"\b(?:(?:all|every|most|typical|average|any)\s+)?(?:women|woman|girls|girl|females|female)\s+(?:are|is|was|were|r|'re)\s+(?:(?:just|all|so|too|very|really|basically|literally|such|also|always|still|as|inherently|naturally|obviously|definitely|generally|simply)\s+){0,5}" + adj + r"\b"
    if re.search(pat, t):
        return 1
    if re.search(r"\b(?:everything|anything|nothing)\s+(?:women|woman|girls|females)\s+(?:do|does|say|think|want|are|is)\b", t):
        return 1
    return -1



def lf_not_sexist_family_neutral_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bitches|bitch|cunts?|whores?|sluts?|pussy|pussies|thot|roastie|femoid|landwhale|whorish|whoreish)\b", t):
        return -1
    if re.search(r"\b(?:all|every|most|these)\s+(?:single\s+)?(?:wo)?m[ae]n\b", t):
        return -1
    if re.search(r"\b(?:wo)?m[ae]n\s+(?:are|is)\s+(?:all\s+|just\s+|basically\s+)*(?:whore|slut|escort|gold|inferior|object|property|crazy|stupid|dumb|liars?|dishonest|trash|garbage|whores|sluts)", t):
        return -1
    if re.search(r"\b(?:women|woman|girls?)\s+(?:should|must|belong)\b", t):
        return -1
    pos_terms = ["daughter", "father", "mother", "mom", "dad", "sister", "brother", "son", "wife", "husband",
                 "family", "lady", "ladies", "girlfriend", "birthday", "anniversary", "congrats", "congratulations",
                 "happy", "fun", "loved", "proud", "beautiful", "smart", "strong", "amazing", "wonderful",
                 "respect", "equality", "thank"]
    hits = set()
    for w in pos_terms:
        if re.search(r"\b" + w + r"\b", t):
            hits.add(w)
    if len(hits) >= 2:
        return 0
    return -1

def lf_sexist_manosphere_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|never|don'?t|doesn'?t|aren'?t|isn'?t|shouldn'?t|no)\b[^.?!]{0,30}\b(?:hit\s+the\s+wall|past\s+her\s+prime|used\s+goods|damaged\s+goods|gold\s?-?digger|sex\s+object|objectif\w*|hypergamy|hypergamous)\b", t):
        return -1
    strong = [r"past\s+her\s+prime", r"used\s+goods", r"damaged\s+goods", r"alpha\s+widow",
              r"hypergam(?:y|ous)", r"roastie", r"femoid", r"landwhale", r"thot", r"gold\s?-?digger",
              r"sexual\s+marketplace", r"pump\s+and\s+dump", r"beta\s+cuck", r"beta\s+orbiter",
              r"(?:female|woman'?s|women'?s)\s+(?:nature|imperative)", r"baby\s+machine",
              r"breeding\s+stock", r"cum\s?dump(?:ster)?", r"fuck\s?toys?", r"sex\s+object",
              r"broodmare", r"whorish", r"whoreish"]
    hits = 0
    for p in strong:
        if re.search(r"\b" + p, t):
            hits += 1
    if re.search(r"\bhit\s+the\s+wall\b", t) and re.search(r"\b(?:she|her|women|woman|girls?|females?)\b", t):
        hits += 1
    if hits >= 1:
        return 1
    return -1

def lf_not_sexist_denial_or_challenge(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bitches|bitch|cunts?|whores?|sluts?|pussy|pussies|thot|roastie|femoid|landwhale)\b", t):
        return -1
    if re.search(r"\b(?:all|every|most)\s+(?:single\s+)?(?:wo)?m[ae]n\b", t):
        return -1
    if re.search(r"\b(?:wo)?m[ae]n\s+(?:are|is)\s+(?:all\s+|just\s+|basically\s+)*(?:whore|slut|escort|gold|inferior|object|property|crazy|stupid|dumb|liars?|dishonest|trash|garbage|whores|sluts)", t):
        return -1
    if re.search(r"\b(?:i|we)\s+(?:don'?t|do\s+not|never|dont)\s+(?:hate|dislike)\s+(?:wo)?m[ae]n\b", t):
        return 0
    if re.search(r"\b(?:i|we)\s+(?:don'?t|do\s+not|never|dont)\s+(?:hate|dislike)\s+(?:you|her|them|him)\b", t):
        return 0
    if re.search(r"\b(?:why|do\s+you|does\s+he|how|who)\b[^.?!]{0,45}\b(?:hate|hates|hating|hate\s+on)\s+(?:wo)?m[ae]n\b", t):
        return 0
    if re.search(r"\bdeny\b[^.?!]{0,25}\bhate\s+(?:wo)?m[ae]n\b", t):
        return 0
    if re.search(r"\b(?:i'?m|i\s+am|this\s+is|that'?s|that\s+is|it'?s)\s+not\s+(?:sexi|misogyn)\w*", t):
        return 0
    if re.search(r"\bnot\s+(?:all|every|every\s+single)\s+(?:wo)?m[ae]n\b", t):
        return 0
    if re.search(r"\b(?:what\s+makes\s+you\s+think|where\s+did\s+you\s+get|are\s+you\s+saying|why\s+would\s+you\s+(?:think|say|assume))\b", t):
        return 0
    return -1

def lf_sexist_universal_generalization(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|never|no|aren'?t|isn'?t|don'?t)\b[^.?!]{0,25}\b(?:all|every|most|any)\s+(?:single\s+)?(?:wo)?m[ae]n\b", t):
        return -1
    if re.search(r"\b(?:treated|viewed|considered|seen|regarded|portrayed|depicted|shown)\s+(?:as|like)\b", t):
        return -1
    strong = r"(?:whores?|sluts?|escorts?|gold\s?-?diggers?|hypergam\w*|chad|beta\s+(?:male|cuck|orbiter)|simp\w*|roastie|femoid|landwhale|thot|used\s+goods|damaged\s+goods|inferior|objects?|property|baby\s+machine|breeding\s+stock|cum\s?dump\w*|fuck\s?toys?|sex\s+objects?|liars?|dishonest|good\s+for\s+nothing)"
    quant = r"(?:all|every|most|typical|these|those|any)\s+(?:single\s+)?(?:wo)?m[ae]n"
    if re.search(quant + r"[^.!?]{0,70}" + strong, t):
        return 1
    if re.search(r"\b(?:wo)?m[ae]n\s+(?:are|is)\s+(?:all\s+|just\s+|basically\s+)?(?:just\s+|basically\s+)?" + strong, t):
        return 1
    if re.search(r"\b(?:what|that'?s\s+what|typical)\s+(?:wo)?m[ae]n\s+(?:do|are\s+like)\b", t):
        return 1
    if re.search(r"\b(?:wo)?m[ae]n\s+(?:always|never|only)\s+(?:just\s+)?(?:want|need|love|like|care\s+about|go\s+after|chase|dates?|marry)\s+(?:money|attention|validation|chad|rich\s+men|beta|drama|status|looks)\b", t):
        return 1
    return -1



def lf_sexist_misogyny_contempt_lexicon(text):
    t = text.lower()
    import re
    cues = [
        r"what do we (even )?need women for",
        r"fuck (charity to )?women",
        r"women (constantly )?(overvalue|undervalue)",
        r"undervalue men",
        r"women want what other women have",
        r"women are (an? )?insult",
        r"no (use|need) for women",
        r"punish women",
        r"women get away with",
        r"pussypass",
        r"female privilege",
        r"women'?s? privilege",
        r"women always (get|want|need|use)",
        r"women only (want|care|use)",
        r"women can'?t be trusted",
        r"women are (all |so )?(emotional|irrational|crazy|stupid|inferior|manipulative|vain|shallow|greedy)",
        r"women think they",
        r"women don'?t know",
        r"women belong",
        r"a woman'?s place",
        r"back to the kitchen",
        r"make me a sandwich",
        r"gold ?digger",
        r"gold digging",
        r"women use men",
        r"women only date",
        r"hypergamy",
        r"hit the wall",
        r"post ?wall",
        r"used up",
        r"for the streets",
        r"women (are|r) (objects?|property|toys?|broodmares?|baby machines?)",
        r"women exist (only |just )?(to|for)",
        r"women are here to serve",
        r"women (should|must) (obey|serve|submit)",
        r"women are less (mature|smart|intelligent|rational|logical|capable|strong|competent|trustworthy)",
        r"female logic",
        r"woman logic",
        r"women logic",
        r"woman driver",
        r"women drivers?",
        r"women shouldn'?t (vote|work|lead|hold)",
        r"women (can'?t|cannot) (think|drive|lead|reason)",
        r"women (always|usually) (overreact|complain|ruin|spoil)",
        r"this is why women",
        r"typical woman",
        r"typical female",
        r"women amirite",
        r"women am i right",
    ]
    anti = [
        r"women'?s rights",
        r"women'?s equality",
        r"equal rights",
        r"feminism",
        r"feminist",
        r"respect women",
        r"love women",
        r"strong women",
        r"women are (strong|amazing|wonderful|brilliant|smart|brave|equal|human)",
        r"not (all )?women",
        r"i (love|admire|respect) (my |women|her|she)",
        r"my (wife|mother|mom|sister|daughter|girlfriend) is",
        r"anti[- ]?sexism",
        r"misogyny",
        r"sexism is",
        r"against sexism",
        r"women deserve",
        r"empower",
        r"stereotype",
        r"myth",
        r"not true",
        r"false",
        r"rhetoric",
    ]
    score = 0
    for c in cues:
        if re.search(c, t):
            score += 1
    penalty = 0
    for a in anti:
        if re.search(a, t):
            penalty += 1
    if score - 2 * penalty >= 1:
        return 1
    return -1

def lf_not_sexist_positive_women_lexicon(text):
    t = text.lower()
    import re
    if not re.search(r"\b(woman|women|girl|girls|female|females|lady|ladies|she|her|wife|mom|mother|sister|daughter|girlfriend)\b", t):
        return -1
    bad = [
        r"\b(bitch|cunt|whore|slut|thot|skank|twat|foid|femoid|roastie)\b",
        r"\b(woman|women|girl|girls|female|females)\b[^.!?]{0,30}\b(stupid|dumb|inferior|irrational|emotional|worthless|useless|crazy|insane|manipulative|greedy|vain|shallow|ugly|fat|disgusting|pathetic|trash|garbage|objects?|property|toys?)\b",
        r"\b(stupid|dumb|inferior|irrational|emotional|worthless|useless|crazy|insane|manipulative|greedy|vain|shallow|ugly|fat|disgusting|pathetic|trash|garbage)\b[^.!?]{0,30}\b(woman|women|girl|girls|female|females)\b",
        r"\b(women|woman|girl|girls) (are|is|r) (too|so|all) (emotional|irrational|crazy|manipulative|stupid|inferior|greedy|vain|shallow)\b",
        r"\b(what do we|why do we) (need|have) (women|females?) for\b",
        r"\bwomen (belong|should|must)\b[^.!?]{0,20}\b(kitchen|home|obey|serve|submit|stay)\b",
        r"\b(women|females?) (can'?t|cannot|don'?t|never) (think|drive|lead|reason|understand|do math)\b",
        r"\b(women|females?) (are|r) (all |so |too |just )?(less|not as) (smart|intelligent|logical|rational|capable|mature|strong|competent)\b",
        r"\bwomen (overvalue|undervalue)\b",
        r"\bwomen want what other women have\b",
        r"\bpunish women\b",
        r"\bpussypass\b",
        r"\bfemale logic\b",
        r"\b(women|females?) (always|only|just) (want|need|use|complain|lie|cheat|take)\b",
        r"\b(man up|like a girl|for a girl|a woman'?s place)\b",
        r"\b(women|females?) (shouldn'?t|should not|must not|can'?t) (vote|work|lead|hold)\b",
    ]
    for p in bad:
        if re.search(p, t):
            return -1
    good = [
        r"\b(love|adore|admire|respect|appreciate|proud of) (my |her |women|women'?s|the )?(wife|mom|mother|sister|daughter|girlfriend|woman|women|girl|girls|lady|ladies|female|females)\b",
        r"\b(women|woman|girl|girls|lady|ladies) (are|is|r) (so |very |really |truly |absolutely )?(strong|smart|intelligent|brave|beautiful|amazing|wonderful|talented|kind|sweet|cute|pretty|gorgeous|awesome|fantastic|inspiring|hardworking|capable|powerful|funny|great|lovely|adorable|brilliant)\b",
        r"\b(strong|smart|beautiful|amazing|wonderful|talented|brave|kind|pretty|gorgeous|awesome|inspiring|powerful) (woman|women|girl|girls|lady|ladies|female|females)\b",
        r"\b(women'?s|girls'?|female) (rights|empowerment|sports|team|soccer|football|basketball|education|history|health|suffrage)\b",
        r"\b(girl power|empowering women|respect women|i stand with women|support women)\b",
        r"\b(my|our) (wife|mom|mother|sister|daughter|girlfriend|grandma|grandmother|aunt|cousin|friend) (is|was) (a )?(great|amazing|wonderful|strong|smart|kind|beautiful|lovely|sweet|brave|funny|hardworking)\b",
        r"\b(lady|ladies|girl|girls|woman|women)\b[^.!?]{0,25}\b(pretty|beautiful|gorgeous|cute|lovely|charming|elegant|hot)\b",
        r"\b(mother|wife|sister|daughter|woman|girl) (of|from) (the )?(year|month)\b",
        r"\b(thank|thanks to|shout ?out to|props to|kudos to) (my |the |a |this )?(woman|women|girl|girls|lady|ladies|wife|mom|mother|sister|daughter)\b",
        r"\b(proud|happy|glad|excited) (for|of) (her|my (wife|mom|sister|daughter|girlfriend)|women|girls)\b",
        r"\b(yes|yeah|yep|fun|funny|pretty|lady|ladies)\b",
    ]
    score = 0
    for p in good:
        if re.search(p, t):
            score += 1
    if score >= 1:
        return 0
    return -1

def lf_sexist_group_essentializing(text):
    t = text.lower()
    import re
    neg_adj = r"(stupid|dumb|inferior|irrational|emotional|hormonal|crazy|insane|hysterical|useless|worthless|incompetent|incapable|weak|manipulative|shallow|vain|greedy|deceitful|untrustworthy|unstable|delusional|illogical|objects?|property|toys?|broodmares?|baby machines?|good for nothing)"
    if re.search(r"\b(women|females?) (are not|aren'?t)\b[^.!?]{0,20}" + neg_adj, t):
        return -1
    pats = [
        r"\bwomen (are|r|is|can be)\b[^.!?]{0,25}\b" + neg_adj + r"\b",
        r"\b(women|females?) (are|r) (all |so |too |just |completely |naturally |inherently )?(less|not as) (smart|intelligent|logical|rational|capable|mature|strong|competent|trustworthy)\b",
        r"\b(women|females?) (can'?t|cannot|don'?t|never|are unable to) (think|reason|drive|lead|understand|do math|be (trusted|leaders|in charge)|make decisions)\b",
        r"\ba woman'?s? place\b",
        r"\b(women|females?) belong (in the kitchen|at home|barefoot|to men|in the home)\b",
        r"\bno (use|need) for (women|females?)\b",
        r"\b(what do we|why do we) (need|have) (women|females?) for\b",
        r"\bwomen\b[^.!?]{0,20}\b(overvalue|undervalue)\b",
        r"\bwomen want what other women have\b",
        r"\b(women|females?) (always|only|just) (want|need|use|complain|lie|cheat|take)\b",
        r"\b(women|females?) (are|r) (all|so|too) (the same|alike|emotional|irrational|crazy|stupid|worthless)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_citation_context, lf_not_sexist_pragmatic_lexicon, lf_sexist_violent_dehumanize, lf_sexist_generalized_derogation, lf_not_sexist_family_neutral_lexicon, lf_sexist_manosphere_lexicon, lf_not_sexist_denial_or_challenge, lf_sexist_universal_generalization, lf_sexist_misogyny_contempt_lexicon, lf_not_sexist_positive_women_lexicon, lf_sexist_group_essentializing]
