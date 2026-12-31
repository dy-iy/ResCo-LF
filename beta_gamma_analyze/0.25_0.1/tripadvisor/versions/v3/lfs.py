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
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'smells', 'smelly', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'problems', 'complaint', 'complaints', 'unhelpful', 'unfriendly', 'awful', 'bad', 'unsafe', 'not recommend', 'never recommend', 'not impressed', 'frustrating', 'frustrated']
    neg_re = re.compile(r'(?:\b(?:not|never|no|hardly|cannot|isn|aren|wasn|weren|don|doesn|didn|wouldn|couldn|shouldn)\b|\b(?:can|won|n)[^a-z]t\b)(?:\s+\w+){0,2}\s*$')
    p = 0
    n = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ctx = t[max(0, m.start() - 28):m.start()]
            if neg_re.search(ctx):
                continue
            if w == 'friendly' and re.search(r'(?:environmental(?:ly)?|eco|user|kid|child|pet)[\s-]*$', ctx):
                continue
            p += 1
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            ctx = t[max(0, m.start() - 28):m.start()]
            if neg_re.search(ctx):
                continue
            n += 1
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    n_tail = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            ctx = tail[max(0, m.start() - 28):m.start()]
            if neg_re.search(ctx):
                continue
            if w == 'friendly' and re.search(r'(?:environmental(?:ly)?|eco|user|kid|child|pet)[\s-]*$', ctx):
                continue
            p_tail += 1
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            ctx = tail[max(0, m.start() - 28):m.start()]
            if neg_re.search(ctx):
                continue
            n_tail += 1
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

LFS = [lf_positive_hotel_headline, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_lex_value_net, lf_neg_lex_room_condition_net, lf_neg_lex_service_attitude_net]
