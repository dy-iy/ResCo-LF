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
    if re.search(r'\b(bitch(?:es)?|cunts?|whores?|sluts?|pussy|skank\w*|thots?|hoes?|wenches?|hags?|feminazis?|femoids?|bastards?|dicks?|fuck\w*|shit\w*)\b', t):
        return -1
    if re.search(r'\b(irrational|hysterical|emotional|dramatic|crazy|nasty|stupid|ugly|dumb|inferior)\b[^.!?\n]{0,40}\b(women|woman|girls?|females?|female|she|her)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,40}\b(creepy|stupid|inferior|objects?|property|toys?|meat|food|useless|dramatic|nagging|whores?|sluts?|cunts?|bitches?)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^\n]{0,60}\b(they.re|they are|are)\s+(the\s+)?worst\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^\n]{0,30}\b(are|r|is)\s+(all\s+)?(so\s+|too\s+|just\s+|the\s+)?(worst|mentally ill|children)\b', t):
        return -1
    if re.search(r'\b(ignore|avoid|dismiss)\s+(all\s+)?(women|woman|girls?|females?)\b', t):
        return -1
    if re.search(r'\b(slag|hooker\w*|bimbo\w*|tramp\w*|harlot\w*|get laid|vagina\w*|boobs?|breasts?|tits?|booty|nudes?|porn\w*)\b', t):
        return -1
    if re.search(r'\b(don\'?t|never|can\'?t|cannot|stop)\s+(believe|trust|listen to)\s+(what\s+)?(women|females|girls)\b', t):
        return -1
    if re.search(r'\b(it\'?s|and)\s+a\s+(woman|girl|female)\b[^.!?\n]{0,10}!', t):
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



def lf_sexist_generalized_women_contempt(text):
    import re
    t = text.lower()
    female = r'(?:women|woman|females?|girls?)'
    preds = r'(?:creepy|shallow|stupid|inferior|cat food|objects?|things?|property|servants?|slaves?|worthless|useless|empty|disgusting|dumb|insane|crazy|liars?|manipulative|gold ?diggers?|attention seekers?|whores?|bitches?|cunts?|sluts?|toys?|tools?|meat|flesh|breeders?)'
    if re.search(female + r'\s+(?:are|is|were|always|never|only|just|can\'t|cannot|don\'t|do not|will always|usually)\b.{0,70}\b' + preds + r'\b', t):
        return 1
    if re.search(r'\bevery\s+(?:woman|girl|female)\b.{0,60}\b(?:wants?|needs?|is|are|only|just|should|must)\b.{0,60}\b(?:model|free|money|attention|fame|rich|man|men|sex|babies|kitchen|serve|obey|submit|shallow|stupid|liar|whore|bitch)\b', t):
        return 1
    if re.search(r'\beverything\s+(?:women|a woman|girls?|females?)\s+(?:do|does|say|think)\s+is\b', t):
        return 1
    if re.search(r'\ball\s+(?:women|females?|girls?)\s+(?:are|should|must|need|deserve|can)\b.{0,60}\b' + preds + r'\b', t):
        return 1
    if re.search(r'\b(?:fire|remove|ban|exclude|get rid of|kill)\s+(?:all\s+)?(?:women|females?|girls?)\b', t):
        return 1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:don\'t|do not|never)\s+know\s+(?:what|anything|their)\b', t):
        return 1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:only|just)\s+(?:want|care about|go for|date)\b.{0,40}\b(?:money|rich|top|status|attention|fame|looks|height|chad|alpha|success)\b', t):
        return 1
    return -1

def lf_sexist_violent_threat_female(text):
    import re
    t = text.lower()
    fem = r'(?:her|she|women|woman|girls?|females?|bitch|cunt|whore|slut)'
    explicit = r'(?:rope around (?:her|their) neck|belong on a cross|waste of oxygen|needs a rope|die in a fire|should (?:be killed|be dead|be beaten|be raped|die|burn)|deserve to (?:die|burn|be killed|be raped)|needs to be (?:killed|beaten))'
    for m in re.finditer(explicit, t):
        s = max(0, m.start() - 60)
        e = min(len(t), m.end() + 60)
        if re.search(fem, t[s:e]):
            return 1
    report = r'\b(?:was|were|been|being|got|says?|said|claims?|claimed|alleged|allegedly|accused|report(?:ed|s|ing)?|police|trial|court|case|convicted|charged|victim|survivor|stereotype|perpetuate|article|news|study|imagine|hypothetical|because|whether)\b'
    verbs = r'(?:kill|rape|raped|choke|strangle|shoot|stab|hang|burn|beat)\s+(?:her|women|woman|girls?|them)\b'
    endorse = r'\b(?:should|deserve|needs?|gonna|gotta|will|would|must|ought|want|wants|need)\b'
    for m in re.finditer(verbs, t):
        s = max(0, m.start() - 45)
        e = min(len(t), m.end() + 45)
        seg = t[s:e]
        if not re.search(fem, seg):
            continue
        if not re.search(endorse, seg):
            continue
        if re.search(report, seg):
            continue
        return 1
    return -1

def lf_sexist_dehumanizing_description(text):
    import re
    t = text.lower()
    fem = r'\b(?:she|her|woman|women|girl|girls|female|females|bitch|cunt|whore|slut)\b'
    dehum = r'(?:empty husk|miserable existence|waste of (?:space|oxygen|air)|subhuman|degenerate|vermin|parasite|piece of (?:meat|garbage|trash|shit)|worthless (?:creature|thing|woman|person)|should be (?:seen and not heard|barefoot|pregnant)|breeding machine|sex\s+object|object of|toy to|servant to|slave to|property of|belongs? (?:in the (?:kitchen|home)|to (?:a|her) man)|make (?:me|him) a sandwich)'
    for m in re.finditer(dehum, t):
        pre = t[:m.start()]
        post = t[m.end():]
        left = max(pre.rfind('.'), pre.rfind('!'), pre.rfind('?'), pre.rfind('\n'))
        ends = [x for x in (post.find('.'), post.find('!'), post.find('?'), post.find('\n')) if x != -1]
        sent = t[left + 1: m.end() + (min(ends) if ends else len(post))]
        if not re.search(fem, sent):
            continue
        if re.search(r'\b(?:not|never|no|isn.t|aren.t|ain.t|don.t|doesn.t)\s+(?:\w+\s+){0,3}' + fem, sent):
            continue
        return 1
    if re.search(fem + r'\s+(?:is|are|looks?|seems?|was|were)\s+(?:like\s+)?(?:an?\s+)?(?:creepy|disgusting|miserable|pathetic|worthless|useless|empty|hollow|ugly|fat|stupid|dumb|insane|crazy|subhuman|degenerate|trash|garbage|waste|object|thing|property|toy|slave|servant|breeder|whore|bitch|cunt|slut)\b', t):
        return 1
    return -1

def lf_not_sexist_gender_discussion(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:bitch|cunt|whore|slut|pussy|twat|skank|thot|feminazi)\b', t):
        return -1
    if re.search(r'\b(?:women|woman|girls?|females?)\s+(?:are|is|were)\s+(?:just\s+)?(?:shallow|stupid|inferior|creepy|objects?|things?|property|worthless|useless|disgusting|dumb|crazy|liars?|manipulative|whores?|bitches?|sluts?|cat food)\b', t):
        return -1
    has_women = re.search(r'\b(?:women|woman|female|females|girls?|she|her)\b', t)
    has_men = re.search(r'\b(?:men|man|male|males|boys?|he|his|him)\b', t)
    if not (has_women and has_men):
        return -1
    if re.search(r'\b(?:men|males?|boys?|guys?)\s+(?:are|is|always|only|just|love|want|hate|obsessed|attracted|need|needs)\b.{0,50}\b(?:women|females?|girls?)\b', t):
        if not re.search(r'\b(?:shallow|stupid|inferior|creepy|worthless|useless|disgusting|whore|bitch|cunt|slut|object|property|kitchen)\b', t):
            return 0
    discourse = r'\b(?:research|study|studies|marketing|media|society|discussion|debate|argument|point|evidence|statistics|article|report|opinion|perspective|believe|think|consider|though|however|actually|because|whether|question|problem|issue|both|equal|equality|respect|consent|rights)\b'
    hits = re.findall(discourse, t)
    if len(hits) >= 2:
        neg = re.findall(r'\b(?:inferior|servant|slave|property|kitchen|sandwich|barefoot|pregnant|breeder|object|worthless|useless|stupid|dumb|shallow|creepy|disgusting)\b', t)
        if len(neg) == 0:
            return 0
    return -1



def lf_new_class0_generic_profanity(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|skank|twat|thot|hoes?|feminazi|chicks?)\b', t):
        return -1
    prof = r'(fuck\w*|shit\w*|damn\w*|hell|idiots?|asshole\w*|moron\w*|dumbass\w*|bastard\w*|piss\w*|screw\w*)'
    if not re.search(r'\b' + prof + r'\b', t):
        return -1
    fem = r'\b(?:women|woman|girls?|females?|ladies|chicks?)\b'
    if re.search(r'\b' + prof + r'\b[^.!?]{0,20}' + fem, t):
        return -1
    if re.search(fem + r'[^.!?]{0,20}\b' + prof + r'\b', t):
        return -1
    if re.search(fem + r'[^.!?]{0,30}\b(?:studies|rights|oppression|suffrage|feminism|patriarchy|misogyn\w*)\b', t):
        return -1
    if re.search(fem + r'[^.!?]{0,30}\b(?:are|r|be|deserve|always|never|can.t|cant|only|just|want|wants|need|needs|should|like|likes|love|hate)\b', t):
        return -1
    if re.search(r'\b(she|her)\b[^.!?]{0,20}\b(?:is|was|are|looks?|seems?)\b[^.!?]{0,25}\b(?:stupid|dumb|idiots?|ugly|fat|worthless|useless|pathetic|trash|garbage|crazy|incompetent|slutty|easy)\b', t):
        return -1
    if re.search(r'\b(she|her|girls?|women|woman)\b[^.!?]{0,30}\b(?:suck\w*|blow\w*|ride|rides|spread\w*)\b[^.!?]{0,20}\b(?:him|men|man|dick|cock|way|crazy)\b', t):
        return -1
    return 0

def lf_new_class1_stereotype_generalization(text):
    import re
    t = text.lower()
    subj = r'\b(women|woman|girls?|females?|ladies)\b'
    verb = r'\b(are|r|be|is|always|just|only|never|can.t|cant|cannot|won.t|want|wants|need|needs|like|love|should|deserve\w*)\b'
    pred = r'\b(slutty|sluts?|whores?|emotional|irrational|hysterical|crazy|stupid|dumb|ugly|fat|inferior|weak|fragile|nagging|complain\w*|obsessed|attention|objects?|possessions?|property|servants?|submissive|manipulat\w*|shallow|vain|petty|unstable|useless|incompetent|illogical|gold\s?digg\w*|bitches)\b'
    if re.search(subj + r'.{0,45}' + verb + r'.{0,30}' + pred, t):
        return 1
    if re.search(r'\b(stupid|dumb|slutty|sluts?|crazy|ugly|fat|inferior|incompetent|manipulative|shallow|vain|worthless|hysterical|irrational|weak)\b.{0,20}\b(women|females|girls)\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\b.{0,20}\b(stupid|dumb|sluts?|whores?|bitches|ugly|fat|inferior|weak|worthless|objects?|property)\b', t):
        return 1
    return -1

def lf_new_class1_gendered_mockery_roles(text):
    import re
    t = text.lower()
    pats = [
        r'\blike a (little )?(girl|woman|female)\b',
        r'\b(women|girls) be like\b',
        r'\b(female|woman|girl) logic\b',
        r'\bgirl math\b',
        r'\b(woman|female|girl) moment\b',
        r'\bwoman driver\b',
        r'\bfemale driver\b',
        r'\bmake (me |us )?(a )?sandwich\b',
        r'\b(back )?to the kitchen\b',
        r'\bbarefoot and pregnant\b',
        r'\b(women|girls) (can.t|cannot) (drive|park|think|read|do math|understand|lead)\b',
        r'\bwoman.{0,2}s? place\b',
        r'\b(women|woman) (belong|should (stay|serve|obey|submit|be)|must (obey|submit|serve))\b',
        r'\b(women|woman) (are|r) (inferior|worthless|less (intelligent|capable|smart|logical|rational|competent)|only (good|useful) for|objects|property)\b',
        r'\b(women|woman) (exist|are here) (only )?(to|for)\b',
        r'\b(women|woman) (shouldn.t|should not|can.t|cannot) (lead|rule|work|vote|think)\b',
        r'\b(submissive|obedient) (wife|women|woman)\b',
        r'\bno (place|room) for women\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_class0_positive_women_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|skank|twat|thot|hoes?|feminazi)\b', t):
        return -1
    if re.search(r'\b(kill|killing|beat|beating|rape|raping|molest|punch|slap)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?|she|her)\b.{0,25}\b(are|is|be|should|deserve|always|never|can.t|only|just|want|need)\b.{0,25}\b(stupid|dumb|ugly|fat|slutty|crazy|inferior|weak|useless|objects?|property|attention|kitchen|sandwich|trash|garbage|worthless|dishonest|manipulative|hysterical)\b', t):
        return -1
    pos = ['pretty', 'beautiful', 'gorgeous', 'smart', 'brilliant', 'strong', 'amazing', 'awesome', 'talented', 'kind', 'wonderful', 'sweet', 'respect', 'proud', 'admire', 'inspiring', 'intelligent', 'funny', 'cute', 'lovely', 'great', 'best', 'love', 'adorable', 'stunning', 'elegant', 'powerful', 'queen', 'legend']
    hits = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', t):
            hits += 1
    if hits < 1:
        return -1
    if not re.search(r'\b(she|her|woman|women|girl|girls|wife|mom|mother|daughter|sister|lady|ladies|female|fiancee|girlfriend|grandma|aunt)\b', t):
        return -1
    if re.search(r'\b(but|however|though|although|except|yet|still)\b', t) and hits < 2:
        return -1
    return 0



def lf_new_class0_relationship_advice_conversation(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch|cunt|whore|slut|pussy|twat|skank|hoe|trash|garbage|inferior|rape|raped|kill)\b", t):
        return -1
    if not re.search(r"\b(she|her|hers|girl|girls|woman|women|girlfriend|wife|date|dating|female)\b", t):
        return -1
    if not re.search(r"\b(i|i'?m|i'?ve|my|me|we|us|u|you|your)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(are|r|is)?\s*(not\s+)?(all\s+|just\s+|so\s+|only\s+|too\s+|such\s+)*(trash|garbage|scum|worthless|inferior|objects?|accessories|property|the\s+worst|stupid|dumb|emotional|crazy|insecure|good\s+for|meant\s+for|for)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\s+(only|always|just)\s+(want|date|go\s+for|need|seek)\b", t):
        return -1
    if re.search(r"\b(stupid|dumb|emotional|insecure|worthless|inferior|bad\s+driver|bitchy|crazy)\b", t):
        return -1
    advice = r"\b(should\s+i|should\s+we|what\s+do\s+i|what\s+should|what\s+to\s+do|how\s+do\s+i|how\s+to|any\s+advice|advice|need\s+help|just\s+(go|talk|be\s+honest|be\s+yourself|ask\s+her\s+out|try)|try\s+to|i\s+like\s+her|i\s+want\s+to|go\s+for\s+it|talk\s+to\s+her|approach\s+her|ask\s+her\s+out|looking\s+for\s+from\s+her|get\s+with\s+her|date\s+her|what\s+are\s+you\s+looking\s+for)\b"
    if re.search(advice, t):
        return 0
    if t.strip().endswith("?") and re.search(r"\b(she|her|girl|woman)\b", t) and re.search(r"\b(what|how|why|should|would|do|does|can|could)\b", t) and not re.search(r"\b(women|girls)\b", t):
        return 0
    return -1

def lf_new_class1_women_negative_essence(text):
    import re
    t = text.lower()
    g = r"(women|girls|females|chicks)"
    neg = r"(trash|garbage|scum|worthless|disgusting|inferior|pathetic|subhuman|animals|dirt|filth|the worst|stupid|dumb|emotional|irrational|crazy|hysterical|insecure|dramatic|needy|jealous|manipulative|attention[- ]seeking|psycho|unstable|objects?|accessories|property|possessions?|toys?|slaves?)"
    m = re.search(r"\b" + g + r"\s+(are|r|is)\s+(?!not\b)(?!never\b)(all\s+|just\s+|so\s+|too\s+|such\s+|only\s+|the\s+)*\b" + neg + r"\b", t)
    if m and not re.search(r"\b(crazy|mad|nuts)\s+about\b", t):
        return 1
    if re.search(r"\b" + g + r"\s+(always|just|only|constantly)\s+(cry|complain|nag|overreact|whine|want\s+money|want\s+attention|need\s+attention|drama|with\s+the\s+feelings?|with\s+the\s+fee+elz?)\b", t):
        return 1
    if re.search(r"\b" + g + r"\s+(can'?t|cannot|aren'?t\s+able\s+to)\s+(drive|think|reason|lead|decide|understand|do\s+math|control\s+(themselves|their\s+emotions)|be\s+leaders)\b", t):
        return 1
    if not t.strip().endswith("?"):
        if re.search(r"\b(fuck|fck|despise|loathe|hate)\s+(women|girls|females|chicks|bitches|whores|sluts)\b", t):
            if not re.search(r"\b(don'?t|do\s+not|never|doesn'?t|why\s+do\s+you|why\s+would\s+you)\s+(hate|despise|loathe)\b", t):
                return 1
    return -1

LFS = [lf_sexist_generalization, lf_sexist_gender_roles, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sexist_generalized_women_contempt, lf_sexist_violent_threat_female, lf_sexist_dehumanizing_description, lf_not_sexist_gender_discussion, lf_new_class0_generic_profanity, lf_new_class1_stereotype_generalization, lf_new_class1_gendered_mockery_roles, lf_new_class0_positive_women_lexicon, lf_new_class0_relationship_advice_conversation, lf_new_class1_women_negative_essence]
