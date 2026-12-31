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
    t = text.lower().replace("’", "'")
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "bad", "poor", "expensive", "frustrat", "weird", "complaint", "slow", "dirty", "unfriendly", "wrong", "waited", "waiting", "long wait", "not greeted", "no one", "wished", "problem", "issue", "too much"]
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(?:\b(?:not|no|never|hardly|barely|isn't|wasn't|didn't|doesn't|don't|can't|cannot)\b(?:\s+\w+){0,2}\s*$)", pre):
                continue
            pos_hits += 1
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 18):m.start()]
            if re.search(r"(?:\b(?:not|no|never|hardly|barely|isn't|wasn't|didn't|doesn't|don't|can't|cannot)\b(?:\s+\w+){0,2}\s*$)", pre):
                continue
            tp += 1
    tn = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5:
        final = t[-240:]
        if re.search(r"\b(?:bad|poor|worst|terrible|awful|rude|disgust|disappoint|frustrat|weird|expensive|overpriced|not worth|never again|no one|not greeted|wished|should have|too much|problem|issue|wait|slow|dirty|unfriendly|wrong)\b", final):
            return -1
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



def lf_neg_mediocrity_phrase(text):
    t = text.lower()
    strong = ["not impressed", "less than impressed", "nothing special", "underwhelming", "mediocre", " meh", "not worth", "overpriced", "over-priced", "expected better", "hoped for better", "expected more", "not that good", "not very good", "wasn't very good", "wasn't great", "was not great", "isn't great", "fell short", "not up to par", "not what i expected", "disappointing", "disappointed with", "disappointed in", "was disappointed", "am disappointed", "so disappointed", "really disappointed", "very disappointed", "left disappointed", "nothing to write home about", "won't be back", "not coming back", "just ok", "just okay", "only ok", "only okay", "so-so", "not a fan", "lacked flavor", "need to step it up"]
    weak = ["was ok", "was okay", "is ok", "is okay", "could be better", "should be better", "not the best", "not as good", "not my favorite", "nothing fancy", "not great", "ok but", "okay but", "ok, but", "okay, but"]
    s = 0
    for p in strong:
        if p in t:
            s += 1
    if s >= 1:
        return 0
    w = 0
    for p in weak:
        if p in t:
            w += 1
    if w >= 2:
        return 0
    return -1

def lf_pos_short_enthusiasm(text):
    import re
    t = text.lower()
    if len(text) > 420:
        return -1
    if re.search(r"n't\b|\bnot\b|\bnever\b|\bno\b", t):
        return -1
    if re.search(r"\b(but|however|though|disappoint\w*|rude|slow|worst|terrible|awful|horrible|waste|overpriced|dirty|bland|meh|ok|okay|mediocre|wish|problem|wrong|expensive)\b", t):
        return -1
    strong = ["best", "amazing", "awesome", "delicious", "perfect", "wonderful", "fantastic", "excellent", "favorite", "love", "loved", "great", "highly recommend", "must try", "blown away", "phenomenal", "fabulous", "obsessed", "gem", "yum", "the bomb"]
    weak = ["good", "nice", "friendly", "fresh", "tasty", "recommend", "worth", "happy", "enjoyed", "cozy", "attentive", "generous", "flavorful", "fun", "cute", "clean", "solid", "decent"]
    s = 0
    for x in strong:
        s += t.count(x)
    w = 0
    for x in weak:
        w += t.count(x)
    score = 2 * s + w
    if "!" in text:
        score += 1
    thresh = 2 if len(text) <= 260 else 3
    if s >= 1 and score >= thresh:
        return 1
    return -1

def lf_neg_structural_complaint(text):
    t = text.lower()
    if len(text) < 420:
        return -1
    cues = ["told", "asked", "minutes", "waited", "waiting", "manager", "charged", "overcharged", "bill", "called", "reservation", "refund", "never came", "no one", "had to", "attitude", "forgot", "another server", "our server"]
    c = 0
    for w in cues:
        if w in t:
            c += 1
    strong = ["terrible", "horrible", "awful", "worst", "rude", "refused", "unprofessional", "never again", "not worth", "ignored", "wrong order", "unacceptable", "ridiculous", "bad service", "bad experience", "poor service", "was bad", "is bad", "got our order wrong", "overcharged us"]
    s = 0
    for w in strong:
        if w in t:
            s += 1
    if s < 1:
        return -1
    if c >= 3 or (c >= 2 and s >= 2):
        if "?" in text or " but " in t or "$" in text or "minutes" in t:
            return 0
    return -1

def lf_pos_contrast_lexicon(text):
    t = text.lower()
    poss = ["great", "excellent", "amazing", "awesome", "delicious", "tasty", "loved it", "love", "friendly", "perfect", "wonderful", "fantastic", "best", "fresh", "flavorful", "highly recommend", "recommend", "favorite", "cozy", "attentive", "generous", "yummy", "enjoyed", "worth it", "good", "nice", "happy", "satisfied", "gem", "must try", "will be back", "be back", "definitely", "coming back", "looking forward", "blown away", "pleasantly surprised", "delightful", "phenomenal", "fabulous", "a treat", "can't wait", "new favorite", "top notch", "on point"]
    negs = ["disappointed", "disappointing", "rude", "slow", "awful", "terrible", "horrible", "worst", "overpriced", "bland", "dirty", "ignored", "not worth", "waste", "never again", "unfriendly", "inconsistent", "waited", "cold", "expensive", "mediocre", "meh", "soggy", "stale", "mistake", "unprofessional", "refused", "wrong order", "too long", "not good", "not great"]
    ps = 0
    for w in poss:
        ps += t.count(w)
    ns = 0
    for w in negs:
        ns += t.count(w)
    marks = [" but ", " but,", " however", " though ", " although", " unfortunately", " sadly", "overall", "bottom line"]
    idx = -1
    for m in marks:
        p = t.rfind(m)
        if p > idx:
            idx = p
    if idx < 0 or idx < len(t) * 0.2:
        idx = int(len(t) * 0.6)
    tail = t[idx:]
    tp = 0
    for w in poss:
        tp += tail.count(w)
    tn = 0
    for w in negs:
        tn += tail.count(w)
    pw = ps + 2 * tp
    nw = ns + 2 * tn
    if tp >= 1 and pw >= 4 and pw - nw >= 3:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_mediocrity_phrase, lf_pos_short_enthusiasm, lf_neg_structural_complaint, lf_pos_contrast_lexicon]
