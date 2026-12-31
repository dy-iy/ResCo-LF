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
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:not recommend|never again|worst|terrible|horrible|disgusting|dirty|unacceptable|avoid this|bad experience|let-down|not good|no hot water|no air|broken|did not work|didn.?t work|not working)\b', t):
        return -1
    pattern = r'\b((?:not|never|hardly|n.?t|wasn.?t|weren.?t)(?:\s+\w+){0,2}\s+)?(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b'
    if any(m.group(1) is None for m in re.finditer(pattern, t)):
        return 1
    return -1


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




def lf_positive_tail_balance(text):
    import re
    t = text.lower().replace('’', "'").replace('`', "'")
    pos = ['great', 'excellent', 'wonderful', 'loved', 'perfect', 'amazing', 'fantastic', 'enjoyed', 'recommend', 'best', 'beautiful', 'paradise', 'relaxing', 'happy', 'pleasant', 'worth', 'will return', 'would return']
    neg = ['worst', 'terrible', 'horrible', 'dirty', 'rude', 'broken', 'not recommend', 'never again', 'avoid', 'bad experience', 'waste', 'unacceptable', 'misleading', 'nightmare', 'beware', 'overbooked', 'overbooking', 'disaster', 'complaining', 'locked', 'failed']
    strong_neg = ['worst', 'terrible', 'horrible', 'nightmare', 'disaster', 'beware', 'overbooked', 'overbooking', 'never again', 'not recommend', 'would not return', 'will not return', 'avoid', 'waste', 'unacceptable', 'misleading', 'rude', 'dirty', 'broken']
    tail_start = int(len(t) * 0.45)
    pos_all = 0
    neg_all = 0
    pos_tail = 0
    neg_tail = 0
    strong_count = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 14):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,10}$', prefix) or re.search(r'n.t\s+$', prefix):
                continue
            pos_all += 1
            if s >= tail_start:
                pos_tail += 1
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 12):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,8}$', prefix):
                continue
            neg_all += 1
            if s >= tail_start:
                neg_tail += 1
    for w in strong_neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 15):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,10}$', prefix) or re.search(r'n.t\s+$', prefix):
                continue
            strong_count += 1
    if strong_count >= 2 and neg_tail >= 1:
        return -1
    if strong_count >= 1 and neg_tail >= pos_tail:
        return -1
    if neg_tail >= pos_tail and neg_tail >= 1:
        return -1
    if (pos_tail >= 2 and pos_tail > neg_tail and pos_all > neg_all) or (pos_all >= 3 and pos_all >= neg_all * 1.5 and neg_all <= 1):
        return 1
    return -1

def lf_negative_net_sentiment(text):
    import re
    t = text.lower()
    neg = ['worst', 'terrible', 'horrible', 'disgusting', 'dirty', 'filthy', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'unacceptable', 'misleading', 'rude', 'dump', 'nightmare', 'not recommend', 'never again', 'stay away', 'avoid this', 'bad experience', 'poor service', 'waste of money', 'ripped off', 'refused', 'locked', 'unable', 'not worth', 'overpriced', 'smelled', 'smells', 'stank', 'mold', 'stained', 'outdated', 'worn', 'unhelpful', 'unfriendly', 'no hot water', 'no air conditioning', 'not working', 'did not work', 'could not sleep', 'noisy', 'shabby', 'gross', 'nasty', 'sucked']
    pos = ['great', 'excellent', 'best', 'wonderful', 'loved', 'perfect', 'beautiful', 'clean', 'comfortable', 'friendly', 'helpful', 'amazing', 'fantastic', 'enjoyed', 'recommend', 'worth', 'spacious', 'convenient', 'delicious', 'lovely', 'nice', 'good', 'pleasant', 'relaxing', 'paradise']
    neg_count = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in neg)
    pos_count = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in pos)
    if neg_count >= 2 and neg_count >= pos_count * 0.75:
        return 0
    return -1

def lf_negative_service_value(text):
    import re
    t = text.lower()
    p = r'\b(?:rude|unhelpful|unfriendly|incompetent|unaccommodating|indifferent|ignored|refused|overcharged|ripped off|waste of money|not worth (?:the|it|price|money)|poor service|bad service|worst service|terrible service|hidden charges|misleading website|not as advertised|false advertising|no apology|never again|avoid this (?:hotel|resort|place)|stay away|would not recommend|do not recommend|not recommend (?:this|the) (?:hotel|resort|place))\b'
    if re.search(p, t):
        return 0
    return -1

def lf_negative_facility_issue(text):
    import re
    t = text.lower()
    p1 = r'\b(?:no hot water|no water|no air conditioning|air conditioning (?:did not|didn.?t|was not|wasn.?t|not) ?(?:work|working)?|a/?c (?:did not|didn.?t|not) work|(?:shower|toilet|bathroom|bed|room|door|window|tv|television|fridge|refrigerator|light|lights|lamp|phone|elevator|lift)\b.{0,35}\b(?:broken|dirty|filthy|stained|smelled|stank|leaked|leaking|moldy|mouldy|uncomfortable|unusable|not working|did not work|didn.?t work|worn out|outdated|falling apart))'
    p2 = r'\b(?:broken|dirty|filthy|stained|uncomfortable|unusable|outdated|worn)\b.{0,25}\b(?:room|bed|bathroom|shower|toilet|air conditioning|a/c)\b'
    if re.search(p1, t) or re.search(p2, t):
        return 0
    return -1



def lf_neg_room_condition_lexicon(text):
    import re
    t = text.lower().replace("not dirty", "").replace("not noisy", "")
    weak = ['dirty', 'filthy', 'stained', 'dingy', 'dark', 'musty', 'mold', 'moldy', 'smelly', 'smell', 'odor', 'stink', 'broken', 'leak', 'leaky', 'cracked', 'worn', 'outdated', 'dated', 'uncomfortable', 'lumpy', 'cramped', 'tiny', 'shabby', 'damp', 'rusty', 'peeling', 'unclean', 'cockroach', 'cockroaches', 'bugs', 'insects', 'hair', 'no window', 'windowless', 'no hot water', 'cold shower', 'broken ac', 'no air conditioning', 'noisy', 'thin walls', 'not clean']
    strong = ['cockroach', 'cockroaches', 'mold', 'moldy', 'no hot water', 'no window', 'windowless', 'unsafe', 'dangerous', 'filthy', 'dirty']
    hits = sum(1 for w in weak if re.search(r'\b' + re.escape(w) + r'\b', t))
    strong_hit = any(re.search(r'\b' + re.escape(w) + r'\b', t) for w in strong)
    pos = ['clean', 'spotless', 'immaculate', 'comfortable', 'great', 'excellent', 'lovely', 'perfect', 'nice']
    pos_count = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in pos)
    if strong_hit and (hits >= 2 or pos_count <= 2):
        return 0
    if hits >= 2 and hits >= pos_count * 0.5:
        return 0
    return -1

def lf_neg_value_disappointment(text):
    import re
    t = text.lower().replace("’", "'").replace("`", "'")
    p = r"\b(?:not worth(?: (?:the|it|money|price|penny))?|poor value|bad value|overpriced|waste of money|below average|not up to (?:standard|par)|not what (?:we|i|you) expected|not as (?:described|advertised|expected)|would not return|wouldn't return|will not return|won't return|not return again|never (?:stay|return) again|let down|letdown|disappointing|not impressed|not recommend(?:ed)?)\b"
    if not re.search(p, t):
        return -1
    tail = t[int(len(t) * 0.5):]
    pos = ['great', 'excellent', 'wonderful', 'loved', 'perfect', 'amazing', 'fantastic', 'enjoyed', 'recommend', 'best', 'beautiful', 'pleasant', 'comfortable', 'friendly', 'helpful', 'worth', 'will return', 'would return', 'highly recommend', 'faultless']
    neg_strong = ['worst', 'terrible', 'horrible', 'waste of money', 'never again', 'not worth', 'avoid', 'disappointing', 'let down', 'letdown']
    pos_tail = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in pos)
    strong_neg = any(re.search(r'\b' + re.escape(w) + r'\b', t) for w in neg_strong)
    if strong_neg:
        return 0
    if pos_tail >= 2:
        return -1
    return 0

def lf_positive_clean_location_comfort(text):
    import re
    t = text.lower()
    core = ['clean', 'spotless', 'immaculate', 'comfortable', 'comfy', 'friendly', 'helpful', 'great location', 'good location', 'perfect location', 'convenient', 'close to', 'walk', 'walkable', 'spacious', 'quiet', 'lovely', 'excellent', 'best', 'enjoyed', 'recommend', 'would stay again', 'will return', 'perfect', 'good value', 'worth', 'nice room', 'great room']
    neg = ['dirty', 'rude', 'disappointing', 'disappointed', 'terrible', 'horrible', 'worst', 'broken', 'noisy', 'uncomfortable', 'overpriced', 'not worth', 'avoid', 'never again', 'not recommend', 'not recommended', 'stay away', 'let down', 'letdown', 'poor service', 'bad service']
    tail = t[int(len(t) * 0.45):]
    pos_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in core)
    neg_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in neg)
    pos_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in core)
    neg_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in neg)
    if neg_tail >= 1 or neg_all >= 2:
        return -1
    if pos_tail >= 2 and pos_all >= 3 and pos_tail > neg_tail:
        return 1
    if pos_all >= 4 and neg_all == 0 and pos_tail >= 1:
        return 1
    return -1

def lf_neg_star_mismatch(text):
    import re
    t = text.lower()
    p1 = r"\b(?:not|no|nowhere near|hardly|far from)\s+(?:a\s+)?[1-5][\s-]?star\b"
    p2 = r"\b[1-5][\s-]?star\s+(?:at best|service|prices|rates?)\b"
    p3 = r"\b(?:supposed to be|claimed to be|advertised as|billed as|rated as|says)\s+(?:a\s+)?[1-5][\s-]?star\b"
    neg = r"\b(?:worst|terrible|horrible|awful|poor|bad|disappointing|disappointed|dirty|uncomfortable|overpriced|not worth|never again|avoid|let down|below average|mediocre)\b"
    if re.search(p1, t):
        return 0
    if re.search(p2, t):
        if re.search(r"\bat best\b", t) or re.search(neg, t):
            return 0
    if re.search(p3, t) and re.search(neg, t):
        return 0
    return -1

def lf_neg_tail_contrast_balance(text):
    import re
    t = text.lower().replace("not bad", "").replace("not too bad", "")
    pos = ['great', 'excellent', 'wonderful', 'lovely', 'beautiful', 'perfect', 'amazing', 'fantastic', 'enjoyed', 'friendly', 'helpful', 'clean', 'comfortable', 'spacious', 'convenient', 'best', 'recommend', 'worth', 'pleasant', 'nice', 'good']
    neg = ['worst', 'terrible', 'horrible', 'awful', 'dirty', 'disappointing', 'disappointed', 'rude', 'unhelpful', 'broken', 'uncomfortable', 'overpriced', 'not worth', 'waste', 'unacceptable', 'poor', 'bad', 'dingy', 'musty', 'no window', 'outdated', 'worn', 'noisy', 'cramped', 'not recommended', 'not recommend', 'never again', 'stay away', 'let down', 'let-down', 'below average', 'poor value', 'bad value', 'not as expected', 'would not return', "wouldn't return", "won't return", 'will not return']
    tail = t[int(len(t) * 0.55):]
    markers = ['but', 'however', 'unfortunately', 'overall', 'in the end', 'to sum up', 'all in all', 'basically']
    cut = -1
    for m in markers:
        idx = t.rfind(m)
        if idx > cut:
            cut = idx
    if cut > int(len(t) * 0.35):
        tail = t[cut:]
    pos_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in pos)
    neg_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in neg)
    pos_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in pos)
    neg_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in neg)
    if neg_tail >= 2 and neg_tail > pos_tail and neg_all > pos_all:
        return 0
    if neg_all >= 3 and neg_tail >= 1 and neg_all >= pos_all * 1.2:
        return 0
    return -1



def lf_neg_booking_charge_conflict(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:double charged|overcharged|hidden charges|extra charge|charged (?:me|us|twice)|billing error|credit card (?:charge|problem))\b', t):
        if not re.search(r'\b(?:no|not|without)\s+(?:hidden|extra|over)\s*charges?\b', t):
            return 0
    if re.search(r'\b(?:reservation|booking|confirmation|confirmed|supposed to|promised)\b', t) and re.search(r'\b(?:not honored|not honoured|wrong|problem|issue|lost|missing|failed|no record|not available|not ready|double charged|overcharged|ruined|worst|terrible|horrible|joke|unacceptable)\b', t):
        return 0
    if re.search(r'\b(?:policy|policies)\b', t) and re.search(r'\b(?:bad|poor|unfair|hidden|problem|issue|worst|terrible|charged|extra|not told|misleading)\b', t):
        return 0
    return -1

def lf_neg_strong_lexicon_balance(text):
    import re
    t = text.lower()
    strong = ['horrible', 'terrible', 'worst', 'awful', 'ruined', 'nightmare', 'unacceptable', 'appalling', 'shocking', 'joke', 'ugly', 'bad experience']
    soft = ['dirty', 'broken', 'rude', 'unhelpful', 'incompetent', 'overpriced', 'ripped off', 'waste of money', 'not worth', 'never again', 'stay away', 'avoid', 'poor service', 'bad service', 'no service', 'not recommend', 'seen better', 'let down', 'unsatisfactory', 'problem', 'issue']
    pos = ['great', 'excellent', 'wonderful', 'perfect', 'amazing', 'fantastic', 'beautiful', 'comfortable', 'friendly', 'helpful', 'clean', 'enjoyed', 'recommend', 'best', 'loved', 'pleasant', 'nice', 'good', 'ideal', 'spotless', 'courteous', 'spacious']
    tail = t[int(len(t) * 0.55):]
    neg_all = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in strong + soft)
    pos_all = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in pos)
    neg_tail = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in strong + soft)
    pos_tail = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in pos)
    strong_hits = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in strong)
    score = neg_all + 1.3 * neg_tail - (pos_all + 0.8 * pos_tail)
    if strong_hits >= 1 and neg_tail >= 1 and score >= 0.5 and neg_all >= 2:
        return 0
    if strong_hits >= 2 and score >= -1 and neg_tail >= 1:
        return 0
    return -1

def lf_neg_noise_parking_disturbance(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:unable to sleep|could not sleep|cannot sleep|did not sleep|thin walls)\b', t):
        return 0
    if re.search(r'\b(?:noise|noisy|loud music|so loud|too loud|earplugs|thin walls)\b', t):
        if re.search(r'\b(?:terrible|horrible|worst|unacceptable|ruined|refund|disturbance|disturbed|complaint)\b', t):
            if not re.search(r'\b(?:noise (?:was |is )?(?:minimal|not a problem|no problem)|quiet|peaceful|no noise|not noisy|minimal noise)\b', t):
                return 0
    if re.search(r'\b(?:parking|valet)\b', t):
        if re.search(r'\b(?:no parking|not available|unavailable|not allowed|charged (?:extra|too much)|very expensive|too expensive|screwed|worst|terrible|horrible|unacceptable|refund|complaint)\b', t):
            return 0
    return -1

def lf_neg_star_expectation_gap(text):
    import re
    t = text.lower()
    if re.search(r'\bnot\s+(?:a\s+)?(?:\d|one|two|three|four|five)\s*[- ]?star\b', t):
        return 0
    if re.search(r'\b(?:no|never)\s+(?:awarded|deserve|deserved)\s+(?:any\s+)?stars?\b', t):
        return 0
    if re.search(r'\bstar\s+(?:rate|rating)\s+(?:not|does not|did not)\b', t):
        return 0
    if re.search(r'\b(?:\d|one|two|three|four|five)\s*[- ]?star\s+(?:rates?|prices?)\b', t) and re.search(r'\b(?:\d|one|two|three|four|five)\s*[- ]?star\s+(?:service|staff|rooms?)\b', t):
        return 0
    if re.search(r'\b(?:not|far from|hardly)\s+(?:a\s+)?(?:four|five|4|5)[- ]?star\s+(?:hotel|resort|property|service|staff|rooms?)\b', t):
        return 0
    return -1



def lf_neg_contrast_lexicon_balance(text):
    import re
    t = text.lower().replace('’', "'").replace('`', "'")
    pos = ['great', 'excellent', 'wonderful', 'perfect', 'amazing', 'fantastic', 'enjoyed', 'loved', 'best', 'beautiful', 'comfortable', 'clean', 'friendly', 'helpful', 'nice', 'good', 'pleasant', 'relaxing', 'worth', 'recommend']
    neg = ['terrible', 'horrible', 'worst', 'awful', 'poor', 'bad', 'rude', 'dirty', 'broken', 'noisy', 'noise', 'unhelpful', 'mediocre', 'overpriced', 'waste', 'nightmare', 'unacceptable', 'misleading', 'avoid', 'failed', 'problem', 'issue', 'complaint', 'locked', 'supposed', 'letdown', 'let down', 'disaster', 'beware', 'overbooked', 'overbooking']
    tail_start = int(len(t) * 0.65)
    pos_all = 0
    neg_all = 0
    pos_tail = 0
    neg_tail = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 14):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,10}$', prefix) or re.search(r'n.t\s+$', prefix):
                continue
            pos_all += 1
            if s >= tail_start:
                pos_tail += 1
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 12):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,8}$', prefix):
                continue
            neg_all += 1
            if s >= tail_start:
                neg_tail += 1
    if neg_all >= 2 and neg_tail >= 1 and neg_tail >= pos_tail and neg_all >= pos_all - 1:
        return 0
    if neg_all >= 3 and neg_all >= pos_all * 1.2 and pos_tail <= neg_tail:
        return 0
    return -1

def lf_neg_room_deterioration_noise(text):
    import re
    t = text.lower().replace('’', "'")
    pats = [
        r'\bseen better (?:days|times)\b',
        r'\b(?:needs|needed|need) (?:a )?(?:renovation|update|updating|repair|repairs)\b',
        r'\b(?:old|tired|worn|run down|rundown|outdated|dated)\b.{0,25}\b(?:room|hotel|property|building|decor|furniture|bathroom|bed)\b',
        r'\b(?:room|hotel|property|building|decor|furniture|bathroom|bed)\b.{0,25}\b(?:old|tired|worn|run down|rundown|outdated|dated)\b',
        r'\b(?:air conditioning|a/c|ac|heating|hot water|wifi|internet|elevator|lift|tv|television|phone)\b.{0,35}\b(?:did not work|does not work|not work|broken|out of order|dead|failed)\b',
        r'\b(?:did not work|does not work|not work|broken|out of order|dead|failed)\b.{0,35}\b(?:air conditioning|a/c|ac|heating|hot water|wifi|internet|elevator|lift|tv|television|phone)\b',
        r'\b(?:noise|noisy|thin walls|paper thin|woken|woke)\b.{0,45}\b(?:street|road|train|traffic|neighbour|neighbor|party|construction|elevator|lift|bar|club)\b',
        r'\b(?:street|road|train|traffic|neighbour|neighbor|party|construction|elevator|lift|bar|club)\b.{0,45}\b(?:noise|noisy|woken|woke|hear)\b',
        r'\b(?:dirty|stained|unclean|filthy|smelled|smell|odor|odour|musty)\b.{0,25}\b(?:room|bed|bathroom|sheet|towel|carpet|hall|hotel)\b'
    ]
    count = 0
    for p in pats:
        if re.search(p, t):
            count += 1
    if count >= 1:
        return 0
    return -1

def lf_neg_reservation_failure_evidence(text):
    import re
    t = text.lower().replace('’', "'")
    if re.search(r'\b(?:reservation|booking|confirmation|confirmed|room)\b.{0,70}\b(?:not honored|not honoured|no record|lost reservation|lost booking|cancelled|canceled|overbooked|overbooking|double booked|not available|not ready|wrong room|different room)\b', t):
        if re.search(r'\b(?:no|not|never)\b.{0,25}\b(?:problem|issue|complaint)\b', t) and not re.search(r'\b(?:no record|lost reservation|overbooked|overbooking|double booked|not honored|not honoured|not available|not ready|wrong room|cancelled|canceled)\b', t):
            return -1
        return 0
    if re.search(r'\b(?:double charged|overcharged|hidden charges|billing error)\b', t) or re.search(r'\b(?:charged|charge|billing|credit card)\b.{0,40}\b(?:twice|double|extra|hidden|unexpected|wrong|error)\b', t):
        if not re.search(r'\b(?:no|not|without)\b.{0,15}\b(?:extra|hidden|over)\b.{0,10}\bcharges?\b', t):
            return 0
    return -1

def lf_pos_location_comfort_tail_v2(text):
    import re
    t = text.lower().replace('’', "'")
    pos = ['great location', 'excellent location', 'perfect location', 'good location', 'walking distance', 'close to', 'central', 'clean', 'comfortable', 'spacious', 'large room', 'friendly', 'helpful', 'excellent', 'great', 'best', 'beautiful', 'convenient', 'quiet', 'good value', 'recommend']
    neg = ['terrible', 'horrible', 'worst', 'awful', 'dirty', 'rude', 'noisy', 'broken', 'unhelpful', 'overpriced', 'waste', 'nightmare', 'unacceptable', 'avoid', 'never again', 'not recommend', 'would not return', 'will not return', 'beware', 'overbooked', 'overbooking', 'disaster']
    tail_start = int(len(t) * 0.6)
    pos_all = 0
    pos_tail = 0
    neg_all = 0
    neg_tail = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 14):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,10}$', prefix) or re.search(r'n.t\s+$', prefix):
                continue
            pos_all += 1
            if s >= tail_start:
                pos_tail += 1
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            s = m.start()
            prefix = t[max(0, s - 10):s]
            if re.search(r'\b(?:not|no|never)\b[^.!?]{0,8}$', prefix):
                continue
            neg_all += 1
            if s >= tail_start:
                neg_tail += 1
    if pos_tail >= 2 and pos_tail > neg_tail and pos_all >= neg_all + 2 and neg_all <= 2:
        return 1
    if pos_all >= 4 and pos_all >= neg_all * 2 and pos_tail >= 1 and neg_tail == 0:
        return 1
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_positive_tail_balance, lf_negative_net_sentiment, lf_negative_service_value, lf_negative_facility_issue, lf_neg_room_condition_lexicon, lf_neg_value_disappointment, lf_positive_clean_location_comfort, lf_neg_star_mismatch, lf_neg_tail_contrast_balance, lf_neg_booking_charge_conflict, lf_neg_strong_lexicon_balance, lf_neg_noise_parking_disturbance, lf_neg_star_expectation_gap, lf_neg_contrast_lexicon_balance, lf_neg_room_deterioration_noise, lf_neg_reservation_failure_evidence, lf_pos_location_comfort_tail_v2]
