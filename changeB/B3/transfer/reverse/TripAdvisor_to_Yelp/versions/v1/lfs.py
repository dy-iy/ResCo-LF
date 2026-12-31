"""TripAdvisor 酒店点评冷启动规则。关注开头总评、服务、客房和入住意向。"""

ABSTAIN = -1


def lf_positive_hotel_headline(text):
    import re

    text = text.lower().strip()
    if re.match(
        r"(?:great|wonderful|excellent|fantastic|amazing|lovely|perfect|fabulous) "
        r"(?:hotel|resort|stay|experience|place to stay|place stay)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_positive_helpful_staff(text):
    import re
    text = text.lower().replace("’", "'")
    neg_context = r"\b(?:horrible|worst|terrible|awful|disappointed|disappointing|disgusting|unacceptable|let[- ]?down|not recommend|would not recommend|do not stay|never again|avoid|overpriced|smelly|filthy|rude)\b"
    neg_before = r"(?:not|never|no|hardly|n't|without)(?:\s+(?:very|really|too|so|at all|a|an|the)){0,2}\s*$"
    for m in re.finditer(neg_context, text):
        prefix = text[max(0, m.start() - 24):m.start()]
        if not re.search(neg_before, prefix):
            return ABSTAIN
    pattern = (
        r"\b((?:not|never|hardly|n't|wasn't|weren't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_recommend_or_return(text):
    import re

    text = text.lower().replace("’", "'").replace("`", "'")
    pattern = (
        r"\b((?:not|never|n't|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:highly|strongly|definitely) recommend|definitely (?:stay(?! away)|return|come back))\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_negative_hotel_headline(text):
    import re

    text = text.lower().strip()
    if re.match(
        r"(?:worst|terrible|horrible|awful|disgusting|disappointing|overpriced|nightmare)\b"
        r"|(?:bad|poor) (?:hotel|resort|stay|experience|service)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_negative_room_condition(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|weren't|no)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:dirty|filthy|smelly) (?:rooms?|bathrooms?|sheets|carpet)"
        r"|(?:rooms?|bathrooms?|sheets|carpet) (?:very )?(?:dirty|filthy|smelly)|bed bugs)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_avoid_or_reject(text):
    import re

    text = text.lower().replace("’", "'").replace("`", "'")
    if re.search(
        r"\b(?:(?:not|n't|don't|wouldn't|never) (?:recommend|stay here|return)"
        r"|stay away|avoid (?:this )?(?:hotel|resort|place)|never again)\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_lexicon_net(text):
    import re
    t = text.lower().replace("’", "'").replace("`", "'")
    pos_terms = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'love', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg_terms = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disappointment', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'smelly', 'noisy', 'noise', 'loud', 'avoid', 'not worth', 'not value', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'bad', 'outdated', 'dated', 'worn', 'tired', 'need updated', 'needs updating', 'not good', 'no way', 'unfortunately']
    pos_alt = '|'.join(re.escape(w) for w in sorted(pos_terms, key=len, reverse=True))
    neg_alt = '|'.join(re.escape(w) for w in sorted(neg_terms, key=len, reverse=True))
    neg_before = r"(?:not|never|no|hardly|n't|without)(?:\s+(?:very|really|too|so|at all|a|an|the)){0,2}\s*$"
    tail_start = int(len(t) * 0.65)
    score = 0
    p = 0
    for m in re.finditer(r'\b(?:' + pos_alt + r')\b', t):
        prefix = t[max(0, m.start() - 24):m.start()]
        weight = 2 if m.start() >= tail_start else 1
        if re.search(neg_before, prefix):
            score -= weight
        else:
            p += 1
            score += weight
    for m in re.finditer(r'\b(?:' + neg_alt + r')\b', t):
        prefix = t[max(0, m.start() - 24):m.start()]
        if re.search(neg_before, prefix):
            continue
        score -= 2 if m.start() >= tail_start else 1
    if p < 2:
        return -1
    strong_pat = r'\b(?:not recommend|would not recommend|do not recommend|would not stay|do not stay|never again|worst|horrible|terrible|disgusting|disappointed|disappointing|let[- ]?down|avoid|noise|noisy|loud|overpriced|uncomfortable|dirty|smelly|rude)\b'
    for m in re.finditer(strong_pat, t):
        prefix = t[max(0, m.start() - 24):m.start()]
        if not re.search(neg_before, prefix):
            if score < 6:
                return -1
            break
    if score >= 3:
        return 1
    return -1

def lf_neg_lexicon_net(text):
    t = text.lower()
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'nightmare', 'filthy', 'stained', 'rude', 'overpriced', 'smell', 'smelled', 'noisy', 'leak', 'mold', 'cockroach', 'bug', 'avoid', 'beware', 'waste of money', 'never again', 'not worth', 'poor', 'mediocre', 'shabby', 'outdated', 'tired', 'worn', 'damp', 'cold water', 'no hot water', 'problem', 'complaint', 'unhelpful', 'indifferent', 'ripoff', 'rip off', 'misleading', 'not as described', 'not as pictured', 'not as expected', 'false advertising', 'bait and switch']
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'quiet', 'spacious', 'value', 'worth']
    n = sum(t.count(w) for w in neg)
    p = sum(t.count(w) for w in pos)
    if n < 2:
        return -1
    tail = t[int(len(t) * 0.6):]
    n_tail = sum(tail.count(w) for w in neg)
    p_tail = sum(tail.count(w) for w in pos)
    score = n + n_tail * 2 - (p + p_tail * 2)
    if score >= 2:
        return 0
    return -1

def lf_neg_tired_room(text):
    t = text.lower()
    neg = ['small', 'tired', 'dated', 'worn', 'shabby', 'outdated', 'needs renovation', 'needs updating', 'need renovation', 'seen better days', 'stained', 'broken', 'leaking', 'leak', 'mold', 'dirty', 'uncomfortable', 'loud', 'noisy', 'poor lighting', 'thin walls', 'hard bed', 'lumpy', 'smelly', 'smell', 'musty', 'damp', 'cracked', 'peeling', 'shower curtain', 'budget hotel', 'not worth']
    good = ['great', 'excellent', 'clean', 'comfortable', 'spacious', 'beautiful', 'perfect', 'wonderful', 'amazing', 'renovated', 'modern', 'new', 'lovely', 'delightful']
    n = sum(t.count(w) for w in neg)
    g = sum(t.count(w) for w in good)
    if n < 2:
        return -1
    score = n - g
    if score >= 2:
        return 0
    return -1



def lf_neg_verdict_tail_lex(text):
    t = text.lower()
    neg = ['disappoint', 'horrible', 'terrible', 'awful', 'dirty', 'filthy', 'worst', 'rude', 'unacceptable', 'not worth', 'never again', 'miserable', 'refused', 'unhelpful', 'misleading', 'dump', 'complaint', 'mold', 'mildew', 'stain', 'smell', 'no hot water', 'broken', 'overpriced', 'rip off', 'waste of money', 'do not stay', 'would not recommend', 'not recommend', 'poor service', 'bad service', 'rundown', 'run down', 'nasty', 'gross']
    pos = ['great', 'excellent', 'wonderful', 'amazing', 'lovely', 'perfect', 'best', 'friendly', 'helpful', 'clean', 'beautiful', 'nice', 'good', 'recommend', 'enjoyed', 'loved', 'comfortable', 'fantastic', 'superb', 'charming', 'pleasant', 'delicious', 'convenient']
    tail_start = int(len(t) * 0.62)
    contrast_pos = -1
    for cw in ['but', 'however', 'unfortunately', 'overall', 'in the end', 'to sum up', 'conclusion', 'sadly']:
        idx = t.rfind(cw)
        if idx > contrast_pos:
            contrast_pos = idx
    effective = max(tail_start, contrast_pos)
    if effective >= len(t):
        effective = tail_start
    hit_neg = 0
    score = 0.0
    for w in neg:
        c = t.count(w)
        if c:
            tail_cnt = t[effective:].count(w)
            score -= c + tail_cnt * 1.5
            hit_neg += c
    for w in pos:
        c = t.count(w)
        if c:
            tail_cnt = t[effective:].count(w)
            score += c * 0.8 + tail_cnt * 0.4
    if hit_neg >= 2 and score <= -2.0:
        return 0
    return -1



def lf_neg_service_misconduct(text):
    import re
    t = text.lower()
    pats = [r"\brude", r"\bunfriendly", r"\bunhelpful", r"\bignored\b", r"\bdismissive", r"\bunprofessional", r"\bcondescending", r"\bno apology", r"\bdid nothing\b", r"\bdid ?n.t do anything", r"\bdid not do anything", r"\bdid ?n.t help", r"\bdid not help", r"\brefused to\b", r"\bovercharg", r"\bdouble.charg", r"\blost (our |the |my )?reservation", r"\bno record of\b", r"\bnot honou?red\b", r"\bwrong reservation", r"\bwould ?n.t help", r"\bwould not help", r"\bpoisoning\b", r"\bunsafe\b", r"\bunwilling to help", r"\bdid ?n.t care\b", r"\bdid not care\b", r"\bunresponsive", r"\bno refund\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_room_facility_lexicon(text):
    import re
    t = text.lower()
    strong = [r"\bdirty\b", r"\bfilthy\b", r"\bdisgusting\b", r"\bcockroach", r"\bbed ?bugs?\b", r"\bmold\b", r"\bmould\b", r"\bmildew\b", r"\bstained\b", r"\bstains\b", r"\bsmelly\b", r"\bunclean\b", r"\bleaking\b", r"\bbroken\b", r"\bno hot water\b", r"\bhair in\b", r"\bnot cleaned\b", r"\bnever cleaned\b", r"\bundercooked\b", r"\blumpy\b", r"\bfilth\b"]
    mild = [r"\bsmell", r"\bnoisy\b", r"\bnoise\b", r"\bthin walls?\b", r"\bshabby\b", r"\boutdated\b", r"\bworn\b", r"\bdamp\b", r"\bstale\b", r"\bcramped\b", r"\buncomfortable\b", r"\bnasty\b", r"\bgrime\b", r"\bgrubby\b"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    m = 0
    for p in mild:
        if re.search(p, t):
            m += 1
    if s >= 2 or (s >= 1 and m >= 1) or m >= 3:
        return 0
    return -1

def lf_neg_contrast_leadin_tail(text):
    import re
    t = text.lower()
    poswords = ["great", "good", "nice", "lovely", "beautiful", "excellent", "wonderful", "amazing", "perfect", "best", "enjoy", "excited", "impress", "friendly", "helpful", "clean", "comfortable", "spacious", "recommend", "happy", "pleasant", "fantastic"]
    negwords = ["disappoint", "terrible", "horrible", "dirty", "rude", "unfriendly", "unhelpful", "noisy", "noise", "smell", "broken", "leak", "stain", "mold", "uncomfortable", "worst", "bad", "poor", "problem", "complain", "avoid", "waste", "overpriced", "awful", "cramped", "unacceptable", "refund", "filthy", "disgust"]
    markers = ["but ", "however", "unfortunately", "although", "though ", "overall", "downside", "negative", "problem was"]
    poses = r"\b(?:" + "|".join(poswords) + ")"
    negs = r"\b(?:" + "|".join(negwords) + ")"
    cut = -1
    for m in markers:
        i = t.find(m, 40)
        if i != -1 and (cut == -1 or i < cut):
            cut = i
    if cut < 0:
        return -1
    pre = t[:cut]
    post = t[cut + 6:]
    if len(post) < 90:
        return -1
    if not re.search(poses, pre):
        return -1
    npost = re.findall(negs, post)
    ppost = re.findall(poses, post)
    if len(npost) >= 2 and len(npost) >= len(ppost) + 2:
        return 0
    return -1



def lf_neg_service_billing_lex(text):
    import re
    t = text.lower()
    strong = ['overcharged', 'charged twice', 'charged extra', 'extra charge', 'hidden fee', 'hidden fees', 'hidden charge', 'no refund', 'refund', 'refunded', 'refused', 'rude', 'unhelpful', 'unprofessional', 'complaint', 'complained', 'scam', 'cheated', 'ripped off', 'billing error', 'billing problem', 'wrong room', 'lost reservation', 'double booked', 'false advertising', 'misleading', 'promised', 'supposed to', 'not as advertised', 'not what we booked', 'not what i booked', 'charged']
    context = ['reservation', 'reservations', 'booking', 'front desk', 'reception', 'receptionist', 'manager', 'management', 'accountant', 'desk', 'confirmation', 'confirmed', 'deposit', 'bill', 'invoice']
    pos = ['great', 'excellent', 'helpful', 'friendly', 'wonderful', 'perfect', 'recommend', 'enjoyed']
    ns = 0
    for w in strong:
        ns += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    nc = 0
    for w in context:
        nc += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    np = 0
    for w in pos:
        np += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    score = ns + 0.5 * nc - 0.5 * np
    if ns >= 2 and score >= 2.0:
        return 0
    if ns >= 1 and nc >= 2 and np <= 1 and score >= 2.0:
        return 0
    return -1

def lf_neg_negated_positive_lex(text):
    import re
    t = text.lower()
    neg_pat = r"(?:not|no|never|did not|do not|was not|is not|were not|could not|would not|cannot|can not|didn't|don't|wasn't|isn't|weren't|couldn't|wouldn't|can't|n't)\s+(?:\w+\s+){0,2}(good|great|clean|nice|comfortable|helpful|friendly|worth|best|impressed|satisfied|recommend|enjoy|happy|pleasant|quiet|safe|working|as expected|as advertised|adequate|sufficient|enough|like)"
    n_negated = len(re.findall(neg_pat, t))
    phr = ['not worth', 'not clean', 'not good', 'not nice', 'not comfortable', 'no hot water', 'no air conditioning', 'did not enjoy', 'did not like', 'not as advertised', 'not what expected', 'false advertising', 'run down', 'rundown', 'poorly maintained', 'would not stay', 'would not return', 'never stay', 'never return', 'not impressed', 'not satisfied', 'not best']
    neg = ['dirty', 'uncomfortable', 'rude', 'unhelpful', 'broken', 'noisy', 'smelled', 'disappointing', 'disappointed', 'terrible', 'horrible', 'awful', 'unacceptable', 'unsatisfactory', 'overpriced', 'hassle', 'problem', 'problems']
    n_phr = 0
    for w in phr:
        n_phr += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    n_neg = 0
    for w in neg:
        n_neg += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if n_negated >= 2 and (n_neg + n_phr) >= 1:
        return 0
    if n_negated >= 1 and (n_neg + n_phr) >= 2:
        return 0
    if n_phr >= 2 and n_neg >= 1:
        return 0
    if n_neg >= 4 and re.search(r"(n't|not|never|no)\b", t):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_verdict_tail_lex, lf_neg_service_misconduct, lf_neg_room_facility_lexicon, lf_neg_contrast_leadin_tail, lf_neg_service_billing_lex, lf_neg_negated_positive_lex]
