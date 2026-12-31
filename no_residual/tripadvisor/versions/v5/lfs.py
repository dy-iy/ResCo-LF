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
    if not any(m.group(1) is None for m in re.finditer(pattern, text)):
        return ABSTAIN
    venue = re.compile(r"\b(?:restaurant|bar|cafe|trattoria|meal|breakfast|lunch|dinner|food|menu|tour|tours|excursion|museum|beach|shopping|exploring|sightseeing|touring|pub|club|spa)\b")
    neg = re.compile(
        r"\b(?:(?:not|n't|never|don't|wouldn't|won't)\s+(?:\w+\s+){0,2}(?:stay|recommend\w*|return\w*|again)"
        r"|stay away|avoid\s+(?:this\s+)?(?:hotel|resort|place)"
        r"|worst|terrible|awful|horrible|disgusting|nightmare|let[- ]?down|disappoint\w*"
        r"|(?:no|none|without)\s+(?:air|hot water|heat|water|electricity|wifi|internet|towels|toilet paper))\b"
    )
    for m in neg.finditer(text):
        frag = m.group(0)
        after = text[m.end(): m.end() + 40]
        before = text[max(0, m.start() - 30): m.start()]
        if re.search(r"\b(?:wait|hesitate)\b", frag):
            continue
        if re.search(r"\b(?:worst|terrible|awful|horrible|disgusting|nightmare|let[- ]?down)\b", frag) and re.search(r"\b(?:not|never|nothing|no|n't)\b", before[-15:]):
            continue
        if "recommend" in frag:
            if re.search(r"\b(?:enough|highl\w*|more)\b", after[:20]):
                continue
            clause = re.split(r"[.,;!?]", after)[0]
            if venue.search(clause):
                continue
        if "stay" in frag and re.search(r"\b(?:anywhere else|any other|elsewhere)\b", after[:25]):
            continue
        if "disappoint" in frag and re.search(r"\b(?:not|never|n't)\b", before[-20:]):
            continue
        return ABSTAIN
    return 1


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

    text = text.lower().replace('’', "'").replace('`', "'")
    if re.search(r'\brecommend\b[^.!?]{0,25}\b(?:highly|strongly|enough)\b', text):
        return ABSTAIN
    if re.search(r"\b(?:can't|cannot|can not|ca n't|couldn't|could not)\s+recommend\b[^.!?]{0,25}\bmore\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:(?:not|n't|don't|wouldn't|never) (?:recommend|stay here|return)"
        r"|stay away|avoid (?:this )?(?:hotel|resort|place)|never again)\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_overall_lexicon(text):
    import re
    t = text.lower().replace('’', "'")
    strong = ['great value', 'spotless', 'excellent', 'amazing', 'fantastic', 'perfect', 'wonderful', 'beautiful', 'gorgeous', 'loved', 'best', 'superb', 'delightful', 'luxurious', 'plush', 'gem', 'top notch', 'first class', 'blown away', 'great']
    mild = ['good value', 'lovely', 'good', 'nice', 'comfortable', 'clean', 'friendly', 'helpful', 'courteous', 'efficient', 'convenient', 'spacious', 'quiet', 'pleasant', 'enjoyed', 'value for money', 'relaxing', 'charming', 'modern', 'tidy', 'well appointed', 'well-appointed', 'good deal', 'fun']
    neg = ['not great', 'not good', 'not clean', 'not cleaned', 'not comfortable', 'not friendly', 'not helpful', 'not worth', 'not worth it', 'not worth the money', 'not recommend', 'not as expected', 'poor value', 'bad value', 'waste of money', 'rip off', 'hidden charge', 'overcharged', 'disappointed', 'disappointing', 'disappointment', 'rude', 'unhelpful', 'dirty', 'filthy', 'moldy', 'mouldy', 'musty', 'stained', 'outdated', 'broken', 'noisy', 'overpriced', 'uncomfortable', 'cramped', 'worst', 'terrible', 'horrible', 'awful', 'unacceptable', 'frustrating', 'avoid', 'stay away', 'never again', 'poor service', 'bad service', 'beware', 'bad experience', 'bad experiences', 'bad manager', 'bad managers', 'bad management', 'bad location', 'bad people', 'bad behavior', 'bad behaviour', 'bad food', 'bad hotel', 'bad stay', 'badly', 'rudely', 'loud', 'loudly', 'stolen', 'theft', 'scam', 'fraud', 'nightmare', 'disaster', 'not 5 star', 'not a 5 star', 'not five star', 'no way 5 star', 'no way five star', 'not a five star', 'would not recommend', 'do not recommend', 'cannot recommend', "wouldn't recommend", 'not resolved', 'unresolved', 'poorly', 'problem room', 'just ok', 'sanitary issues', 'nepotism', 'complaints', 'poor', 'bad', 'average at best']
    strong_re = re.compile(r'\b(?:' + '|'.join(re.escape(w) for w in sorted(strong, key=len, reverse=True)) + r')\b')
    mild_re = re.compile(r'\b(?:' + '|'.join(re.escape(w) for w in sorted(mild, key=len, reverse=True)) + r')\b')
    neg_re = re.compile(r'\b(?:' + '|'.join(re.escape(w) for w in sorted(neg, key=len, reverse=True)) + r')\b')
    neg_before = re.compile(r"(?:\b(?:not|never|no|hardly|barely)\b|n't)\s+(?:\w+\s+){0,3}$")
    sc = 0
    for m in strong_re.finditer(t):
        pre = t[max(0, m.start() - 30):m.start()]
        pre = re.split(r'[.!?;]|,?\s+(?:but|however|though|although|yet)\s+', pre)[-1]
        if neg_before.search(pre) and not re.search(r'\bnot only\b', pre):
            continue
        sc += 1
    mc = 0
    for m in mild_re.finditer(t):
        pre = t[max(0, m.start() - 30):m.start()]
        pre = re.split(r'[.!?;]|,?\s+(?:but|however|though|although|yet)\s+', pre)[-1]
        if neg_before.search(pre) and not re.search(r'\bnot only\b', pre):
            continue
        mc += 1
    nc = 0
    for m in neg_re.finditer(t):
        pre = t[max(0, m.start() - 25):m.start()]
        if re.search(r"(?:\b(?:not|no|never|without|hardly)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        nc += 1
    cm = re.search(r'\b(?:however|unfortunately)\b', t)
    if cm and neg_re.search(t[cm.end():]):
        nc += 1
    tail = t[int(len(t) * 0.6):]
    if re.search(r'\b(?:worst|terrible|horrible|awful|stay away|never again|not worth|waste of money|disappointed|disappointing|disappointment|do not recommend|would not recommend)\b', tail):
        nc += 3
    if sc < 1 or (sc + mc) < 3:
        return -1
    if sc * 2 + mc - nc * 2.5 >= 3.0:
        return 1
    return -1

def lf_neg_overall_lexicon(text):
    import re
    t = text.lower()
    neg = ["would not recommend", "wouldn't recommend", "waste of money", "rip off", "not worth", "poor service", "bad service", "slow service", "hidden charge", "thin walls", "wrong room", "not cleaned", "not clean", "not comfortable", "not friendly", "not helpful", "not great", "not good", "never again", "disappointed", "disappointing", "disappointment", "unacceptable", "frustrating", "overpriced", "uncomfortable", "cramped", "neglected", "shabby", "indifferent", "unhelpful", "terrible", "horrible", "dirty", "filthy", "moldy", "mouldy", "musty", "stained", "outdated", "broken", "leaking", "noisy", "awful", "worst", "rude", "beware"]
    pos = ["good value", "great value", "well worth", "excellent", "wonderful", "amazing", "fantastic", "perfect", "beautiful", "comfortable", "friendly", "helpful", "courteous", "efficient", "convenient", "spacious", "spotless", "charming", "delightful", "pleasant", "recommend", "lovely", "great", "good", "nice", "clean", "quiet", "loved", "best", "enjoyed", "gem", "superb"]
    neg_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in sorted(neg, key=len, reverse=True)) + r")\b")
    pos_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(pos, key=len, reverse=True)) + r")\b")
    neg_total = len(neg_re.findall(t))
    if neg_total < 2:
        return -1
    pos_total = len(pos_re.findall(t))
    markers = ["but", "however", "unfortunately", "although", "though", "overall", "in summary", "bottom line", "all in all"]
    cut = 0
    for m in markers:
        idx = t.rfind(m)
        if idx > cut:
            cut = idx
    if cut < int(len(t) * 0.35):
        cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg_tail = len(neg_re.findall(tail))
    pos_tail = len(pos_re.findall(tail))
    neg_head = neg_total - neg_tail
    pos_head = pos_total - pos_tail
    score = (pos_head - neg_head) + 2 * (pos_tail - neg_tail)
    if score <= -2:
        return 0
    return -1

def lf_neg_value_service_phrase(text):
    import re
    t = text.lower().replace('’', "'")
    pats = [
        r"\bnot worth (?:the |a |it\b|paying|spending|money)",
        r"(?<!not a )(?<!not )(?<!n't )(?<!n't a )\bwaste of (?:money|time|space)\b",
        r"(?<!not a )(?<!not )(?<!no )(?<!n't )(?<!n't a )\brip[ -]?off\b",
        r"(?<!not )(?<!not an )(?<!n't )\b(?:way |grossly |extremely |very )?overpriced\b",
        r"(?<!not )(?<!n't )\b(?:poor|bad|terrible|awful|horrible|worst) (?:value|service)\b",
        r"\bnot (?:a |the )?(?:good|great) value\b",
        r"(?<!no )(?<!not )(?<!n't )\bhidden (?:charges?|fees?|costs?)\b",
        r"\bnickel and dime\b",
        r"(?<!not )(?<!n't )\b(?:rude|unhelpful|indifferent|unprofessional|arrogant) (?:staff|service|manager|front desk|reception|employee|employees)\b",
        r"(?<!not )(?<!n't )\b(?:staff|service|manager|front desk|reception) (?:was|were|is|are)? ?(?:very |extremely |quite )?(?:rude|unhelpful|indifferent|unprofessional|arrogant|poor|terrible|awful|horrible)\b",
        r"(?<!not the )(?<!not )(?<!n't )\b(?:worst hotel|worst stay|worst experience|worst service)\b",
        r"(?<!not )(?<!never )(?<!n't )\b(?:overcharged|double charged|hidden fee)\b"
    ]
    count = 0
    for p in pats:
        if re.search(p, t):
            count += 1
    if count == 0:
        return -1
    pos_guard = re.search(r"(?<!not )(?<!n't )\b(?:overall (?:good|great|nice|lovely|positive)|(?:amazing|wonderful|excellent|fantastic|perfect|beautiful|gorgeous|superb|great) (?:holiday|vacation|stay|hotel|resort|time|views?|experience)|loved|paradise|heaven|highly recommend|would recommend|definitely recommend)\b", t)
    if pos_guard and count < 2:
        return -1
    return 0

def lf_neg_dissatisfied_verdict(text):
    import re
    t = text.lower()
    strong = ["not what we expected", "not what i expected", "expected much more", "false advertising", "waste of money", "waste of time", "poor value", "bad value", "would not recommend", "wouldn't recommend", "do not recommend", "don't recommend", "would not stay", "wouldn't stay", "stay elsewhere", "look elsewhere", "save your money", "do not stay", "don't stay", "worst hotel", "worst stay", "worst experience", "bad experience", "let down", "letdown", "nightmare", "disappointed", "disappointing", "disappointment", "wanted to love", "hate to say", "sorry to say", "misleading", "ruined", "not worth", "rip off", "never again", "unacceptable", "frustrating", "rude", "unhelpful", "indifferent", "arrogant"]
    pos = ["excellent", "wonderful", "amazing", "fantastic", "perfect", "beautiful", "comfortable", "clean", "friendly", "helpful", "recommend", "lovely", "great", "good", "nice", "loved", "best", "enjoyed", "superb", "charming", "delightful"]
    strong_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in sorted(strong, key=len, reverse=True)) + r")\b")
    pos_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(pos, key=len, reverse=True)) + r")\b")
    strong_total = len(strong_re.findall(t))
    if strong_total < 1:
        return -1
    cut = int(len(t) * 0.60)
    tail = t[cut:]
    strong_tail = len(strong_re.findall(tail))
    pos_total = len(pos_re.findall(t))
    pos_tail = len(pos_re.findall(tail))
    pos_head = pos_total - pos_tail
    strong_head = strong_total - strong_tail
    score = (pos_head - strong_head) + 2 * (pos_tail - strong_tail)
    if (strong_tail >= 1 or strong_total >= 2) and score <= -1:
        return 0
    return -1



def lf_neg_experience_net_lexicon(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    neg = ['disappointed', 'disappointing', 'disappointment', 'worst', 'terrible', 'awful', 'horrible', 'poor', 'bad', 'rude', 'dirty', 'filthy', 'unclean', 'shabby', 'broken', 'damaged', 'stained', 'smelly', 'stink', 'noisy', 'cramped', 'uncomfortable', 'overpriced', 'not worth', 'waste of money', 'downhill', 'fading', 'dated', 'tired', 'unhelpful', 'unfriendly', 'incompetent', 'disorganized', 'disorganised', 'avoid', 'would not return', 'not stay again', 'let down', 'not impressed', 'nothing special', 'mediocre', 'average at best', 'below average']
    pos = ['excellent', 'wonderful', 'great', 'lovely', 'perfect', 'amazing', 'fantastic', 'beautiful', 'helpful', 'friendly', 'clean', 'spotless', 'comfortable', 'enjoyed', 'loved', 'pleasant', 'convenient', 'attentive', 'welcoming', 'best', 'good value', 'great value', 'superb', 'brilliant', 'delightful', 'heavenly']
    neg_score = 0
    pos_score = 0
    neg_hits = 0
    for term in neg:
        c = len(re.findall(r'\b' + re.escape(term), t))
        neg_score += c
        neg_hits += c
    for term in pos:
        pos_score += len(re.findall(r'\b' + re.escape(term), t))
    if neg_hits >= 3 and neg_score >= 3 and neg_score >= pos_score * 1.15:
        return 0
    return -1

def lf_neg_tail_verdict_balance(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 80:
        return -1
    neg = ['disappoint', 'not recommend', 'would not return', 'not stay again', 'not worth', 'waste of money', 'worst', 'terrible', 'awful', 'horrible', 'poor', 'rude', 'dirty', 'filthy', 'shabby', 'broken', 'overpriced', 'downhill', 'unfriendly', 'unhelpful', 'incompetent', 'let down', 'not impressed', 'nothing special', 'mediocre', 'below average']
    pos = ['excellent', 'wonderful', 'great', 'lovely', 'perfect', 'amazing', 'fantastic', 'beautiful', 'helpful', 'friendly', 'clean', 'comfortable', 'enjoyed', 'loved', 'pleasant', 'convenient', 'attentive', 'welcoming', 'good value', 'great value', 'highly recommend', 'best', 'brilliant', 'superb']
    tail_start = int(n * 0.65)
    neg_score = 0.0
    pos_score = 0.0
    neg_hits = 0
    for term in neg:
        for m in re.finditer(r'\b' + re.escape(term), t):
            w = 2.0 if m.start() >= tail_start else 1.0
            neg_score += w
            neg_hits += 1
    for term in pos:
        for m in re.finditer(r'\b' + re.escape(term), t):
            w = 2.0 if m.start() >= tail_start else 1.0
            pos_score += w
    if neg_hits >= 2 and neg_score >= 2.5 and neg_score >= pos_score * 1.25:
        return 0
    return -1

def lf_neg_service_management_lexicon(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    neg = ['rude', 'unhelpful', 'unfriendly', 'ignored', 'dismissive', 'incompetent', 'poor service', 'bad service', 'terrible service', 'awful service', 'no customer service', 'not accommodating', 'could not care less', 'not interested', 'poor management', 'bad management', 'disorganised', 'disorganized', 'poorly organised', 'poorly organized', 'slow check', 'long wait', 'no apology', 'refused', 'hidden charge', 'hidden fee', 'extra charge', 'nickel and dime', 'timeshare', 'sales pitch', 'unwilling', 'annoyed', 'attitude', 'front desk staff', 'check-in clerk']
    pos = ['helpful', 'friendly', 'attentive', 'welcoming', 'efficient', 'great service', 'excellent service', 'went out of their way', 'warm', 'courteous', 'professional', 'responsive', 'prompt', 'polite', 'amazing service', 'wonderful service']
    neg_score = 0
    pos_score = 0
    neg_hits = 0
    for term in neg:
        c = len(re.findall(r'\b' + re.escape(term), t))
        neg_score += c
        neg_hits += c
    for term in pos:
        pos_score += len(re.findall(r'\b' + re.escape(term), t))
    if neg_hits >= 2 and neg_score >= 2 and neg_score >= pos_score * 1.2:
        return 0
    return -1



def lf_neg_health_safety_pattern(text):
    import re
    t = ' ' + re.sub('[^a-z]+', ' ', text.lower()) + ' '
    triggers = ['food poisoning', 'got sick', 'became sick', 'stomach problems', 'stomach ache', 'diarrhea', 'diarrhoea', 'vomiting', 'vomited', 'bed bugs', 'bedbugs', 'bed bug', 'cockroach', 'roaches', 'unsafe', 'not safe', 'stolen', 'theft', 'robbed', 'broken lock', 'lock broken', 'no hot water', 'fire alarm', 'mold', 'mould', 'black mold', 'allergic reaction', 'hospital']
    for w in triggers:
        if t.count(' ' + w + ' ') > 0:
            return 0
    return -1

def lf_neg_cleanliness_hazard_lex(text):
    import re
    t = ' ' + re.sub('[^a-z]+', ' ', text.lower()) + ' '
    tail = t[int(len(t) * 0.65):]
    neg = ['dirty', 'filthy', 'unclean', 'disgusting', 'gross', 'stain', 'stains', 'stained', 'hair', 'hairs', 'mold', 'mould', 'mildew', 'smell', 'smelled', 'smelly', 'stink', 'stinks', 'odor', 'cockroach', 'roaches', 'roach', 'bedbug', 'bedbugs', 'bugs', 'pest', 'pests', 'grimy', 'dusty', 'musty', 'damp', 'unhygienic', 'not clean', 'not very clean']
    pos = ['clean', 'spotless', 'immaculate', 'fresh', 'hygienic', 'pristine', 'tidy', 'neat', 'well cleaned']
    n = 0
    p = 0
    for w in neg:
        n += t.count(' ' + w + ' ') + tail.count(' ' + w + ' ')
    for w in pos:
        p += t.count(' ' + w + ' ') + tail.count(' ' + w + ' ')
    if n >= 2 and n - p >= 2:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_overall_lexicon, lf_neg_overall_lexicon, lf_neg_value_service_phrase, lf_neg_dissatisfied_verdict, lf_neg_experience_net_lexicon, lf_neg_tail_verdict_balance, lf_neg_service_management_lexicon, lf_neg_health_safety_pattern, lf_neg_cleanliness_hazard_lex]
