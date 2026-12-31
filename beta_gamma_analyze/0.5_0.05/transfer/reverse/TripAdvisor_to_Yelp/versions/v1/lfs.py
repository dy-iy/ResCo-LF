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
    import re
    t = text.lower().replace(chr(8217), chr(39))
    pos_single = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    pos_multi = ['good value', 'value for money', 'well located', 'great location']
    neg_single = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'awful', 'unfriendly', 'unsafe', 'disappointed', 'disappointment', 'waste', 'unpleasant', 'bad', 'disaster', 'overbook', 'complaining', 'ruined', 'appalling', 'shocking', 'hassle', 'aggravation', 'beware']
    neg_multi = ['not worth', 'never again', 'not recommend', 'not impressed', 'let-down', 'let down']
    reject = ['not recommend', 'would not recommend', 'wouldn\x27t recommend', 'do not recommend', 'don\x27t recommend', 'never again', 'never stay', 'never return', 'would not stay', 'wouldn\x27t stay', 'avoid this hotel', 'waste of money', 'not worth the money', 'not worth the price', 'do not stay', 'don\x27t stay', 'would not go back', 'wouldn\x27t go back', 'would not return', 'wouldn\x27t return']
    for r in reject:
        if r in t:
            return -1
    neg_re = r'(?:\bnot\b|\bnever\b|\bno\b|\bhardly\b|n\x27t|\bwasn\x27t\b|\bweren\x27t\b|\bisn\x27t\b|\baren\x27t\b|\bdon\x27t\b|\bdoesn\x27t\b|\bdidn\x27t\b)(?:\s+\w+){0,2}\s+'
    p = 0
    for w in pos_single:
        p += len(re.findall(r'\b' + re.escape(w), t)) - len(re.findall(neg_re + re.escape(w), t))
    for w in pos_multi:
        p += t.count(w)
    n = 0
    for w in neg_single:
        n += len(re.findall(r'\b' + re.escape(w), t)) - len(re.findall(neg_re + re.escape(w), t))
    for w in neg_multi:
        n += t.count(w)
    neg_patterns = [r'\bno\s+(?:air|hot water|heat|heating|ac|a/c|air conditioning)\b', r'\bnone\s+air\s+worked\b', r'\bno\s+double\s+rooms?\b', r'\bnothing\s+worked\b', r'\b(?:air conditioning|aircon|ac)\s+(?:did\s+)?(?:not|n\x27t|never)\s+work(?:ed)?\b']
    for rx in neg_patterns:
        n += len(re.findall(rx, t))
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    for w in pos_single:
        p_tail += len(re.findall(r'\b' + re.escape(w), tail)) - len(re.findall(neg_re + re.escape(w), tail))
    for w in pos_multi:
        p_tail += tail.count(w)
    n_tail = 0
    for w in neg_single:
        n_tail += len(re.findall(r'\b' + re.escape(w), tail)) - len(re.findall(neg_re + re.escape(w), tail))
    for w in neg_multi:
        n_tail += tail.count(w)
    for rx in neg_patterns:
        n_tail += len(re.findall(rx, tail))
    score = p + p_tail * 2 - (n + n_tail * 2)
    if score < 3:
        return -1
    hard = ['worst', 'horrible', 'terrible', 'disgusting', 'unacceptable', 'nightmare', 'avoid this hotel', 'awful', 'atrocious', 'disaster', 'overbook', 'ruined', 'appalling', 'shocking', 'hassle', 'aggravation', 'beware', 'no air', 'no hot water', 'no heating', 'none air worked', 'no double rooms', 'nothing worked', 'poor service', 'no security', 'complaining']
    if any(w in t for w in hard) and (p - n) < 4:
        return -1
    return 1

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



def lf_neg_service_rude_failure(text):
    t = text.lower()
    strong = ['rude', 'very rude', 'extremely rude', 'unhelpful', 'refused', 'ignored', 'dismissive', 'no attempt to rectify', "didn't care", 'did not care', "don't care", "couldn't care", 'poor service', 'bad service', 'terrible service', 'horrible service', 'awful service', 'no customer service', 'unfriendly', 'not helpful', 'not friendly', "did n't help", "would n't help", "was n't helpful", 'worst service', 'unprofessional', 'condescending', 'not interested', "couldn't be bothered", 'could not be bothered', 'no apology', 'did not apologise', 'did not apologize', 'bad attitude']
    weak = ['service', 'staff', 'reception', 'desk', 'manager', 'complaint', 'complained', 'told', 'asked', 'request', 'wait', 'waited', 'shrug', 'attitude']
    score = 0.0
    strong_hits = 0
    for p in strong:
        if p in t:
            score += 2.0
            strong_hits += 1
    for p in weak:
        if p in t:
            score += 0.5
    if strong_hits >= 2:
        return 0
    if strong_hits >= 1 and score >= 2.5:
        return 0
    return -1

def lf_neg_negated_praise(text):
    t = text.lower().replace(chr(8217), chr(39))
    strong = ['not worth', "n't worth", 'never again', 'not recommend', "n't recommend", 'would not recommend', "wouldn't recommend", 'will not return', "won't return", 'would not return', 'not going back', 'not coming back', 'would not stay', "won't stay", 'not stay again', "n't stay again", 'waste of money', 'rip off', 'rip-off', 'not return', "n't return", 'do not stay', "don't stay"]
    weak = ['not clean', "n't clean", 'not nice', "n't nice", 'not good', "n't good", 'not great', "n't great", 'not happy', "n't happy", 'not impressed', "n't impressed", 'not comfortable', 'not acceptable', 'not working', "n't work", 'not helpful', 'not friendly', 'not worth the', 'no hot water', 'not up to', 'not as expected', 'not what we expected', 'not what i expected', 'not what expected', 'not 4 star', 'not 5 star', 'not a 4 star', 'not a 5 star', 'not a four star', 'not a five star', 'not warrant', "n't stay", 'did not stay']
    score = 0.0
    for p in strong:
        if p in t:
            score += 2.0
    for p in weak:
        if p in t:
            score += 1.0
    if score >= 2.0:
        return 0
    return -1

def lf_neg_value_standard_complaint(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    t = re.sub(r'(?:not|never|no|n\x27t)\s+(?:a\s+)?(?:rip[\s-]?off|over[\s-]?priced)\b', ' ', t)
    t = re.sub(r'\bnot\s+worth\s+(?:the\s+)?(?:extra|additional)\s+(?:cost|money|charge|price|fee|upgrade|amount)\b', ' ', t)
    t = re.sub(r'\bnot\s+worth\s+paying\s+(?:extra|more)\b', ' ', t)
    t = re.sub(r'\bnot\s+worth\s+(?:the\s+)?(?:upgrade|add-on|package)\b', ' ', t)
    strong = ['waste of money', 'waste time', 'wasted money', 'wasted time', 'rip off', 'rip-off', 'over priced', 'over-priced', 'overpriced', 'not worth', 'n\x27t worth', 'poor value', 'bad value', 'not good value', 'not great value', 'not a 4 star', 'not a 5 star', 'not 4 star', 'not 5 star', 'does not warrant', 'not up to standard', 'not up to the standard', 'below standard', 'not as described', 'not what we expected', 'not what i expected', 'misleading', 'deceiving', 'deceived', 'not worth the money', 'not worth the price', 'not worth the cost']
    pos_value = ['good value', 'great value', 'excellent value', 'well worth', 'worth every penny']
    score = 0.0
    for p in strong:
        if p in t:
            score += 2.0
    if score < 2.0:
        return -1
    if any(p in t for p in pos_value) and not any(x in t for x in ['not worth', 'n\x27t worth', 'waste of money', 'rip off', 'rip-off', 'overpriced', 'over priced', 'over-priced']):
        return -1
    hard_neg = ['dont bother', 'don\x27t bother', 'not recommend', 'n\x27t recommend', 'never again', 'avoid', 'do not stay', 'don\x27t stay', 'would not return', 'wouldn\x27t return', 'not going back', 'not coming back', 'waste of money', 'rip off', 'rip-off', 'not worth the money', 'not worth the price', 'not worth the cost', 'not worth it']
    if any(p in t for p in hard_neg):
        return 0
    hard_context = ['worst', 'terrible', 'horrible', 'disgusting', 'unacceptable', 'nightmare', 'dirty', 'rude', 'disappointed', 'disappointment', 'avoid this hotel', 'appalling', 'shocking', 'ruined', 'no hot water', 'nothing worked']
    if any(p in t for p in hard_context):
        return 0
    pos_markers = ['recommend', 'loved', 'great time', 'best', 'perfect', 'excellent', 'amazing', 'wonderful', 'enjoyed', 'satisfactory', 'hard to beat', 'outweigh', 'good value', 'great value', 'would stay again', 'would return', 'will return']
    pos_hits = 0
    for w in pos_markers:
        if w in t:
            pos_hits += 1
    if pos_hits >= 2:
        return -1
    if 'recommend' in t and pos_hits >= 1:
        return -1
    return 0

def lf_neg_lexicon_late_weight(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    neg = ['horrible', 'terrible', 'awful', 'disgusting', 'filthy', 'dirty', 'disappointing', 'disappointed', 'worst', 'rude', 'unhelpful', 'overpriced', 'over-priced', 'noisy', 'smelly', 'stained', 'stains', 'mold', 'mould', 'damp', 'broken', 'refused', 'unable', 'unacceptable', 'nightmare', 'waste', 'avoid', 'never again', 'not worth', 'rip off', 'rip-off', 'poor', 'neglected', 'outdated', 'shabby', 'cramped', 'uncomfortable', 'frustrating', 'frustration', 'misleading', 'deceiving', 'sanitary', 'garbage', 'locked', 'mistake', 'unclean', 'smell', 'smells', 'stink', 'stinks']
    pos = ['great', 'wonderful', 'excellent', 'perfect', 'best', 'lovely', 'fantastic', 'amazing', 'clean', 'friendly', 'helpful', 'nice', 'good', 'comfortable', 'beautiful', 'enjoyed', 'recommend', 'delicious', 'convenient', 'spacious', 'relaxing', 'memorable', 'happy']
    split = int(len(t) * 0.65)
    head = t[:split]
    tail = t[split:]
    neg_h = 0
    neg_t = 0
    pos_h = 0
    pos_t = 0
    for w in neg:
        pat = r'\b' + re.escape(w) + r'\b'
        neg_h += len(re.findall(pat, head))
        neg_t += len(re.findall(pat, tail))
    for w in pos:
        pat = r"(?<!not )(?<!n't )\b" + re.escape(w) + r'\b'
        pos_h += len(re.findall(pat, head))
        pos_t += len(re.findall(pat, tail))
    neg_score = neg_h + 2 * neg_t
    pos_score = pos_h + 2 * pos_t
    if neg_h + neg_t >= 3 and neg_score >= 3 and neg_score > pos_score and neg_t >= 1:
        return 0
    if neg_t >= 3 and neg_score >= 4 and neg_score > pos_score:
        return 0
    return -1



def lf_neg_late_contrast_lexicon(text):
    import re
    t = text.lower()
    neg_words = ["disappointed", "disappointing", "terrible", "horrible", "worst", "dirty", "uncomfortable", "rude", "poor", "bad", "nasty", "not worth", "never again", "waste", "mediocre", "overpriced", "noisy", "stale", "cold", "unacceptable", "mistake", "worn", "locked"]
    pos_words = ["great", "good", "nice", "excellent", "beautiful", "loved", "enjoyed", "perfect", "helpful", "friendly", "recommend", "best", "comfortable"]
    markers = ["but", "however", "unfortunately", "overall", "in the end", "needless to say", "sadly", "bottom line"]
    last = -1
    for m in markers:
        p = t.rfind(m)
        if p > last:
            last = p
    seg = t[last:] if last >= 0 else t[int(len(t) * 0.65):]
    neg_seg = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", seg)) for w in neg_words)
    pos_seg = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", seg)) for w in pos_words)
    if neg_seg >= 2 and neg_seg > pos_seg:
        return 0
    neg_all = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in neg_words)
    pos_all = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in pos_words)
    if neg_all >= 3 and neg_all > pos_all + 1:
        return 0
    return -1

def lf_neg_booking_failure_pattern(text):
    import re
    t = text.lower()
    patterns = [
        r"\b(lost|no record of|could not find|did not have|didn't have).{0,40}reservation\b",
        r"\breservation.{0,40}(lost|cancelled|canceled|missing|not found|wrong)\b",
        r"\b(confirmed|confirmation).{0,50}(not|no|none|never).{0,40}(reservation|room|found)\b",
        r"\b(charged|billed).{0,30}(twice|double|extra|again)\b",
        r"\bovercharg(ed|e)\b",
        r"\bhidden (fees|charges|costs)\b",
        r"\b(deposit|refund).{0,40}(not returned|never returned|not received|not refunded)\b",
        r"\bnot what (we|i) (booked|reserved|expected)\b",
        r"\bwrong (room|reservation|booking)\b",
        r"\bhad to (wait|pay extra).{0,40}\b"
    ]
    for p in patterns:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_food_resort_balance(text):
    import re
    t = text.lower()
    strong = ["mediocre", "disappointing", "awful", "terrible", "horrible", "repetitive", "bland", "undercooked", "overcooked", "unorganized", "disorganized", "overpriced", "poor", "waste of money", "ran out", "closed for", "under construction", "not worth", "dirty", "rude", "smelly", "broken", "worst", "never again", "unacceptable", "disgusting", "filthy"]
    weak = ["cold", "lukewarm", "noise", "noisy", "mosquito", "mosquitos", "long wait", "waiting", "expensive", "small", "tight", "crowded", "dated", "worn", "slow"]
    pos_words = ["great", "good", "nice", "excellent", "delicious", "beautiful", "loved", "liked", "enjoyed", "perfect", "recommend", "recommended", "best", "friendly", "helpful", "outstanding", "fantastic", "superb", "pleasant", "satisfied", "happy", "clean", "wonderful", "amazing", "comfortable", "spacious", "affordable", "value"]
    strong_all = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in strong)
    weak_all = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in weak)
    pos_all = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in pos_words)
    tail = t[int(len(t) * 0.65):]
    strong_tail = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in strong)
    pos_tail = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in pos_words)
    if strong_all >= 2 and strong_all >= pos_all:
        return 0
    if strong_all >= 1 and strong_all > pos_all and weak_all >= 1:
        return 0
    if strong_all >= 1 and pos_all == 0 and weak_all >= 2:
        return 0
    if strong_tail >= 1 and strong_tail > pos_tail and pos_all <= 1:
        return 0
    return -1



def lf_neg_negated_praise_context(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:not|n't|never|no)\s+(?:really\s+|very\s+|that\s+|so\s+|a\s+|the\s+)?(?:good|great|nice|clean|comfortable|helpful|friendly|worth|impressed|happy|pleasant|satisfied|recommend(?:ed)?|grand|what\s+we\s+expected|up\s+to)\b",
        r"\b(?:nothing|anything)\s+(?:special|great|to\s+write\s+home\s+about)\b",
        r"\bfar\s+from\s+(?:good|great|clean|comfortable|impressive)\b",
        r"\bnot\s+(?:the\s+)?(?:best|greatest)\b"
    ]
    neg_cues = ["disappoint", "terrible", "poor", "worst", "dirty", "rude", "unhelpful", "worn", "tired", "problem", "issue", "complaint", "overpriced", "waste", "avoid", "never again", "noisy", "broken", "damp", "smelly", "cramped"]
    hits = sum(len(re.findall(p, t)) for p in pats)
    if hits >= 2:
        return 0
    if hits >= 1 and any(w in t for w in neg_cues):
        return 0
    return -1

def lf_neg_reservation_mismatch(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:lost|no)\s+(?:our\s+|the\s+)?reservation\b(?!\s+(?:problem|issue|complaint))",
        r"\breservation\s+(?:was\s+)?(?:not\s+(?:found|honored|honoured|available)|lost|missing|wrong|cancelled|canceled)\b",
        r"\b(?:room|rooms)\s+(?:was\s+|were\s+)?not\s+available\b",
        r"\b(?:hotel|resort)\s+(?:was\s+)?overbooked\b",
        r"\boverbooked\b",
        r"\b(?:gave|give|given)\s+(?:away\s+)?(?:our|the)\s+room\b",
        r"\bnot\s+the\s+(?:room|hotel|resort)\s+(?:we|i)\s+(?:booked|reserved|requested|paid\s+for)\b",
        r"\b(?:double|twice)\s+(?:charged|billed)\b",
        r"\bcharged\s+(?:us\s+)?twice\b",
        r"\bwrong\s+room\b",
        r"\b(?:we|i)\s+(?:had\s+)?booked\b.{0,60}\b(?:but|however)\b.{0,80}\b(?:room\s+was\s+not|no\s+room|different\s+room|smaller\s+room|wrong\s+room|not\s+available|not\s+what\s+we)\b"
    ]
    if any(re.search(p, t) for p in pats):
        return 0
    return -1

def lf_neg_lexicon_balance_v2(text):
    t = text.lower()
    strong = ["terrible", "worst", "horrible", "awful", "appalling", "dreadful", "filthy", "disgusting", "unacceptable", "nightmare", "rip off", "rip-off", "waste of money", "never again"]
    neg = ["dirty", "uncomfortable", "disappointing", "disappointed", "worn", "stained", "mold", "mould", "damp", "smelly", "stink", "rude", "unhelpful", "overpriced", "joke", "poor", "mediocre", "grim", "noisy", "broken", "leaking", "cockroach", "bugs", "dated", "outdated", "faded", "scratched", "torn", "cracked", "squeaky", "cramped", "stale", "nasty", "gross", "shabby", "neglected", "locked", "no hot water", "no air conditioning", "long wait", "poor service"]
    pos = ["great", "excellent", "wonderful", "fantastic", "amazing", "best", "lovely", "perfect", "spotless", "clean", "comfortable", "helpful", "friendly", "recommend", "beautiful", "nice", "good", "happy", "satisfied", "pleasant"]
    neg_hits = sum(t.count(w) for w in strong) * 2 + sum(t.count(w) for w in neg)
    pos_hits = sum(t.count(w) for w in pos)
    cut = max(t.rfind("overall"), t.rfind("in conclusion"), t.rfind("to sum up"), t.rfind("in summary"), t.rfind("all in all"), t.rfind("bottom line"))
    if cut != -1:
        tail = t[cut:]
    else:
        tail = t[int(len(t) * 0.65):]
    late_neg = sum(tail.count(w) for w in strong) * 2 + sum(tail.count(w) for w in neg)
    late_pos = sum(tail.count(w) for w in pos)
    score = neg_hits + 0.6 * late_neg - pos_hits - 0.3 * late_pos
    if neg_hits >= 3 and score >= 3 and neg_hits > pos_hits * 0.9:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_service_rude_failure, lf_neg_negated_praise, lf_neg_value_standard_complaint, lf_neg_lexicon_late_weight, lf_neg_late_contrast_lexicon, lf_neg_booking_failure_pattern, lf_neg_food_resort_balance, lf_neg_negated_praise_context, lf_neg_reservation_mismatch, lf_neg_lexicon_balance_v2]
