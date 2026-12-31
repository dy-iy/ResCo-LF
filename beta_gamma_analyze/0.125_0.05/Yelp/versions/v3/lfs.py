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
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5:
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
    pos = ["great","delicious","amazing","awesome","love","loved","loves","excellent","fantastic","perfect","friendly","tasty","favorite","favourite","wonderful","fresh","recommend","best","yummy","gem","must try","must-try","will be back","definitely be back","coming back","spot on","highly recommend","can't wait","worth it","impressed","happy","pleased","satisfied","superb","divine","phenomenal","outstanding","delish","good","nice","fun","cute","cozy","clean"]
    neg = ["disappointed","disappointing","mediocre","underwhelming","overpriced","bland","rude","slow","dirty","terrible","awful","horrible","worst","soggy","greasy","meh","not worth","waste","never again","not going back","won't be back","will not be back","not good","not great","too expensive","expected better","hoped for better","problem","complaint","wrong","came out cold","waited","long wait"]
    ps = 0.0
    ns = 0.0
    for w in pos:
        if " " in w or "-" in w or "'" in w:
            ms = [m.start() for m in re.finditer(re.escape(w), t)]
        else:
            ms = [m.start() for m in re.finditer(r'\b' + w + r'\b', t)]
        for s in ms:
            pre = t[max(0, s - 12):s]
            if re.search(r"(not |n't |never |no )\s*$", pre):
                continue
            wt = 1.0
            if s >= cut:
                wt *= 2.0
            ps += wt
    for w in neg:
        if " " in w or "'" in w:
            ms = [m.start() for m in re.finditer(re.escape(w), t)]
        else:
            ms = [m.start() for m in re.finditer(r'\b' + w + r'\b', t)]
        for s in ms:
            wt = 1.0
            if s >= cut:
                wt *= 2.0
            ns += wt
    if ps >= 2.5 and ps - ns >= 1.5:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_short_endorsement, lf_neg_complaint_narrative, lf_neg_lexicon_discourse, lf_neg_mediocre_framing, lf_pos_lexicon_discourse]
