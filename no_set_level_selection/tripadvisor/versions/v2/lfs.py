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




def lf_pos_lexicon_balance_net(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 100:
        return -1
    poss = ("great", "excellent", "wonderful", "amazing", "perfect", "fantastic", "superb", "comfortable", "friendly", "helpful", "clean", "spotless", "beautiful", "lovely", "loved", "recommend", "recommended", "enjoyed", "brilliant", "pleasant", "delightful", "charming", "attentive", "courteous", "spacious", "impeccable", "convenient", "awesome", "affordable", "central", "immaculate")
    negs = ("dirty", "horrible", "terrible", "worst", "disgusting", "broken", "rude", "unhelpful", "disappointing", "uncomfortable", "overpriced", "noisy", "dated", "worn", "smelly", "mold", "cockroach", "bugs", "stained", "avoid", "nightmare", "ripoff", "dump", "unacceptable", "complained", "complaint", "refund", "misleading", "beware", "poorly", "not worth", "tired")
    cut = int(n * 0.65)
    for kw in ("however", "but ", "unfortunately", "overall", "bottom line", "all in all", "in the end", "to sum up", "in summary"):
        idx = t.rfind(kw)
        if 0 <= idx < cut:
            cut = idx
    ps = 0.0
    ph = 0
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ps += 2.0 if m.start() >= cut else 1.0
            ph += 1
    ns = 0.0
    nh = 0
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ns += 2.0 if m.start() >= cut else 1.0
            nh += 1
    if ph >= 3 and ps - ns >= 3.0 and ps >= 1.8 * ns:
        return 1
    return -1

def lf_pos_aspect_praise(text):
    import re
    t = text.lower()
    pos_pats = [r"(staff|service|reception|employees|concierge|front desk|manager)[^.]{0,45}\b(helpful|friendly|attentive|courteous|welcoming|efficient|accommodating|pleasant|great|excellent|wonderful|kind|fantastic|superb)\b", r"\b(great|excellent|perfect|ideal|superb|convenient|central|good|fantastic|wonderful|quiet)\b[^.]{0,25}\b(location|position|area|neighbourhood|neighborhood)\b", r"\b(location|position)\b[^.]{0,25}\b(great|excellent|perfect|ideal|superb|convenient|central|fantastic|wonderful)\b", r"\b(room|bed|bathroom|shower)\b[^.]{0,35}\b(clean|spotless|comfortable|spacious|quiet|lovely|nice|modern|immaculate|well appointed)\b", r"\b(breakfast|food|meal|restaurant)\b[^.]{0,30}\b(great|excellent|good|delicious|wonderful|fresh|varied|plentiful|superb|amazing)\b", r"\b(good|great|excellent|reasonable|fair|fantastic)\b[^.]{0,20}\b(value|price|rate|deal)\b", r"value for money", r"\b(great|lovely|wonderful|excellent|perfect|enjoyable)\b[^.]{0,20}\b(stay|holiday|vacation|trip|experience)\b", r"(home away from home)|(can ?t wait to (return|go back))|(look forward to (returning|coming back))"]
    neg_guard = r"\b(worst|terrible|horrible|disgusting|filthy|dirty|cockroach|bed ?bugs|rip-?off|nightmare|misleading|unacceptable|broken|rude|smelly|mold)\b"
    if re.search(neg_guard, t):
        return -1
    hits = 0
    for p in pos_pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 1
    return -1

def lf_neg_lexicon_balance_net(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 100:
        return -1
    negs = ("dirty", "filthy", "horrible", "terrible", "worst", "disgusting", "disappointing", "uncomfortable", "broken", "rude", "unhelpful", "overpriced", "ripoff", "stained", "smelly", "mold", "cockroach", "roaches", "noisy", "cramped", "dated", "worn", "tired", "misleading", "beware", "unacceptable", "nightmare", "refund", "complained", "sick", "dump", "gross", "unpleasant", "not worth", "waste of money", "false advertising", "never again", "no hot water", "did n't work", "did n't fix", "n't recommend", "seen better days", "needs renovation", "poorly")
    poss = ("great", "excellent", "wonderful", "amazing", "perfect", "fantastic", "superb", "comfortable", "friendly", "helpful", "clean", "spotless", "beautiful", "lovely", "loved", "recommend", "enjoyed", "enjoy", "brilliant", "pleasant", "delightful", "charming", "attentive", "courteous", "spacious", "impeccable", "convenient", "nice")
    cut = int(n * 0.65)
    for kw in ("however", "but ", "unfortunately", "overall", "bottom line", "all in all", "in the end", "to sum up", "in summary"):
        idx = t.rfind(kw)
        if 0 <= idx < cut:
            cut = idx
    ns = 0.0
    nh = 0
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ns += 2.0 if m.start() >= cut else 1.0
            nh += 1
    ps = 0.0
    ph = 0
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ps += 2.0 if m.start() >= cut else 1.0
            ph += 1
    if nh >= 2 and ns - ps >= 2.0:
        return 0
    return -1

def lf_neg_facility_failure_pattern(text):
    import re
    t = text.lower()
    strong = [r"no hot water", r"cockroach", r"roach(es)?\b", r"bed ?bugs", r"mould|mold", r"(dirty|filthy|grimy)[^.]{0,30}(room|bathroom|bed|sheet|towel|carpet|floor)", r"(air ?condition\w*|shower|toilet|lock|door|tv|fridge|television)[^.]{0,35}(broken|did ?n't work|not work|leak|died)", r"needs? (renovation|updating|repair)"]
    weak = [r"(shower|bath)[^.]{0,30}(weak|no pressure|clog|dribbl)", r"(towel|sheet)s?[^.]{0,25}(not changed|never changed|stained)", r"in need of (repair|renovation|updating)", r"(room|hotel|bathroom)[^.]{0,20}(smell|smelly|stink)", r"(carpet|sheets|towel|mattress|wall)[^.]{0,20}(stained|worn|torn|damp)", r"(lobby|lift|elevator|pool)[^.]{0,25}(dirty|broken|closed|out of order)"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    if s >= 1:
        return 0
    w = 0
    for p in weak:
        if re.search(p, t):
            w += 1
    if w >= 2:
        return 0
    return -1

def lf_neg_verdict_severe(text):
    import re
    t = text.lower()
    verdicts = [r"would ?n't (recommend|stay|return)", r"would not (recommend|stay|return)", r"do n't stay", r"don't stay", r"never again", r"never stay(ing)? again", r"not recommend", r"avoid (this|the) (hotel|resort|place)", r"stay away", r"waste of money", r"worst (hotel|vacation|stay|room|resort|trip|place)", r"beware", r"will not (return|be back)", r"wo n't (return|be back)", r"not worth (the|a) (money|price)", r"(will|would) never (stay|return|go back)"]
    severe = [r"\bworst\b", r"\bterrible\b", r"\bhorrible\b", r"\bdirty\b", r"\bfilthy\b", r"\bdisgusting\b", r"nightmare", r"rip-?off", r"misleading", r"\bdump\b", r"unacceptable", r"rundown", r"\brude\b", r"\bbroken\b", r"uncomfortable", r"\bsick\b"]
    v = 0
    for p in verdicts:
        if re.search(p, t):
            v += 1
    if v >= 1:
        s = 0
        for p in severe:
            if re.search(p, t):
                s += 1
        if s >= 1:
            return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_balance_net, lf_pos_aspect_praise, lf_neg_lexicon_balance_net, lf_neg_facility_failure_pattern, lf_neg_verdict_severe]
