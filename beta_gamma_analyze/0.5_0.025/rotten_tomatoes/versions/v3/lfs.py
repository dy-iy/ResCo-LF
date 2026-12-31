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

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_praise_balance, lf_neg_contrast_balance, lf_neg_contrast_clause_pattern, lf_pos_affect_recommend]
