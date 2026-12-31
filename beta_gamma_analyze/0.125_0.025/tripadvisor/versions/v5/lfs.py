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
    veto = (
        r"\b(?:would\s*n'?t|would\s+not|won'?t|will\s+not)\s+(?:recommend|return|be\s+back|stay\s+(?:here|there|again))\b"
        r"|\bnot\s+recommend(?:ed)?\b|\bnever\s+(?:again|return|recommend)\b"
        r"|\b(?:do\s+not|don'?t)\s+stay\s+(?:at\s+)?(?:this|here|there)\b"
        r"|\b(?:worst|nightmare|terrible|horrible|awful|disgusting|unacceptable|rude|unhelpful|broken|dirty|filthy|yuck)\b"
        r"|\bwaste\s+(?:of\s+)?(?:time|money)\b|\bnot\s+worth\b"
        r"|\bavoid\s+(?:this|the)\s+(?:hotel|place|property)\b"
    )
    if re.search(veto, text):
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
    t = text.lower()
    t = re.sub(r"\b(?:environmental(?:ly)?\s+|eco[- ]?)friendly\b", " ", t)
    veto = (
        r"\b(?:would\s*n'?t|would\s+not|won'?t|will\s+not)\s+(?:recommend|return|be\s+back|stay\s+(?:here|there|again))\b"
        r"|\bnot\s+recommend(?:ed)?\b|\bnever\s+(?:again|return|recommend)\b"
        r"|\b(?:do\s+not|don'?t)\s+stay\s+(?:at\s+)?(?:this|here|there)\b"
        r"|\bwaste\s+(?:of\s+)?(?:time|money)\b|\bworst\b|\bnightmare\b"
        r"|\bavoid\s+(?:this|the)\s+(?:hotel|place|property)\b"
    )
    if re.search(veto, t):
        return ABSTAIN
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'awful', 'unsafe', 'not impressed', 'bad experience', 'nightmare', 'hollow', 'thin walls', 'paper thin', 'low spec', 'grievances', 'complained', 'rip-off', 'rip off', 'run down', 'rundown', 'musty', 'mold', 'mould', 'bugs', 'cockroach']
    p = 0
    n = 0
    for w in pos:
        p += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in neg:
        n += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if re.search(r"\b(?:not|never|wouldn't|don't|doesn't|didn't|no)\s+(?:\w+\s+){0,2}(?:recommend|worth|good|great|clean|comfortable|friendly|helpful|nice)\b", t):
        n += 2
    if p < 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    n_tail = 0
    for w in pos:
        p_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in neg:
        n_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = p + p_tail * 2 - (n + n_tail * 3)
    if score >= 3:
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



def lf_neg_service_value_balance(text):
    import re
    t = text.lower()
    strong = ["rude","unhelpful","indifferent","dismissive","unprofessional","refused","ignored","overpriced","over-priced","rip off","ripoff","not worth","waste of money","poor value","bad value","bad service","poor service","not recommend","never again","not returning","do not stay","would not stay","not stay","avoid","unacceptable","appalling","disgraceful","terrible service","horrible service","no help","not helpful","no apology","charged extra","hidden fee","hidden fees","scam","cheated","incompetent","nightmare"]
    mild = ["expensive","complaint","complaints","chaotic","queue","queues","long queues","slow","mistake","unable","locked","confirmation","confirmed","issue","issues","problem","problems","fees","extra charge","understaffed"]
    pos = ["helpful","friendly","professional","attentive","great","excellent","good","wonderful","polite","courteous","valuable","worth","recommend","reasonable","accommodating","responsive","efficient","kind"]
    s = 0.0
    m = 0.0
    p = 0.0
    for w in strong:
        s += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in mild:
        m += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in pos:
        for mm in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, mm.start() - 12):mm.start()]
            if re.search(r"(not|n't|never)\s*$", pre):
                continue
            p += 1.0
    tail = t[int(len(t) * 0.6):]
    ts = 0.0
    for w in strong:
        ts += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = 1.6 * s + 0.7 * m + 0.7 * ts - 1.1 * p
    clues = s + m + ts
    if clues >= 2 and score >= 1.8:
        if s + ts >= 1 or m >= 3:
            return 0
    if s + ts >= 2 and score >= 2.2:
        return 0
    return -1

def lf_neg_late_turn_balance(text):
    import re
    t = text.lower()
    neg = ["horrible","terrible","awful","worst","disappointing","disappointed","dirty","filthy","rude","unhelpful","overpriced","over-priced","waste","nightmare","poor","bad","noisy","tiny","cramped","dated","worn","stained","broken","refused","ignored","unable","mistake","uncomfortable","mediocre","gross","damp","mold","stink","stunk","avoid","not worth","not recommend","never again","not returning","not stay","problem","problems","issue","issues","complaint","complaints","chaotic","queue","queues","bare","jail cells","soul-less","cold","old"]
    pos = ["great","excellent","best","nice","clean","lovely","perfect","wonderful","amazing","fabulous","helpful","friendly","good","enjoyed","beautiful","comfortable","spacious","convenient","fantastic","delightful","superb","impressive","satisfied","brilliant","recommend"]
    tail = t[int(len(t) * 0.55):]
    tn = 0.0
    tp = 0.0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 12):m.start()]
            if w not in ("not worth", "not recommend", "not returning", "not stay") and re.search(r"(not|n't)\s*$", pre):
                continue
            tn += 1.0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 12):m.start()]
            if re.search(r"(not|n't|never)\s*$", pre):
                continue
            tp += 1.0
    cn = 0.0
    for m in re.finditer(r"\b(but|however|unfortunately|though|although|overall|in the end|to be fair|that said)\b", t):
        seg = t[m.end():m.end() + 200]
        for w in neg:
            cn += seg.count(w)
    total_neg = 0.0
    for w in neg:
        total_neg += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    total_pos = 0.0
    for w in pos:
        total_pos += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    late_score = tn + 0.5 * cn - 0.7 * tp
    if (tn + 0.5 * cn) >= 2.0 and late_score >= 1.6 and total_neg >= 0.45 * total_pos:
        return 0
    return -1

def lf_neg_expectation_gap_pattern(text):
    import re
    t = text.lower()
    pos_words = ['great','excellent','wonderful','amazing','beautiful','stunning','friendly','helpful','clean','comfortable','lovely','perfect','best','recommend','recommended','enjoyed','relaxing','nice','good','incredible']
    neg_guard = r'\b(?:disappoint\w*|avoid|worst|terrible|awful|horrible|dirty|rude|broken|uncomfortable|filthy|stained|mold|bugs|noisy|never again|would not return|won.?t return|waste of money|rip[ -]?off|misleading|deceptive|false advertising|not recommend)\b'
    has_neg = re.search(neg_guard, t)
    p = 0
    for w in pos_words:
        p += len(re.findall(r'\b' + w + r'\b', t))
    if p >= 2 and not has_neg:
        return -1
    t = re.sub(r'\bnot\s+worth\b[^.!?]{0,30}\b(?:breakfast|parking|wifi|wi-fi|drinks?|cocktails?|taxi|shuttle|tour|tickets?|entrance)\b', ' ', t)
    pats = [r'\bnot\s+warrant\b', r'\bdoes\s*n.?t\s+warrant\b', r'\bnot\s+up\s+to\s+(?:the\s+)?(?:standard|standards|expectations|par)\b', r'\bnot\s+as\s+(?:advertised|described|shown|promised)\b', r'\blook(?:s|ed)?\s+deceiv', r'\bdeceptive\b', r'\bfalse\s+advertising\b', r'\bmisleading\b', r'\bnot\s+what\s+(?:we\s+|i\s+)?(?:expected|paid\s+for|booked)\b', r'\bnot\s+worth\s+(?:the\s+)?(?:money|price|rate|\d+)\b', r'\bdoes\s*n.?t\s+(?:meet|match)\b', r'\bnot\s+meet\b', r'\bbelow\s+(?:our\s+|my\s+)?expectations\b', r'\bnot\s+expect(?:ed|ing)\b', r'\bwaste\s+of\s+(?:time\s+and\s+)?money\b', r'\bover[\s-]?priced\b']
    for pat in pats:
        if re.search(pat, t):
            return 0
    return -1

def lf_neg_room_defect_balance(text):
    import re
    t = text.lower()
    strong = ["dirty","filthy","grimy","stained","damp","mold","mould","mildew","smelly","stink","noisy","thin walls","broken","damaged","worn","dated","shabby","rusty","leaking","tiny","cramped","hard bed","lumpy","uncomfortable","no hot water","cold shower","roaches","cockroaches","cockroach","bugs","ants","unclean","dusty","jail cells","soul-less","dingy","gloomy","depressing","disgusting","nasty","gross","sucked"]
    mild = ["smell","noise","creaking","leak","small room","bare","old","tired","cold","cut corners","needs updating","poorly maintained"]
    pos = ["great","clean","nice","comfortable","good","lovely","spacious","helpful","friendly","excellent","perfect","wonderful","beautiful","recommend","modern","fresh","cozy","cosy"]
    s = 0.0
    m = 0.0
    p = 0.0
    for w in strong:
        s += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in mild:
        m += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if re.search(r"\b(not|n't)\s+clean\b", t):
        s += 2.0
    for w in pos:
        for mm in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, mm.start() - 10):mm.start()]
            if re.search(r"(not|n't)\s*$", pre):
                continue
            p += 1.0
    tail = t[int(len(t) * 0.6):]
    ts = 0.0
    tm = 0.0
    for w in strong:
        ts += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in mild:
        tm += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = 1.5 * s + 0.8 * m + 0.8 * ts + 0.4 * tm - 1.1 * p
    if (s + m) >= 2 and (s + ts) >= 1 and score >= 2.0:
        return 0
    if (s + m) >= 3 and score >= 1.5:
        return 0
    return -1



def lf_neg_facility_lexicon_balance(text):
    if not isinstance(text, str):
        return -1
    t = text.lower()
    neg = ['broken', 'dirty', 'stained', 'mold', 'mould', 'leaking', 'water leak', 'smelled', 'smelly', 'cockroach', 'bugs', 'insects', 'rusty', 'cracked', 'damp', 'did not work', 'not working', 'stopped working', 'no hot water', 'out of order', 'shabby', 'worn out', 'uncomfortable', 'noisy', 'noise from']
    pos = ['clean', 'spotless', 'comfortable bed', 'comfortable room', 'very comfortable', 'spacious', 'quiet', 'modern', 'renovated', 'fresh', 'well maintained', 'worked fine', 'nice room', 'great room', 'good condition']
    neg_count = sum(t.count(p) for p in neg)
    pos_count = sum(t.count(p) for p in pos)
    tail = t[int(len(t) * 0.65):]
    tail_neg = sum(tail.count(p) for p in neg)
    tail_pos = sum(tail.count(p) for p in pos)
    score = (neg_count - pos_count) + 1.2 * (tail_neg - tail_pos)
    if neg_count >= 2 and pos_count <= 1 and score >= 2.0:
        return 0
    if tail_neg >= 1 and neg_count >= 1 and pos_count == 0 and score >= 1.2:
        return 0
    return -1

def lf_neg_staff_attitude_balance(text):
    if not isinstance(text, str):
        return -1
    t = text.lower()
    neg = ['rude', 'unhelpful', 'indifferent', 'dismissive', 'ignored', 'unfriendly', 'no apology', 'not helpful', 'could not care', 'argued', 'blamed', 'never resolved', 'no response', 'did not respond', 'not interested', 'unprofessional', 'condescending', 'unwelcoming', 'bad service', 'poor service', 'told us no', 'shrugged']
    pos = ['very friendly', 'friendly staff', 'friendly service', 'polite', 'attentive', 'courteous', 'great service', 'excellent service', 'accommodating', 'went out of way', 'prompt', 'efficient', 'very welcoming', 'welcoming staff', 'very professional', 'professional staff', 'good service', 'amazing staff', 'wonderful staff']
    neg_count = sum(t.count(p) for p in neg)
    pos_count = sum(t.count(p) for p in pos)
    tail = t[int(len(t) * 0.65):]
    tail_neg = sum(tail.count(p) for p in neg)
    tail_pos = sum(tail.count(p) for p in pos)
    score = (neg_count - pos_count) + 1.2 * (tail_neg - tail_pos)
    if neg_count >= 2 and pos_count <= 1 and score >= 2.0:
        return 0
    if tail_neg >= 1 and neg_count >= 1 and pos_count == 0 and score >= 1.2:
        return 0
    return -1

def lf_neg_sleep_noise_balance(text):
    if not isinstance(text, str):
        return -1
    import re
    t = text.lower()
    core = ["could not sleep", "couldn't sleep", "unable to sleep", "woke us", "woke me", "thin walls", "paper thin", "sleepless", "street noise", "traffic noise", "construction noise", "renovation noise", "barking dog", "barking dogs", "noisy", "noise from", "noise at", "noise in", "loud music", "woke up"]
    weak = ["construction", "renovation", "party", "drunk", "alarm", "late night"]
    pos = ["quiet", "peaceful", "slept well", "good sleep", "comfortable bed", "soundproof", "silent", "relaxing", "great stay", "great hotel", "wonderful service", "excellent", "awesome", "amazing", "enjoyed", "loved", "perfect", "comfortable", "nice", "best"]
    neg_score = 0
    core_hits = 0
    weak_hits = 0
    for term in core:
        pat = re.compile(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])")
        for m in pat.finditer(t):
            s = m.start()
            e = m.end()
            left = t[max(0, s - 35):s]
            right = t[e:min(len(t), e + 45)]
            ctx = left + " " + right
            if re.search(r"\b(no|not|never|without|didn't|did not|don't|doesn't|couldn't|could not|wasn't|was not|isn't|is not|aren't|hadn't|avoid|avoided|despite|although)\b[^.!?]{0,28}$", left):
                continue
            if re.search(r"\b(did not|didn't|could not|couldn't|do not|don't|does not|doesn't|never)\b[^.!?]{0,20}\b(hear|heard|notice|noticed|bother|bothered|matter|disturb)\b", right):
                continue
            if re.search(r"\b(not|no)\b[^.!?]{0,20}\b(problem|issue|complaint|disturbance|noise|noisy|bother)\b", right):
                continue
            if term == "woke up" and not re.search(r"\b(noise|noisy|loud|early|construction|street|traffic|party|alarm|thin|wall)\b", ctx):
                continue
            if term == "loud music" and re.search(r"\b(live music|good music|great music|enjoyed the music|music was great)\b", ctx):
                continue
            neg_score += 2
            core_hits += 1
    for term in weak:
        pat = re.compile(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])")
        for m in pat.finditer(t):
            s = m.start()
            e = m.end()
            left = t[max(0, s - 40):s]
            right = t[e:min(len(t), e + 50)]
            ctx = left + " " + right
            if re.search(r"\b(no|not|never|without|didn't|did not|don't|doesn't|couldn't|could not|wasn't|was not|isn't|is not|aren't|hadn't|avoid|avoided|despite|although)\b[^.!?]{0,28}$", left):
                continue
            if re.search(r"\b(did not|didn't|could not|couldn't|do not|don't|does not|doesn't|never)\b[^.!?]{0,20}\b(hear|heard|notice|noticed|bother|bothered|matter|disturb)\b", right):
                continue
            if re.search(r"\b(not|no)\b[^.!?]{0,20}\b(problem|issue|complaint|disturbance|noise|noisy|bother)\b", right):
                continue
            if term in ("construction", "renovation") and re.search(r"\b(finished|completed|complete|done|over|great shape|beautiful|newly renovated|no longer)\b", ctx):
                continue
            if re.search(r"\b(noise|noisy|loud|woke|could not sleep|couldn't sleep|unable to sleep|all night|until|bothered|disturb)\b", ctx):
                weak_hits += 1
                neg_score += 1
    pos_score = sum(t.count(p) for p in pos)
    if core_hits >= 1 and neg_score >= 2 and neg_score > pos_score:
        return 0
    return -1



def lf_neg_value_letdown_pattern(text):
    t = text.lower()
    phrases = ['not worth the money', 'not worth the price', 'not worth it', 'not worth', 'poor value', 'bad value', 'waste of money', 'overpriced', 'expensive for what', 'expected more', 'expected better', 'not what we expected', 'not what i expected', 'not as expected', 'below expectations', 'below our expectations', 'not up to standard', 'not up to the standard', 'not up to scratch', 'not a 4 star', 'not 4 star', 'not four star', 'not a 5 star', 'not 5 star', 'not five star', 'should have stayed elsewhere', 'wish we had stayed', 'wish we stayed', 'let down', 'let-down', 'not grand', 'look better hotel', 'staying away', 'stay away from', 'not right hotel', 'not the right hotel', 'dissatisfied', 'dissatisfaction', 'not as advertised', 'not as described']
    if any(p in t for p in phrases):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_service_value_balance, lf_neg_late_turn_balance, lf_neg_expectation_gap_pattern, lf_neg_room_defect_balance, lf_neg_facility_lexicon_balance, lf_neg_staff_attitude_balance, lf_neg_sleep_noise_balance, lf_neg_value_letdown_pattern]
