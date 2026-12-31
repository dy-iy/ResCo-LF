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



def lf_pos_lexicon_tail(text):
    import re
    t = text.lower()
    if len(t) < 15:
        return -1
    t2 = re.sub(r"(?:not|no|never|n't|isn't|wasn't|aren't|don't|didn't|doesn't|wouldn't|couldn't|can't|hardly)\s+(?:very\s+|that\s+|too\s+|really\s+|so\s+)?(?:good|great|nice|friendly|fast|fresh|worth|impressed|recommend|amazing|delicious|awesome|tasty|perfect|clean|love)", " __neg__ ", t)
    t2 = re.sub(r"\b(?:not|never|n't)\s+(?:too\s+|that\s+|so\s+)?bad\b", " __pos__ ", t2)
    pos_pat = r"\b(?:great|delicious|amazing|love|loved|friendly|awesome|perfect|tasty|best|wonderful|excellent|fresh|recommend|recommended|favorite|nice|good|enjoy|enjoyed|satisfied|pleasant|fantastic|yummy|outstanding|phenomenal|clean|cozy|delightful|incredible|glad|happy|superb|delish|yum)\b"
    neg_pat = r"\b(?:worst|horrible|terrible|awful|rude|bad|disappointing|disappointed|bland|slow|overpriced|dirty|cold|stale|mediocre|unprofessional|unacceptable|waste|poor|lacking|soggy|greasy|flavorless|nasty|frustrating|pathetic|inconsiderate|unfriendly|ignored|forgot|meh|subpar|underwhelming|disgusting|hate|avoid)\b"
    pos_n = len(re.findall(pos_pat, t2)) + t2.count("__pos__")
    neg_n = len(re.findall(neg_pat, t2)) + t2.count("__neg__")
    if pos_n < 2 or pos_n <= neg_n:
        return -1
    tail = t2[int(len(t2) * 0.6):]
    tail_pos = len(re.findall(pos_pat, tail)) + tail.count("__pos__")
    tail_neg = len(re.findall(neg_pat, tail)) + tail.count("__neg__")
    segs = re.split(r"\b(?:but|however|although|though|yet|overall|in the end|definitely|will be back)\b", t2)
    after = " ".join(segs[1:]) if len(segs) > 1 else ""
    after_pos = len(re.findall(pos_pat, after)) + after.count("__pos__")
    score = pos_n + 1.1 * tail_pos + 0.6 * after_pos - (neg_n + 1.0 * tail_neg)
    if score >= 2.5 and tail_pos >= tail_neg and len(t2) <= 1400:
        return 1
    return -1



def lf_neg_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["terrible", "horrible", "awful", "worst", "rude", "disappointing", "disappointed", "mediocre", "overpriced", "dirty", "slow", "soggy", "bland", "gross", "disgusting", "unprofessional", "unfriendly", "ignored", "forgot", "forgotten", "wrong", "mistake", "sucks", "sucked", "poor", "unacceptable", "ridiculous", "waste", "pathetic", "lousy", "frustrating", "annoying", "cold"]
    pos = ["great", "good", "amazing", "delicious", "friendly", "helpful", "best", "love", "awesome", "perfect", "fresh", "tasty", "recommend", "favorite", "worth", "nice", "excellent", "fantastic", "yum", "enjoyed", "happy"]
    neg_re = r"\b(" + "|".join(neg) + r")\b"
    pos_re = r"\b(" + "|".join(pos) + r")\b"
    n = len(re.findall(neg_re, t))
    p = len(re.findall(pos_re, t))
    turn = -1
    for m in re.finditer(r"\b(but|however|though|although|unfortunately|sadly|overall|bottom line)\b", t):
        turn = m.start()
    wn, wp = n, p
    if turn >= 0:
        tail = t[turn:]
        wn += 2 * len(re.findall(neg_re, tail))
        wp += 2 * len(re.findall(pos_re, tail))
    tail2 = t[int(len(t) * 0.65):]
    wn += len(re.findall(neg_re, tail2))
    wp += len(re.findall(pos_re, tail2))
    if wn >= 3 and wn >= wp * 1.25 + 1:
        return 0
    return -1



def lf_neg_service_friction(text):
    import re
    t = text.lower()
    friction = ['told', 'asked', 'said', 'did not', 'do not', 'minutes', 'waited', 'wait', 'called', 'left', 'money', 'charge', 'charged', 'bill', 'order', 'wrong', 'never', 'no one', 'nobody']
    neg = ['bad', 'poor', 'rude', 'worst', 'horrible', 'terrible', 'awful', 'disappointed', 'disappointing', 'overpriced', 'waste', 'not worth', 'mediocre', 'bland', 'unfriendly', 'dirty', 'nasty', 'sucks', 'complaint', 'refused', 'ignored', 'slow']
    pos = ['great', 'good', 'love', 'best', 'awesome', 'delicious', 'friendly', 'amazing', 'nice', 'excellent', 'perfect', 'recommend', 'favorite']
    f = 0
    for w in friction:
        f += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    n = 0
    for w in neg:
        n += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    p = 0
    for w in pos:
        p += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if n >= 1 and f >= 2 and n >= p:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_pos_lexicon_tail, lf_neg_lexicon_weighted, lf_neg_service_friction]
