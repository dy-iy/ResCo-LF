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
    t = text.lower().replace("’", "'")
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'not recommend', 'not return', 'not stay', 'no hot water', 'not clean', 'not helpful']
    strong = ['worst', 'horrible', 'terrible', 'awful', 'disgusting', 'unacceptable', 'never again', 'not recommend', 'unfriendly', 'unhelpful', 'not return']
    ordered = sorted(pos, key=len, reverse=True)
    negpos = re.compile(r"\b(?:not|no|never|hardly|barely|isn't|wasn't|weren't|aren't|didn't|don't|doesn't|couldn't|wouldn't|can't|won't)\s+(?:\w+\s+){0,2}(?:" + "|".join(re.escape(w) for w in ordered) + r")\b")
    p = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in pos)
    p = max(p - len(negpos.findall(t)), 0)
    n = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in neg) + sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in strong)
    if p < 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in pos)
    p_tail = max(p_tail - len(negpos.findall(tail)), 0)
    n_tail = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in neg) + sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in strong)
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

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_lexicon_tail, lf_neg_hygiene_quality, lf_neg_value_expectation]
