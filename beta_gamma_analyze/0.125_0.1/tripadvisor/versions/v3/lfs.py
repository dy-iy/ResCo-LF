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
    strong_neg = ('worst', 'horrible', 'terrible', 'awful', 'rude', 'unfriendly', 'not recommend', 'never again', 'ashamed', 'disappoint', 'let-down', 'let down', 'unacceptable')
    if any(w in text for w in strong_neg):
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
    strong_neg = ('worst', 'horrible', 'terrible', 'awful', 'not recommend', 'never again', 'never return', 'not return', 'not impressed', 'rude', 'unfriendly', 'unacceptable', 'disappoint', 'let-down', 'let down', 'unsafe', 'ashamed')
    if any(w in text for w in strong_neg):
        return ABSTAIN
    pattern = (
        r"\b((?:not|never|n't|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:highly|strongly|definitely) recommend|definitely (?:stay(?! away)|return|come back))\b"
        r"(?:\s+(not|n't|avoid|against|elsewhere))?"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is None and m.group(2) is None:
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
    t = text.lower()
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'awful', ' bad', 'unfriendly', 'unsafe', 'not recommend', 'not impressed', 'frustrating', 'annoying', 'disappointed']
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg)
    score = p + p_tail * 2 - (n + n_tail * 2)
    strong_neg = ('worst', 'horrible', 'terrible', 'awful', 'never again', 'not recommend', 'not impressed', 'unfriendly', 'rude', 'unsafe', 'unacceptable')
    if any(w in t for w in strong_neg) and score < 5:
        return -1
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

def lf_neg_service_failure(text):
    import re
    t = text.lower()
    patterns = ["no hot water", "no water for", "cold water", "did n'?t work", "did not work", "not working", "air ?condition(?:ing)? (?:was |did )?(?:not|n'?t|broken)", "broken air", "front desk (?:was |were )?(?:rude|unhelpful|indifferent)", "rude staff", "unhelpful staff", "waited .* (?:hour|hours)", "never (?:came|arrived|responded)", "no apology", "double (?:charged|billed)", "overcharged", "extra charge", "hidden (?:fees|charges)", "not cleaned", "never cleaned", "no (?:maid|housekeeping|clean) service", "ignored (?:our|my) complaint", "nothing was done"]
    strong = ["no hot water", "no water for", "cold water", "double (?:charged|billed)", "overcharged", "not cleaned", "never cleaned"]
    neg = sum(1 for p in patterns if re.search(p, t))
    strong_hit = sum(1 for p in strong if re.search(p, t))
    pos_words = ['great', 'excellent', 'wonderful', 'perfect', 'loved', 'best']
    p = sum(t.count(w) for w in pos_words)
    if neg >= 2:
        return 0
    if strong_hit >= 1 and p <= 1:
        return 0
    return -1



def lf_neg_contrast_lexicon(text):
    import re
    t = text.lower()
    strong = ['horrible', 'terrible', 'awful', 'disgusting', 'filthy', 'worst', 'nightmare', 'unacceptable', 'rude', 'unprofessional', 'disappointing', 'disappointed', 'waste of money', 'not worth', 'overpriced', 'ripoff', 'rip off', 'never again', 'not recommend', 'do not stay', 'would not stay', 'will not return', 'not returning', 'refused', 'unable', 'mistake', 'frustrating', 'frustrated', 'soulless', 'soul-less', 'jail cells', 'sanitary issues', 'poor service', 'bad service', 'terrible service', 'did not money worth']
    mild = ['dirty', 'unclean', 'smelly', 'noisy', 'dingy', 'cramped', 'broken', 'stained', 'damp', 'poor', 'unhelpful', 'inefficient', 'ignored', 'unpleasant', 'complained', 'complaint', 'tiny', 'expensive', 'confusing', 'chaotic']
    pos = ['great', 'excellent', 'wonderful', 'amazing', 'fantastic', 'perfect', 'lovely', 'best', 'clean', 'friendly', 'helpful', 'comfortable', 'spacious', 'recommend', 'happy', 'enjoyed', 'nice', 'good', 'beautiful', 'relaxing', 'pleasant', 'convenient']
    s = 0
    for w in strong:
        if w in t:
            s += 2
    for w in mild:
        if w in t:
            s += 1
    p = 0
    for w in pos:
        p += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        p -= t.count('not ' + w)
        p -= t.count('n' + chr(39) + 't ' + w)
    m = list(re.finditer(r'\b(but|however|unfortunately|although|though|yet)\b', t))
    if m:
        tail = t[m[-1].start():]
    else:
        tail = t[int(len(t) * 0.65):]
    for w in strong:
        if w in tail:
            s += 2
    for w in mild:
        if w in tail:
            s += 1
    if 'not worth' in t or 'waste of money' in t or 'never again' in t or 'would not recommend' in t or 'do not stay' in t or 'will not return' in t or 'not returning' in t or 'did not money worth' in t:
        s += 2
    if 'unable to fault' in t:
        s -= 2
    if s >= 4 and s > p * 1.15:
        return 0
    return -1

def lf_neg_room_sanitation(text):
    import re
    t = text.lower()
    severe = ['filthy', 'cockroach', 'cockroaches', 'bed bug', 'bedbugs', 'bedbug', 'mold', 'mould', 'mildew', 'unclean', 'dirty', 'disgusting', 'sanitary issues', 'sanitation issues', 'not clean', 'not very clean', 'no hot water', 'no air conditioning', 'air conditioning not working']
    moderate = ['smelly', 'smell', 'damp', 'stained', 'stains', 'dingy', 'cramped', 'torn', 'leaking', 'leak', 'broken', 'bugs', 'insects', 'dusty', 'grime', 'greasy', 'no shower curtain', 'worn out', 'cold room', 'no heating', 'poorly cleaned', 'cleaning standards']
    very_severe = ['filthy', 'cockroach', 'cockroaches', 'bed bug', 'bedbugs', 'bedbug', 'mold', 'mould', 'mildew', 'unclean', 'disgusting', 'sanitary issues', 'sanitation issues']
    pos = ['clean', 'spotless', 'immaculate', 'fresh', 'comfortable', 'spacious', 'nice room', 'great room']
    s = 0
    for w in severe:
        if w in t:
            s += 2
    for w in moderate:
        if w in t:
            s += 1
    v = 0
    for w in very_severe:
        if w in t:
            v += 1
    p = 0
    for w in pos:
        p += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        p -= t.count('not ' + w)
        p -= t.count('n' + chr(39) + 't ' + w)
    if (v >= 1 and s >= 2 and s > p * 1.2) or (s >= 3 and s > p * 1.1):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_contrast_lexicon, lf_neg_room_sanitation]
