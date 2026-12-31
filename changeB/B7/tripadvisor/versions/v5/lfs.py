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





def lf_positive_recommend_or_return(text):
    import re

    text = text.lower().replace("’", "'").replace("`", "'")
    pattern = (
        r"\b((?:not|never|n't|wouldn't|don't|won't|hardly)(?:\s+\w+){0,3}\s+)?"
        r"(?:(?:highly|strongly|definitely) recommend|definitely (?:stay(?! away)|return|come back))\b"
        r"((?:\s+\w+){0,3}\s+(?:not|n't|avoid|against|elsewhere|instead))?"
    )
    neg_ctx = re.compile(
        r"\b(?:worst|rude|terrible|awful|horrible|disappointing|unacceptable|"
        r"not recommend|wouldn't recommend|do not recommend|avoid|never again|poor|mediocre|let.?down)\b"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is not None or m.group(2) is not None:
            continue
        ctx = text[max(0, m.start() - 50):m.end() + 50]
        if neg_ctx.search(ctx):
            continue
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
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'awful', 'dated', 'worn', 'tired', 'stinks', 'let down', 'letdown', 'not recommend', 'would not recommend', 'do not recommend']
    negr = r"(?:not|no|never|hardly|barely|n't|without|far from|anything but)"
    cut = int(len(t) * 0.65)
    p = 0
    p_tail = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 25):m.start()]
            if re.search(negr + r"(?:\s+\w+){0,2}\s+$", pre):
                continue
            p += 1
            if m.start() >= cut:
                p_tail += 1
    n = 0
    n_tail = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            n += 1
            if m.start() >= cut:
                n_tail += 1
    if p < 2:
        return -1
    score = p + p_tail * 2 - (n + n_tail * 2)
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



def lf_neg_value_disappointment(text):
    t = text.lower().replace('’', "'")
    strong = ['waste of money', 'waste money', 'wasted money', 'rip off', 'rip-off', 'poor value', 'bad value', 'not good value', 'would not return', 'will not return', 'would not stay', 'will not stay', 'never again', 'do not stay', "don't stay", 'would not recommend', 'do not recommend', "don't recommend", 'not recommend']
    value = ['not worth', "n't worth", 'overpriced', 'over priced', 'over-priced', 'disappointing', 'disappointment', 'disappointed', 'let down', 'waste of time', 'waste time']
    pos = ['good value', 'great value', 'excellent value', 'worth every', 'highly recommend', 'would recommend', 'would definitely return', 'will definitely return', 'would return', 'will return', 'would stay again', 'will stay again', 'no complaints', 'no complaint', 'great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless']
    n = len(t)
    tail = int(n * 0.65)
    contrast = 0
    for w in ['however', 'but', 'unfortunately', 'although', 'though', 'overall']:
        j = t.rfind(w)
        if j > contrast:
            contrast = j
    strong_s = 0
    for w in strong:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            wt = 3
            if j >= tail or j >= contrast:
                wt += 1
            strong_s += wt
            idx = j + len(w)
    value_s = 0
    for w in value:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            wt = 2
            if j >= tail or j >= contrast:
                wt += 1
            value_s += wt
            idx = j + len(w)
    pos_s = 0
    for w in pos:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            pre = t[max(0, j - 15):j]
            skip = False
            for q in ['not', 'no ', 'never', 'hardly', 'barely', "n't"]:
                if q in pre:
                    skip = True
            if not skip:
                wt = 1
                if j >= tail or j >= contrast:
                    wt += 1
                pos_s += wt
            idx = j + len(w)
    neg_s = strong_s + value_s
    if strong_s >= 3 and strong_s >= pos_s:
        return 0
    if neg_s >= 4 and neg_s > pos_s + 1:
        return 0
    return -1

def lf_neg_service_checkin_lex(text):
    import re
    t = text.lower()
    neg = ['rude', 'rudest', 'unhelpful', 'unprofessional', 'incompetent', 'refused', 'locked', 'argued', 'shouted', 'yelled', 'lied', 'cheated', 'scam', 'scammed', 'overcharged', 'over charged', 'charged twice', 'double charged', 'wrong room', 'lost reservation', 'lost our reservation', 'lost my reservation', 'no apology', 'unacceptable', 'dismissed', 'ignored', 'hung up', 'no help', 'not helpful', "n't helpful", 'did nothing', 'no attempt', 'not interested', 'bad attitude', 'attitude problem', 'nasty', 'hostile', 'condescending', 'arrogant', 'disrespectful', 'unpleasant', 'horrible service', 'terrible service', 'worst service', 'poor service', 'bad service', 'awful service', 'unwilling', 'not willing', 'would not help', "wouldn't help", "would n't help", 'could not help', "could n't help", 'unable to help', 'did not help', "did n't help", 'unresponsive', 'no response', 'blamed us', 'blamed me', 'not willing to help', 'refused to help', 'no interest in helping']
    pos = ['great service', 'excellent service', 'wonderful service', 'amazing service', 'fantastic service', 'good service', 'attentive', 'courteous', 'polite', 'welcoming', 'professional', 'pleasant', 'accommodating', 'went out of their way', 'went above and beyond']
    neg_pat = re.compile(r'\b(?:' + '|'.join(neg) + r')\b')
    pos_pat = re.compile(r'\b(?:' + '|'.join(pos) + r')\b')
    n = len(t)
    tail = int(n * 0.65)
    contrast = 0
    for w in ['however', 'but', 'unfortunately', 'overall', 'although', 'though']:
        j = t.rfind(w)
        if j > contrast:
            contrast = j
    neg_s = 0
    for m in neg_pat.finditer(t):
        j = m.start()
        wt = 2 if (j >= tail or j >= contrast) else 1
        neg_s += wt
    pos_s = 0
    for m in pos_pat.finditer(t):
        j = m.start()
        before = t[max(0, j - 10):j]
        if 'not' in before or "n't" in before or 'no ' in before:
            continue
        wt = 2 if (j >= tail or j >= contrast) else 1
        pos_s += wt
    if neg_s >= 3 and neg_s > pos_s:
        return 0
    return -1

def lf_neg_star_quality_pattern(text):
    import re
    t = text.lower()
    pats = [r'\bn\x27?t\s+(?:a\s+|even\s+(?:a\s+)?|really\s+a\s+|quite\s+a\s+)?[1-5]\s*[-\s]?star\b', r'\bnot\s+(?:a\s+|even\s+(?:a\s+)?|really\s+a\s+|quite\s+a\s+)?[1-5]\s*[-\s]?star\b', r'\b(?:does|did|will|would|can|could)?\s*not\s+(?:warrant|deserve|live\s+up\s+to)\b', r'\bnot\s+meet\s+(?:our\s+|my\s+|the\s+)?(?:expectations|standards)\b', r'\bnot\s+up\s+to\s+(?:a\s+)?[1-5]\s*[-\s]?star\b', r'\bat\s+best\s+(?:a\s+)?[12]\s*[-\s]?star\b', r'\brate\s+(?:this\s+|the\s+)?(?:hotel\s+|place\s+|property\s+)?(?:as\s+)?[12]\s*[-\s]?star\b', r'\b[12]\s*[-\s]?star\s+(?:experience|hotel|standard|quality|property)\b', r'\bnot\s+[45]\s*[-\s]?star\s+(?:standard|quality|hotel|property)\b', r'\bshould\s+be\s+(?:a\s+)?[1-3]\s*[-\s]?star\s+(?:hotel|property)\b', r'\b(?:definitely|certainly)\s+not\s+[45]\s*[-\s]?star\b', r'\bnot\s+worth\s+[45]\s*star\b', r'\bno\s+way\s+(?:a\s+)?[45]\s*star\b']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_room_hygiene_lex(text):
    t = text.lower().replace('’', "'")
    hard = ['dirty', 'filthy', 'stained', 'stains', 'smell', 'mold', 'mould', 'mildew', 'musty', 'cockroach', 'roach', 'bugs', 'broken', 'leak', 'no hot water', 'no air conditioning', 'no a/c', 'air conditioning not working', 'stink', 'damp', 'dusty', 'unvacuumed', 'bad smell', 'sanitary issues', 'unhygienic', 'noisy', 'noise', 'thin walls']
    weak = ['tired', 'worn', 'shabby', 'outdated', 'needs renovation', 'need of renovation', 'run down', 'rundown', 'small room', 'tiny room', 'cramped', 'hard bed', 'lumpy', 'uncomfortable']
    pos = ['clean', 'spotless', 'immaculate', 'comfortable', 'spacious', 'quiet', 'fresh', 'modern', 'newly renovated', 'nice room', 'great room', 'lovely room', 'good size', 'beautiful', 'pristine', 'well maintained', 'nice bathroom', 'great bathroom', 'smelled great', 'smells great']
    n = len(t)
    tail = int(n * 0.65)
    contrast = 0
    for w in ['however', 'but', 'unfortunately', 'overall', 'although', 'though']:
        j = t.rfind(w)
        if j > contrast:
            contrast = j
    hard_s = 0
    for w in hard:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            pre = t[max(0, j - 15):j]
            skip = False
            if not w.startswith('no '):
                for q in ['not', 'no ', 'never', 'hardly', 'barely', "n't", 'without']:
                    if q in pre:
                        skip = True
            after = t[j:j + len(w) + 12]
            if w == 'smell' and ('great' in after or 'good' in after or 'fresh' in after or 'clean' in after):
                skip = True
            if not skip:
                wt = 2
                if j >= tail or j >= contrast:
                    wt += 1
                hard_s += wt
            idx = j + len(w)
    weak_s = 0
    for w in weak:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            pre = t[max(0, j - 15):j]
            skip = False
            for q in ['not', 'no ', 'never', 'hardly', 'barely', "n't", 'without']:
                if q in pre:
                    skip = True
            if not skip:
                wt = 1
                if j >= tail or j >= contrast:
                    wt += 1
                weak_s += wt
            idx = j + len(w)
    pos_s = 0
    for w in pos:
        idx = 0
        while True:
            j = t.find(w, idx)
            if j == -1:
                break
            pre = t[max(0, j - 12):j]
            skip = False
            for q in ['not', 'no ', 'never', 'hardly', 'barely', "n't", 'without']:
                if q in pre:
                    skip = True
            if not skip:
                wt = 1
                if j >= tail or j >= contrast:
                    wt += 1
                pos_s += wt
            idx = j + len(w)
    total_s = hard_s + weak_s
    if hard_s >= 2 and hard_s > pos_s + 1:
        return 0
    if total_s >= 4 and total_s > pos_s + 2:
        return 0
    return -1



def lf_neg_strong_intensity_lex(text):
    t = ' ' + text.lower() + ' '
    strong = ['horrible', 'worst', 'dirty', 'terrible', 'uncomfortable', 'disgusting', 'filthy', 'rude', 'broken', 'nightmare', 'disaster', 'unacceptable', 'appalling', 'awful', 'pathetic', 'infested', 'cockroach', 'bed bug', 'stolen', 'ripoff', 'rip off', 'scam', 'unsafe', 'no hot water', 'did not work', 'not working', 'locked', 'shocking', 'waste of money', 'never again', 'refused', 'no apology', 'unprofessional', 'joke', 'furious', 'outrageous']
    soft = ['great', 'excellent', 'wonderful', 'amazing', 'lovely', 'fantastic', 'perfect', 'delicious', 'best', 'beautiful', 'superb', 'awesome', 'friendly', 'helpful', 'clean', 'comfortable', 'attentive', 'spotless', 'immaculate', 'outstanding', 'exceeded', 'recommend']
    ns = 0
    for w in strong:
        ns += t.count(w)
    np_ = 0
    for w in soft:
        np_ += t.count(w)
    if ns >= 2 and ns >= np_:
        return 0
    if ns == 1 and np_ == 0:
        return 0
    return -1

def lf_neg_service_booking_mixup_lex(text):
    t = ' ' + text.lower() + ' '
    hard = ['rude', 'unhelpful', 'unprofessional', 'indifferent', 'ignored', 'no apology', 'did nothing', 'refused', 'double booked', 'overbooked', 'wrong room', 'locked out', 'never again', 'would not return', 'would not stay', 't recommend', 'bad service', 'poor service', 'attitude', 'not helpful', 'not interested', 'stolen', 'extra charge', 'hidden charge', 'surcharge', 'overcharged', 'argued', 'blamed', 'no record']
    soft = ['confirmed', 'confirmation', 'supposed to', 'mistake', 'had to ask', 'manager', 'complain', 'complaint', 'deposit']
    t2 = t
    for k in ('not helpful', 'unhelpful', 'not friendly', 'not interested', 'not a problem', 'no problem', 'no apology', 'nothing wrong', 'no complaint', 'no complaints', 'no mistake'):
        t2 = t2.replace(k, ' ')
    praise = ['great', 'excellent', 'wonderful', 'amazing', 'lovely', 'fantastic', 'perfect', 'delicious', 'best', 'beautiful', 'superb', 'awesome', 'friendly', 'helpful', 'spotless', 'immaculate', 'attentive', 'outstanding', 'exceeded', 'comfortable']
    hc = 0
    for w in hard:
        hc += t.count(w)
    sc = 0
    for w in soft:
        sc += t2.count(w)
    pc = 0
    for w in praise:
        pc += t2.count(w)
    if hc >= 2 and hc >= pc:
        return 0
    if hc >= 1 and hc + sc >= 2 and hc + sc >= pc:
        return 0
    return -1

def lf_neg_facility_shortfall_lex(text):
    t = ' ' + text.lower() + ' '
    for k in ('good water pressure', 'great water pressure', 'excellent water pressure', 'strong water pressure', 'no problems', 'no problem'):
        t = t.replace(k, ' ')
    strong = ['tiny', 'cramped', 'no closet', 'no hot water', 'thin walls', 'lumpy', 'worn out', 'outdated', ' dated ', 'stained', 'stains', 'staining', 'mold', 'mould', 'leaking', 'leak', 'broken', 'did not work', 'not working', 'water pressure', 'peeling', 'musty', 'damp', 'cockroach', 'bed bug', 'hair on', 'unclean', 'filthy', 'dusty', 'no air conditioning', 'smelled', 'bad smell', 'noise from', 'paper thin']
    praise = ['great', 'excellent', 'wonderful', 'amazing', 'lovely', 'fantastic', 'perfect', 'delicious', 'best', 'beautiful', 'superb', 'awesome', 'friendly', 'helpful', 'spotless', 'immaculate', 'comfortable', 'attentive', 'recommend', 'outstanding', 'exceeded']
    ns = 0
    for w in strong:
        ns += t.count(w)
    np_ = 0
    for w in praise:
        np_ += t.count(w)
    if ns >= 2 and ns >= np_:
        return 0
    return -1

def lf_neg_tail_net_lex(text):
    t = ' ' + text.lower() + ' '
    for k in ('not bad', 'not too bad', 'no problem', 'no problems', 'no issue', 'no issues', 'not dirty', 'not noisy', 'not a problem', 'nothing bad'):
        t = t.replace(k, ' ')
    negs = ['disappoint', 'unfortunately', 'poor', 'horrible', 'terrible', 'worst', 'dirty', 'uncomfortable', 'rude', 'noisy', 'overpriced', 'problem', 'issue', 'complaint', 'mediocre', 'underwhelming', 'let down', 'not impressed', 'never again', 't recommend', 'avoid', 'shabby', 'worn', 'cramped', 'stained', 'smell', 'broken', 'mistake', 'joke', 'unhelpful', 'ignored', 'no apology', 'waste', 'frustrat', 'unacceptable', 'nightmare', 'rip off', 'wrong', 'lacking']
    poss = ['great', 'excellent', 'wonderful', 'amazing', 'lovely', 'fantastic', 'perfect', 'delicious', 'best', 'beautiful', 'superb', 'awesome', 'brilliant', 'spotless', 'immaculate', 'faultless', 'outstanding', 'exceeded']
    nneg = 0
    for w in negs:
        nneg += t.count(w)
    npos = 0
    for w in poss:
        npos += t.count(w)
    L = len(t)
    tail = t[int(L * 0.62):]
    tneg = 0
    for w in negs:
        tneg += tail.count(w)
    tpos = 0
    for w in poss:
        tpos += tail.count(w)
    markers = [' however', ' but ', ' although', ' though ', ' unfortunately', ' overall', ' all in all', ' in conclusion', ' bottom line', ' in short']
    idx = -1
    for m in markers:
        j = t.rfind(m)
        if j > idx:
            idx = j
    cneg = 0
    cpos = 0
    if idx >= 0:
        seg = t[idx:]
        for w in negs:
            cneg += seg.count(w)
        for w in poss:
            cpos += seg.count(w)
    score = (nneg - npos) + 2 * (tneg - tpos) + 2 * (cneg - cpos)
    if nneg >= 3 and score >= 5:
        return 0
    return -1



def lf_neg_lukewarm_mixed_net(text):
    t = text.lower()
    neg = ["nothing special", "just ok", "just okay", "only ok", "would not return", "wouldn't return", "would not stay again", "won't be back", "will not be back", "not recommend", "would not recommend", "overpriced", "over priced", "expected more", "not what we expected", "not up to", "poor value", "not great", "not very good", "not good", "mediocre", "average at best", "disappointing", "disappointed", "below average", "needs updating", "needs renovation", "uncomfortable", "unfriendly", "unhelpful", "small room", "small rooms", "rock hard", "no hot water", "rude", "dirty", "smelled", "noisy", "stained", "broken", "not clean", "not impressed"]
    pos = ["great", "excellent", "wonderful", "amazing", "perfect", "friendly", "clean", "comfortable", "helpful", "recommend", "loved", "best", "beautiful", "spacious", "enjoyed", "nice", "good", "fantastic", "superb", "impressed"]
    tail = t[int(len(t) * 0.65):]
    neg_t = sum(t.count(w) for w in neg)
    neg_t = neg_t + (t.count("problem") - t.count("no problem")) + (t.count("complaint") - t.count("no complaint") - t.count("without complaint"))
    neg_tail = sum(tail.count(w) for w in neg) + tail.count("problem") + tail.count("complaint")
    pos_t = sum(t.count(w) for w in pos)
    pos_t = pos_t - t.count("uncomfortable") - t.count("unfriendly") - t.count("not clean") - t.count("not good") - t.count("not very good") - t.count("not great") - t.count("not nice") - t.count("not helpful") - t.count("not recommend") - t.count("not impressed")
    pos_tail = sum(tail.count(w) for w in pos) - tail.count("uncomfortable") - tail.count("not clean") - tail.count("not good") - tail.count("not great") - tail.count("not impressed")
    wneg = neg_t + neg_tail
    wpos = pos_t + pos_tail
    if neg_t >= 2 and wneg >= wpos + 3:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_value_disappointment, lf_neg_service_checkin_lex, lf_neg_star_quality_pattern, lf_neg_room_hygiene_lex, lf_neg_strong_intensity_lex, lf_neg_service_booking_mixup_lex, lf_neg_facility_shortfall_lex, lf_neg_tail_net_lex, lf_neg_lukewarm_mixed_net]
