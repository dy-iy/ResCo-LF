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
    neg_guard = r"\b(?:not recommend|never again|worst|horrible|terrible|disappointing|unacceptable|disgusting|rude|unhelpful|avoid|bad experience|waste of money)\b"
    if re.search(neg_guard, text):
        return ABSTAIN
    pattern = (
        r"\b((?:not|never|hardly|n't|wasn't|weren't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b"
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
    t = text.lower().replace("’", "'")
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'worse', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'outdated', 'worn', 'tired room']
    pos_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in pos) + r")\b")
    neg_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in neg) + r"|disappoint\w*|bitter\w*|horrif\w*|bad\s+nights?|needs?\s+(?:help|updat\w*|upgrad\w*))\b")
    neg_prefix = re.compile(r"(?:(?:n't|\b(?:not|never|no|nothing|none|hardly|wasn't|weren't|isn't|aren't|don't|didn't|wouldn't|cannot|without)\b)(?:\s+\w+){0,3}\s*)$")
    p = 0
    last = -1
    for m in pos_re.finditer(t):
        if m.start() < last:
            continue
        if not neg_prefix.search(t[max(0, m.start() - 30):m.start()]):
            p += 1
            last = m.end()
    n = 0
    last = -1
    for m in neg_re.finditer(t):
        if m.start() < last:
            continue
        if not neg_prefix.search(t[max(0, m.start() - 30):m.start()]):
            n += 1
            last = m.end()
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    last = -1
    for m in pos_re.finditer(tail):
        if m.start() < last:
            continue
        if not neg_prefix.search(tail[max(0, m.start() - 30):m.start()]):
            p_tail += 1
            last = m.end()
    n_tail = 0
    last = -1
    for m in neg_re.finditer(tail):
        if m.start() < last:
            continue
        if not neg_prefix.search(tail[max(0, m.start() - 30):m.start()]):
            n_tail += 1
            last = m.end()
    strong_neg = re.search(r"(?:\b(?:never again|worst|horrible|terrible|disgusting|unacceptable|avoid|rude|unhelpful|waste|sick)\b|\bdisappoint\w*\b|\bneeds?\s+help\b|n't\s+recommend|not\s+recommend|no\s+way\s+\d*\s*star|\bnot\s+up\s+to\b|\bnot\s+worth\b|waste\s+of\s+money|would\s+not\s+return|not\s+returning)", t)
    score = p + p_tail * 2 - (n + n_tail * 2)
    if strong_neg and score < 6:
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



def lf_neg_service_attitude(text):
    if not text:
        return -1
    t = text.lower()
    neg = ('rude','unhelpful','unprofessional','dismissive','ignored','indifferent','careless','attitude','inefficient','no attempt','did not help','would not help','could not help','poor service','bad service','terrible service','awful service','worst service','no apology','had to ask','not friendly','not helpful','unable to help','refused','locked out','mistake')
    strong = ('rude','unhelpful','refused','unprofessional','no attempt','worst service','terrible service','dismissive','locked out')
    pos = ('great service','excellent service','wonderful service','went out of their way','very attentive','very professional','attentive staff')
    neg_hits = 0
    for p in neg:
        neg_hits += t.count(p)
    strong_hits = 0
    for p in strong:
        strong_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    if neg_hits >= 2 and neg_hits - pos_hits >= 1:
        return 0
    if strong_hits >= 1 and neg_hits > pos_hits:
        return 0
    return -1

def lf_neg_value_mismatch(text):
    if not text:
        return -1
    t = text.lower()
    neg = ('not worth','waste of money','waste money','rip off','rip-off','overpriced','over priced','not recommend','would not stay','never again','not returning','will not return','not warrant','not 4 star','not 5 star','not four star','not five star','2 star','expected more','expect more','money paid','bad value','poor value','not up to','does not warrant','did not money worth','not money worth')
    strong = ('not worth','waste of money','rip off','rip-off','not recommend','would not stay','never again','not returning','will not return','not warrant','does not warrant','did not money worth','not money worth')
    pos = ('great value','good value','worth it','highly recommend','would recommend','will return','loved','excellent','perfect','best','amazing','wonderful')
    neg_hits = 0
    for p in neg:
        neg_hits += t.count(p)
    strong_hits = 0
    for p in strong:
        strong_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    if neg_hits >= 2 and neg_hits - pos_hits >= 1:
        return 0
    if strong_hits >= 1 and neg_hits > pos_hits:
        return 0
    return -1

def lf_neg_room_condition_net(text):
    if not text:
        return -1
    t = text.lower()
    neg = ('dirty','filthy','stained','mold','mould','smelly','smell','odor','damp','musty','bugs','cockroach','hair','unclean','grime','shabby','worn','outdated','broken','leaking','leak','noisy','cramped','tiny','cold','hard bed','lumpy','jail','soulless','soul-less','not clean','no air conditioning','no hot water','thin walls','cleaning standards','did not clean','not renovated','in need of repair')
    strong = ('dirty','filthy','stained','mold','mould','cockroach','bugs','unclean','smelly','no hot water','no air conditioning','jail','soulless','soul-less')
    pos = ('comfortable','spacious','renovated','modern','spotless','fresh','lovely','beautiful')
    neg_hits = 0
    for p in neg:
        neg_hits += t.count(p)
    strong_hits = 0
    for p in strong:
        strong_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    if strong_hits >= 1 and neg_hits >= 2 and neg_hits > pos_hits:
        return 0
    if neg_hits >= 4 and neg_hits - pos_hits >= 2:
        return 0
    return -1

def lf_neg_lex_net_contrast(text):
    import re
    if not text:
        return -1
    t = text.lower()
    neg = ('horrible','terrible','awful','worst','disappointing','disappointed','dirty','filthy','rude','unhelpful','unacceptable','disgusting','nightmare','overpriced','cramped','stained','broken','shabby','outdated','damp','refused','unable','waste','poor','noisy','jail','soulless','soul-less','rectify','mistake')
    pos = ('great','excellent','wonderful','lovely','perfect','best','amazing','beautiful','clean','friendly','helpful','comfortable','spacious','recommend','enjoyed','nice','good','happy','delicious','outstanding')
    cut = int(len(t) * 0.65)
    segs = ((t[:cut], 1), (t[cut:], 2))
    neg_score = 0
    pos_score = 0
    neg_set = set()
    for seg, w in segs:
        toks = re.findall(r'[a-z]+(?:-[a-z]+)?', seg)
        for tok in toks:
            if tok in neg:
                neg_score += w
                neg_set.add(tok)
            elif tok in pos:
                pos_score += w
    if len(neg_set) >= 3 and neg_score >= 4 and neg_score - 0.7 * pos_score >= 2.5:
        return 0
    return -1





def lf_neg_food_buffet(text):
    import re
    t = text.lower().replace("’", "'")
    food_re = r'\b(food|buffet|buffets|breakfast|dinner|lunch|restaurant|restaurants|meal|meals|menu)\b'
    if not re.search(food_re, t):
        return -1
    neg_re = r'\b(terrible|horrible|awful|inedible|disappointing|repetitive|cold food|cold buffet|food was cold|ran out|went hungry|worst|joke|long line|poor quality|poor selection|poor service|poor food|poor choice|poor breakfast|poor buffet)\b'
    neg_prefix = re.compile(r"(?:(?:n't|\b(?:not|never|no|nothing|hardly)\b)(?:\s+\w+){0,3}\s*|\b(?:expect\w*|thought|think|hoped)\s+)$")
    pos_prefix = re.compile(r"\b(?:great|good|excellent|nice|lovely|perfect|amazing|wonderful|fantastic|varied|wide|comprehensive|decent)\b(?:\s+\w+){0,2}\s*$")
    for m in re.finditer(neg_re, t):
        before = t[max(0, m.start() - 25):m.start()]
        if neg_prefix.search(before):
            continue
        if pos_prefix.search(before):
            continue
        w = t[max(0, m.start() - 25):m.end() + 25]
        if re.search(food_re, w):
            return 0
    return -1

def lf_neg_not_recommend_verdict(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:would|do|does|did|can|ca|could|should|wo)\s*(?:not|n.?t)\s+(?:recommend|stay|return|go back|come back)\b', t):
        return 0
    if re.search(r'\b(not recommend|not worth the money|not worth staying|avoid this hotel|avoid this place|never again|do not stay|would not stay|not coming back)\b', t):
        return 0
    return -1

def lf_neg_tail_net_balance(text):
    t = text.lower()
    neg = ['terrible','horrible','awful','disappointing','disappointed','uncomfortable','dirty','worst','mistake','joke','rude','unhelpful','slow','broken','poor','mediocre','outdated','noisy','overpriced','not worth','waste of money','not recommend','would not return','problem','complaint','bad experience','bad hotel','bad room','bad service','nightmare','frustrating','annoying','expensive','cramped','disgusting','unacceptable']
    pos = ['great','good','nice','excellent','wonderful','perfect','fantastic','amazing','beautiful','clean','friendly','helpful','comfortable','recommend','loved','enjoyed','best','lovely','pleased','happy']
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    neg_full = sum(t.count(w) for w in neg)
    pos_full = sum(t.count(w) for w in pos)
    neg_tail = sum(tail.count(w) for w in neg)
    pos_tail = sum(tail.count(w) for w in pos)
    neg_score = neg_full + 2 * neg_tail
    pos_score = pos_full + 1.5 * pos_tail
    if neg_score - pos_score >= 2 and neg_full >= 3:
        return 0
    return -1



def lf_neg_booking_problem(text):
    import re
    t = text.lower()
    strong_pats = [
        r"\blost (?:our|my|the) (?:reservation|booking)\b",
        r"\bno record of (?:our|my|the) (?:reservation|booking)\b",
        r"\b(?:reservation|booking) (?:was |got )?(?:lost|cancelled|canceled|wrong|not found|mixed up)\b",
        r"\bdouble[- ]?book\w*\b",
        r"\boverbook\w*\b",
        r"\bwrong room\b",
        r"\bgave (?:us|me) the wrong room\b",
        r"\bunable to (?:find|locate|confirm) (?:our|my|the)? ?(?:reservation|booking)\b",
        r"\bpayment (?:problem|issue)\b",
        r"\bcharged (?:twice|again|our card|my card)\b",
        r"\bcredit card (?:problem|issue|declined|charge)\b",
        r"\bdeposit (?:was )?not (?:refunded|returned)\b"
    ]
    for p in strong_pats:
        if re.search(p, t):
            return 0
    neg_re = r"\b(?:wrong|lost|problem|issue|mistake|error|confused|unable|denied|missing|cancel\w*|not found|delayed|delay)\b"
    for m in re.finditer(r"\b(?:reservation|booking|confirmation)\b", t):
        s = max(0, m.start() - 70)
        e = min(len(t), m.end() + 70)
        win = t[s:e]
        if re.search(neg_re, win):
            if re.search(r"\b(?:no problem|no issue|no hassle)\b", win) and not re.search(r"\b(?:wrong|lost|mistake|error|unable|denied|missing|cancel\w*|not found|delayed|delay)\b", win):
                continue
            return 0
    return -1

def lf_neg_theft_unsafe_structural(text):
    import re
    t = text.lower()
    strong = [r"\bstolen\b", r"\btheft\b", r"\brobbed\b", r"\bburglar", r"\bbroke into\b", r"\bbreak[- ]?in\b", r"\bunsafe\b", r"\bnot safe\b", r"\bdangerous (?:area|neighborhood|neighbourhood|street|location)\b", r"\bavoid walking\b", r"\bdo not walk\b", r"\bsketchy\b", r"\bscam\w*"]
    weak = [r"\bbe careful\b", r"\bwatch out\b", r"\bkeep (?:your )?valuables\b", r"\bwarning\b", r"\bcaution\b", r"\bpolice\b", r"\bmissing (?:items|belongings|cash|money|passport)\b", r"\bdouble charged\b", r"\bovercharged\b", r"\bcredit card (?:fraud|cloned|charge)\b"]
    for p in strong:
        if re.search(p, t):
            return 0
    w = 0
    for p in weak:
        if re.search(p, t):
            w += 1
    if w >= 2:
        return 0
    return -1

def lf_neg_lexicon_balance_net(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    neg_terms = ["dirty", "filthy", "dingy", "musty", "mold", "mildew", "stained", "smelly", "odor", "stinks", "gross", "disgusting", "broken", "leaking", "noisy", "uncomfortable", "unhelpful", "rude", "impolite", "disappointed", "disappointing", "disappointment", "terrible", "horrible", "awful", "worst", "overpriced", "ripped off", "rip off", "not worth", "waste of", "bad experience", "poor service", "poor value", "no hot water", "paper thin", "thin walls", "cockroach", "bugs", "ants", "avoid", "mistake", "unacceptable", "never again", "would not return", "will not return", "would not recommend", "not recommend", "complaint", "unable", "problem", "leak", "stain"]
    strong_terms = ["worst", "terrible", "horrible", "awful", "never again", "would not recommend", "not recommend", "waste of", "avoid", "disappointing", "disappointment", "disgusting", "would not return", "will not return", "unacceptable"]
    pos_terms = ["great", "excellent", "clean", "friendly", "comfortable", "perfect", "wonderful", "lovely", "highly recommend", "would recommend", "definitely recommend", "best", "beautiful", "nice", "amazing", "helpful", "convenient", "enjoyed", "fantastic", "spotless", "delicious", "spacious", "relaxing", "impressed", "pleasant", "good"]
    tail_start = int(len(t) * 0.65)
    tail = t[tail_start:]
    neg_score = 0.0
    pos_score = 0.0
    neg_distinct = 0
    strong_hits = 0
    for w in neg_terms:
        p = r"\b" + re.escape(w) + r"\b"
        c = len(re.findall(p, t))
        if c:
            neg_distinct += 1
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            neg_score += c + tc
            if w in strong_terms:
                strong_hits += 1
    for w in pos_terms:
        p = r"(?<!not )(?<!n't )\b" + re.escape(w) + r"\b"
        c = len(re.findall(p, t))
        if c:
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            pos_score += c + tc
    if strong_hits >= 1 and neg_score >= 2.0 and neg_score >= pos_score:
        return 0
    if neg_distinct >= 2 and neg_score >= 2.0 and neg_score >= pos_score * 1.3 and (neg_score - pos_score) >= 1.5:
        return 0
    return -1

def lf_neg_expectation_gap_lex(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    gap_terms = ["unfortunately", "disappointed", "disappointing", "disappointment", "let down", "letdown", "not what we expected", "not what i expected", "expected more", "expected better", "expected much more", "never again", "would not return", "will not return", "would not stay", "would not recommend", "not recommend", "waste of money", "not worth", "regret", "sadly", "sad to say", "not impressed", "underwhelming", "poor value", "rip off", "ripped off", "overpriced", "false advertising", "misleading", "not as advertised", "not as described", "different from the pictures", "avoid this hotel", "do not stay", "worst hotel", "worst stay", "worst experience"]
    hard_terms = ["never again", "worst hotel", "worst stay", "worst experience", "avoid this hotel", "do not stay", "false advertising", "rip off", "ripped off", "waste of money"]
    strong_terms = ["never again", "would not return", "will not return", "would not stay", "would not recommend", "not recommend", "waste of money", "not worth", "rip off", "ripped off", "false advertising", "misleading", "not as advertised", "not as described", "avoid this hotel", "do not stay", "worst hotel", "worst stay", "worst experience"]
    pos_terms = ["excellent", "fantastic", "wonderful", "amazing", "perfect", "highly recommend", "would recommend", "exceeded expectations", "loved it", "loved the", "loved", "will return", "definitely recommend", "best hotel", "great value", "great location", "great stay", "great time", "good stay", "nice stay", "will be back", "would go back", "enjoyed", "still recommend", "overall", "all in all"]
    tail_start = int(len(t) * 0.65)
    tail = t[tail_start:]
    gap = 0.0
    pos = 0.0
    gap_distinct = 0
    strong_hits = 0
    hard_hits = 0
    for w in gap_terms:
        p = r"\b" + re.escape(w)
        c = len(re.findall(p, t))
        if c:
            gap_distinct += 1
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            gap += c + tc
            if w in strong_terms:
                strong_hits += 1
            if w in hard_terms:
                hard_hits += 1
    for w in pos_terms:
        p = r"\b" + re.escape(w)
        c = len(re.findall(p, t))
        if c:
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            pos += c + tc
    if hard_hits >= 1 and gap >= 2.0 and gap >= pos:
        return 0
    if strong_hits >= 1 and gap >= 2.0 and gap >= pos * 1.2:
        return 0
    if gap_distinct >= 2 and gap >= 2.5 and gap >= pos * 1.6 and (gap - pos) >= 2.0:
        return 0
    return -1

def lf_neg_property_condition_lex(text):
    import re
    t = text.lower()
    if len(t) < 120:
        return -1
    cond_terms = ["dirty", "filthy", "grimy", "dingy", "mold", "moldy", "mildew", "musty", "damp", "stained", "stain", "smelly", "odor", "stinks", "broken", "leak", "leaking", "cracked", "peeling", "chipped", "worn", "worn out", "shabby", "dated", "outdated", "tiny", "cramped", "uncomfortable", "hard bed", "lumpy", "thin walls", "paper thin", "noisy", "no window", "no windows", "cold water", "no hot water", "shower curtain", "cockroach", "cockroaches", "bugs", "ants", "clogged", "plumbing", "stale", "poorly cleaned", "smell of"]
    pos_terms = ["clean", "spotless", "modern", "comfortable", "spacious", "quiet", "cozy", "fresh", "updated", "renovated", "beautiful", "immaculate", "nice", "good", "great"]
    tail_start = int(len(t) * 0.7)
    tail = t[tail_start:]
    neg = 0.0
    pos = 0.0
    neg_distinct = 0
    for w in cond_terms:
        p = r"\b" + re.escape(w)
        c = len(re.findall(p, t))
        if c:
            neg_distinct += 1
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            neg += c + tc
    for w in pos_terms:
        p = r"(?<!not )(?<!n't )\b" + re.escape(w) + r"\b"
        c = len(re.findall(p, t))
        if c:
            c = min(c, 3)
            tc = len(re.findall(p, tail))
            pos += c + tc
    if neg_distinct >= 2 and neg >= 3.0 and neg >= pos * 1.2:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_service_attitude, lf_neg_value_mismatch, lf_neg_room_condition_net, lf_neg_lex_net_contrast, lf_neg_food_buffet, lf_neg_not_recommend_verdict, lf_neg_tail_net_balance, lf_neg_booking_problem, lf_neg_theft_unsafe_structural, lf_neg_lexicon_balance_net, lf_neg_expectation_gap_lex, lf_neg_property_condition_lex]
