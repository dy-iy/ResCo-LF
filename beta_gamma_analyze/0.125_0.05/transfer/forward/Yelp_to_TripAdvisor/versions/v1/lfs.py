"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b"
        r"|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) "
        r"(?:very |really )?(?:friendly|helpful|attentive)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_product(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:delicious|fantastic|amazing|excellent|great)\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|coffee|burger) (?:was|is) "
        r"(?:really |absolutely )?(?:delicious|excellent|fantastic)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|"
        r"can't wait to (?:go back|return)|love this place)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_negative_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|rude|unprofessional|slow)\s+"
        r"(?:service|staff|waiter|waitress|experience|customer service)\b"
        r"|\b(?:the|our) (?:service|staff|waiter|waitress) (?:is|was|were) (?:very |really )?"
        r"(?:terrible|awful|horrible|rude|unprofessional)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_quality(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:disgusting|inedible|stale|undercooked|overcooked)\s+(?:food|meal|pizza|sushi|chicken|burger)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|chicken|burger) (?:was|came out) "
        r"(?:completely |still )?(?:cold|inedible|undercooked|overcooked|burnt)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_return(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:never (?:go|going|come|coming) back|will (?:not|never) (?:return|be back)|"
        r"won't be back|do not recommend|don't recommend|avoid this place|"
        r"worst (?:service|experience|restaurant))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_lexicon_weighted(text):
    import re
    t = text.lower()
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund"]
    if re.search(r"\b(never again|won'?t (?:be back|return)|will not (?:be back|return)|not coming back|not returning|wouldn'?t recommend|would not recommend|don'?t recommend|won'?t be returning)\b", t):
        return -1
    if re.search(r"\b(?:not|isn'?t|wasn'?t|weren'?t|aren'?t|didn'?t|doesn'?t)\s+(?:really\s+|the\s+|very\s+|that\s+|so\s+)?(?:good|great|best|worth|impressed|thrilled|happy|recommend|as good)\b", t):
        return -1
    if re.search(r"\b(failed to meet|below (?:my|our) expectations|expected better|did not live up to|didn'?t live up to)\b", t):
        return -1
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5 and tp > tn:
        return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower()
    p = r"(never again|never coming back|not coming back|won'?t be (?:back|returning)|will not be back|would not (?:go back|return)|wouldn'?t (?:go back|return|recommend)|(?:do not|don'?t) recommend|don'?t waste (?:your )?(?:money|time)|save (?:your )?(?:money|time)|stay away|steer clear|avoid (?:this place|at all costs)|not worth (?:the |it|your |my )|worst (?:experience|service|meal|food|place|restaurant|burger|pizza)|go somewhere else|eat elsewhere|find (?:a )?better|zero stars|0 stars|one star|waste of (?:money|time)|can'?t recommend)"
    if re.search(p, t):
        return 0
    return -1

def lf_neg_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["disappoint", "rude", "overpriced", "bland", "soggy", "burnt", "dirty", "worst", "terrible", "awful", "mediocre", "unimpressed", "incompetent", "stale", "greasy", "ignored", "unprofessional", "undercooked", "ripoff", "rip off", "gross", "nasty", "lukewarm", "slow", "unacceptable", "inedible"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous"]
    neg_phr = ["not good", "not great", "not impressed", "not a fan", "nothing special", "not worth", "didn't like", "did not like", "do not recommend", "don't recommend", "wouldn't recommend", "won't be back", "not coming back", "never again", "not fresh", "no flavor", "not what i expected", "too long", "waited"]
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    for p in neg_phr:
        neg_hits += 2 * t.count(p)
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    tail = t[int(len(t) * 0.62):]
    tn = 0
    tp = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = (neg_hits - pos_hits) + (tn - tp)
    if neg_hits >= 2 and score >= 3:
        return 0
    return -1

def lf_pos_endorsement_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(never again|not coming back|won'?t be back|one star|0 stars|zero stars)", t):
        return -1
    p = r"(highly recommend|definitely recommend|would definitely recommend|can'?t wait to (?:go back|return|come back)|will definitely be back|definitely be back|definitely coming back|will be back|new favorite|one of my favorites?|love this place|love it here|never disappoints?|never had a bad|worth every penny|blown away|go-?to (?:spot|place|joint)|5 stars|five stars|10 ?/ ?10|top notch|hidden gem|can'?t go wrong|didn'?t disappoint|did not disappoint)"
    if re.search(p, t):
        return 1
    return -1

def lf_neg_service_friction(text):
    import re
    t = text.lower()
    strong = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "unacceptable", "incompetent", "never again", "not worth", "inedible", "disappoint", "frustrating", "unprofessional", "attitude"]
    weak = ["wait", "minutes", "hour", "never", "told", "asked", "said", "forgot", "ignored", "wrong", "cold", "slow", "remade", "refund", "complain", "manager", "left"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "awesome", "recommend", "favorite"]
    s = 0
    for w in strong:
        s += len(re.findall(r"\b" + re.escape(w), t))
    k = 0
    for w in weak:
        k += len(re.findall(r"\b" + re.escape(w), t))
    p = 0
    for w in pos:
        p += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if s >= 2 and k >= 5 and p <= 2:
        return 0
    return -1



def lf_pos_short_endorsement(text):
    import re
    t = text.lower()
    if len(t) > 240:
        return -1
    pos = ["best","great","good","delicious","amazing","awesome","love","loved","excellent","favorite","fantastic","perfect","yummy","wonderful","nice","tasty","friendly","recommend","gem","fresh","superb","solid"]
    neg = ["worst","bad","rude","terrible","awful","horrible","disappointed","disappointing","mediocre","bland","dirty","slow","soggy","overpriced","not good","not great","meh","not worth","closed","no longer"]
    strong = ["best","amazing","awesome","delicious","favorite","excellent","fantastic","perfect","superb","wonderful","love","loved"]
    pc = 0
    strongc = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 12):m.start()]
            if re.search(r"(not |n't |never |no )\s*$", pre):
                continue
            pc += 1
            if w in strong:
                strongc += 1
    nc = 0
    for w in neg:
        if " " in w:
            nc += t.count(w)
        else:
            nc += len(re.findall(r'\b' + w + r'\b', t))
    if nc > 0:
        return -1
    if pc >= 2 or (pc >= 1 and strongc >= 1) or (pc >= 1 and len(t) <= 80):
        return 1
    return -1

def lf_neg_complaint_narrative(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    cues = ["told","asked","said","manager","minutes","waited","money","refund","charged","called","complaint","apologize","took forever","still waiting","never came","wrong order","overcharged"]
    neg = ["bad","horrible","worst","rude","awful","terrible","disappointed","disappointing","unacceptable","ridiculous","dirty","cold","soggy","bland","poor","waste","not good","not great","never again","not going back","won't be back","will not be back","didn't","wasn't","i won't","won't return"]
    pos = ["great","delicious","amazing","awesome","love","loved","excellent","fantastic","perfect","friendly","tasty","favorite","wonderful","best","nice","recommend"]
    cc = 0
    for w in cues:
        if " " in w:
            cc += t.count(w)
        else:
            cc += len(re.findall(r'\b' + w + r'\b', t))
    nc = 0
    for w in neg:
        if " " in w or "'" in w:
            nc += t.count(w)
        else:
            nc += len(re.findall(r'\b' + w + r'\b', t))
    pc = 0
    for w in pos:
        pc += len(re.findall(r'\b' + w + r'\b', t))
    if cc >= 3 and nc >= 2 and nc > pc:
        return 0
    if cc >= 2 and nc >= 3 and nc >= pc:
        return 0
    return -1

def lf_neg_lexicon_discourse(text):
    import re
    t = text.lower()
    n = len(t)
    cut = int(n * 0.62)
    cm = None
    for m in re.finditer(r'\b(but|however|though|unfortunately|sadly|overall|bottom line|in the end|honestly)\b', t):
        cm = m.start()
    pos = ["great","delicious","amazing","awesome","love","loved","excellent","fantastic","perfect","friendly","tasty","favorite","wonderful","fresh","recommend","best","nice","good","yummy","gem"]
    neg = ["disappointed","disappointing","mediocre","underwhelming","overpriced","bland","rude","slow","dirty","terrible","awful","horrible","worst","unprofessional","inattentive","soggy","greasy","meh","average","nothing special","not impressed","was not impressed","wasn't impressed","not worth","waste of money","mistake","poor service","never again","will not be back","will not return","won't be back","not good","not great","too expensive","not what i expected","expected better","hoped for better","fell short","rip off","rip-off","apologize","apology"]
    ps = 0.0
    ns = 0.0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            s = m.start()
            pre = t[max(0, s - 14):s]
            if re.search(r"(not |n't |never |no |isn't |wasn't )\s*$", pre):
                continue
            wt = 1.0
            if s >= cut:
                wt *= 2.0
            if cm is not None and s >= cm:
                wt *= 1.5
            ps += wt
    for w in neg:
        if " " in w or "'" in w or "-" in w:
            ms = [m.start() for m in re.finditer(re.escape(w), t)]
        else:
            ms = [m.start() for m in re.finditer(r'\b' + w + r'\b', t)]
        for s in ms:
            wt = 1.0
            if s >= cut:
                wt *= 2.0
            if cm is not None and s >= cm:
                wt *= 1.5
            ns += wt
    if ns >= 3.0 and ns - ps >= 1.5:
        return 0
    return -1

def lf_neg_mediocre_framing(text):
    import re
    t = text.lower()
    strong = ["disappointed","disappointing","underwhelming","mediocre","not impressed","wasn't impressed","was not impressed","not worth","nothing special","never again","will not be back","will not return","won't be back","won't return","wouldn't go back","would not go back","expected better","hoped for better","not what i expected","fell short","rip off","ripoff","not going back","not that good","not as good"]
    soft = ["just ok","only ok","just okay","only okay","pretty ok","so-so","so so","meh","average at best","nothing to write home","just fine","just average","hit or miss","inconsistent","ok at best","okay at best"]
    extra = ["bland","rude","slow","dry","cold","tiny","waited","expensive","overpriced","bad","wrong","messy","dirty","loud","unfriendly","inattentive","soggy","greasy"]
    sc = 0
    for w in strong:
        if " " in w or "'" in w:
            sc += t.count(w)
        else:
            sc += len(re.findall(r'\b' + w + r'\b', t))
    oc = 0
    for w in soft:
        if " " in w or "-" in w:
            oc += t.count(w)
        else:
            oc += len(re.findall(r'\b' + w + r'\b', t))
    ec = 0
    for w in extra:
        ec += len(re.findall(r'\b' + w + r'\b', t))
    if sc >= 2:
        return 0
    if sc >= 1 and oc >= 1:
        return 0
    if sc >= 1 and ec >= 2:
        return 0
    if oc >= 2 and ec >= 2:
        return 0
    return -1

def lf_pos_lexicon_discourse(text):
    import re
    t = text.lower()
    n = len(t)
    cut = int(n * 0.6)
    pos = ["great", "delicious", "amazing", "awesome", "love", "loved", "loves", "excellent", "fantastic", "perfect", "friendly", "tasty", "favorite", "favourite", "wonderful", "fresh", "recommend", "best", "yummy", "gem", "must try", "must-try", "will be back", "definitely be back", "coming back", "spot on", "highly recommend", "can't wait", "worth it", "impressed", "happy", "pleased", "satisfied", "superb", "divine", "phenomenal", "outstanding", "delish", "good", "nice", "fun", "cute", "cozy", "clean"]
    neg = ["disappointed", "disappointing", "mediocre", "underwhelming", "overpriced", "bland", "rude", "slow", "dirty", "terrible", "awful", "horrible", "worst", "soggy", "greasy", "meh", "not worth", "waste", "never again", "not going back", "won't be back", "will not be back", "not good", "not great", "too expensive", "expected better", "hoped for better", "problem", "complaint", "wrong", "came out cold", "waited", "long wait", "non-existent", "nonexistent", "not so much", "not returning", "not coming back", "never coming back", "avoid", "different story", "not a fan", "fell flat", "failed", "too long", "took forever", "big boo", "too bad", "bad"]
    ps = 0.0
    ns = 0.0
    pos_tail = 0.0
    neg_tail = 0.0
    for w in pos:
        if " " in w or "-" in w or "'" in w:
            ms = [m.start() for m in re.finditer(re.escape(w), t)]
        else:
            ms = [m.start() for m in re.finditer(r'\b' + w + r'\b', t)]
        for s in ms:
            pre = t[max(0, s - 20):s]
            if re.search(r"(?:not|n't|never|no|hardly|nothing|less)\s+(?:\w+\s+){0,2}$", pre):
                continue
            wt = 1.0
            if s >= cut:
                wt *= 2.0
                pos_tail += wt
            ps += wt
    for w in neg:
        if " " in w or "'" in w or "-" in w:
            ms = [m.start() for m in re.finditer(re.escape(w), t)]
        else:
            ms = [m.start() for m in re.finditer(r'\b' + w + r'\b', t)]
        for s in ms:
            wt = 1.0
            if s >= cut:
                wt *= 2.0
                neg_tail += wt
            ns += wt
    if re.search(r"\b(not|never|won't|will not|wouldn't|don't|do not)\b[^.!?]{0,35}\b(return|back|recommend|go again)\b", t):
        if not re.search(r"wouldn't hesitate|won'?t be back as (?:often|much|frequently)", t):
            ns += 2.0
            neg_tail += 2.0
    for m in re.finditer(r"\b(?:not|wasn'?t|isn'?t|weren'?t|aren'?t|never|hardly)\s+(?:really\s+|that\s+|very\s+|too\s+|all that\s+)?(?:good|great|amazing|awesome|delicious|the best|worth it|impressed|thrilled|satisfied|friendly|fresh|clean)\b", t):
        ns += 1.5
        if m.start() >= cut:
            neg_tail += 1.5
    if re.search(r"\b(failed (?:my|our|to meet)?\s*expectations?|below (?:my|our) expectations|did not meet|not up to|so much better than|big boo)\b", t):
        ns += 2.0
        neg_tail += 2.0
    if re.search(r"\b(?:good points?|the good|pros|pluses)\b", t) and re.search(r"\b(?:the bad|bad points?|bad|cons|downsides?|the ugly)\b\s*[:\-]", t):
        ns += 2.5
        neg_tail += 2.5
    if ns >= ps * 0.75 and ns >= 2.0:
        return -1
    if neg_tail >= 2.0 and pos_tail <= neg_tail + 1.0:
        return -1
    if ps >= 3.0 and ps - ns >= 2.0 and pos_tail >= neg_tail:
        return 1
    return -1



def lf_neg_mixed_tail_balance(text):
    import re
    t = text.lower()
    pos_terms = ["great", "good", "love", "loved", "amazing", "delicious", "awesome", "excellent", "favorite", "friendly", "nice", "best", "enjoyed", "perfect", "fresh", "tasty", "recommend", "wonderful", "fantastic", "happy", "impressed", "worth it", "well worth", "worth the wait", "generous", "attentive", "cozy", "clean", "solid", "decent", "above average", "slow cooked", "slow smoked", "slow roasted"]
    neg_terms = ["not worth", "overpriced", "expensive", "mediocre", "average at best", "nothing special", "meh", "disappoint", "so so", "just ok", "just okay", "was ok", "was okay", "bland", "dry", "slow", "rude", "dirty", "cold", "soggy", "overcooked", "undercooked", "not good", "not great", "not impressed", "won't be back", "won't go back", "wouldn't recommend", "not recommend", "skip this", "skip it", "save your money", "waste of money", "rip off", "rip-off", "poor", "bad", "terrible", "awful", "horrible", "never again", "never go back", "my last time", "not coming back", "not going back", "too pricey", "too expensive", "small portions", "small portion", "no thanks", "not for me", "waited", "wait", "told us", "took forever", "forgot", "wrong order", "mixed up", "understaffed", "worst", "disappointing"]
    pos_terms = sorted(pos_terms, key=len, reverse=True)
    neg_terms = sorted(neg_terms, key=len, reverse=True)
    pos_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in pos_terms) + r")\b")
    neg_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in neg_terms) + r")\b")
    n = len(t)
    cut = int(n * 0.6)
    pos_h = 0
    pos_tail = 0
    for m in pos_pat.finditer(t):
        before = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s+(\w+\s+){0,1}$", before):
            continue
        pos_h += 1
        if m.start() >= cut:
            pos_tail += 1
    neg_h = 0
    neg_tail = 0
    for m in neg_pat.finditer(t):
        before = t[max(0, m.start() - 14):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s*(\w+\s*){0,1}$", before):
            continue
        neg_h += 1
        if m.start() >= cut:
            neg_tail += 1
    if neg_h < 2 or neg_tail < 1:
        return -1
    score = (neg_h + 2 * neg_tail) - (pos_h + 2 * pos_tail)
    if score >= 3:
        return 0
    return -1

def lf_neg_wait_delay_pattern(text):
    import re
    t = text.lower()
    dur = re.search(r"\b(\d{1,3}[\s-]*(min|mins|minute|minutes|hour|hours|hr|hrs|day|days)|\d{1,2}\s*-\s*\d{1,3}\s*(min\w*|hour\w*)|an?\s+hour(\s+and\s+(a\s+half|\d{1,2}\s*min\w*))?|half\s+an\s+hour|over\s+an\s+hour|more\s+than\s+an\s+hour)\b", t)
    if not dur:
        return -1
    wait_ctx = re.search(r"\b(wait(ed|ing)?|told|took|finally|still\s+(waiting|not)|never\s+(came|arrived|showed|got)|delay(ed)?|late|stood\s+there|sit(ting)?\s+there)\b", t)
    if not wait_ctx:
        return -1
    neg = re.search(r"\b(never\s+(came|arrived|showed|got|brought)|still\s+not|not\s+yet|stone\s+cold|cold|rude|wrong|missing|forgot(ten)?|unacceptable|ridiculous|terrible|awful|horrible|worst|disappoint\w*|my\s+last|won'?t\s+be\s+back|never\s+again|not\s+worth|overpriced|mediocre|poor|bad|stupid|nickle|nickel|taking\s+advantage|waste|frustrat\w*|annoy\w*)\b", t)
    if neg:
        return 0
    return -1

def lf_neg_value_money_lexicon(text):
    import re
    t = text.lower()
    neg_terms = ["not worth", "overpriced", "over priced", "too expensive", "way too expensive", "rip off", "rip-off", "ripoff", "nickel and dime", "nickle and dime", "nickel and diming", "nickle and diming", "nickel-and-dime", "overcharged", "over charged", "charged extra", "extra charge", "hidden fee", "hidden fees", "upcharge", "waste of money", "not worth the money", "not worth the price", "expensive for what", "pricey for what", "not a good value", "bad value", "poor value", "scam", "scammed", "gouging", "charge for everything", "charged for everything", "too much money", "way overpriced", "highway robbery", "taking advantage", "nickle and dimed"]
    pos_terms = ["reasonable price", "reasonable prices", "prices are reasonable", "good value", "great value", "good price", "great price", "affordable", "worth every penny", "worth the price", "worth the money", "great deal", "good deal", "fair price", "well priced", "priced well", "great prices", "good prices", "reasonable"]
    neg_terms = sorted(neg_terms, key=len, reverse=True)
    pos_terms = sorted(pos_terms, key=len, reverse=True)
    neg_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in neg_terms) + r")\b")
    pos_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in pos_terms) + r")\b")
    n = len(t)
    cut = int(n * 0.6)
    neg_h = 0
    neg_tail = 0
    for m in neg_pat.finditer(t):
        before = t[max(0, m.start() - 14):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s*$", before):
            continue
        neg_h += 1
        if m.start() >= cut:
            neg_tail += 1
    pos_h = 0
    pos_tail = 0
    for m in pos_pat.finditer(t):
        before = t[max(0, m.start() - 16):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s+(\w+\s+){0,1}$", before):
            continue
        pos_h += 1
        if m.start() >= cut:
            pos_tail += 1
    if neg_h == 0:
        return -1
    score = (neg_h + 2 * neg_tail) - (pos_h + 2 * pos_tail)
    if score >= 3 and neg_h >= pos_h:
        return 0
    return -1

def lf_neg_staff_treatment_balance(text):
    import re
    t = text.lower()
    neg_terms = ["rude", "rudest", "unprofessional", "disrespectful", "condescending", "dismissive", "snobby", "snob", "inconsiderate", "hostile", "abrasive", "unfriendly", "attitude problem", "bad attitude", "poor attitude", "terrible attitude", "horrible attitude", "nasty attitude", "ignored us", "ignored me", "ignored our", "treated us poorly", "treated us badly", "treated me poorly", "treated me badly", "poor treatment", "bad treatment", "terrible service", "horrible service", "awful service", "bad service", "unattentive", "inattentive", "never checked on us", "never came back", "forgot about us", "forgot our", "rolled her eyes", "rolled his eyes", "rolled their eyes", "very rude", "extremely rude", "downright rude", "horrible customer service", "bad customer service", "poor customer service", "awful customer service", "worst customer service", "snotty", "bitchy", "unhelpful", "not helpful", "unpleasant", "condescendingly", "sucks", "sucked"]
    pos_terms = ["friendly", "attentive", "helpful", "welcoming", "polite", "courteous", "professional", "kind", "patient", "accommodating", "went above and beyond", "great service", "good service", "excellent service", "wonderful service", "amazing service", "nice staff", "friendly staff", "attentive staff", "helpful staff", "great customer service", "excellent customer service", "super friendly", "thoughtful"]
    neg_terms = sorted(neg_terms, key=len, reverse=True)
    pos_terms = sorted(pos_terms, key=len, reverse=True)
    neg_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in neg_terms) + r")\b")
    pos_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in pos_terms) + r")\b")
    n = len(t)
    cut = int(n * 0.6)
    pos_h = 0
    pos_tail = 0
    for m in pos_pat.finditer(t):
        before = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s+(\w+\s+){0,1}$", before):
            continue
        pos_h += 1
        if m.start() >= cut:
            pos_tail += 1
    neg_h = 0
    neg_tail = 0
    for m in neg_pat.finditer(t):
        before = t[max(0, m.start() - 14):m.start()]
        if re.search(r"(not|n't|no|never|hardly|barely)\s*(\w+\s*){0,1}$", before):
            continue
        neg_h += 1
        if m.start() >= cut:
            neg_tail += 1
    if neg_h == 0:
        return -1
    score = (neg_h + 2 * neg_tail) - (pos_h + 2 * pos_tail)
    if score >= 3 and neg_h >= pos_h:
        return 0
    return -1



def lf_neg_recount_failure_structure(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    recount = ["told", "asked", "said", "explained", "mentioned", "called", "spoke", "went back", "came back", "waited", "i said", "he said", "she said"]
    fail = ["didn't", "did not", "never", "refused", "ignored", "wrong", "rude", "manager", "charged", "apology", "no one", "lied", "argued", "lost my business", "won't", "will not", "not returning", "worst", "horrible", "terrible", "bad"]
    tail = t[int(len(t) * 0.62):]
    r = sum(t.count(w) for w in recount)
    f = sum(t.count(w) for w in fail)
    tail_neg = any(w in tail for w in ["won't", "will not", "never", "lost my business", "not returning", "horrible", "terrible", "worst", "bad", "shame", "unacceptable", "disappointed", "no apology"])
    if r >= 1 and f >= 2 and (tail_neg or f >= 3):
        return 0
    if r >= 2 and f >= 1 and tail_neg:
        return 0
    return -1

def lf_neg_disappointed_expectation_balance(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    strong = ["wanted to like", "expected more", "not impressed", "underwhelmed", "disappointing", "disappointed", "fell short", "nothing special", "nothing particularly", "average at best", "pretty average", "just ok", "just okay", "only ok", "only okay", "not worth", "wouldn't go back", "would not go back", "won't be back", "won't return", "not returning", "overpriced", "over priced", "not fresh", "too dark", "too loud", "uncomfortable", "uncomfy", "meh", "lacked", "lacking", "nothing to write home", "mediocre", "nope"]
    weak = ["didn't", "did not", "don't", "not great", "not good", "not happy", "too long", "waited", "expensive", "rude", "ignored", "slow", "wrong"]
    pos = ["good", "great", "delicious", "tasty", "excellent", "amazing", "love", "loved", "best", "fresh", "friendly", "nice", "wonderful", "perfect", "recommend", "enjoyed", "worth it", "fan", "favorite"]
    tail = t[int(len(t) * 0.65):]
    neg_all = sum(t.count(p) for p in strong) + 0.7 * sum(t.count(p) for p in weak)
    pos_all = sum(t.count(p) for p in pos)
    neg_tail = sum(tail.count(p) for p in strong) + 0.7 * sum(tail.count(p) for p in weak)
    pos_tail = sum(tail.count(p) for p in pos)
    score = neg_all + 1.3 * neg_tail - 0.75 * (pos_all + 0.5 * pos_tail)
    has_dis = any(p in t for p in ["wanted to like", "expected more", "not impressed", "underwhelmed", "disappointing", "disappointed", "fell short", "nothing special", "nothing particularly", "average at best", "pretty average", "just ok", "just okay", "only ok", "mediocre", "meh", "not worth", "wouldn't go back", "won't be back", "won't return"])
    if has_dis and score >= 1.5:
        return 0
    if score >= 3 and neg_all >= 2 and pos_all <= neg_all * 1.5:
        return 0
    return -1

def lf_neg_comparative_go_elsewhere(text):
    import re
    t = text.lower()
    if len(t) < 25:
        return -1
    pat = r"better off (?:going|to|buying|checking)|go (?:somewhere else|elsewhere|to a different|to another)|there are (?:far )?better|better (?:places|options|restaurants)|would rather (?:go|eat)|save (?:your|a few|some) (?:money|bucks|dollars)|do yourself a favor and (?:avoid|skip|go (?:elsewhere|somewhere else|to a different))|check out .{0,45} instead|not worth (?:the|it)"
    if re.search(pat, t):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_short_endorsement, lf_neg_complaint_narrative, lf_neg_lexicon_discourse, lf_neg_mediocre_framing, lf_pos_lexicon_discourse, lf_neg_mixed_tail_balance, lf_neg_wait_delay_pattern, lf_neg_value_money_lexicon, lf_neg_staff_treatment_balance, lf_neg_recount_failure_structure, lf_neg_disappointed_expectation_balance, lf_neg_comparative_go_elsewhere]
