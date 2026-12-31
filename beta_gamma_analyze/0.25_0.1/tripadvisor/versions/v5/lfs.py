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
    t = text.lower().replace(chr(8217), chr(39)).replace(chr(96), chr(39))
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'recommended', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'smells', 'smelly', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'problems', 'complaint', 'complaints', 'unhelpful', 'unfriendly', 'awful', 'bad', 'unsafe', 'not recommend', "n't recommend", 'never recommend', 'not impressed', 'frustrating', 'frustrated', 'nasty', 'tired', 'worn', 'dated', 'outdated', 'mold', 'mildew', 'stink', 'leak', 'leaks', 'refund', 'nightmare', 'let-down', 'damp', 'cramped', 'not great', 'not good', 'not the best', 'just ok', 'just okay', 'could be better', 'hate', 'hated', 'disaster', 'disastrous', 'sick', 'ill', 'illness', 'vomiting', 'diarrhea', 'food poisoning', 'unwell', 'rip off', 'ripped off', 'rip-off']
    strong = ['not recommend', "n't recommend", 'never recommend', 'not worth', 'avoid', 'dirty', 'horrible', 'worst', 'terrible', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'filthy', 'nightmare', 'disaster', 'food poisoning', 'mold', 'mildew', 'smell', 'smells', 'smelly', 'outdated', 'stained', 'broken', 'not good', 'not great']
    neg_re = re.compile(r'(?:\b(?:not|never|no|hardly|cannot|isn|aren|wasn|weren|don|doesn|didn|wouldn|couldn|shouldn|far from|anything but|nowhere near)\b|\b(?:can|won|n)[^a-z]t\b)(?:\s+\w+){0,2}\s*$')
    segs = [(t, 1)]
    piv = None
    for m in re.finditer(r'\b(?:but|however|though|although|yet|unfortunately|sadly)\b', t):
        piv = m
    if piv is not None:
        segs.append((t[piv.end():], 4))
    p = 0
    n = 0
    strong_hit = 0
    for seg, wgt in segs:
        for w in pos:
            for m in re.finditer(r'\b' + re.escape(w) + r'\b', seg):
                ctx = seg[max(0, m.start() - 28):m.start()]
                if neg_re.search(ctx):
                    continue
                if w == 'friendly' and re.search(r'(?:environmental(?:ly)?|eco|user|kid|child|pet)[\s-]*$', ctx):
                    continue
                after = seg[m.end():m.end() + 18]
                if w in ('recommend', 'recommended') and re.search(r'\b(?:avoid\w*|against|not)\b', after):
                    continue
                p += wgt
        for w in neg:
            pat = r'\b' + re.escape(w) + (r'\w*' if w == 'avoid' else '') + r'\b'
            for m in re.finditer(pat, seg):
                ctx = seg[max(0, m.start() - 28):m.start()]
                is_neg_phrase = w.startswith('not ') or w.startswith('never ') or w.startswith('no ') or "n't" in w
                if not is_neg_phrase and neg_re.search(ctx):
                    continue
                wd = 2 if w in strong else 1
                if w in ('not recommend', "n't recommend", 'never recommend', 'not worth', 'avoid'):
                    wd = 3
                if wd > 1:
                    strong_hit += 1
                n += wgt * wd
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            ctx = tail[max(0, m.start() - 28):m.start()]
            if neg_re.search(ctx):
                continue
            if w == 'friendly' and re.search(r'(?:environmental(?:ly)?|eco|user|kid|child|pet)[\s-]*$', ctx):
                continue
            after = tail[m.end():m.end() + 18]
            if w in ('recommend', 'recommended') and re.search(r'\b(?:avoid\w*|against|not)\b', after):
                continue
            p += 2
    for w in neg:
        pat = r'\b' + re.escape(w) + (r'\w*' if w == 'avoid' else '') + r'\b'
        for m in re.finditer(pat, tail):
            ctx = tail[max(0, m.start() - 28):m.start()]
            is_neg_phrase = w.startswith('not ') or w.startswith('never ') or w.startswith('no ') or "n't" in w
            if not is_neg_phrase and neg_re.search(ctx):
                continue
            wd = 2 if w in strong else 1
            if w in ('not recommend', "n't recommend", 'never recommend', 'not worth', 'avoid'):
                wd = 3
            if wd > 1:
                strong_hit += 1
            n += 2 * wd
    if p < 3:
        return -1
    if p < n + 3:
        return -1
    if strong_hit > 0 and p < n + 5:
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



def lf_neg_lex_value_net(text):
    import re
    t = text.lower()
    strong = ["not worth", "waste of money", "rip off", "rip-off", "overpriced", "not recommend", "never stay", "avoid this hotel", "false advertising", "misleading", "deceiving", "deceptive", "waste time", "waste of time"]
    weak = ["disappointing", "disappointed", "expected better", "expected more", "poor value", "not good value", "not value for money", "bad value", "over priced", "over-priced", "expensive for what"]
    pos = ["worth it", "good value", "great value", "reasonable", "bargain", "excellent", "perfect", "loved", "love", "fantastic", "amazing", "great"]
    strong_hits = 0
    for p in strong:
        strong_hits += t.count(p)
    weak_hits = 0
    for p in weak:
        weak_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    tail = t[-max(200, len(t) // 3):]
    tail_strong = 0
    for p in strong:
        tail_strong += tail.count(p)
    tail_weak = 0
    for p in weak:
        tail_weak += tail.count(p)
    tail_pos = 0
    for p in pos:
        tail_pos += tail.count(p)
    score = strong_hits * 2 + weak_hits + tail_strong * 2 + tail_weak - pos_hits - tail_pos
    if strong_hits >= 1 and score >= 2:
        return 0
    if weak_hits >= 2 and score >= 2:
        return 0
    return -1

def lf_neg_lex_room_condition_net(text):
    import re
    t = text.lower()
    neg = ["tiny room", "small room", "rooms small", "cramped", "outdated", "dated", "worn", "tired", "shabby", "damp", "mold", "mould", "smelly", "stained", "broken", "leaking", "no hot water", "no air conditioning", "air conditioning not", "uncomfortable", "hard bed", "thin walls", "noisy", "jail cell", "bare", "dingy", "grimy", "dirty", "filthy", "musty", "old carpet", "soul-less", "soulless"]
    pos = ["clean", "spacious", "comfortable", "renovated", "updated", "modern", "nice room", "great room", "lovely room", "huge room", "good size"]
    neg_hits = 0
    for p in neg:
        neg_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    tail = t[-max(200, len(t) // 3):]
    tail_neg = 0
    for p in neg:
        tail_neg += tail.count(p)
    tail_pos = 0
    for p in pos:
        tail_pos += tail.count(p)
    score = neg_hits + tail_neg - pos_hits - tail_pos
    if neg_hits >= 2 and score >= 2:
        return 0
    return -1

def lf_neg_lex_service_attitude_net(text):
    import re
    t = text.lower()
    neg = ["rude", "unhelpful", "unfriendly", "indifferent", "ignored", "dismissed", "refused", "no attempt", "poor service", "bad service", "terrible service", "awful service", "inefficient", "incompetent", "lazy", "unpleasant", "hassle", "frustrating", "frustration", "not helpful", "no help", "lack of service", "unprofessional", "attitude"]
    pos = ["polite", "attentive", "welcoming", "accommodating", "went out of their way", "great service", "excellent service", "good service"]
    neg_hits = 0
    for p in neg:
        neg_hits += t.count(p)
    pos_hits = 0
    for p in pos:
        pos_hits += t.count(p)
    tail = t[-max(200, len(t) // 3):]
    tail_neg = 0
    for p in neg:
        tail_neg += tail.count(p)
    tail_pos = 0
    for p in pos:
        tail_pos += tail.count(p)
    score = neg_hits + tail_neg - pos_hits - tail_pos
    if neg_hits >= 2 and score >= 2:
        return 0
    return -1



def lf_neg_lex_noise_sleep_net(text):
    t = text.lower()
    neg = ["noisy", "noise", "woken by", "woke us", "couldn't sleep", "couldnt sleep", "could not sleep", "sleepless", "thin walls", "paper thin", "street noise", "sirens", "shouting", "loud music", "hard mattress", "lumpy", "uncomfortable", "no hot water", "cold water", "stink", "bad smell", "musty", "mold", "mildew", "damp", "stained", "dirty", "filthy", "cockroach", "broken", "leaking", "leak", "worst", "horrible", "disgusting", "awful", "terrible", "not clean", "not very clean"]
    pos = ["quiet", "peaceful", "slept well", "comfortable bed", "very clean", "spotless", "immaculate", "no noise"]
    n = 0
    p = 0
    for w in neg:
        n += t.count(w)
    for w in pos:
        p += t.count(w)
    if n >= 2 and n >= p + 2:
        return 0
    return -1

def lf_neg_reservation_admin(text):
    t = text.lower()
    anchor = ["reservation", "booking", "confirmation", "confirmed", "deposit", "prepaid", "advance", "reserved"]
    a = 0
    for w in anchor:
        a += t.count(w)
    neg = ["overcharged", "charged twice", "refused", "unable", "locked", "no record", "sold out", "double booked", "wrong room", "extra charge", "price charged", "lost our booking", "lost booking", "not honor", "did n't honor", "didnt honor", "no confirmation", "never confirmed", "wrong hotel", "supposed to be", "charged us"]
    n = 0
    for w in neg:
        n += t.count(w)
    if a >= 1 and n >= 2:
        return 0
    if t.count("reservation") >= 2 and n >= 1:
        return 0
    return -1

def lf_neg_verdict_tail(text):
    t = text.lower()
    strong = ["never again", "stay away", "avoid this", "save your money", "would not return", "would n't return", "wouldn't return", "wouldnt return", "won't be back", "wont be back", "not coming back", "would not recommend", "would n't recommend", "wouldn't recommend", "wouldnt recommend", "left disappointed", "very disappointed", "quite disappointed"]
    medium = ["not worth", "definitely not", "not again", "expected much more", "not what we hoped", "no better than", "unlikely return", "better off", "far better", "not a 4 star", "not 4 star", "not five star", "not 5 star"]
    pos = ["would return", "will return", "will be back", "would recommend", "will recommend", "loved it", "great stay", "highly recommend", "best hotel"]
    can_phrases = ["can't recommend", "cant recommend", "cannot recommend", "can not recommend"]
    strong_n = 0
    medium_n = 0
    p = 0
    for w in strong:
        strong_n += t.count(w)
    for w in medium:
        medium_n += t.count(w)
    raw_nr = t.count("not recommend") - t.count("cannot recommend") - t.count("can not recommend")
    if raw_nr > 0:
        medium_n += raw_nr
    for w in pos:
        p += t.count(w)
    for w in can_phrases:
        start = 0
        while True:
            idx = t.find(w, start)
            if idx == -1:
                break
            after = t[idx + len(w): idx + len(w) + 25]
            if ("enough" in after) or ("highly" in after) or ("more" in after):
                p += 1
            else:
                strong_n += 1
            start = idx + 1
    cut = int(len(t) * 0.6)
    tail = t[cut:]
    strong_tn = 0
    medium_tn = 0
    tp = 0
    for w in strong:
        strong_tn += tail.count(w)
    for w in medium:
        medium_tn += tail.count(w)
    raw_tnr = tail.count("not recommend") - tail.count("cannot recommend") - tail.count("can not recommend")
    if raw_tnr > 0:
        medium_tn += raw_tnr
    for w in pos:
        tp += tail.count(w)
    for w in can_phrases:
        start = 0
        while True:
            idx = tail.find(w, start)
            if idx == -1:
                break
            after = tail[idx + len(w): idx + len(w) + 25]
            if ("enough" in after) or ("highly" in after) or ("more" in after):
                tp += 1
            else:
                strong_tn += 1
            start = idx + 1
    score = 3 * strong_n + 3 * strong_tn + medium_n + medium_tn - (p + 2 * tp)
    if strong_n >= 1 and score >= 3:
        return 0
    if medium_n >= 2 and score >= 3:
        return 0
    return -1

def lf_neg_lex_staff_incompetent_net(text):
    t = text.lower()
    staff = ["staff", "reception", "desk", "service", "waiter", "waitress", "manager", "concierge", "employee", "bell boy", "front desk"]
    s = 0
    for w in staff:
        s += t.count(w)
    neg = ["amateur", "incompetent", "hopeless", "rude", "unhelpful", "not helpful", "n't helpful", "not friendly", "unfriendly", "ignored", "disinterested", "did n't know", "didn't know", "did not know", "no clue", "clueless", "poor service", "terrible service", "no service", "slow service", "indifferent", "unprofessional", "would n't help", "wouldn't help", "refused", "not willing"]
    pos = ["friendly staff", "very friendly", "very helpful", "helpful staff", "attentive", "courteous", "polite", "welcoming", "professional", "great staff", "lovely staff", "excellent staff"]
    n = 0
    p = 0
    for w in neg:
        n += t.count(w)
    for w in pos:
        p += t.count(w)
    if n >= 2 and n >= p + 2 and s >= 1:
        return 0
    return -1



def lf_neg_service_billing_lex_net(text):
    import re
    t = text.lower().replace("’", "'")
    t = t.replace('would not recommend', 'avoid').replace('not recommended', 'avoid').replace('not recommend', 'avoid')
    strong = ('rude','unhelpful','unprofessional','indifferent','dismissive','ignored','refused','denied','unable','locked','lied','stolen','theft','overcharged','charged twice','extra charge','no refund','no response','never responded','no reply','poor service','bad service','complaint','complained','locked out','avoid')
    weak = ('front desk','reception','manager','confirmation','confirmed','refund','hours','wait','waited')
    pos = ('friendly','helpful','courteous','professional','responsive','excellent','great','efficient','smooth','welcoming','accommodating','polite','kind','quick','easy','pleasant','recommend','best','perfect')
    sp = r'\b(?:' + '|'.join(strong) + r')\b'
    wp = r'\b(?:' + '|'.join(weak) + r')\b'
    pp = r'\b(?:' + '|'.join(pos) + r')\b'
    sh = re.findall(sp, t)
    wh = re.findall(wp, t)
    ph = re.findall(pp, t)
    if len(set(sh)) + len(set(wh)) < 2:
        return -1
    if len(sh) < 1 and len(set(wh)) < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    st = re.findall(sp, tail)
    wt = re.findall(wp, tail)
    pt = re.findall(pp, tail)
    score = 2 * len(sh) + len(wh) + 4 * len(st) + 2 * len(wt) - len(ph) - 2 * len(pt)
    if score >= 4:
        return 0
    return -1

def lf_neg_mediocre_underwhelming_net(text):
    import re
    t = text.lower().replace("’", "'")
    t = t.replace('not good', 'poor').replace('not great', 'poor').replace('no good', 'poor')
    med = ('average','mediocre','nothing special','expected more','not as expected','not what we expected','fell short','letdown','let down','underwhelmed','underwhelming','okay','just ok','just okay','basic','plain','dated','worn','poor','subpar','lacking','disappointing','disappointed','could be better','so so','so-so')
    pos = ('great','excellent','amazing','fantastic','best','wonderful','perfect','loved','beautiful','outstanding','superb','incredible','delightful','fabulous')
    mp = r'\b(?:' + '|'.join(med) + r')\b'
    pp = r'\b(?:' + '|'.join(pos) + r')\b'
    mh = re.findall(mp, t)
    ph = re.findall(pp, t)
    if len(set(mh)) < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    mt = re.findall(mp, tail)
    pt = re.findall(pp, tail)
    score = len(mh) + 2 * len(mt) - len(ph) - 2 * len(pt)
    if score >= 2:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_lex_value_net, lf_neg_lex_room_condition_net, lf_neg_lex_service_attitude_net, lf_neg_lex_noise_sleep_net, lf_neg_reservation_admin, lf_neg_verdict_tail, lf_neg_lex_staff_incompetent_net, lf_neg_service_billing_lex_net, lf_neg_mediocre_underwhelming_net]
