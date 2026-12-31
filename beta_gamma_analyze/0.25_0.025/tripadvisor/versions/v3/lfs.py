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
    t = text.lower().replace("’", "'").replace("`", "'")
    for phrase in ("not recommend", "wouldn't recommend", "don't recommend", "cannot recommend", "can't recommend"):
        t = t.replace(phrase, "not_rec")
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'unsafe', 'not_rec', 'not impressed', 'bad experience', 'poor service', 'worst service', 'disappointed', 'atrocious']
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    if p < 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg)
    score = p + p_tail * 2 - (n * 2 + n_tail * 3)
    if score >= 4 and n <= p:
        return 1
    return ABSTAIN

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



def lf_neg_not_quality_explicit(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot (a |very |really |that |so )?(good|great|clean|comfortable|nice|happy|impressed|satisfied|worth|recommend|recommended|acceptable)\b",
        r"\bnot (what we|what i|as|up to) (expected|expect|standard|advertised)\b",
        r"\b(?:wasn't|weren't|isn't|aren't|didn't|don't|doesn't|couldn't|wouldn't)\s+(?:a |very |really |that |so )?(?:good|great|clean|comfortable|nice|happy|impressed|satisfied|worth|recommend|recommended|acceptable)\b",
        r"\bnever (felt )?(good|comfortable|happy|clean)\b",
        r"\bfar from (good|great|clean|comfortable|satisfactory)\b",
        r"\bnowhere near (good|great|clean|comfortable|standard)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_rude_service_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|no|isn't|wasn't|aren't|weren't)\s+(rude|unhelpful|unprofessional|unfriendly|ignored|refused)\b", t):
        return -1
    terms = ["rude", "rudely", "unhelpful", "unprofessional", "inefficient", "unfriendly", "indifferent", "dismissive", "condescending", "ignored", "refused", "incompetent", "clueless", "nightmare", "attitude problem", "bad attitude", "no apology", "terrible service", "horrible service", "awful service", "poor service", "not helpful", "not interested"]
    score = 0
    hits = 0
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                continue
            score += 1
            hits += 1
    strong_terms = ["rude", "rudely", "unhelpful", "unprofessional", "incompetent", "clueless", "nightmare", "refused", "ignored"]
    for term in strong_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if not re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                return 0
    if score >= 2:
        return 0
    return -1

def lf_neg_sanitary_filth_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|no|isn't|wasn't|aren't|weren't)\s+(dirty|filthy|smelly|stained|moldy|dusty|unclean)\b", t):
        return -1
    terms = ["dirty", "filthy", "unclean", "unsanitary", "moldy", "mold", "mildew", "stained", "cockroach", "roach", "roaches", "bugs", "bedbugs", "odor", "odour", "smelly", "grimy", "dusty", "grubby", "soiled", "disgusting"]
    score = 0
    hits = 0
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                continue
            score += 1
            hits += 1
    if re.search(r"\bsanitary issues?\b", t):
        score += 2
        hits += 1
    if re.search(r"\bnot clean\b", t):
        score += 2
        hits += 1
    strong_terms = ["filthy", "cockroach", "roach", "roaches", "bedbugs", "disgusting", "unsanitary", "unclean", "mold", "moldy", "not clean", "sanitary issues"]
    strong = False
    for term in strong_terms:
        for m in re.finditer(re.escape(term), t):
            before = t[max(0, m.start() - 18):m.start()]
            if not re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                strong = True
                break
        if strong:
            break
    if strong or score >= 2:
        return 0
    return -1

def lf_neg_value_starrating_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"not worth (the |a )?(money|price|cost|rate|stay)",
        r"waste of (money|time)",
        r"over[ -]?priced",
        r"rip[ -]?off",
        r"not (a )?(4|5|four|five)[ -]?star",
        r"does not warrant",
        r"not up to (a )?(4|5|four|five)[ -]?star",
        r"poor value",
        r"bad value",
        r"expected (much )?more for",
        r"not what (we|i) paid for",
        r"certainly does not warrant",
        r"not worth staying"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_not_quality_explicit, lf_neg_rude_service_lex, lf_neg_sanitary_filth_lex, lf_neg_value_starrating_pattern]
