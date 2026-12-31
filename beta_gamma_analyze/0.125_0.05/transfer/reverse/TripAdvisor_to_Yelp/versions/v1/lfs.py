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
    if re.search(r"\b(?:worst|horrible|terrible|awful|disappointing|disappointed|rude|unhelpful|unfriendly|not recommend|never again|avoid|ashamed|let[- ]?down|unacceptable|dirty|filthy|broken|uncomfortable|overpriced|mediocre)\b", text):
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
    t = text.lower().replace('\u2019', "'").replace('`', "'")
    tl = len(t)
    tail_cut = tl * 0.65
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'awful', 'bad', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disgusting', 'unacceptable', 'rude', 'unfriendly', 'overpriced', 'smell', 'smelly', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unsafe', 'not recommend', 'not impressed', 'limited', 'cut short', 'stolen', 'theft', 'robbed', 'beware', 'vulgar', 'fading', 'dated', 'outdated', 'worn', 'rundown', 'run down', 'needs updating', 'dangerous', 'crime', 'musty', 'mold', 'mould', 'damp', 'stale', 'windowless', 'no window', 'no windows', 'avoiding']
    strong = ['worst', 'horrible', 'terrible', 'awful', 'disgusting', 'unacceptable', 'rude', 'never again', 'not recommend', 'not impressed', 'stolen', 'theft', 'robbed', 'vulgar', 'unsafe', 'dangerous', 'disappointed', 'disappointing', 'filthy', 'avoiding']
    p = 0.0
    pc = 0
    n = 0.0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            prefix = t[max(0, m.start() - 22):m.start()]
            suffix = t[m.end():m.end() + 24]
            mult = 3.0 if m.start() >= tail_cut else 1.0
            if re.search(r'(?:not|never|n\'t|no|hardly|without)\s+(?:\w+\s+){0,2}$', prefix):
                n += 2.0 if mult > 1.0 else 1.0
                continue
            if w == 'recommend' and re.match(r'\s+(?:to\s+)?(?:avoid|against|elsewhere|another|other)\b', suffix):
                n += 4.0
                continue
            p += mult
            pc += 1
    for m in re.finditer(r'\btired\b', t):
        ctx = t[max(0, m.start() - 45):m.end() + 45]
        if re.search(r'\b(?:room|rooms|pool|decor|furniture|bathroom|carpet|hotel|bed|beds|building|lobby|grounds|beach|gym|lounge|hallway)\b', ctx):
            n += 2.0 if m.start() >= tail_cut else 1.0
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            before = t[max(0, m.start() - 12):m.start()]
            if re.search(r'(?:not|never|no|hardly)\s+$', before):
                continue
            mult = 2.0 if m.start() >= tail_cut else 1.0
            n += mult * (2.0 if w in strong else 1.0)
    if pc < 2:
        return -1
    score = p - n
    if score < 3:
        return -1
    if re.search(r'\b(?:stolen|theft|robbed|burglary|vulgar|unsafe|dangerous|crime)\b', t) and pc < 5 and not re.search(r'\b(?:highly|strongly|definitely)\s+(?:recommend|return)\b', t):
        return -1
    if re.search(r'\b(?:disappointed|disappointing)\b', t) and pc <= 3 and not re.search(r'\b(?:highly|strongly|definitely)\s+(?:recommend|return)\b', t):
        return -1
    if re.search(r'\b(?:fading|dated|outdated|worn|rundown|run down|needs updating)\b', t) and score < 5:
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



def lf_neg_room_comfort_lb(text):
    import re
    t = text.lower()
    very_strong = [r"\bfilthy\b", r"\bmold\b", r"\bmould\b", r"\bdamp\b", r"\bno hot water\b", r"\bcold shower\b", r"\bpaper[- ]thin walls\b", r"\bthin walls\b", r"\buncomfortable (bed|room)\b", r"\blumpy (bed|pillow|mattress)\b", r"\bhard (bed|mattress)\b", r"\bno air conditioning\b", r"\bair conditioning (broken|not working)\b", r"\bair con (broken|not working)\b", r"\bno shower curtain\b", r"\bleaking\b", r"\bleak\b", r"\bdingy\b", r"\bshabby\b", r"\bcramped\b", r"\bno view\b", r"\bdark room\b", r"\btiny room\b"]
    normal = [r"\bstain(ed|s)?\b", r"\bnoisy\b", r"\bnoise\b", r"\bsmell(s|ed|y)?\b", r"\bstink(s|y)?\b", r"\bdirty\b", r"\bdated\b", r"\boutdated\b", r"\bworn\b", r"\btired\b", r"\bbroken\b", r"\bsmall room\b"]
    pos_terms = [r"\bclean\b", r"\bspacious\b", r"\bcomfortable\b", r"\bnice\b", r"\bgreat\b", r"\blovely\b", r"\bmodern\b", r"\brenovated\b", r"\bquiet\b", r"\blarge\b", r"\bhuge\b", r"\bperfect\b"]
    neg_hits = 0
    pos_hits = 0
    for p in normal:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start()-20):m.start()]
            if "not " in pre or "no " in pre or "n't " in pre or "never " in pre:
                continue
            neg_hits += 1
    for p in very_strong:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start()-20):m.start()]
            if not p.startswith(r"\bno ") and ("not " in pre or "n't " in pre):
                continue
            neg_hits += 2
    for p in pos_terms:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start()-20):m.start()]
            if "not " in pre or "no " in pre or "n't " in pre or "never " in pre:
                continue
            pos_hits += 1
    if neg_hits >= 4 and neg_hits > pos_hits:
        return 0
    if neg_hits >= 2 and pos_hits <= 1:
        return 0
    return -1

def lf_neg_staff_attitude_lb(text):
    import re
    t = text.lower()
    neg_terms = [r"\brude\b", r"\bunhelpful\b", r"\bunprofessional\b", r"\barrogant\b", r"\bincompetent\b", r"\bdismissive\b", r"\bconfrontational\b", r"\bargumentative\b", r"\bunfriendly\b", r"\bno apology\b", r"\bdidn't care\b", r"\bdid not care\b", r"\bcouldn't be bothered\b", r"\bcould not be bothered\b", r"\bno attempt to rectify\b", r"\brefused to help\b", r"\brefused to assist\b", r"\bignored us\b", r"\bshouted at\b", r"\byelled at\b", r"\bblamed us\b", r"\bbad attitude\b", r"\bnot helpful\b", r"\bunwelcoming\b", r"\bnasty\b", r"\babusive\b"]
    pos_terms = [r"\bhelpful\b", r"\bfriendly\b", r"\battentive\b", r"\bpolite\b", r"\bcourteous\b", r"\bprofessional\b", r"\baccommodating\b", r"\bwelcoming\b", r"\bamazing\b", r"\bexcellent\b", r"\bgreat\b", r"\bwonderful\b", r"\bkind\b", r"\befficient\b"]
    neg_hits = 0
    for p in neg_terms:
        neg_hits += len(re.findall(p, t))
    pos_hits = 0
    for p in pos_terms:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start()-12):m.start()]
            if "not " in pre or "n't " in pre or "no " in pre:
                continue
            pos_hits += 1
    if neg_hits >= 2:
        return 0
    if neg_hits == 1 and pos_hits <= 1:
        return 0
    return -1

def lf_neg_value_star_rating(text):
    import re
    t = text.lower()
    pats = [r"\bnot worth\b", r"\bnot value for money\b", r"\bpoor value\b", r"\boverpriced\b", r"\bover-priced\b", r"\brip[- ]?off\b", r"\bnot (a )?(5|4|five|four|3|three)[- ]star\b", r"\bdoes(n't| not) warrant\b", r"\bnot up to (the )?standard\b", r"\bbelow standard\b", r"\bwaste of money\b", r"\bmoney (was )?wasted\b", r"\bnot what we paid for\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_neg_dirty_facility_pattern(text):
    import re
    t = text.lower()
    strong = r'\b(dirty|filthy|stained|moldy|mold|mildew|cockroach|roaches|bed ?bugs?|leaking|out of order|not working|no hot water|no air conditioning|broken air|broken a/?c|broken toilet|broken shower|broken lock|smelled bad|bad smell|smelled musty|smelled mold|smelled like smoke|smelled of smoke)\b'
    if re.search(strong, t):
        return 0
    moderate = r'\b(broken|uncomfortable|noisy|worn|threadbare|shabby|rusty|rust|damp|poorly cleaned)\b'
    if len(re.findall(moderate, t)) >= 2 and not re.search(r'\b(clean|spotless|immaculate|great|excellent|wonderful|amazing|perfect)\b', t):
        return 0
    return -1

def lf_neg_contrast_tail_lb(text):
    import re
    t = text.lower()
    if len(t) < 120:
        return -1
    neg = ['dirty','terrible','horrible','disappointing','disappointed','worst','uncomfortable','broken','ruined','refused','unable','unacceptable','poor','bad','awful','rude','ignored','overpriced','noisy','noise','stained','cold','slow','never again','not worth','waste of money','would not recommend','complaint','complained','poor service','not clean','not good','smelled']
    pos = ['great','excellent','wonderful','amazing','perfect','lovely','beautiful','clean','comfortable','friendly','helpful','relaxing','best','enjoyed','fantastic','superb','nice','good','spacious']
    neg_score = 0.0
    pos_score = 0.0
    for w in neg:
        neg_score += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    for w in pos:
        pos_score += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    tail_neg = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in neg)
    tail_pos = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in pos)
    m = re.search(r'\b(but|however|although|though|unfortunately|overall|yet)\b', t)
    if m:
        seg = t[m.end():]
    else:
        seg = ''
    seg_neg = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', seg)) for w in neg)
    seg_pos = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', seg)) for w in pos)
    net = (neg_score - pos_score) + 0.8 * (tail_neg - tail_pos) + 0.6 * (seg_neg - seg_pos)
    neg_total = neg_score + tail_neg + seg_neg
    if net >= 2.0 and neg_total >= 2 and (tail_neg >= 1 or seg_neg >= 1):
        return 0
    return -1

def lf_neg_multi_complaint_density(text):
    import re
    t = text.lower()
    if len(t) < 150:
        return -1
    cues = [
        r'not (clean|good|worth|helpful|friendly|comfortable|working|what)',
        r'no (hot water|towels|service|apology|air|a/?c|parking|chairs|loungers)',
        r'did\s*n.t (work|help|clean|apologize|care|respond|get|bother)',
        r'did not (work|help|clean|apologize|care|respond|get|bother)',
        r'never (again|return|came|got|going back)',
        r'terrible|horrible|worst|awful|disgusting|unacceptable',
        r'rude|ignored|refused|unable|broken|dirty|filthy',
        r'overpriced|waste of money|not worth|poor value'
    ]
    hits = 0
    for c in cues:
        if re.search(c, t):
            hits += 1
    pos_summary = len(re.findall(r'\b(great|excellent|wonderful|amazing|perfect|highly recommend|best|loved|lovely)\b', t))
    neg_summary = len(re.findall(r'\b(terrible|horrible|worst|awful|disappointing|disappointed|never again|bad|poor|unacceptable)\b', t))
    if hits >= 3 and neg_summary >= 1 and neg_summary >= pos_summary:
        return 0
    if hits >= 2 and neg_summary >= 2 and pos_summary <= 1:
        return 0
    return -1

def lf_neg_food_amenity_lb(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    neg = ['food was bad','food was terrible','food was awful','food was cold','food was poor','food terrible','food bad','bad food','terrible food','awful food','poor food','bland food','food bland','buffet terrible','buffet poor','slow service','rude staff','staff rude','unhelpful','ignored us','waited long','waited ages','no towels','no beach towels','pool closed','beach dirty','dirty beach','too crowded','no chairs','no loungers','not enough chairs','not enough loungers','poor quality','poor selection']
    pos = ['food was great','food was good','food was excellent','food amazing','great food','good food','excellent food','wonderful food','amazing food','beautiful beach','clean beach','plenty chairs','plenty towels','great service','friendly staff','helpful staff','excellent service']
    neg_c = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in neg)
    pos_c = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in pos)
    if neg_c >= 1 and neg_c > pos_c:
        return 0
    if neg_c >= 2 and pos_c <= 1:
        return 0
    return -1



def lf_lb_neg_disappointment_tail(text):
    t = text.lower()
    neg = ['disappointed', 'disappointing', 'disappointment', 'not worth', 'waste of money', 'overpriced', 'not good value', 'poor value', 'expected much more', 'expected better', 'mediocre', 'terrible', 'horrible', 'awful', 'uncomfortable', 'noisy', 'broken', 'unacceptable', 'rude', 'refused', 'worst', 'not recommend', 'would not return', 'never again', 'poor service']
    pos = ['great', 'excellent', 'wonderful', 'lovely', 'perfect', 'amazing', 'friendly', 'helpful', 'enjoyed', 'fantastic', 'best']
    n = 0
    for w in neg:
        if w in t:
            n += 1
    p = 0
    for w in pos:
        if w in t:
            p += 1
    tail = t[int(len(t) * 0.65):]
    tn = 0
    for w in neg:
        if w in tail:
            tn += 1
    tp = 0
    for w in pos:
        if w in tail:
            tp += 1
    score = (n - p) + (tn - tp) * 1.5
    if (n + tn) >= 2 and score >= 2.5:
        return 0
    return -1

def lf_structural_negative_warning(text):
    import re
    t = text.lower()
    strong = ['wish we (had|would have) (stayed|booked) (elsewhere|somewhere else|at)', 'wish we had not', 'should have (stayed|booked) (elsewhere|somewhere else)', 'save yourself', 'steer clear', 'stay away', 'look elsewhere', 'avoid (this|the) (hotel|place|resort)', 'do not make the same mistake', 'you have been warned']
    warn = ['be careful', 'beware', 'watch out', 'spend (a little )?more', 'pay (a little )?more', 'check your bill', 'check your reservation']
    neg = ['disappointed', 'disappointing', 'terrible', 'horrible', 'awful', 'worst', 'uncomfortable', 'noisy', 'broken', 'rude', 'refused', 'overpriced', 'not worth', 'waste of money', 'poor', 'mediocre', 'unacceptable', 'mistake', 'charged', 'no apology']
    for p in strong:
        if re.search(p, t):
            return 0
    cnt = 0
    for w in neg:
        if w in t:
            cnt += 1
    if cnt >= 1:
        for p in warn:
            if re.search(p, t):
                return 0
    return -1

def lf_lb_neg_booking_value_tail(text):
    t = text.lower()
    strong = ['double booked', 'overbooked', 'overbooking', 'booking error', 'reservation error', 'not what we booked', 'not the room we booked', 'moved to another hotel', 'walked to another hotel', 'downgraded', 'dishonest', 'stolen', 'rip off', 'rip-off', 'hidden charge', 'extra charge']
    neg = ['charged', 'refund', 'compensation', 'overpriced', 'expensive', 'not value', 'poor value', 'disappointed', 'disappointing', 'terrible', 'worst', 'mistake', 'unacceptable', 'rude', 'refused', 'no apology', 'no help']
    pos = ['great', 'excellent', 'wonderful', 'lovely', 'perfect', 'amazing', 'friendly', 'helpful', 'enjoyed', 'fantastic', 'best']
    s = 0
    for w in strong:
        if w in t:
            s += 2
    for w in neg:
        if w in t:
            s += 1
    for w in pos:
        if w in t:
            s -= 1
    tail = t[int(len(t) * 0.65):]
    ts = 0
    for w in strong:
        if w in tail:
            ts += 2
    for w in neg:
        if w in tail:
            ts += 1
    for w in pos:
        if w in tail:
            ts -= 1
    if s >= 3 and (s + ts) >= 4:
        return 0
    if ts >= 3 and s >= 2:
        return 0
    return -1

def lf_neg_pattern_expectation_mismatch(text):
    import re
    t = text.lower()
    pats = ['not what (we|i) expected', 'not what it (says|said|claims)', 'not up to (our|my)? ?expectations', 'did not meet (our|my)? ?expectations', 'did not meet expectations', 'expected much more', 'expected better', 'waste of money', 'not worth the money', 'poor value', 'not value for money', 'think twice', 'big mistake', 'worst hotel', 'not as described', 'misleading', 'false advertising', 'nothing like the (photos|pictures)', 'not like the (photos|pictures)']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_room_comfort_lb, lf_neg_staff_attitude_lb, lf_neg_value_star_rating, lf_neg_dirty_facility_pattern, lf_neg_contrast_tail_lb, lf_neg_multi_complaint_density, lf_neg_food_amenity_lb, lf_lb_neg_disappointment_tail, lf_structural_negative_warning, lf_lb_neg_booking_value_tail, lf_neg_pattern_expectation_mismatch]
