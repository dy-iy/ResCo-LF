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
    text = text.lower().replace("\u2019", "'")
    neg_guard = r"(?:n'?t|not|never)\s+(recommend|worth|good|great|nice|stay|return)\b|\bwould\s*n'?t\s+(recommend|stay|return)\b|\b(worst|terrible|horrible|awful|disgusting|filthy|dirty|rude|indifferent|unhelpful|down ?right|disappoint\w*|dissapoint\w*|nightmare|rip-?off|unacceptable|misleading)\b"
    if re.search(neg_guard, text):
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




def lf_pos_lexicon_balance_net(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 100:
        return -1
    neg_verdict = r"\b(not recommend|would not recommend|wouldn't recommend|do not recommend|don't recommend|not return|would not return|wouldn't return|will not return|won't return|never again|never stay|do not stay|don't stay|worst experience|worst service|terrible service|awful service|bad service|poor service|not worth|waste of money|would not stay|wouldn't stay|not going back|not again|deeply disappointing|very disappointing)\b"
    if re.search(neg_verdict, t):
        return -1
    poss = ('great', 'excellent', 'wonderful', 'amazing', 'perfect', 'fantastic', 'superb', 'comfortable', 'friendly', 'helpful', 'clean', 'spotless', 'beautiful', 'lovely', 'loved', 'recommend', 'recommended', 'enjoyed', 'brilliant', 'pleasant', 'delightful', 'charming', 'attentive', 'courteous', 'spacious', 'impeccable', 'convenient', 'awesome', 'affordable', 'central', 'immaculate')
    negs = ('dirty', 'horrible', 'terrible', 'worst', 'disgusting', 'broken', 'rude', 'unhelpful', 'disappointing', 'uncomfortable', 'overpriced', 'noisy', 'dated', 'worn', 'smelly', 'mold', 'cockroach', 'bugs', 'stained', 'avoid', 'nightmare', 'ripoff', 'dump', 'unacceptable', 'complained', 'complaint', 'refund', 'misleading', 'beware', 'poorly', 'not worth', 'tired',
            'not recommend', 'not return', 'worst experience', 'terrible service', 'worst service', 'bad service', 'poor service', 'waste of money', 'incompetent', 'lazy', 'badly', 'not good', 'not great', 'not nice', 'not clean', 'not comfortable', 'not impressed', 'not satisfied')
    cut = int(n * 0.65)
    best = -1
    for kw in ('however', 'but ', 'unfortunately', 'overall', 'bottom line', 'all in all', 'in the end', 'to sum up', 'in summary'):
        idx = t.rfind(kw)
        if 0 <= idx < cut and idx > best:
            best = idx
    if best >= 0:
        cut = best
    ps = 0.0
    ph = 0
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ps += 2.0 if m.start() >= cut else 1.0
            ph += 1
    ns = 0.0
    nh = 0
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ns += 2.0 if m.start() >= cut else 1.0
            nh += 1
    if ph >= 3 and ps - ns >= 3.0 and ps >= 1.8 * ns:
        return 1
    return -1



def lf_neg_lexicon_balance_net(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 100:
        return -1
    negs = ("dirty", "filthy", "horrible", "terrible", "worst", "disgusting", "disappointing", "uncomfortable", "broken", "rude", "unhelpful", "overpriced", "ripoff", "stained", "smelly", "mold", "cockroach", "roaches", "noisy", "cramped", "dated", "worn", "tired", "misleading", "beware", "unacceptable", "nightmare", "refund", "complained", "sick", "dump", "gross", "unpleasant", "not worth", "waste of money", "false advertising", "never again", "no hot water", "did n't work", "did n't fix", "n't recommend", "seen better days", "needs renovation", "poorly")
    poss = ("great", "excellent", "wonderful", "amazing", "perfect", "fantastic", "superb", "comfortable", "friendly", "helpful", "clean", "spotless", "beautiful", "lovely", "loved", "recommend", "enjoyed", "enjoy", "brilliant", "pleasant", "delightful", "charming", "attentive", "courteous", "spacious", "impeccable", "convenient", "nice")
    cut = int(n * 0.65)
    for kw in ("however", "but ", "unfortunately", "overall", "bottom line", "all in all", "in the end", "to sum up", "in summary"):
        idx = t.rfind(kw)
        if 0 <= idx < cut:
            cut = idx
    ns = 0.0
    nh = 0
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ns += 2.0 if m.start() >= cut else 1.0
            nh += 1
    ps = 0.0
    ph = 0
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ps += 2.0 if m.start() >= cut else 1.0
            ph += 1
    if nh >= 2 and ns - ps >= 2.0:
        return 0
    return -1

def lf_neg_facility_failure_pattern(text):
    import re
    t = text.lower()
    strong = [r"no hot water", r"cockroach", r"roach(es)?\b", r"bed ?bugs", r"mould|mold", r"(dirty|filthy|grimy)[^.]{0,30}(room|bathroom|bed|sheet|towel|carpet|floor)", r"(air ?condition\w*|shower|toilet|lock|door|tv|fridge|television)[^.]{0,35}(broken|did ?n't work|not work|leak|died)", r"needs? (renovation|updating|repair)"]
    weak = [r"(shower|bath)[^.]{0,30}(weak|no pressure|clog|dribbl)", r"(towel|sheet)s?[^.]{0,25}(not changed|never changed|stained)", r"in need of (repair|renovation|updating)", r"(room|hotel|bathroom)[^.]{0,20}(smell|smelly|stink)", r"(carpet|sheets|towel|mattress|wall)[^.]{0,20}(stained|worn|torn|damp)", r"(lobby|lift|elevator|pool)[^.]{0,25}(dirty|broken|closed|out of order)"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    if s >= 1:
        return 0
    w = 0
    for p in weak:
        if re.search(p, t):
            w += 1
    if w >= 2:
        return 0
    return -1

def lf_neg_verdict_severe(text):
    import re
    t = text.lower()
    verdicts = [r"would ?n't (recommend|stay|return)", r"would not (recommend|stay|return)", r"do n't stay", r"don't stay", r"never again", r"never stay(ing)? again", r"not recommend", r"avoid (this|the) (hotel|resort|place)", r"stay away", r"waste of money", r"worst (hotel|vacation|stay|room|resort|trip|place)", r"beware", r"will not (return|be back)", r"wo n't (return|be back)", r"not worth (the|a) (money|price)", r"(will|would) never (stay|return|go back)"]
    severe = [r"\bworst\b", r"\bterrible\b", r"\bhorrible\b", r"\bdirty\b", r"\bfilthy\b", r"\bdisgusting\b", r"nightmare", r"rip-?off", r"misleading", r"\bdump\b", r"unacceptable", r"rundown", r"\brude\b", r"\bbroken\b", r"uncomfortable", r"\bsick\b"]
    v = 0
    for p in verdicts:
        if re.search(p, t):
            v += 1
    if v >= 1:
        s = 0
        for p in severe:
            if re.search(p, t):
                s += 1
        if s >= 1:
            return 0
    return -1



def lf_neg_lex_contrast_net(text):
    t = ' ' + text.lower() + ' '
    neg = {
        'horrible': 2.0, 'terrible': 2.0, 'awful': 2.0, 'worst': 2.2,
        'disgusting': 2.5, 'filthy': 2.5, 'dirty': 1.6, 'gross': 1.8,
        'disappointing': 1.8, 'disappointed': 1.5, 'disappointment': 1.5,
        'unacceptable': 2.0, 'rude': 1.6, 'unhelpful': 1.6, 'unfriendly': 1.4,
        'broken': 1.4, 'worn': 1.2, 'dated': 1.2, 'shabby': 1.4,
        'overpriced': 1.5, 'not worth': 2.0, 'waste of money': 2.2,
        'rip off': 1.8, 'ripped off': 1.8, 'never again': 2.2,
        'stay away': 2.0, 'not recommend': 1.8, 'would not recommend': 2.2,
        'wouldnt recommend': 2.2, 'would not return': 2.2, 'wouldnt return': 2.2,
        'will not return': 1.8, 'wont return': 1.8, 'not impressed': 1.6,
        'let down': 1.8, 'letdown': 1.8, 'poor service': 1.6, 'bad service': 1.6,
        'no service': 1.4, 'not clean': 1.6, 'unclean': 1.8, 'smell': 1.2,
        'smells': 1.2, 'smelly': 1.6, 'stink': 1.6, 'cockroach': 2.2,
        'stains': 1.3, 'mildew': 1.6, 'leaking': 1.4, 'out of order': 1.6,
        'nothing worked': 1.6, 'no hot water': 1.8, 'did not enjoy': 1.6,
        'didnt enjoy': 1.6, 'not enjoy': 1.4
    }
    pos = {
        'great': 1.2, 'excellent': 1.5, 'wonderful': 1.5, 'amazing': 1.5,
        'perfect': 1.4, 'beautiful': 1.2, 'lovely': 1.2, 'comfortable': 1.0,
        'friendly': 1.0, 'helpful': 1.0, 'spacious': 1.0, 'delicious': 1.2,
        'fabulous': 1.4, 'superb': 1.4, 'enjoyed': 1.0, 'exceeded': 1.2
    }
    cut = -1
    for w in (' but ', ' however ', ' unfortunately ', ' overall ', ' bottom line ', ' in short ', ' all in all ', ' to sum up ', ' frankly '):
        i = t.rfind(w)
        if i > cut:
            cut = i
    tail = int(len(t) * 0.6)
    start = cut if cut > tail else tail
    head = t[:start] + ' '
    after = t[start:] + ' '
    ns = 0.0
    nh = 0
    for p, w in neg.items():
        c1 = head.count(' ' + p + ' ')
        c2 = after.count(' ' + p + ' ')
        if c1 + c2 > 0:
            nh += 1
        ns += w * c1 + 2.0 * w * c2
    ps = 0.0
    for p, w in pos.items():
        c1 = head.count(' ' + p + ' ')
        c2 = after.count(' ' + p + ' ')
        ps += w * c1 + 1.5 * w * c2
    if nh >= 2 and (ns - ps) >= 3.0:
        return 0
    return -1

def lf_neg_service_attitude_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\b(rude|rudely|unhelpful|unfriendly|unprofessional|incompetent)\b', t):
        return 0
    hits = 0
    if re.search(r'\b(staff|reception|front desk|waiters?|waitresses?|bartenders?|service)\b[^.]{0,45}\b(ignored|poor|bad|terrible|awful|horrible|worst|slow|non[- ]?existent|uncaring|indifferent)\b', t):
        hits += 1
    if re.search(r'\b(no|zero|non[- ]?existent)\s+(customer\s+)?service\b', t):
        hits += 1
    if re.search(r'\bnot\s+(very\s+)?(helpful|friendly|attentive|accommodating)\b', t):
        hits += 1
    if re.search(r'\bcustomer service\b[^.]{0,25}\b(poor|bad|terrible|awful|horrible|worst|non[- ]?existent)\b', t):
        hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_neg_value_disappoint_lex(text):
    t = ' ' + text.lower() + ' '
    neg = {
        'not worth': 2.2, 'not worth the money': 2.5, 'waste of money': 2.5,
        'wasted money': 2.5, 'overpriced': 1.8, 'over priced': 1.8,
        'rip off': 2.2, 'ripped off': 2.2, 'poor value': 2.0,
        'not good value': 2.0, 'not as described': 2.0, 'not as advertised': 2.0,
        'misleading': 1.6, 'deceiving': 1.8, 'deceptive': 1.8,
        'expected much more': 1.8, 'expected more': 1.6,
        'not what we expected': 2.0, 'not what i expected': 2.0,
        'disappointing': 2.0, 'disappointed': 1.6, 'disappointment': 1.8,
        'let down': 2.0, 'letdown': 2.0, 'poor standard': 1.6,
        'not up to standard': 2.0, 'below standard': 1.8,
        'not a 4 star': 2.0, 'not 5 star': 1.8, 'not a 5 star': 2.0,
        'not luxury': 1.4, 'far from luxury': 2.0, 'cheap and nasty': 2.2
    }
    strong = ('not worth', 'not worth the money', 'waste of money', 'wasted money',
              'overpriced', 'over priced', 'rip off', 'ripped off', 'poor value',
              'not good value', 'not as described', 'not as advertised',
              'not what we expected', 'not what i expected', 'not up to standard',
              'below standard', 'not a 4 star', 'not 5 star', 'not a 5 star',
              'not luxury', 'far from luxury', 'cheap and nasty', 'let down', 'letdown')
    pos = {'worth every': 1.8, 'value for money': 1.8, 'great value': 1.8,
           'good value': 1.8, 'reasonably priced': 1.4, 'would return': 1.6,
           'will return': 1.6, 'will be back': 1.6, 'recommend': 1.2,
           'amazing': 1.2, 'excellent': 1.4, 'perfect': 1.4, 'loved': 1.2,
           'spotless': 1.4, 'best': 1.0, 'worth it': 1.0}
    ns = 0.0
    nh = 0
    has_strong = False
    for p, w in neg.items():
        c = t.count(' ' + p + ' ')
        if c > 0:
            nh += 1
            ns += w * c
            if p in strong:
                has_strong = True
    ps = 0.0
    for p, w in pos.items():
        ps += w * t.count(' ' + p + ' ')
    if has_strong and ns >= 1.8 and ns > ps:
        return 0
    if nh >= 2 and ns >= 2.6 and (ns - ps) >= 2.0:
        return 0
    return -1

def lf_neg_hygiene_wear_lex(text):
    t = ' ' + text.lower() + ' '
    neg = {
        'dirty': 2.0, 'filthy': 2.5, 'disgusting': 2.5, 'gross': 2.0,
        'unclean': 2.0, 'not clean': 2.0, 'unsanitary': 2.2,
        'stain': 1.4, 'stains': 1.6, 'stained': 1.6, 'mildew': 2.0,
        'smelly': 1.8, 'smell': 1.4, 'smells': 1.4, 'smelt': 1.4,
        'stink': 1.8, 'stinks': 1.6, 'stank': 1.6, 'odor': 1.6, 'odour': 1.6,
        'musty': 1.8, 'damp': 1.2, 'cockroach': 2.5, 'roaches': 2.5, 'ants': 1.6,
        'worn': 1.5, 'dated': 1.4, 'outdated': 1.4, 'shabby': 1.6,
        'run down': 1.8, 'run-down': 1.8, 'needs updating': 1.6,
        'needed updating': 1.8, 'needs a makeover': 1.6, 'looked tired': 1.6,
        'broken': 1.8, 'leaking': 1.6, 'leak': 1.2, 'rusty': 1.4,
        'peeling': 1.4, 'cracked': 1.2, 'out of order': 1.8, 'not working': 1.6,
        'no hot water': 1.8, 'torn': 1.4, 'uncomfortable': 1.0
    }
    pos = {'clean': 1.2, 'spotless': 1.6, 'comfortable': 1.0, 'friendly': 1.0,
           'great': 1.0, 'nice': 0.8, 'beautiful': 1.0, 'excellent': 1.2,
           'perfect': 1.0, 'helpful': 1.0}
    severe = ('filthy', 'disgusting', 'cockroach', 'roaches', 'unsanitary', 'mildew')
    ns = 0.0
    nh = 0
    sev = False
    for p, w in neg.items():
        c = t.count(' ' + p + ' ')
        if c > 0:
            nh += 1
            ns += w * c
            if p in severe:
                sev = True
    ps = 0.0
    for p, w in pos.items():
        ps += w * t.count(' ' + p + ' ')
    if sev and ns >= 2.2 and ns > ps:
        return 0
    if nh >= 2 and (ns - ps) >= 2.5:
        return 0
    return -1



def lf_neg_expectation_failure_lex(text):
    import re
    t = text.lower()
    expect = ['supposed to','confirmed','confirmation','promised','expected','told us','told me']
    severe = ['terrible','horrible','dirty','disappointing','worst','broken','worn','refused','unable','not worth','waste','overpriced','bad','poor']
    e = 0
    for w in expect:
        if w in t:
            e += 1
    s = 0
    for w in severe:
        s += t.count(w)
    if 'not bad' in t:
        s -= t.count('not bad')
    if s >= 2 or (e >= 1 and s >= 1):
        return 0
    return -1

def lf_neg_lexicon_final35_contrast(text):
    import re
    t = text.lower()
    neg = ['terrible','horrible','dirty','disappointing','disappointed','worst','broken','worn','refused','unable','not worth','waste of money','overpriced','rip off','poor','awful','unacceptable','not good','not clean','noisy','rude','unhelpful','outdated','tired','problem','problems','complaint','bad']
    pos = ['great','excellent','clean','friendly','helpful','comfortable','nice','good','loved','love','best','wonderful','amazing','perfect','recommend','spotless','beautiful','fantastic','enjoyed','pleasant']
    n = 0
    for w in neg:
        n += t.count(w)
    p = 0
    for w in pos:
        p += t.count(w)
    if 'not bad' in t:
        n -= t.count('not bad')
    tail = t[int(len(t)*0.65):]
    for w in neg:
        if w in tail:
            n += 1
    for w in pos:
        if w in tail:
            p += 1
    m = re.search(r'(but|however|unfortunately|sadly|overall)', t)
    if m:
        after = t[m.end():]
        for w in neg:
            if w in after:
                n += 1
        for w in pos:
            if w in after:
                p += 1
    if n >= 2 and n - p >= 2:
        return 0
    return -1

def lf_neg_booking_confirmation_pattern(text):
    import re
    t = text.lower()
    pat = r'double[- ]?booked|overbooked|no record of (our|my|the) reservation|lost (our|my|the) reservation|reservation (was|is|got) (lost|canceled|cancelled|wrong|not found|changed)|refused to (honor|accommodate|let us)|unable to (find|honor|accommodate)|told (us|me) (that )?(we|i) (had|did) not|not what (we|i) booked|moved (us|me) to (another|a different) hotel|confirmation (number|email) (was|is) (wrong|not|never)'
    if re.search(pat, t):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_balance_net, lf_neg_lexicon_balance_net, lf_neg_facility_failure_pattern, lf_neg_verdict_severe, lf_neg_lex_contrast_net, lf_neg_service_attitude_pattern, lf_neg_value_disappoint_lex, lf_neg_hygiene_wear_lex, lf_neg_expectation_failure_lex, lf_neg_lexicon_final35_contrast, lf_neg_booking_confirmation_pattern]
