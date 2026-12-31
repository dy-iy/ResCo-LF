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
    import re
    t = text.lower()
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointment', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'awful', ' bad', 'unfriendly', 'unsafe', 'not recommend', 'not impressed', 'frustrating', 'annoying', 'disappointed']
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    if re.search(r'\b(?:not|no|never|n.?t)\s+(?:\w+\s+){0,3}(?:value|worth|good|great|clean|comfortable|friendly|helpful|recommend|impressed|pleasant|perfect)\b', t):
        n += 2
    if re.search(r'\b(?:great|big|huge|major)\s+(?:disappointment|problem|letdown)\b', t):
        n += 2
    extra_neg = ['hell', 'bug', 'bugs', 'cockroach', 'scary', 'refused', 'sub standard', 'substandard']
    n += sum(t.count(w) for w in extra_neg)
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg)
    n_tail += sum(tail.count(w) for w in extra_neg)
    if re.search(r'\b(?:not|no|never|n.?t)\s+(?:\w+\s+){0,3}(?:value|worth|good|great|clean|comfortable|recommend|impressed)\b', tail):
        n_tail += 2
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
    patterns = [
        r'no hot water', r'no water for', r'cold water', r'did n.?t work', r'did not work',
        r'not working', r'air ?condition(?:ing)? (?:was |did )?(?:not|n.?t|broken)', r'broken air',
        r'front desk (?:was |were )?(?:rude|unhelpful|indifferent)', r'rude staff', r'unhelpful staff',
        r'\bwaited\s+(?:\d+|a|an|over|several|two|three|four|five|ten|long)?\s*hours?\b',
        r'never (?:came|arrived|responded)', r'no apology', r'double (?:charged|billed)',
        r'overcharged', r'extra charge', r'hidden (?:fees|charges)', r'not cleaned', r'never cleaned',
        r'no (?:maid|housekeeping|clean) service', r'ignored (?:our|my) complaint', r'nothing was done'
    ]
    strong = [r'no hot water', r'no water for', r'cold water', r'double (?:charged|billed)', r'overcharged', r'not cleaned', r'never cleaned', r'nothing was done']
    neg = sum(1 for p in patterns if re.search(p, t))
    strong_hit = sum(1 for p in strong if re.search(p, t))
    pos_words = ['great', 'excellent', 'wonderful', 'perfect', 'loved', 'best', 'beautiful', 'splendid', 'nice', 'good value', 'phenomenal']
    p = sum(t.count(w) for w in pos_words)
    if neg == 0:
        return -1
    resolved = re.search(r'\b(?:fixed|resolved|sorted|corrected|repaired|compensated|compensate|made good|taken care of)\b', t)
    if resolved:
        if neg >= 2 and strong_hit >= 2:
            return 0
        return -1
    if re.search(r'\b(?:worst|horrible|terrible|awful|unacceptable)\b', t):
        return 0
    if neg >= 2 and p <= 1:
        return 0
    if strong_hit >= 1 and p == 0:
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



def lf_neg_food_health_lexicon(text):
    import re
    t = text.lower()
    neg = ["food poisoning","sick","illness","diarrhea","stomach","bland","inedible","horrendous","terrible food","bad food","worst food","cold food","undercooked","raw meat","stale","rotten","poor quality","bad quality","food was terrible","food was horrible","food was bad","food was bland","poorly cooked","overcooked","dried out","no seasoning"]
    pos = ["delicious","fresh","tasty","great food","good food","excellent food","wonderful food","amazing food","fantastic food","loved the food","food was great","food was good","food was excellent"]
    nscore = 0
    nclue = 0
    pscore = 0
    for term in neg:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if re.search(r"(not|never|no|n't|n’t)\s+$", pre) and not term.startswith("not "):
                continue
            nscore += 2
            nclue += 1
    for term in pos:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if re.search(r"(not|never|no|n't|n’t)\s+$", pre):
                continue
            pscore += 1
    if nclue >= 2 and nscore - pscore >= 2:
        return 0
    return -1

def lf_neg_core_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["terrible","horrible","worst","disappointing","disappointed","uncomfortable","dirty","noisy","rude","poorly","refused","unacceptable","nightmare","broken","leaking","leak","smell","smelled","stinks","stunk","outdated","worn","overpriced","waste of money","avoid","complaint","complaints","poor","bland","inedible","horrendous"]
    pos = ["great","excellent","wonderful","perfect","lovely","clean","friendly","comfortable","good","best","enjoyed","beautiful","recommend","relaxing","fantastic","amazing"]
    neg_phrases = ["not good","not clean","not nice","not worth","n't good","n't clean","n't nice"]
    contrast = re.compile(r"\b(but|however|unfortunately|overall|summary|although|though|yet)\b")
    nlen = len(t)
    score = 0
    clues = 0
    for term in neg_phrases + neg:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if term in neg and re.search(r"(not|never|no|n't|n’t)\s+$", pre):
                continue
            w = 2 if m.start() >= int(nlen*0.65) else 1
            cseg = t[max(0, m.start()-60):m.start()]
            if contrast.search(cseg):
                w = 2
            score -= w
            clues += 1
    for term in pos:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if re.search(r"(not|never|no|n't|n’t)\s+$", pre):
                continue
            w = 2 if m.start() >= int(nlen*0.65) else 1
            cseg = t[max(0, m.start()-60):m.start()]
            if contrast.search(cseg):
                w = 2
            score += w
    if clues >= 2 and score <= -2:
        return 0
    return -1

def lf_neg_noise_comfort_lexicon(text):
    import re
    t = text.lower()
    neg = ["noisy","noise","loud","thin walls","woke up","woken","could not sleep","couldn't sleep","sleepless","tram noise","tram rails","traffic noise","train noise","hard bed","lumpy","uncomfortable","cramped","small room","tiny room","smell","smelled","smelly","smoke","smoky","stink","stunk","broken","leaking","leak","no hot water","cold shower","no air conditioning"]
    pos = ["quiet","clean","comfortable","spacious","large room","nice room","good size","great room","beautiful room","excellent","friendly","good"]
    nscore = 0
    nclue = 0
    pscore = 0
    for term in neg:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if re.search(r"(not|never|no|n't|n’t)\s+$", pre) and not term.startswith("no "):
                continue
            nscore += 2
            nclue += 1
    for term in pos:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start()-14):m.start()]
            if re.search(r"(not|never|no|n't|n’t)\s+$", pre):
                continue
            pscore += 1
    if nclue >= 2 and nscore - pscore >= 2:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_contrast_lexicon, lf_neg_room_sanitation, lf_neg_food_health_lexicon, lf_neg_core_lexicon_weighted, lf_neg_noise_comfort_lexicon]
