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
    extra_neg = ['hell', 'bug', 'bugs', 'cockroach', 'scary', 'refused', 'sub standard', 'substandard', 'dingy', 'outdated', 'worn out', 'cramped', 'musty', 'mold', 'mould', 'damp', 'leak']
    age_pat = r'\b(?:needs?|needed|need)\s+(?:to be\s+)?(?:updating|updated|upgrading|upgraded|renovating|renovated|refurbishing|refurbished)\b|\b(?:worn|tired|dated|dingy|dark)\s+(?:\w+\s+){0,2}(?:room|rooms|bed|beds|pillow|pillows|carpet|furniture|decor|bathroom)\b|\bold\s+(?:\w+\s+){0,2}(?:bed|beds|pillow|pillows|carpet|furniture|bathroom)\b'
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg) + sum(t.count(w) for w in extra_neg)
    n += 2 * len(re.findall(r'\b(?:not|no|never|n.?t)\s+(?:\w+\s+){0,3}(?:value|worth|good|great|clean|comfortable|friendly|helpful|recommend|impressed|pleasant|perfect)\b', t))
    n += 2 * len(re.findall(r'\b(?:great|big|huge|major)\s+(?:disappointment|problem|letdown)\b', t))
    n += 2 * len(re.findall(age_pat, t))
    if re.search(r'\b(?:not|n.?t)\s+recommend\b[^.!?]{0,40}\b(?:highly|enough)\b', t):
        p += 3
        n = max(0, n - 2)
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg) + sum(tail.count(w) for w in extra_neg)
    n_tail += 2 * len(re.findall(r'\b(?:not|no|never|n.?t)\s+(?:\w+\s+){0,3}(?:value|worth|good|great|clean|comfortable|recommend|impressed)\b', tail))
    n_tail += 2 * len(re.findall(age_pat, tail))
    for m in re.finditer(r'\b(?:not|never|won.?t|wouldn.?t|will not|did not|do not)\s+(?:\w+\s+){0,2}(?:return|back|recommend|stay again|go back)\b', tail):
        if re.search(r'\b(?:hesitate|wait|fail|miss)\b', m.group(0)):
            continue
        n_tail += 3
    score = p + p_tail * 2 - (n + n_tail * 2)
    strong_neg = ('worst', 'horrible', 'terrible', 'awful', 'never again', 'not recommend', 'not impressed', 'unfriendly', 'rude', 'unsafe', 'unacceptable')
    if any(w in t for w in strong_neg) and score < 5:
        return -1
    dis = bool(re.search(r'\bdisappoint\w*', t)) and not bool(re.search(r'\b(?:not|no|never|n.?t)\s+(?:\w+\s+){0,2}disappoint', t))
    if dis and score < 5:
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
    strong = ["food poisoning", "food was terrible", "food was horrible", "food was bad", "worst food", "inedible", "rotten", "undercooked", "raw meat", "diarrhea", "vomiting"]
    mild = ["sick", "illness", "stomach", "bland", "horrendous", "terrible food", "bad food", "cold food", "poor quality", "bad quality", "food was bland", "poorly cooked", "overcooked", "dried out", "no seasoning", "stale"]
    pos = ["delicious", "fresh", "tasty", "great food", "good food", "excellent food", "wonderful food", "amazing food", "fantastic food", "loved the food", "food was great", "food was good", "food was excellent", "best food"]
    sh = 0
    for term in strong:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(r"\b(?:not|never|no|n.?t)\s+$", pre):
                continue
            sh += 1
    mh = 0
    for term in mild:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(r"\b(?:not|never|no|n.?t)\s+$", pre):
                continue
            mh += 1
    ph = 0
    for term in pos:
        for m in re.finditer(r'\b' + re.escape(term) + r'\b', t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(r"\b(?:not|never|no|n.?t)\s+$", pre):
                continue
            ph += 1
    broad = sum(t.count(w) for w in ["great", "excellent", "amazing", "wonderful", "fantastic", "awesome", "best", "perfect", "loved", "recommend"])
    if sh >= 1 and ph < 2:
        return 0
    if sh >= 2 and broad < 2:
        return 0
    if mh >= 2 and ph == 0 and broad < 3:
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



def lf_new_neg_booking_dispute(text):
    import re
    t = text.lower()
    pos_words = ["great", "excellent", "wonderful", "loved", "love", "enjoyed", "enjoy", "recommend", "beautiful", "gorgeous", "amazing", "perfect", "good", "best", "fabulous", "fantastic", "comfortable", "clean", "friendly", "nice", "superb"]
    pos_hits = 0
    for w in pos_words:
        if w in t:
            pos_hits += 1
    hard_patterns = [
        r"(lost|wrong|missing|cancel(?:l)?ed|overbooked)\s+(?:\w+\s+){0,3}(reservation|booking|room)",
        r"(reservation|booking|room)\s+(?:\w+\s+){0,3}(lost|wrong|missing|cancel(?:l)?ed|overbooked)",
        r"(double|wrong)\s+(booked|booking|reservation|room)",
        r"(charged|billed|overcharged)\s+(?:\w+\s+){0,3}(twice|double|extra|wrong|again)",
        r"(refund|deposit|prepaid)\s+(?:\w+\s+){0,3}(refused|denied|not|never|missing|lost|problem)",
        r"(no|without)\s+(refund|response|reply|news)",
        r"(hidden|surprise|extra)\s+(fee|fees|charge|charges)",
        r"(scam|fraud|stolen)\s+(?:\w+\s+){0,3}(deposit|booking|reservation|hotel|charged|payment|refund)",
        r"(deposit|booking|reservation|hotel|charged|payment|refund)\s+(?:\w+\s+){0,3}(stolen|scam|fraud)",
        r"(did not|didn't|not)\s+honou?r",
        r"overcharged"
    ]
    for p in hard_patterns:
        if re.search(p, t):
            return 0
    domain = ["reservation", "booking", "confirmation", "prepaid", "deposit", "refund", "charged", "overcharged", "extra charge", "credit card", "front desk", "manager", "email", "bill", "invoice", "money"]
    bad = ["wrong", "problem", "refused", "no response", "stolen", "scam", "fraud", "double booked", "lost", "ignored", "charged twice", "hidden", "surprise", "not honor", "did not honor", "cancel", "overbooked", "error", "complaint"]
    domain_hits = 0
    bad_hits = 0
    for w in domain:
        if w in t:
            domain_hits += 1
    for w in bad:
        if w in t:
            bad_hits += 1
    if domain_hits >= 2 and bad_hits >= 2:
        if pos_hits >= 3 or (pos_hits >= 2 and bad_hits <= 2):
            return -1
        return 0
    return -1

def lf_new_neg_waste_resort(text):
    t = text.lower()
    phrases = ["don't waste", "dont waste", "do not waste", "waste of money", "waste money", "wasting money", "not worth the money", "not worth", "crap hole", "craphole", "sucked", "sucks", "not a resort", "not resort", "don't stay", "dont stay", "do not stay", "avoid this", "never again", "would not recommend", "not recommend"]
    strong = ["crap hole", "craphole", "sucked", "don't waste", "dont waste", "waste of money", "not a resort"]
    hits = 0
    strong_hit = False
    for p in phrases:
        if p in t:
            hits += 1
            if p in strong:
                strong_hit = True
    if strong_hit and hits >= 1:
        return 0
    if hits >= 2:
        return 0
    return -1

def lf_new_neg_narrative_net(text):
    t = text.lower()
    neg = ["disappointed", "disappointing", "uncomfortable", "dirty", "terrible", "horrible", "worst", "worn", "refused", "bad experience", "bad manager", "bad service", "bad staff", "bad people", "bad behavior", "not recommend", "do not recommend", "would not stay", "never again", "waste of money", "not worth", "poor service", "rude", "outdated", "shabby", "cramped", "broken", "noisy", "overpriced", "misleading", "unacceptable", "letdown", "no hot water", "bad smell", "dirty sheets", "stained", "rundown", "stolen", "scam", "fraud", "no money", "no news", "shocked"]
    pos = ["great", "excellent", "comfortable", "helpful", "friendly", "clean", "spacious", "good value", "recommend", "lovely", "nice", "best", "wonderful", "perfect", "enjoyable", "pleasant", "convenient", "fantastic", "amazing", "worth"]
    neg_hits = 0
    pos_hits = 0
    for w in neg:
        if w in t:
            neg_hits += 2 if ' ' in w else 1
    for w in pos:
        if w in t:
            pos_hits += 1
    start = int(len(t) * 0.65)
    tail = t[start:]
    tail_neg = 0
    tail_pos = 0
    for w in neg:
        if w in tail:
            tail_neg += 2 if ' ' in w else 1
    for w in pos:
        if w in tail:
            tail_pos += 1
    score = neg_hits - pos_hits + 1.5 * (tail_neg - tail_pos)
    if neg_hits >= 2 and neg_hits > pos_hits and score >= 2.0:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_contrast_lexicon, lf_neg_room_sanitation, lf_neg_food_health_lexicon, lf_neg_core_lexicon_weighted, lf_neg_noise_comfort_lexicon, lf_new_neg_booking_dispute, lf_new_neg_waste_resort, lf_new_neg_narrative_net]
