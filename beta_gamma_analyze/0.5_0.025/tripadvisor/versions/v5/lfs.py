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
    neg_guard = re.compile(r"\b(?:horrible|worst|terrible|ashamed|let-down|letdown|disappointed|disappointing|not recommend|avoid|unfortunately|rude|bad experience|never again|overpriced|short fallings?|shortcoming)\b")
    if neg_guard.search(text):
        return ABSTAIN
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
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'awful', 'unfriendly', 'disappointed', 'not recommend', 'not impressed', 'unsafe', 'unpleasant', 'dreadful', 'dated', 'fading', 'rundown', 'exorbitant', 'stolen', 'theft', 'scam', 'beware', 'cheated', 'musty', 'mold', 'stink', 'leak']
    strong = ['stolen', 'theft', 'unsafe', 'dirty', 'filthy', 'disgusting', 'worst', 'terrible', 'horrible', 'rude', 'avoid', 'scam', 'cheated', 'beware', 'unacceptable', 'never again', 'not recommend', 'unhelpful', 'smell', 'musty', 'mold', 'stink', 'overpriced', 'exorbitant', 'not worth', 'awful']
    pos_pat = r"\b(?:" + "|".join(re.escape(w) for w in pos) + r")\b"
    neg_pat = r"\b(?:" + "|".join(re.escape(w) + r"(?:s|ed|ing|y|e)?" for w in neg) + r")\b"
    strong_pat = r"\b(?:" + "|".join(re.escape(w) + r"(?:s|ed|ing|y|e)?" for w in strong) + r")\b"
    neg_before = re.compile(r"(?:\b(?:not|no|never|hardly|barely|isn't|wasn't|aren't|weren't|don't|doesn't|didn't|can't|couldn't|wouldn't|n't)\s+(?:\w+\s+){0,3})$")
    p = 0
    n = 0
    for m in re.finditer(pos_pat, t):
        prefix = t[max(0, m.start() - 30):m.start()]
        if neg_before.search(prefix):
            n += 1
        else:
            p += 1
    n += len(re.findall(neg_pat, t))
    sc = len(re.findall(strong_pat, t))
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    n_tail = 0
    for m in re.finditer(pos_pat, tail):
        prefix = tail[max(0, m.start() - 30):m.start()]
        if neg_before.search(prefix):
            n_tail += 1
        else:
            p_tail += 1
    n_tail += len(re.findall(neg_pat, tail))
    score = p + p_tail * 2 - 2 * (n + n_tail * 2) - 2 * sc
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



def lf_neg_room_condition_lex(text):
    import re
    t = text.lower()
    terms = [r"\bdirty\b", r"\bfilthy\b", r"\bgrimy\b", r"\bstained\b", r"\bmold\b", r"\bmould\b", r"\bmildew\b", r"\bsmelled\b", r"\bstank\b", r"\bstink\b", r"\bodou?r\b", r"\bdamp\b", r"\bmusty\b", r"\bcockroach\w*\b", r"\broach\w*\b", r"\bbed ?bugs?\b", r"\bants\b", r"\bbroken\b", r"\bleak\w*\b", r"\bthreadbare\b", r"\bworn\b", r"\bdated\b", r"\brun down\b", r"\bshabby\b", r"\bunder construction\b", r"\bnoisy\b", r"\bthin walls\b", r"\bpaper thin walls\b", r"\boutdated\b", r"\brusted\b", r"\bpeeling\b", r"\bneeds renovation\b", r"\bneed(?:s|ed)? updating\b"]
    hits = 0
    hard = 0
    for p in terms:
        for m in re.finditer(p, t):
            start = m.start()
            end = m.end()
            prefix = t[max(0, start - 25):start]
            window = t[max(0, start - 40):min(len(t), end + 40)]
            if re.search(r"(?:\bno\b|\bnot\b|\bnever\b|\bwithout\b|\bfree of\b|n't)[^.]{0,18}$", prefix):
                continue
            if re.search(r"\b(?:review|reviews|comment|comments|report|reports)\b", window):
                continue
            if re.search(r"\b(?:despite|although|though|minor|small|little|bit|slightly|somewhat|only (?:problem|issue|downside))\b[^.]{0,20}$", prefix):
                continue
            hits += 1
            if re.search(r"(?:filthy|mold|mould|cockroach|roach|bed ?bugs?|stank|stink)", p):
                hard += 1
    if hard >= 1 or hits >= 2:
        return 0
    return -1

def lf_neg_tail_lex(text):
    import re
    t = text.lower()
    neg = [r"\bhorrible\b", r"\bterrible\b", r"\bdisappointing\b", r"\bworst\b", r"\bdirty\b", r"\bfilthy\b", r"\brude\b", r"\bunhelpful\b", r"\boverpriced\b", r"\bover-priced\b", r"\bwaste\b", r"\bmistake\b", r"\bnightmare\b", r"\bunacceptable\b", r"\bawful\b", r"\bpoor\b", r"\bmediocre\b", r"\bshabby\b", r"\boutdated\b", r"\bdeceiving\b", r"\bavoid\b", r"\bnever again\b", r"\bnot worth\b", r"\bnot clean\b", r"\bnot comfortable\b", r"\bnot recommended\b"]
    pos = [r"\bgreat\b", r"\bexcellent\b", r"\blovely\b", r"\bwonderful\b", r"\bbeautiful\b", r"\bclean\b", r"\bfriendly\b", r"\bhelpful\b", r"\bcomfortable\b", r"\bperfect\b", r"\bdelicious\b", r"\bamazing\b", r"\bfantastic\b", r"\bpleasant\b", r"\bconvenient\b", r"\benjoyed\b", r"\brecommend\b", r"\bgood value\b", r"\bexcellent value\b", r"\bnice\b", r"\bgood\b", r"\bbest\b"]
    neg_count = sum(len(re.findall(p, t)) for p in neg)
    pos_count = sum(len(re.findall(p, t)) for p in pos)
    tail = t[int(len(t) * 0.65):]
    tail_neg = sum(len(re.findall(p, tail)) for p in neg)
    tail_pos = sum(len(re.findall(p, tail)) for p in pos)
    score = (neg_count + tail_neg) - (pos_count + tail_pos)
    if (neg_count + tail_neg) >= 2 and score >= 2:
        return 0
    return -1

def lf_neg_negation_signals(text):
    import re
    t = text.lower()
    strong = [
        r"\b(?:do not|don't|would not|wouldn't|did not|didn't|will not|won't) (?:stay|book|recommend|return|go back)\b",
        r"\bnever (?:again|return|stay|book|go back)\b",
        r"\bn't recommend\b|\bnot recommended\b",
        r"\bnot worth\b",
        r"\bno (?:hot water|air conditioning|a/c|heating|shower|towels|internet|wifi|toiletries)\b",
        r"\bnot (?:very |so |that )?(?:clean|comfortable|friendly|helpful|impressed|happy|good|nice)\b",
        r"\bnot up to (?:the )?(?:standard|standards|expectations)\b",
        r"\bnothing (?:special|great|fancy|to write home about)\b",
        r"\b(?:lacked|missing|no) (?:hot water|air conditioning|heating|shower|towels)\b"
    ]
    weak = [
        r"\bunable to (?:get|obtain|sleep|use|access|resolve|find)\b",
        r"\bfailed to (?:fix|repair|clean|resolve|honor|provide|deliver)\b",
        r"\bn't (?:work|working|function)\b",
        r"\bno (?:help|attempt|apology|service|response)\b"
    ]
    pos = ['great', 'excellent', 'wonderful', 'fantastic', 'enjoyed', 'loved', 'perfect', 'amazing', 'lovely', 'recommend', 'best', 'clean', 'comfortable', 'friendly', 'helpful', 'worth', 'bliss', 'satisfied']
    pos_pat = r"\b(?:" + "|".join(re.escape(w) for w in pos) + r")\b"
    s = sum(len(re.findall(p, t)) for p in strong)
    w = sum(len(re.findall(p, t)) for p in weak)
    posc = len(re.findall(pos_pat, t))
    if s >= 2 and s * 2 > posc:
        return 0
    if s >= 1 and w >= 2 and s + w > posc:
        return 0
    if s >= 1 and posc == 0:
        return 0
    return -1



def lf_neg_value_money_lex(text):
    import re
    t = text.lower()
    cues = ["not worth","waste of money","waste money","rip off","rip-off","overpriced","poor value","money better","expected more","supposed to","did not get","charged","charge","expensive for","bad value","disappointed","disappointing","cheated","stolen","refund","complaint","unacceptable"]
    pos = ["great","good","worth it","excellent","reasonable","value for money","enjoyed","nice"]
    neg = 0
    for w in cues:
        neg += t.count(w)
    posc = 0
    for w in pos:
        posc += t.count(w)
    if neg >= 2 and neg > posc:
        return 0
    if any(w in t for w in ["not worth","waste of money","rip off","rip-off","money better","poor value","cheated"]):
        return 0
    return -1

def lf_neg_strong_dissatisfaction_lex(text):
    import re
    t = text.lower()
    negs = ["horrible","terrible","dirty","disappointing","disappointed","uncomfortable","broken","refused","worst","unacceptable","rude","filthy","dingy","stained","smelly","shabby","dated","awful","appalling","ignored","noisy"]
    poss = ["great","nice","good","excellent","friendly","helpful","clean","comfortable","enjoy","wonderful","amazing","perfect","loved","best"]
    idx = int(len(t) * 0.65)
    tail = t[idx:]
    neg = 0
    pos = 0
    for w in negs:
        neg += len(re.findall(r"\b" + w + r"\b", t))
        neg += len(re.findall(r"\b" + w + r"\b", tail))
    for w in poss:
        pos += len(re.findall(r"\b" + w + r"\b", t))
        pos += len(re.findall(r"\b" + w + r"\b", tail))
    if neg >= 2 and neg - pos >= 2:
        return 0
    return -1



def lf_neg_disappointment_net(text):
    import re
    t = text.lower()
    l = len(t)
    neg = ["disappointing", "disappointed", "disappointment", "unfortunately", "terrible", "horrible", "awful", "worst", "poor", "unacceptable", "let down", "letdown", "not worth", "waste of money", "waste of time", "never again", "avoid this", "not recommend", "would not stay", "wouldn't stay", "would not return", "not what", "dirty", "rude", "broken", "uncomfortable", "overpriced", "rip off", "complaint"]
    pos = ["great", "excellent", "wonderful", "perfect", "amazing", "best", "loved", "friendly", "helpful", "clean", "nice", "enjoyed", "pleasant", "beautiful", "fantastic", "superb", "comfortable"]
    n = 0.0
    p = 0.0
    for w in neg:
        for m in re.finditer(re.escape(w), t):
            n += 2.0 if m.start() > 0.65 * l else 1.0
    for w in pos:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if t[max(0, m.start() - 4):m.start()] == "not ":
                continue
            p += 1.0 if m.start() < 0.65 * l else 2.0
    if n >= 3.0 and n > p * 1.3:
        return 0
    return -1

def lf_neg_service_attitude_pat(text):
    import re
    t = text.lower()
    if re.search(r"\b(overall|in general|all in all|in summary)\s+(good|great|excellent|positive|splendid|wonderful|fantastic|enjoyable|pleasant|satisfactory)\b", t):
        if re.search(r"\b(worst|rude|unhelpful|unfriendly|dismissive)\s+(service|staff)\b", t):
            return 0
        if re.search(r"\b(service|staff)\s+(?:was|were|is|are)?\s*(?:worst|rude|unhelpful|unfriendly|dismissive)\b", t):
            return 0
        if re.search(r"\b(overcharged|billed twice|charged twice|double charged|hidden (charge|fee))\b", t):
            return 0
        if re.search(r"\b(never cleaned|never fixed|not cleaned)\b", t):
            return 0
        return -1
    if re.search(r"\b(staff|front desk|reception|management|manager|waiter|waitress|service)\s+(?:(?:was|were|is|are|seemed|felt|very|so|really|extremely|quite|too|always|completely|absolutely)\s+)?(rude|unhelpful|unfriendly|dismissive|indifferent|poor|terrible|horrible|awful|worst|appalling)\b", t):
        return 0
    if re.search(r"(?<!not )(?<!never )(?<!no )\b(rude|unhelpful|unfriendly|dismissive|indifferent|poor|terrible|horrible|awful|worst|appalling)\s+(staff|front desk|reception|management|manager|waiter|waitress|service)\b", t):
        return 0
    if re.search(r"\b(staff|front desk|reception|management|manager|waiter|waitress|service)[^.]{0,10}(not helpful|never helpful)\b", t):
        return 0
    if re.search(r"(?<!not )(?<!never )(?<!no )\b(worst|poor|terrible|awful|horrible|bad|rude|unhelpful)\s+(service|staff)\b", t):
        return 0
    if re.search(r"\b(ignored|overcharged|billed twice|charged twice|double charged)\b", t):
        return 0
    if re.search(r"(?<!no )(?<!without )(?<!never )(?<!not )\b(hidden|extra)\s+(charge|fee)\b", t):
        return 0
    if re.search(r"\b(not cleaned|never cleaned|never fixed|never came)\b", t):
        return 0
    if re.search(r"\b(no apology|did (not|n't) (apologize|help|fix|clean)|would (not|n't) (help|fix|clean|move us))\b", t):
        return 0
    if re.search(r"\b(staff|front desk|reception|management|manager|waiter|waitress|service|they|them)[^.]{0,60}\bdid (not|n't) care\b", t):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_room_condition_lex, lf_neg_tail_lex, lf_neg_negation_signals, lf_neg_value_money_lex, lf_neg_strong_dissatisfaction_lex, lf_neg_disappointment_net, lf_neg_service_attitude_pat]
