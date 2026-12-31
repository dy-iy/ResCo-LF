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
    t = text.lower().replace("’", "'")
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'nightmare', 'horrendous', 'flee', 'not recommend', 'dated', 'worn', 'refund', 'exorbitant']
    strong = ['nightmare', 'worst', 'terrible', 'horrible', 'disgusting', 'unacceptable', 'never again', 'not recommend', 'avoid', 'overpriced', 'rude', 'refund', 'exorbitant', 'horrendous', 'flee']
    pat = r"(?:needs?|needed)\s+(?:updating|updated|renovation|renovating|repair)|bad\s+nights?\s+sleep|old\s+(?:beds?|pillows?|sheets?|carpets?|furniture)|(?:run|worn)\s+down"
    neg_pre = r"(?:not|never|no|n't|hardly|barely|wasn't|weren't|isn't|aren't|don't|didn't|cannot|can't|without)\s+(?:\w+\s+){0,2}$"
    p = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start()-40):m.start()]
            if not re.search(neg_pre, pre):
                p += 1
    if p < 2:
        return ABSTAIN
    n = len(re.findall(pat, t))
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start()-30):m.start()]
            if not re.search(neg_pre, pre):
                n += 1
    head = t[:int(len(t) * 0.30)]
    s_head = 0
    for w in strong:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", head):
            pre = head[max(0, m.start()-30):m.start()]
            if not re.search(neg_pre, pre):
                s_head += 1
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start()-40):m.start()]
            if not re.search(neg_pre, pre):
                p_tail += 1
    if n >= 3 or (n >= 2 and n >= p_tail) or (s_head >= 1 and n >= 1):
        return ABSTAIN
    n_tail = len(re.findall(pat, tail))
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start()-30):m.start()]
            if not re.search(neg_pre, pre):
                n_tail += 1
    score = p + p_tail * 2 - (n + n_tail * 2)
    if score >= 4:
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



def lf_neg_negated_positive(text):
    import re
    t = text.lower()
    m = re.findall(r'(\bn.t\b|never|nothing|hardly|far from)\s+(?:\w+\s+){0,4}?(?:good|great|nice|clean|comfortable|worth|recommend|special|impressed|happy|satisfied|as expected|what we expected|what i expected|luxury|star standard|5 star|4 star)', t)
    if not m:
        return -1
    neg = re.findall(r'(disappoint\w*|terrible|horrible|worst|awful|dirty|rude|poor|unacceptable|nightmare|waste|avoid|no apology|unhelpful|refused|broken|noisy|stained|not recommend|never again)', t)
    if len(m) >= 2 or (len(m) == 1 and len(neg) >= 2):
        return 0
    return -1

def lf_neg_room_condition2(text):
    import re
    t = text.lower()
    hits = re.findall(r'(tiny room|rooms? (?:was|were|are)? ?(?:tiny|small|dirty|filthy|noisy|smelly|damp|cold|dark|dated|tired|cramped)|no (?:air ?conditioning|a/c|hot water|heating|view|windows?)|air ?con\w* (?:did ?n.t|was ?n.t|was not|did not) work|air ?con\w* (?:broken|noisy|not working)|thin walls|stained|mold|mould|smell\w* (?:bad|of smoke|like mold|musty|damp|of mildew)|bad smell|leak\w*|beds? (?:was|were|are)? ?(?:hard|uncomfortable|lumpy)|shower (?:was |were )?(?:broken|dirty|cold|weak|tiny)|toilet (?:did ?n.t|would ?n.t|was ?n.t|was broken|was dirty|overflow\w*)|room (?:needed|needs) (?:updating|renovation)|not enough (?:towels|space|light))', t)
    if not hits:
        return -1
    neg = re.findall(r'(disappoint\w*|horrible|terrible|awful|worst|dirty|rude|unhelpful|not worth|nightmare|avoid|never again|not recommend|unacceptable|poor|no apology|complain\w*|noisy)', t)
    if len(neg) >= 1 or len(hits) >= 2:
        return 0
    return -1

def lf_neg_value_money(text):
    import re
    t = text.lower()
    hits = re.findall(r'(not worth|waste of (money|time)|over[- ]?priced|rip[- ]?off|poor value|bad value|terrible value|expensive for what|not value|paid too much|cost too much|charged extra|extra charge|hidden fee\w*|nickel and dime|over ?charged|price\w* (was|were|is|are|too|very|quite)? ?(too|very|high|steep)|money worth)', t)
    if not hits:
        return -1
    neg = re.findall(r'(disappoint\w*|horrible|terrible|awful|worst|dirty|rude|unhelpful|nightmare|avoid|never again|poor|bad experience|not recommend|unacceptable|no apology|refund)', t)
    if len(neg) >= 1 or len(hits) >= 2:
        return 0
    return -1

def lf_neg_lexicon_tail(text):
    t = text.lower()
    neg = ['disappointing', 'disappointed', 'disappointment', 'horrible', 'terrible', 'awful', 'worst', 'dirty', 'filthy', 'rude', 'refused', 'unhelpful', 'nightmare', 'waste of money', 'not worth', 'poor service', 'poor quality', 'run down', 'tired rooms', 'bad experience', 'never again', 'avoid', 'not recommend', 'unacceptable', 'appalling', 'pathetic', 'overpriced', 'smelly', 'damp', 'mold', 'mould', 'noisy', 'broken', 'stained', 'uncomfortable', 'frustrating', 'regret', 'rip off', 'rip-off', 'no apology', 'jail']
    pos = ['great', 'excellent', 'wonderful', 'fantastic', 'perfect', 'lovely', 'beautiful', 'memorable', 'recommend', 'comfortable', 'enjoyed', 'amazing', 'delicious', 'spotless', 'nice', 'good', 'clean']
    score = 0.0
    total = 0
    for w in neg:
        c = t.count(w)
        if c:
            score += 1.5 * c
            total += c
    for w in pos:
        c = t.count(w)
        if c:
            score -= 0.8 * c
            total += c
    if total < 2:
        return -1
    n = len(t)
    tail = t[int(n * 0.65):]
    tscore = 0.0
    for w in neg:
        tscore += 1.5 * tail.count(w)
    for w in pos:
        tscore -= 0.8 * tail.count(w)
    if tscore > 0.0:
        score += 0.5 * tscore
    if score >= 3.0 and tscore > 0.0:
        return 0
    return -1



def lf_neg_amenity_hygiene_failure(text):
    import re
    t = text.lower()
    for p in ["no bugs", "no smell", "no bad smell", "no mold", "no mould", "no roaches", "no cockroaches", "not dirty", "no leak", "not noisy", "no noise", "no problem", "no problems", "not broken", "no complaint", "no complaints", "not smelly"]:
        t = t.replace(p, " ")
    pats = [r"\bno hot water\b", r"\bno a/?c\b", r"\bno air conditioning\b", r"\bno air con\b", r"air conditioning (?:did not|didn't|not|was not|wasn't|stopped)", r"air con (?:did not|didn't|not|was not|wasn't)", r"\bno towels?\b", r"\bno toilet paper\b", r"\bno soap\b", r"\bno shampoo\b", r"\bno internet\b", r"\bno wi-?fi\b", r"wi-?fi (?:did not|didn't|not|was not|wasn't)", r"\b(?:did not|didn't|does not|doesn't) work\b", r"\bnot working\b", r"\bout of order\b", r"\bno elevators?\b", r"\bno lifts?\b", r"\bno heating\b", r"\bno power\b", r"\bcold water only\b", r"\bwater pressure (?:terrible|poor|bad|low|non-?existent)\b", r"\bcockroaches?\b", r"\broaches\b", r"\bbed ?bugs?\b", r"\bmou?ldy?\b", r"\bleaks?\b", r"\bleaking\b", r"\bstained\b", r"\bunsanitary\b", r"\bfilthy\b", r"\bdirty (?:towels?|sheets?|bathroom|room|carpet|floor|blanket)\b", r"\b(?:smelly|smell of|stinks?|stink of)\b", r"\bunhygienic\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    if re.search(r"\b(dirty|bugs|stained)\b", t):
        return 0
    return -1

def lf_pos_location_comfort_lex(text):
    import re
    t = text.lower()
    pos = ["great location", "good location", "perfect location", "excellent location", "ideal location", "central", "convenient", "walking distance", "short walk", "walk to", "close to", "clean", "comfortable", "spacious", "friendly", "helpful", "pleasant", "quiet", "good breakfast", "great breakfast", "reasonable", "good value", "great value", "enjoyed", "recommend", "will return", "would stay again", "excellent", "great", "lovely", "wonderful", "perfect", "nice"]
    neg = ["dirty", "rude", "terrible", "horrible", "awful", "worst", "overpriced", "noisy", "small room", "rooms small", "dingy", "shabby", "uncomfortable", "not clean", "not worth", "disappointing", "disappointed", "broken", "smell", "bugs", "avoid", "not recommend", "not good", "not great", "no hot water", "complaint", "complaints", "smelly", "stained"]
    cleaned = t
    for p in ["not good", "not great", "not clean", "not nice", "no problem", "no problems", "not bad", "not noisy", "not disappointed"]:
        cleaned = cleaned.replace(p, " ")
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", cleaned))
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if pos_hits >= 3 and pos_hits - 2 * neg_hits >= 3 and neg_hits <= 2:
        return 1
    return -1

def lf_neg_booking_dispute(text):
    import re
    t = text.lower()
    for p in ["no problem", "no problems", "not a problem", "no issue", "no issues", "no mistake", "no complaints", "no complaint", "no hassle", "no trouble", "no worries"]:
        t = t.replace(p, " ")
    strong = ["reservation was not", "reservation not", "not honored", "not honoured", "overcharged", "over-charged", "charged twice", "double charged", "double booked", "double-booked", "overbooked", "overbook", "refused to", "wrong room", "downgraded", "downgrade", "lost our reservation", "lost the reservation", "cancelled our", "canceled our", "confirmation did not", "confirmation not", "no record of", "never got the room", "gave our room", "given away", "hidden charge", "hidden fee", "bait and switch", "misleading", "false advertising"]
    for p in strong:
        if p in t:
            return 0
    booking = ["reservation", "reservations", "booked", "booking", "confirmation", "confirmed", "charged", "credit card", "deposit", "front desk", "reception", "room rate"]
    bad = ["mistake", "mistakes", "refused", "wrong", "rude", "problem", "problems", "downgrade", "denied", "unhelpful", "dishonest", "cheat", "rip off", "error", "confusion", "worse", "argument"]
    bh = 0
    for w in booking:
        bh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    nh = 0
    for w in bad:
        nh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if bh >= 1 and nh >= 2:
        return 0
    return -1

def lf_neg_value_room_quality(text):
    import re
    t = text.lower()
    for p in ["not expensive", "not overpriced", "not dirty", "not small", "no smell", "not noisy", "no noise", "no problem", "no problems", "not disappointed", "no complaints", "no complaint", "not bad", "not worth mentioning"]:
        t = t.replace(p, " ")
    value = ["overpriced", "over-priced", "not worth", "waste of money", "rip off", "rip-off", "poor value", "not cheap", "pricey", "expensive for", "too expensive", "high price", "prices high", "extra charge", "hidden charge", "costly"]
    room = ["shabby", "dingy", "dated", "worn", "cramped", "bare", "jail", "uncomfortable", "stained", "smelly", "noisy", "thin walls", "broken", "rusty", "moldy", "mouldy", "bugs", "musty", "tiny", "small room", "rooms small", "room small", "old room", "old rooms", "tired", "aged", "poorly", "cheap furniture", "worse"]
    gen = ["disappointed", "disappointing", "terrible", "horrible", "awful", "worst", "rude", "not good", "dirty", "unacceptable", "avoid", "unhappy"]
    pos = ["great", "excellent", "wonderful", "perfect", "best", "amazing", "loved", "beautiful", "fantastic", "comfortable", "spacious", "clean", "friendly", "helpful", "recommend", "enjoyed", "lovely"]
    vh = 0
    for w in value:
        vh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    rh = 0
    for w in room:
        rh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    gh = 0
    for w in gen:
        gh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    ph = 0
    for w in pos:
        ph += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    neg_score = 2 * vh + rh + gh
    if neg_score >= 3 and (vh + rh + gh) >= 2 and neg_score > ph:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_negated_positive, lf_neg_room_condition2, lf_neg_value_money, lf_neg_lexicon_tail, lf_neg_amenity_hygiene_failure, lf_pos_location_comfort_lex, lf_neg_booking_dispute, lf_neg_value_room_quality]
