"""Rotten Tomatoes 短影评冷启动规则。关注影评人的简短评价和观影建议。"""

ABSTAIN = -1


def lf_positive_critical_praise(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|no|neither|nor|far from|anything but)(?:\s+\w+){0,2}\s+)?"
        r"(?:brilliant|excellent|superb|wonderful|masterpiece|outstanding)\b"
    )
    neg_eval = (
        r"\b(?:mess|dull|boring|tedious|fails?|failure|faltering|collapses?|disappointing|"
        r"awful|terrible|dreadful|waste|forgettable|flat|lame|pointless|predictable|"
        r"weak|uneven|lacks?|lacking|nonsense|disaster|embarrassing|alas|unfortunately)\b"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 40):m.start()]
        after = text[m.end():]
        if re.search(r"\b(?:would|could|should|might|if)\b[^.,;]{0,25}$", before):
            continue
        if re.search(r"\b(?:too|not)\b[^.,;]{0,25}$", before):
            continue
        bad = False
        for nm in re.finditer(neg_eval, after[:150]):
            pre = after[max(0, nm.start() - 15):nm.start()]
            if not re.search(r"\b(?:never|not|no|hardly|isn't|doesn't|don't|without)\b", pre):
                bad = True
                break
        if bad:
            continue
        return 1
    return ABSTAIN


def lf_positive_audience_appeal(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|less than)(?:\s+\w+){0,2}\s+)?"
        r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_worth_seeing(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|hardly|isn't|never)(?:\s+\w+){0,2}\s+)?"
        r"(?:worth (?:seeing|watching|a look)|must(?:\s*-\s*|\s+)see|one of the (?:year's )?best)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_negative_dull_or_stale(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|anything but)(?:\s+\w+){0,2}\s+)?"
        r"(?:dull|boring|tedious|plodding|predictable|forgettable)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_critical_pan(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:thought|think|supposed to be)\b.{0,50}\b(?:awful|terrible)\b.{0,30}\b(?:but|however)\b.{0,20}\b(?:wasn't|was not|isn't|is not|not)\b", t):
        return -1
    if re.search(r"\b(?:not|never|hardly|isn't|wasn't|aren't|no)\b(?:\s+\w+){0,2}\s+(?:dreadful|lousy|disappointing|a mess|waste of (?:time|talent|money))\b", t):
        return -1
    if re.search(r"\b(dreadful|lousy|disappointing|a (?:total |complete |real )?mess|waste of (?:time|talent|money))\b", t):
        return 0
    if re.search(r"\b(?:film|movie|it|this|that|plot|story|script|acting|comedy|thriller|sequel|remake)\b.{0,25}\b(?:is|was|are|were|seems|feels|gets|becomes)\b.{0,25}\b(?:awful|terrible)\b", t):
        return 0
    if re.search(r"\b(?:awful|terrible)\s+(?:film|movie|mess|comedy|thriller|sequel|remake)\b", t):
        return 0
    return -1


def lf_negative_falls_short(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:(?:not|isn't|never) (?:very |particularly )?(?:funny|interesting|entertaining|worth seeing)"
        r"|fails to (?:deliver|engage|entertain|convince)|falls flat|doesn't work)\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_lexicon_balance(text):
    import re
    t = text.lower()
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst']
    toks = set(re.findall(r"[a-z]+", t))
    p = sum(1 for w in pos if w in toks)
    n = sum(1 for w in neg if w in toks)
    if p == 0:
        return -1
    score = p - n
    m = re.search(r"\b(but|however|though|although|yet|still|overall)\b", t)
    if m:
        tail = set(re.findall(r"[a-z]+", t[m.end():]))
        score += sum(1 for w in pos if w in tail) - sum(1 for w in neg if w in tail)
    if re.search(r"\b(not|never|no|hardly|barely)\b", t) and score < 2 and p < 2:
        return -1
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and p >= 1 and n == 0 and not re.search(r"\b(not|never|no|hardly|barely)\b", t):
        return 1
    return -1

def lf_neg_lexicon_balance(text):
    import re
    t = text.lower()
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'disappointment', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'ludicrous', 'exasperating', 'laughable', 'dreary', 'slog', 'painful', 'poorly', 'silly', 'stupid', 'worst']
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece']
    toks = set(re.findall(r"[a-z]+", t))
    n = sum(1 for w in neg if w in toks)
    p = sum(1 for w in pos if w in toks)
    if n == 0:
        return -1
    score = n - p
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|still)\b", t)
    if m:
        tail = set(re.findall(r"[a-z]+", t[m.end():]))
        score += sum(1 for w in neg if w in tail) - sum(1 for w in pos if w in tail)
    if re.search(r"\b(not|never|no|hardly|barely)\b", t) and score < 2 and n < 2:
        return -1
    if score >= 2 and n >= 2:
        return 0
    if score >= 1 and n >= 1 and p == 0:
        return 0
    return -1

def lf_pos_acclaim_pattern(text):
    import re
    t = text.lower()
    pats = [r"\badmirable\b", r"\bexceptional\b", r"\bamazing\b", r"\bbreakthrough\b", r"\bwell[- ]directed\b", r"\breal star\b", r"\bhas a brain\b", r"\bhas heart\b", r"\bfeel[- ]good\b", r"\bmust[- ]see\b", r"\bworth seeing\b", r"\bhighly recommend(?:ed)?\b", r"\ba joy\b", r"\btour de force\b", r"\btour-de-force\b", r"\bmasterpiece\b", r"\btriumph\b", r"\bluminous\b", r"\bbreathtaking\b", r"\bstunning\b", r"\bsuperbly\b", r"\bbrilliantly\b", r"\bwonderfully\b", r"\bone of the best\b", r"\bgenuinely\b", r"\bheartfelt\b", r"\buplifting\b", r"\bcaptivating\b", r"\briveting\b", r"\bgripping\b", r"\bprofound\b", r"\bsparkling\b", r"\bbest film\b", r"\bbest movie\b", r"\bexquisite\b", r"\bmagical\b", r"\btruly\b", r"\bremarkable\b"]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits >= 2:
        return 1
    if hits == 1 and not re.search(r"\b(but|though|however|unfortunately|nevertheless)\b", t):
        return 1
    return -1

def lf_neg_comedy_weak(text):
    import re
    t = text.lower()
    if not re.search(r"\b(comedy|comedies|sitcom|laughs|funny)\b", t):
        return -1
    neg_pats = [r"\bno laughs\b", r"\bnot funny\b", r"\bunfunny\b", r"\bpoorly executed\b", r"\boff-putting\b", r"\blow comedy\b", r"\bcomedy doesn['\u2019]t\b", r"\bdoesn['\u2019]t come\b", r"\bfalls flat\b", r"\bflat\b", r"\bstale\b", r"\blame\b", r"\bshallow\b", r"\bcontrived\b", r"\bforced\b", r"\bwitless\b", r"\btired\b", r"\bnever funny\b", r"\bhardly funny\b", r"\bno joke\b", r"\bjoke is repeated\b", r"\brepeated at least\b", r"\bwants to be\b", r"\blacks\b", r"\bmissing\b", r"\bsilly\b"]
    pos = re.search(r"\b(hilarious|genuinely funny|great comedy|best comedy|wonderful|delightful|charming|smart|clever)\b", t)
    hits = sum(1 for p in neg_pats if re.search(p, t))
    if hits >= 1 and not pos:
        return 0
    return -1



def lf_pos_craft_praise_balance(text):
    import re
    t = text.lower()
    pos_terms = [
        "audacious","outrageous","probing","mournful","delicate","unerring",
        "revealing","purity","succeeds","artful","artistry","beautifully",
        "beautiful","stunning","exquisite","masterful","assured","elegant",
        "graceful","nuanced","subtle","vivid","richly","haunting","poetic",
        "cinematography","performance","performances","direction","screenplay",
        "complex","offers","style","actors","thriller","fun","work","world",
        "characters","honest","respect","study"
    ]
    pos_phrases = [
        "perfectly formed","small in scope","unerring respect","revealing study",
        "delicate treatment","thought-provoking","silent film","mournful composition",
        "hard work","comedic work","good work","fine work","strong work",
        "creates a world","world of","succeeds with","respect for them",
        "treatment of these characters","study of"
    ]
    neg_terms = [
        "bad","boring","dull","slow","sluggish","flat","lifeless","tedious",
        "predictable","contrived","cliche","cliched","formulaic","forgettable",
        "pointless","shallow","hollow","uneven","disjointed","muddled","messy",
        "sloppy","weak","thin","strained","overlong","indulgent","pretentious",
        "stale","tired","generic","shaky","uncertain","fails","failed","failure",
        "lacks","lacking","waste","wasted","disappointing","disappointment",
        "bland","incoherent","amateurish","trite","banal","derivative","mawkish",
        "saccharine","unfunny","humorless"
    ]
    neg_phrases = [
        "falls short","doesn't work","does not work","not enough","not much",
        "never quite","little more than","not everything works","low on energy",
        "too eager","well-behaved","convenient ending"
    ]
    pos = 0
    for term in pos_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no|isn't|wasn't|doesn't|don't|didn't|cannot|can't)\b", pre):
                continue
            pos += 1
    for phrase in pos_phrases:
        for m in re.finditer(r"\b" + re.escape(phrase) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no|isn't|wasn't|doesn't|don't|didn't|cannot|can't)\b", pre):
                continue
            pos += 1
    neg = 0
    for term in neg_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no)\b", pre):
                continue
            neg += 1
    for phrase in neg_phrases:
        neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", t))
    contrast = re.search(r"\b(?:but|however|though|although|yet|unfortunately|still|overall|in the end|ultimately)\b", t)
    if contrast:
        tail = t[contrast.end():]
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
    if len(t) > 70:
        tail35 = t[int(len(t) * 0.65):]
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
    if pos >= 2 and pos - neg >= 2:
        return 1
    if contrast and pos >= 2 and pos > neg:
        return 1
    if pos >= 3 and pos - neg >= 1:
        return 1
    return -1

def lf_neg_contrast_balance(text):
    import re
    t = text.lower()
    neg_terms = [
        "meandering","slow","sluggish","dull","bland","flat","lifeless","tedious",
        "predictable","contrived","cliche","cliched","formulaic","forgettable",
        "pointless","shallow","hollow","uneven","disjointed","muddled","messy",
        "sloppy","weak","thin","strained","overlong","indulgent","pretentious",
        "stale","tired","generic","shaky","uncertain","exasperating","exasperatingly",
        "quirky","copout","cop-out","well-behaved","lacks","lacking","fails","failed",
        "failure","falters","stumbles","misses","disappointing","disappointment",
        "boring","confusing","trite","banal","derivative","mawkish","saccharine",
        "sentimental","unfunny","humorless","amateurish","incoherent","silly"
    ]
    neg_phrases = [
        "low on energy","falls short","doesn't work","does not work","didn't work",
        "not enough","never quite","not really","little substance","not much",
        "not everything works","convenient ending","too convenient","stopped challenging"
    ]
    pos_terms = [
        "good","great","fun","funny","entertaining","charming","moving","powerful",
        "beautiful","engaging","compelling","enjoyable","smart","clever","honest",
        "strong","solid","impressive","delightful","refreshing","successful",
        "succeeds","worth","recommend","best","love","liked","likable","appealing",
        "touching","heartfelt","uplifting","original","vivid","nuanced","delicate",
        "assured","elegant","masterful","haunting","poetic","provocative",
        "thought-provoking"
    ]
    pos_phrases = ["well done","works well","works beautifully","works perfectly","a gem"]
    neg = 0
    for term in neg_terms:
        neg += len(re.findall(r"\b" + re.escape(term) + r"\b", t))
    for phrase in neg_phrases:
        neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", t))
    pos = 0
    for term in pos_terms:
        pos += len(re.findall(r"\b" + re.escape(term) + r"\b", t))
    for phrase in pos_phrases:
        pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", t))
    contrast = re.search(r"\b(?:but|however|though|although|yet|unfortunately|still|overall|in the end|ultimately)\b", t)
    if contrast:
        tail = t[contrast.end():]
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
    if len(t) > 70:
        tail35 = t[int(len(t) * 0.65):]
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
    if neg >= 2 and pos == 0:
        return 0
    if contrast and neg >= 2 and neg > pos:
        return 0
    if neg >= 3 and neg - pos >= 2:
        return 0
    return -1

def lf_neg_contrast_clause_pattern(text):
    import re
    t = text.lower()
    neg_after_contrast = r"\b(?:but|however|though|although|yet|unfortunately)\b[^.!?]{0,90}\b(?:too|slow|sluggish|bland|dull|thin|weak|flat|lifeless|meandering|shaky|uncertain|sloppy|messy|uneven|tedious|predictable|contrived|cliche|cliched|formulaic|forgettable|pointless|shallow|hollow|strained|overlong|pretentious|stale|generic|disjointed|muddled|incoherent|disappointing|fails?|wastes?|squanders?|copout|cop-out|lacks|lacking|not enough|not much|never quite|doesn't quite|fails to)\b"
    if re.search(neg_after_contrast, t):
        return 0
    direct = [
        r"\b(?:isn't|wasn't|doesn't|don't|didn't|can't|cannot)\s+(?:really\s+|quite\s+|very\s+|that\s+)?(?:work|works|working|succeed|succeeds|convince|convinces|engage|engages|deliver|delivers|gel|gels|come together|add up|hold up)\b",
        r"\b(?:not|never)\s+(?:quite|really|entirely|fully)\s+(?:work|works|succeed|succeeds|convince|convinces|engage|engages|deliver|delivers|gel|gels|come together|add up|hold up)\b",
        r"\b(?:little|nothing)\s+more\s+than\b",
        r"\b(?:has|have)\s+(?:its|their)\s+moments\b",
        r"\b(?:a|the)?\s*(?:movie|film)\s+to\s+forget\b",
        r"\bjust\s+another\b",
        r"\byet\s+another\b",
        r"\b(?:squanders?|wastes?)\s+(?:its|the|a)\s+(?:potential|talent|cast|premise|idea|opportunity)\b",
        r"\bnot\s+as\s+good\s+as\b"
    ]
    for p in direct:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_affect_recommend(text):
    import re
    t = text.lower()
    pos_terms = [
        "good","great","fun","funny","delightful","charming","entertaining",
        "engaging","compelling","moving","touching","heartfelt","uplifting",
        "inspiring","smart","clever","original","refreshing","satisfying",
        "rewarding","wonderful","beautiful","powerful","impressive","solid",
        "enjoyable","enjoyed","love","loved","loves","liked","gem",
        "treasure","treat","best","favorite","favourite","laugh","laughs",
        "joy","joyful","vibrant","lively","works","succeeds","recommend",
        "recommended","worth","deserves","deserved"
    ]
    pos_phrases = [
        "worth watching","worth seeing","worth a look","must-see","must see",
        "highly recommend","strongly recommend","deserves a look","a must see",
        "works beautifully","works perfectly","works well","like it","liked it",
        "love it","loved it","hard work","comedic work","good work"
    ]
    neg_terms = [
        "bad","boring","dull","slow","sluggish","flat","lifeless","tedious",
        "predictable","forgettable","pointless","shallow","hollow","weak","thin",
        "messy","sloppy","uneven","disappointing","disappointment","fails","failed",
        "failure","waste","wasted","lacks","lacking","mess","disaster","terrible",
        "horrible","worst","hate","hated","stupid","trite","banal","derivative",
        "mawkish","saccharine","overlong","pretentious","stale","generic",
        "incoherent","unfunny","humorless"
    ]
    neg_phrases = ["waste of time","falls flat","doesn't work","does not work","not worth","too slow","too long"]
    pos = 0
    for term in pos_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no|isn't|wasn't|doesn't|don't|didn't|cannot|can't)\b", pre):
                continue
            pos += 1
    for phrase in pos_phrases:
        for m in re.finditer(r"\b" + re.escape(phrase) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no|isn't|wasn't|doesn't|don't|didn't|cannot|can't)\b", pre):
                continue
            pos += 1
    neg = 0
    for term in neg_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 15):m.start()]
            if re.search(r"\b(?:not|never|no)\b", pre):
                continue
            neg += 1
    for phrase in neg_phrases:
        neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", t))
    contrast = re.search(r"\b(?:but|however|though|although|yet|unfortunately|still|overall|in the end|ultimately)\b", t)
    if contrast:
        tail = t[contrast.end():]
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail))
    if len(t) > 70:
        tail35 = t[int(len(t) * 0.65):]
        for term in pos_terms:
            pos += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in pos_phrases:
            pos += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
        for term in neg_terms:
            neg += len(re.findall(r"\b" + re.escape(term) + r"\b", tail35))
        for phrase in neg_phrases:
            neg += len(re.findall(r"\b" + re.escape(phrase) + r"\b", tail35))
    strong = ["must-see","must see","worth watching","worth seeing","deserves a look","highly recommend","works beautifully","works perfectly","a must see"]
    if neg == 0:
        for sp in strong:
            if re.search(r"\b" + re.escape(sp) + r"\b", t):
                return 1
    if pos >= 2 and pos - neg >= 2:
        return 1
    if contrast and pos >= 2 and pos > neg:
        return 1
    if pos >= 3 and pos - neg >= 1:
        return 1
    return -1



def lf_pos_accessible_fun_balance(text):
    import re
    t = text.lower()
    if len(t) < 8:
        return -1
    pos = {
        "fun", "funny", "hilarious", "laugh", "laughs", "laugh-out-loud",
        "entertaining", "entertainment", "enjoy", "enjoys", "enjoyable", "enjoyment",
        "delight", "delightful", "pleasant", "charming", "witty", "clever", "rollicking",
        "adventure", "adventurous", "thrilling", "thrill", "gripping", "riveting",
        "engrossing", "captivating", "spellbinding", "suspenseful", "scary", "creepy",
        "accessible", "comprehensible", "kid-friendly", "family-friendly", "all ages",
        "crowd-pleaser", "crowd pleaser", "good time", "watchable", "appealing",
        "likable", "likeable", "delights", "pleasure", "treat", "gem", "winner",
        "enthralling", "exhilarating", "rousing", "lively", "breezy", "spirited",
        "sprightly", "playful", "whimsical", "sweet", "warm-hearted", "feel-good",
        "feel good", "uproarious", "comical", "comedic"
    }
    neg = {
        "boring", "dull", "tedious", "lifeless", "unfunny", "clumsy", "messy", "flat",
        "fails", "fail", "waste", "wasted", "disappointing", "disappointment", "unwatchable",
        "stupid", "dumb", "predictable", "forgettable", "drags", "drags on", "lags",
        "stale", "tired", "bland", "generic", "formulaic", "derivative", "overlong",
        "too long", "feels long", "a bit long", "unconvincing", "contrived", "sloppy"
    }
    neg_pos = len(re.findall(r"\b(?:not|n't|never|hardly|barely)\s+(?:\w+\s+){0,2}(?:fun|funny|hilarious|entertaining|enjoyable|enjoy|delightful|charming|witty|clever|gripping|riveting|engrossing|captivating|thrilling|suspenseful|accessible|comprehensible|watchable|appealing|likable|likeable|pleasant|good time|gem|treat)\b", t))
    neg_pos += len(re.findall(r"\bno\s+(?:fun|funny|entertaining|enjoyment|delight|charm|appeal|thrill|good time)\b", t))
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    score = pos_hits - 1.5*neg_hits - 2*neg_pos
    if pos_hits == 0:
        return -1
    if score >= 2:
        return 1
    if score >= 1 and neg_hits == 0 and neg_pos == 0:
        return 1
    if score >= 1 and len(t) >= 30 and neg_hits <= 1 and neg_pos == 0:
        return 1
    return -1

def lf_neg_execution_balance(text):
    import re
    t = text.lower()
    if len(t) < 12:
        return -1
    neg = {
        "drags", "drag", "dragged", "lagging", "lags", "lag", "lagged", "tedious", "tedium",
        "plodding", "listless", "lifeless", "sluggish", "wears thin", "wears out", "wearing thin",
        "thin", "hollow", "shallow", "underdeveloped", "underwritten", "unconvincing",
        "clumsy", "clunky", "sloppy", "muddled", "incoherent", "forgettable", "predictable",
        "formulaic", "derivative", "disjointed", "contrived", "strained", "sputters", "fizzles",
        "falls flat", "fall flat", "misfire", "misfires", "wasted", "squanders", "squandered",
        "fails", "fail", "failed", "failure", "weak", "weakened", "flat", "stale", "tired",
        "generic", "bland", "dull", "boring", "unfunny", "messy", "uneven", "disappointing",
        "disappoints", "disappointment", "unsatisfying", "confusing", "confused", "pretentious",
        "pretension", "self-indulgent", "overlong", "overstays", "slogs", "slog", "stumbles",
        "falters", "collapses", "falls apart", "falls short", "lacks", "lack", "lacking",
        "misses", "missed", "hurts", "undermines", "detracts", "dilutes", "weighs down",
        "brings down", "by the numbers", "goes through the motions", "on autopilot",
        "no life of its own", "any life of its own", "no pulse", "no soul", "drags on",
        "lags badly", "too busy", "feels long", "feels a bit long", "a bit long",
        "runs out of steam"
    }
    pos = {
        "works", "working", "charming", "engaging", "effective", "moving", "smart", "sharp",
        "clever", "enjoyable", "delightful", "compelling", "gripping", "riveting", "beautiful",
        "superb", "wonderful", "excellent", "great", "good", "fun", "funny",
        "entertaining", "satisfying", "powerful", "touching", "memorable", "refreshing",
        "impressive", "masterful", "assured", "confident", "elegant", "lovely", "heartfelt",
        "sincere", "captivating", "engrossing", "thrilling", "witty", "inventive",
        "original", "ambitious", "successful", "succeeds"
    }
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if re.search(r"\b(not|n't|never|hardly|barely)\s+(too\s+|very\s+|that\s+)?(bad|boring|dull|tedious|long|slow|weak|sloppy|messy|predictable|forgettable|thin|hollow|shallow|flat|stale|tired|unfunny|clumsy|busy)\b", t):
        neg_hits = max(0, neg_hits - 2)
    if neg_hits == 0:
        return -1
    total = neg_hits - pos_hits
    if total >= 2:
        return 0
    if total == 1 and pos_hits == 0 and len(t) >= 35:
        return 0
    if neg_hits >= 2 and pos_hits <= 1 and len(t) >= 35:
        return 0
    return -1

def lf_neg_faint_praise(text):
    import re
    t = text.lower()
    if len(t) < 8:
        return -1
    pats = [
        r"\bnot\b[^.,!?]{0,30}\b(enough|all that|as (good|funny|scary|engaging|original|convincing|memorable|effective|interesting|entertaining|satisfying|enjoyable|moving|touching|clever|smart))\b",
        r"(?:n't|never|hardly|barely|far from|not quite)\b[^.,!?]{0,30}\b(enough|as (good|funny|scary|engaging|original|convincing|memorable|effective|interesting|entertaining|satisfying|enjoyable|moving|touching|clever|smart))\b",
        r"\b(doesn't|does not|don't|do not|isn't|is not|aren't|are not|never|fails? to|failed to)\b[^.,!?]{0,25}\b(quite|really|fully|entirely)?\s*(manage|work|succeed|deliver|convince|engage|entertain|amount to|add up|come together|hold together)\b",
        r"\bfails? to\b",
        r"\bfell short\b",
        r"\bfalls? (flat|short)\b",
        r"\bleaves? (much|a lot|plenty|something) to be desired\b",
        r"\bmisses? (the mark|the boat|the point)\b",
        r"\bnot enough\b",
        r"\bnot original\b",
        r"\bnot too much of anything\b",
        r"\bstopped challenging (himself|herself|themselves)\b",
        r"\bhardly (works|succeeds|convinces?|engages?|funny|entertaining|memorable|original|effective)\b",
        r"\bisn't (very |particularly |especially )?(good|funny|scary|engaging|original|convincing|memorable|effective|interesting|entertaining)\b",
        r"\bnot (very |particularly |especially )?(good|funny|scary|engaging|original|convincing|memorable|effective|interesting|entertaining)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_craft_uplift_balance(text):
    import re
    t = text.lower()
    if len(t) < 8:
        return -1
    pos = {
        "craft", "crafted", "craftsmanship", "assured", "confident", "elegant", "graceful",
        "exquisite", "impeccable", "superb", "masterful", "masterpiece", "remarkable",
        "memorable", "radiant", "joyful", "joyous", "delightful", "delight", "uplifting",
        "hopeful", "illuminating", "illuminated", "moving", "touching", "resonant",
        "resonance", "poignant", "satisfying", "rewarding", "rich", "subtle", "nuanced",
        "authentic", "sincere", "heartfelt", "warm", "generous", "lovely", "beautiful",
        "stunning", "breathtaking", "sublime", "triumph", "triumphant", "achievement",
        "impressive", "inspired", "inspiring", "vivid", "luminous", "excellent", "great",
        "wonderful", "powerful", "grace", "elegance", "artful", "skilled", "polished",
        "oozes", "brimming", "richly"
    }
    neg = {
        "flawed", "uneven", "misses", "disappointing", "disappoints", "dull", "boring",
        "tedious", "lifeless", "hollow", "shallow", "thin", "weak", "sloppy", "clumsy",
        "muddled", "contrived", "predictable", "forgettable", "lacks", "lack", "fails",
        "fail", "falls short", "falls flat", "wasted", "messy", "overlong", "stale",
        "flat", "unconvincing", "clunky", "incoherent", "pretentious", "derivative",
        "formulaic", "generic", "bland", "hurts", "undermines", "not enough", "not quite",
        "feels long", "a bit long", "too long", "drags", "drags on", "lags", "lags badly",
        "fizzles", "sputters", "muddles", "stumbles"
    }
    last_contrast = -1
    for m in re.finditer(r"\b(but|however|though|although|yet|still)\b", t):
        last_contrast = m.start()
    if last_contrast >= 0:
        head = t[:last_contrast]
        tail = t[last_contrast:]
    else:
        head = t
        tail = ""
    pos_head = 0
    for w in pos:
        pos_head += len(re.findall(r"\b" + re.escape(w) + r"\b", head))
    neg_head = 0
    for w in neg:
        neg_head += len(re.findall(r"\b" + re.escape(w) + r"\b", head))
    pos_tail = 0
    for w in pos:
        pos_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    neg_tail = 0
    for w in neg:
        neg_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    neg_pos = len(re.findall(r"\b(?:not|n't|never|hardly|barely)\s+(?:\w+\s+){0,2}(?:craft|crafted|assured|elegant|graceful|exquisite|impeccable|superb|masterful|remarkable|memorable|joyful|delightful|uplifting|hopeful|illuminating|moving|touching|resonant|poignant|satisfying|rewarding|rich|subtle|authentic|heartfelt|lovely|beautiful|stunning|breathtaking|sublime|triumph|impressive|inspired|inspiring|vivid|luminous)\b", t))
    score = pos_head + 1.5*pos_tail - neg_head - 1.5*neg_tail - 2*neg_pos
    total_pos = pos_head + pos_tail
    total_neg = neg_head + neg_tail
    if total_pos == 0:
        return -1
    if score >= 2:
        return 1
    if score >= 1 and total_neg == 0 and total_pos >= 1:
        return 1
    if score >= 1 and len(t) >= 30 and total_neg <= 1:
        return 1
    return -1

def lf_neg_overlong_runtime(text):
    import re
    t = text.lower()
    if len(t) < 10:
        return -1
    if re.search(r"\b(never|not|doesn't|does not|isn't|is not|without|hardly)\s+(feels?|seems?|drag\w*|too long)\b", t):
        return -1
    if re.search(r"\b(never|doesn't|does not|isn't|is not)\s+(too )?long\b", t):
        return -1
    pats = [
        r"\b(feels?|seems?|is|runs?|gets?)\s+(a bit |a little |rather |somewhat |just |quite )?(too )?long\b",
        r"\btoo long\b",
        r"\boverlong\b",
        r"\boutstays? (its|their) welcome\b",
        r"\bruns? out of steam\b",
        r"\bruns? on (for )?too long\b",
        r"\b(even )?(at|in) (just )?\d{2,3}\s*(minutes?|mins?)\b[^.]{0,40}\b(feels?|seems?|long|slow|drag\w*)",
        r"\b\d{2,3}\s*(minutes?|mins?)\b[^.]{0,40}\b(feels?|seems?)\s+(a bit |a little |rather |somewhat )?long\b",
        r"\b(wears?|wearing) on\b",
        r"\bslow(ly)?[ -]?(pace|paced|pacing|going|moving)\b",
        r"\b(crawls?|slogs?) (along|through|by)\b",
        r"\b(drags? (on|along|through|in the middle|badly))\b",
        r"\bfeels? (a bit |a little |rather |somewhat )?(long|slow)\b",
        r"\b(lasts?|clocking in at|running time of)\s+\d{2,3}\s*(minutes?|mins?)\b[^.]{0,40}\b(too long|long|feels?|slow|drag)",
        r"\b(a bit|a little|slightly|rather|somewhat) (too )?long\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_neg_craft_failure_balance(text):
    import re
    t = text.lower()
    neg = ["slovenly", "primitive", "pointless", "insipid", "tedious", "plodding", "lifeless", "clumsy", "incoherent", "contrived", "bland", "stale", "generic", "hackneyed", "derivative", "vapid", "tepid", "shrill", "grating", "wooden", "amateurish", "sloppy", "muddled", "shallow", "superficial", "dreary", "lumbering", "disjointed", "unconvincing", "boring", "dull", "mediocre", "forgettable", "waste", "mess", "bad", "poor", "weak"]
    pos = ["beautiful", "beautifully", "gorgeous", "masterful", "remarkable", "extraordinary", "compelling", "riveting", "absorbing", "memorable", "powerful", "witty", "clever", "charming", "delightful", "hilarious", "poignant", "nuanced", "vivid", "vibrant", "fresh", "original", "insightful", "intelligent", "assured", "stunning", "exquisite", "superb", "brilliant", "excellent"]
    guard = re.compile(r"(?:not|n't|never|no|hardly|barely)\s*$")
    nc = 0
    for w in neg:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if guard.search(t[max(0, m.start() - 9):m.start()]):
                continue
            nc += 1
    pc = 0
    for w in pos:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if guard.search(t[max(0, m.start() - 9):m.start()]):
                continue
            pc += 1
    if nc >= 1 and nc - 2 * pc >= 1:
        return 0
    return -1

def lf_pos_ambition_vision_balance(text):
    import re
    t = text.lower()
    pos = ["ambitious", "provocative", "intelligent", "insightful", "thoughtful", "perceptive", "nuanced", "complex", "challenging", "daring", "bold", "subversive", "uncompromising", "visionary", "refreshing", "original", "fresh", "unexpected", "surprising", "unique", "authentic", "honest", "sincere", "beautifully", "beautiful", "emotional", "moving", "affecting", "touching", "resonant", "resonates", "immersive", "engrossing", "gripping", "riveting", "captivating", "absorbing", "vibrant", "vivid", "luminous", "rich", "layered", "cinematic", "powerful", "poignant", "tender", "warm", "human", "charming", "witty", "clever", "delightful", "inventive", "imaginative", "assured", "confident", "polished", "superb", "excellent", "outstanding", "marvelous", "remarkable", "extraordinary", "brilliant", "masterful", "masterpiece", "triumph", "gem"]
    neg = ["predictable", "formulaic", "generic", "shallow", "superficial", "bland", "dull", "boring", "tedious", "clumsy", "incoherent", "contrived", "derivative", "hackneyed", "unoriginal", "stale", "mess", "disappointment", "waste", "forgettable", "lifeless", "plodding", "wooden", "amateurish", "sloppy", "muddled", "pointless", "insipid", "vapid", "weak", "poor", "bad", "flat", "flawed", "uneven", "unconvincing", "overlong", "draggy", "lacks"]
    guard = re.compile(r"(?:not|n't|never|no|hardly|barely)\s*$")
    pc = 0
    for w in pos:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if guard.search(t[max(0, m.start() - 9):m.start()]):
                continue
            pc += 1
    nc = 0
    for w in neg:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if guard.search(t[max(0, m.start() - 9):m.start()]):
                continue
            nc += 1
    if pc >= 1 and pc - 2 * nc >= 1:
        return 1
    return -1

def lf_neg_negated_praise_pattern(text):
    import re
    t = text.lower()
    pat1 = r"\b(?:not|never|hardly|barely|no)\b(?:\s+\w+){0,2}\s+(?:a\s+|an\s+)?(?:very\s+|particularly\s+|especially\s+|all that\s+)?(?:good|great|funny|entertaining|interesting|original|worth|compelling|convincing|memorable|engaging|fun|smart|scary|exciting|moving|effective|successful|special|fresh)\b"
    for m in re.finditer(pat1, t):
        if re.search(r"\b(?:only|just|doubt|question|wonder|less|few)\b", m.group(0)):
            continue
        return 0
    pat2 = r"(?:n't|\bnot\b)\s+(?:a\s+|an\s+)?(?:very\s+|particularly\s+|especially\s+)?(?:good|great|funny|entertaining|interesting|original|worth|compelling|convincing|memorable|engaging|smart|effective|special)\b"
    for m in re.finditer(pat2, t):
        seg = m.group(0)
        if "only" in seg or "just" in seg:
            continue
        return 0
    pat3 = r"\b(?:little more than|nothing more than|no better than|can't be called|cannot be called|falls? flat|fails? to|doesn't offer|doesn't deliver|doesn't work|doesn't hold|never gets (?:to|there|going|beyond|started)|misses the mark|missed the mark|misses the boat|hardly worth|scarcely worth)\b"
    if re.search(pat3, t):
        return 0
    return -1

def lf_pos_concessive_resolution(text):
    import re
    t = text.lower()
    pos = r"(?:gets the job done|does the trick|gets to you|gets under your skin|hits the mark|worth (?:seeing|watching|a look|a try|the effort|checking out|your time)|is worth|keeps? (?:you|one|the audience) (?:interested|watching|engaged|entertained|involved|hooked)|still works|really works|holds? (?:up|together|one's interest|your interest|the screen)|charming|entertaining|enjoyable|engaging|effective|compelling|moving|funny|fun to watch|delightful|succeeds|shines|lovely|amusing|pleasing|wins you over)"
    neg_after = r"\b(?:fails?|flops?|boring|dull|tedious|mess|waste|bad|poor|weak|disappoint\w*|lacks?|never|not|isn't|doesn't|can't|stale|bland|clumsy|incoherent|forgettable|mediocre)\b"
    neg_before = r"(?:not|n't|never|hardly|barely|fails?|cannot|lacks?|no longer)"
    for m in re.finditer(r"\b(?:but|however|still|yet|though)\b[^.!?]{0,80}?" + pos, t):
        pm = re.search(pos, m.group(0))
        pstart = m.start() + pm.start()
        pend = m.start() + pm.end()
        if re.search(neg_before, t[max(0, pstart - 25):pstart]):
            continue
        rest = t[pend:]
        e = re.search(r"[.!?]", rest)
        tail = rest[:e.start()] if e else rest
        if re.search(neg_after, tail):
            continue
        return 1
    for m in re.finditer(r"\b(?:despite|in spite of)\b[^.!?]{0,80}?" + pos, t):
        pm = re.search(pos, m.group(0))
        pstart = m.start() + pm.start()
        pend = m.start() + pm.end()
        if re.search(neg_before, t[max(0, pstart - 25):pstart]):
            continue
        rest = t[pend:]
        e = re.search(r"[.!?]", rest)
        tail = rest[:e.start()] if e else rest
        if re.search(neg_after, tail):
            continue
        return 1
    if re.search(r"\b(?:flawed but|in its own (?:floundering |small |modest |simple |clumsy |rough )?way)\b[^.!?]{0,50}\b(?:gets? (?:to you|the job done|under your skin)|works|charming|moving|entertaining|succeeds)\b", t):
        return 1
    return -1

def lf_neg_derivative_rehash_pattern(text):
    import re
    t = text.lower()
    pat1 = r"\b(?:rehash(?:es|ed|ing)?|retread(?:s|ing)?|recycl(?:ed|es|ing)|ripoff|rip-off|assembly-line|by-the-numbers|by the numbers|cookie-cutter|nothing new|old themes|old ground|formulaic|unoriginal|half-baked|reheated|second-hand|watered-down|dumbed-down|done to death)\b"
    if re.search(pat1, t):
        return 0
    if re.search(r"\b(?:i've|we've|you've)\s+seen\s+(?:it|this|that|better)\s+(?:before|all before|already|a thousand times|too many times|somewhere)\b", t):
        return 0
    if re.search(r"\bseen\s+(?:it|this|that)\s+before\b", t):
        return 0
    if re.search(r"\bbeen there,?\s+done that\b", t):
        return 0
    if re.search(r"\b(?:ruined|butchered|destroyed|desecrated|mangled|trampled|rapes|pillages|incinerates|insults?|wrecks?|tarnishes?|vandalizes?)\b[^.!?]{0,45}\b(?:classic|original|masterpiece|franchise|series|legacy|memory|source material)\b", t):
        return 0
    if re.search(r"\b(?:an insult to|a slap in the face)\b", t):
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_praise_balance, lf_neg_contrast_balance, lf_neg_contrast_clause_pattern, lf_pos_affect_recommend, lf_pos_accessible_fun_balance, lf_neg_execution_balance, lf_neg_faint_praise, lf_pos_craft_uplift_balance, lf_neg_overlong_runtime, lf_neg_craft_failure_balance, lf_pos_ambition_vision_balance, lf_neg_negated_praise_pattern, lf_pos_concessive_resolution, lf_neg_derivative_rehash_pattern]
