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
    neg_cue = re.compile(r"\b(?:worst|terrible|horrible|awful|dreadful|rude|unfriendly|disappoint\w*|unimpressed|not impressed|never again|not recommend|not worth|mediocre|would not|wouldn't|won't|not stay|not return)\b")
    for m in re.finditer(pattern, text):
        if m.group(1) is not None or m.group(2) is not None:
            continue
        start = text.rfind('.', 0, m.start())
        left = start + 1 if start != -1 else 0
        end = text.find('.', m.end())
        end = end if end != -1 else len(text)
        if neg_cue.search(text[left:end]):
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
    t = text.lower().replace('’', "'")
    t = re.sub(r'\bbest\s+western\b', ' ', t)
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'bad', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'not recommend', 'not return', 'not returning', 'would not recommend', "wouldn't recommend", 'would not stay', "wouldn't stay", 'no hot water', 'not clean', 'not helpful', 'dated', 'outdated', 'worn', 'tired', 'need updated', 'needs updating', 'needs update']
    strong = ['worst', 'horrible', 'terrible', 'awful', 'disgusting', 'unacceptable', 'never again', 'not recommend', 'unfriendly', 'unhelpful', 'not return']
    pord = sorted(pos, key=len, reverse=True)
    nord = sorted(neg, key=len, reverse=True)
    negtail = r"(?:\b(?:not|no|never|hardly|barely)\b|n't)(?:\s+\w+){0,2}\s+"
    negpos = re.compile(negtail + r'(?:' + '|'.join(re.escape(w) for w in pord) + r')\b')
    negneg = re.compile(r"(?:\b(?:not|no|never|without|hardly)\b|n't)(?:\s+\w+){0,1}\s+(?:" + '|'.join(re.escape(w) for w in nord) + r')\b')
    pc = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in pos)
    nc = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in neg)
    sc = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', t)) for w in strong)
    np_ = len(negpos.findall(t))
    nn_ = len(negneg.findall(t))
    p = pc - np_
    if p < 0:
        p = 0
    n = nc - nn_
    if n < 0:
        n = 0
    n = n + sc + np_
    if p < 2:
        return ABSTAIN
    if n >= 1 and (p - n) <= 1:
        return ABSTAIN
    if sc >= 1 and (p - n) <= 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.65):]
    pt = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in pos)
    nt = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in neg)
    st = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', tail)) for w in strong)
    npt = len(negpos.findall(tail))
    nnt = len(negneg.findall(tail))
    p_tail = pt - npt
    if p_tail < 0:
        p_tail = 0
    n_tail = nt - nnt
    if n_tail < 0:
        n_tail = 0
    n_tail = n_tail + st + npt
    score = p + p_tail * 2 - 2 * (n + n_tail * 2)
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



def lf_neg_lexicon_tail(text):
    t = text.lower()
    neg = ('horrible','dirty','filthy','disgusting','disappointing','disappointed','terrible','worst','awful','rude','unacceptable','overpriced','over-priced','rip off','rip-off','waste of money','not worth','poor value','poor service','not clean','unclean','stale','damp','mold','mould','broken','noisy','uncomfortable','not recommend','would not stay','never again','not return','avoid this hotel','soul-less','soulless','jail cell','jail cells')
    pos = ('great','excellent','wonderful','perfect','lovely','nice','helpful','friendly','comfortable','spacious','beautiful','amazing','best','good value','enjoyed','fantastic','superb','convenient','pleasant','impressed','ideal','spotless')
    neg_n = 0
    for w in neg:
        neg_n += t.count(w)
    pos_n = 0
    for w in pos:
        pos_n += t.count(w)
    tail = t[int(len(t) * 0.65):]
    tail_neg = 0
    for w in neg:
        tail_neg += tail.count(w)
    tail_pos = 0
    for w in pos:
        tail_pos += tail.count(w)
    ns = neg_n + 2 * tail_neg
    ps = pos_n + 2 * tail_pos
    if tail_neg >= 1 and neg_n >= 2 and ns >= 4 and ns * 10 >= ps * 12:
        return 0
    return -1

def lf_neg_hygiene_quality(text):
    import re
    t = text.lower()
    strong = ('filthy','disgusting','cockroach','cockroaches','roach','bedbug','bedbugs','mold','mould','mildew','stained','stains','unclean','no hot water','no air conditioning','no a/c','broken air')
    neg = ('dirty','dusty','smelly','stink','odor','odour','damp','musty','run-down','rundown','shabby','dingy','worn','damaged','not clean','poorly cleaned','hair in','grimy','grubby','unsanitary')
    strong_n = 0
    for w in strong:
        strong_n += t.count(w)
    neg_n = 0
    for w in neg:
        neg_n += t.count(w)
    p = t.replace('not clean',' ').replace("n't clean",' ').replace('not very clean',' ')
    pos_n = len(re.findall(r'\bclean\b|\bspotless\b|\bhygienic\b|\bfresh\b|\bcomfortable\b|\bmodern\b|\brenovated\b|\bupdated\b|\bspacious\b', p))
    if strong_n >= 1 and (strong_n + neg_n) >= pos_n:
        return 0
    if neg_n >= 2 and neg_n * 5 >= pos_n * 4:
        return 0
    return -1

def lf_neg_value_expectation(text):
    t = text.lower()
    strong = ('not worth','waste of money','waste money','rip off','rip-off','overpriced','over-priced','poor value','bad value','not 4 star','not 5 star','not four star','not five star','does not warrant','not up to standard','not up to the standard','below standard','expected more','expected better','not recommend',"wouldn't recommend",'would not stay',"wouldn't stay",'never stay','never again','do not stay',"don't stay",'not return',"won't return",'stay elsewhere','find another hotel')
    moderate = ('disappointing','disappointed','poor','bad experience','substandard','underwhelmed','let down')
    hits = 0
    for p in strong:
        hits += t.count(p)
    mod = 0
    for w in moderate:
        mod += t.count(w)
    if hits >= 1 and (hits + mod) >= 2:
        return 0
    if mod >= 2 and (t.count('room') + t.count('hotel')) >= 1:
        return 0
    return -1



def lf_neg_staff_attitude_lex(text):
    import re
    t = text.lower().replace('’', "'")
    if len(t) < 80:
        return -1
    terms = ['rude', 'unhelpful', 'incompetent', 'amateur', 'hopeless', 'clueless', 'dismissive', 'condescending', 'arrogant', 'surly', 'unfriendly', 'unprofessional', 'indifferent', 'no apology', 'never apologised', 'never apologized', 'shouted at', 'yelled at', 'laughed at', 'refused to', 'refused our', 'ignored us', 'ignored our', 'treated us like', "couldn't care less", 'could not care less', "didn't care", "did n't care", 'no one cared', 'not helpful', "n't helpful", 'poor service', 'bad service', 'terrible service', 'worst service', 'horrible service', 'slow service', 'no service', 'attitude problem', 'bad attitude', 'abrupt', 'appalling', 'unwilling', 'unwelcoming', 'disrespectful', 'had no idea', "didn't know", "did n't know", "couldn't help", 'could not help', 'not interested']
    mod = ['asked to speak', 'spoke to the manager', 'complained to', 'told us to', 'not our problem', 'never came', 'took forever', 'no help', 'no one answered', "didn't answer", 'no response', 'not respond', 'shrug', 'dismissed', 'ignored', "manager didn't", "manager did n't", 'manager did not']
    hits = 0
    for w in terms:
        if w.startswith("n't"):
            pat = re.escape(w) + r'(?!\w)'
        else:
            pat = r'(?<!\w)' + re.escape(w) + r'(?!\w)'
        ok = False
        for m in re.finditer(pat, t):
            pre = t[max(0, m.start() - 30):m.start()]
            if re.search(r"(?:\b(?:not|never|no|hardly|barely)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
                continue
            ok = True
            break
        if ok:
            hits += 1
    if re.search(r'\bpatroniz(?:ing|e)\b', t):
        if not re.search(r'\bpatroniz(?:ing|e)\s+(?:the|this|that|our|their|a|an)?\s*(?:hotel|restaurant|bar|place|establishment|business|shop|store|resort)\b', t):
            hits += 1
    m_hits = 0
    for w in mod:
        if w.startswith("n't"):
            pat = re.escape(w) + r'(?!\w)'
        else:
            pat = r'(?<!\w)' + re.escape(w) + r'(?!\w)'
        if re.search(pat, t):
            m_hits += 1
    if hits >= 1:
        return 0
    if m_hits >= 3:
        return 0
    return -1

def lf_neg_theft_pattern(text):
    import re
    t = text.lower().replace('’', "'")
    if len(t) < 40:
        return -1
    theft = ['stolen', 'theft', 'robbed', 'burgled', 'burglary', 'break in to our room', 'break-in', 'missing from our room', 'missing from the room', 'taken from our room', 'safe was broken', 'valuables missing', 'money missing', 'items missing']
    hit = False
    for w in theft:
        if re.search(r'(?<!\w)' + re.escape(w) + r'(?!\w)', t):
            hit = True
            break
    if not hit and 'police' in t and any(x in t for x in ['luggage', 'passport', 'belongings', 'wallet', 'cameras']):
        hit = True
    if not hit and any(x in t for x in ['absolute nightmare', 'fled the hotel', 'fled the place', 'nightmare from start']):
        hit = True
    if hit:
        neg = ['not recommend', 'would not recommend', "wouldn't recommend", 'never again', 'avoid', 'nightmare', 'ruined', 'unsafe', 'terrible', 'worst', 'awful', 'disgusting', 'dirty', 'unhelpful', 'poor', 'complaint', 'no apology']
        pos = ['would recommend', 'highly recommend', 'definitely stay', 'would stay again', 'recommend this hotel', 'recommend hotel', 'lovely time', 'fantastic trip', 'overall recommend', 'loved the hotel', 'love this hotel']
        if any(p in t for p in pos) and not any(n in t for n in neg):
            return -1
        return 0
    if 'beware' in t and any(x in t for x in ['scam', 'fraud', 'stolen', 'theft', 'robbed', 'pickpocket', 'pickpockets']):
        return 0
    return -1

def lf_neg_overall_lexnet(text):
    t = text.lower()
    n = len(t)
    if n < 80:
        return -1
    phrases = ['n\u0027t worth', 'not worth', 'n\u0027t recommend', 'not recommend', 'n\u0027t good', 'not good', 'n\u0027t nice', 'not nice', 'n\u0027t clean', 'not clean', 'n\u0027t great', 'not great', 'n\u0027t happy', 'not happy', 'n\u0027t helpful', 'not helpful', 'n\u0027t friendly', 'not friendly', 'n\u0027t comfortable', 'not comfortable', 'n\u0027t impressed', 'not impressed', 'n\u0027t satisfied', 'not satisfied', 'n\u0027t acceptable', 'not acceptable', 'n\u0027t as expected', 'not as expected', 'n\u0027t as described', 'not as described', 'never again', 'steer clear', 'do not stay', 'no hot water', 'not up to', 'not value', 'avoid this', 'avoid the hotel']
    neg_ph = 0
    for p in phrases:
        c = t.count(p)
        if c:
            neg_ph += c
            t = t.replace(p, ' ')
    neg_terms = [('terrible', 3), ('awful', 3), ('horrible', 3), ('horrendous', 3), ('nightmare', 3), ('disappoint', 2), ('worst', 3), ('disgusting', 3), ('filthy', 2), ('dirty', 2), ('uncomfortable', 2), ('broken', 2), ('unhelpful', 2), ('rude', 2), ('refused', 2), ('incompetent', 2), ('unacceptable', 2), ('overpriced', 2), ('shabby', 2), ('outdated', 2), ('stink', 2), ('stank', 2), ('smelled', 2), ('stolen', 3), ('theft', 3), ('complain', 2), ('unprofessional', 2), ('unsafe', 2), ('dangerous', 2), ('noisy', 2), ('cramped', 2), ('smoky', 2), ('stained', 2), ('leaking', 2), ('waste', 2), ('poor', 1), ('bad', 1), ('avoid', 1)]
    pos_terms = [('great', 2), ('excellent', 3), ('wonderful', 3), ('amazing', 2), ('fabulous', 2), ('fantastic', 2), ('lovely', 2), ('perfect', 2), ('beautiful', 2), ('clean', 1), ('comfortable', 2), ('friendly', 2), ('helpful', 2), ('best', 2), ('superb', 2), ('delightful', 2), ('spotless', 2), ('pleasant', 2), ('enjoyable', 2), ('impressive', 2), ('loved', 1), ('gorgeous', 2), ('ideal', 2), ('worth', 1), ('recommend', 1), ('enjoyed', 1), ('good', 1), ('nice', 1)]
    tail = t[int(n * 0.6):]
    neg_s = 3.0 * neg_ph
    pos_s = 0.0
    neg_t = 0.0
    pos_t = 0.0
    hits = 1 if neg_ph > 0 else 0
    for w, wt in neg_terms:
        c = t.count(w)
        if c:
            neg_s += c * wt
            hits += 1
        ct = tail.count(w)
        if ct:
            neg_t += ct * wt
    for w, wt in pos_terms:
        c = t.count(w)
        if c:
            pos_s += c * wt
        ct = tail.count(w)
        if ct:
            pos_t += ct * wt
    net_neg = neg_s + neg_t
    net_pos = pos_s + pos_t
    if hits >= 3 and (net_neg - net_pos) >= 5 and net_neg >= net_pos * 1.2:
        return 0
    return -1

def lf_neg_contrast_tail_net(text):
    t = text.lower()
    n = len(t)
    if n < 150:
        return -1
    marks = ['however', ' but ', 'unfortunately', 'although', 'though ', 'overall', 'in the end', 'bottom line', 'the problem', 'downside', 'only issue', 'let down', 'shame ', 'apart from', 'on the other hand', 'that said', 'nevertheless', 'sadly']
    idx = -1
    for m in marks:
        i = t.rfind(m)
        if i > idx:
            idx = i
    if idx < 0:
        idx = int(n * 0.65)
    seg = t[idx:]
    if len(seg) < 60:
        seg = t[int(n * 0.65):]
    for ph in ('no real complaints', 'no complaints', 'no complaint', 'only complaint', 'only issue', 'no problem', 'not a problem', 'nothing to complain', 'no issues'):
        seg = seg.replace(ph, ' ')
    neg = [('terrible', 3), ('awful', 3), ('horrible', 3), ('horrendous', 3), ('nightmare', 3), ('disappoint', 2), ('worst', 3), ('disgusting', 3), ('dirty', 2), ('filthy', 2), ('uncomfortable', 2), ('broken', 2), ('unhelpful', 2), ('rude', 2), ('refused', 2), ('incompetent', 2), ('amateur', 2), ('hopeless', 2), ('unacceptable', 2), ('overpriced', 2), ('not worth', 3), ('n\'t worth', 3), ('not recommend', 3), ('n\'t recommend', 3), ('never again', 3), ('waste', 2), ('avoid', 2), ('poor', 1), ('bad', 1), ('problem', 1), ('complaint', 1), ('complain', 1), ('noisy', 2), ('shabby', 2), ('outdated', 2), ('no apology', 2), ('stolen', 3), ('expensive', 1)]
    pos = [('great', 2), ('excellent', 3), ('wonderful', 3), ('amazing', 2), ('fabulous', 2), ('fantastic', 2), ('lovely', 2), ('perfect', 2), ('beautiful', 2), ('clean', 1), ('comfortable', 2), ('friendly', 2), ('helpful', 2), ('best', 2), ('superb', 2), ('spotless', 2), ('pleasant', 2), ('enjoyable', 2), ('loved', 1), ('gorgeous', 2), ('ideal', 2), ('recommend', 1), ('good', 1), ('nice', 1), ('worth', 1), ('awesome', 2), ('incredible', 2), (' love ', 2), ('love,', 2), ('value', 1)]
    hits = 0
    neg_s = 0.0
    pos_s = 0.0
    for w, wt in neg:
        c = seg.count(w)
        if c:
            hits += 1
            neg_s += c * wt
    for w, wt in pos:
        c = seg.count(w)
        if c:
            pos_s += c * wt
    full_pos_s = 0.0
    for w, wt in pos:
        full_pos_s += t.count(w) * wt
    diff = neg_s - pos_s
    if full_pos_s >= 6 and diff < 6:
        return -1
    if ('overall good' in t or 'overall very good' in t or 'overall great' in t or 'overall excellent' in t) and diff < 6:
        return -1
    if hits >= 2 and diff >= 4:
        return 0
    return -1



def lf_neg_booking_dispute_struct(text):
    t = text.lower()
    booking = ['booking', 'booked', 'reservation', 'reserved', 'confirmation', 'confirmed', 'overbook', 'double book', 'double-book']
    problem = ['refused', 'denied', 'unable', 'not honor', 'not honour', 'not honored', 'not honoured', 'problem', 'disappointed', 'disappointing', 'inconvenience', 'wrong room', 'single room double', 'no room', 'not available', 'shifted', 'transferred', 'moved us', 'untrustworthy', 'misled', 'never again', 'would not stay', 'did not stay', 'not stay', 'complaint', 'overbooked', 'not what', 'supposed']
    booking_hits = 0
    problem_hits = 0
    for w in booking:
        booking_hits += t.count(w)
    for w in problem:
        problem_hits += t.count(w)
    if 'no problem' in t:
        problem_hits -= t.count('no problem')
    if ('overbook' in t) and booking_hits >= 1 and problem_hits >= 1:
        return 0
    if booking_hits >= 1 and problem_hits >= 2:
        return 0
    if booking_hits >= 2 and problem_hits >= 1 and ('disappoint' in t or 'refus' in t or 'unable' in t):
        return 0
    return -1

def lf_neg_room_value_ledger(text):
    t = text.lower()
    room_neg = ['small', 'tiny', 'cramped', 'dirty', 'filthy', 'stained', 'mold', 'mould', 'smell', 'smelly', 'damp', 'dated', 'worn', 'old', 'broken', 'leak', 'leaking', 'noisy', 'noise', 'thin wall', 'hard bed', 'uncomfortable', 'lumpy', 'no hot water', 'cold water', 'poor', 'bad']
    value_neg = ['overpriced', 'expensive', 'not worth', 'waste of money', 'rip off', 'ripped off', 'poor value', 'expected', 'supposed', 'disappointing', 'disappointed', 'underwhelming', 'not as pictured', 'misrepresented', 'bad deal', 'bad value']
    pos_room = ['clean', 'comfortable', 'spacious', 'nice', 'good', 'great', 'lovely', 'quiet', 'modern', 'updated', 'beautiful', 'perfect', 'excellent', 'wonderful', 'amazing']
    neg_hits = 0
    pos_hits = 0
    value_hits = 0
    for w in room_neg:
        neg_hits += t.count(w)
    for w in value_neg:
        c = t.count(w)
        value_hits += c
        neg_hits += c
    for w in pos_room:
        pos_hits += t.count(w)
    if value_hits >= 2 and neg_hits >= 3 and neg_hits > pos_hits * 0.9:
        return 0
    if neg_hits >= 3 and neg_hits > pos_hits * 1.3:
        return 0
    if ('not worth' in t or 'waste of money' in t or 'overpriced' in t) and neg_hits >= 2 and neg_hits >= pos_hits:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_lexicon_tail, lf_neg_hygiene_quality, lf_neg_value_expectation, lf_neg_staff_attitude_lex, lf_neg_theft_pattern, lf_neg_overall_lexnet, lf_neg_contrast_tail_net, lf_neg_booking_dispute_struct, lf_neg_room_value_ledger]
