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
    t = text.lower().replace('’', chr(39))
    if re.search(r'\b(?:not recommend|never again|worst|terrible|horrible|disgusting|dirty|unacceptable|avoid this|bad experience|let-down|not good|no hot water|no air|broken|did not work|didn.?t work|not working)\b', t):
        return -1
    pattern = r'\b((?:not|never|hardly|n.?t|wasn.?t|weren.?t)(?:\s+\w+){0,2}\s+)?(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b'
    if any(m.group(1) is None for m in re.finditer(pattern, t)):
        return 1
    return -1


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




def lf_positive_tail_balance(text):
    import re
    t = text.lower()
    pos = ['great', 'excellent', 'wonderful', 'loved', 'perfect', 'amazing', 'fantastic', 'enjoyed', 'recommend', 'best', 'beautiful', 'paradise', 'relaxing', 'happy', 'pleasant', 'worth', 'will return', 'would return', 'highly recommend']
    neg = ['worst', 'terrible', 'horrible', 'dirty', 'disappointing', 'disappointed', 'rude', 'broken', 'uncomfortable', 'not recommend', 'never again', 'avoid', 'bad experience', 'waste', 'refused', 'unacceptable', 'misleading', 'nightmare']
    tail = t[int(len(t) * 0.5):]
    pos_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in pos)
    neg_all = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in neg)
    pos_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in pos)
    neg_tail = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', tail)) for p in neg)
    if (pos_tail >= 2 and pos_tail > neg_tail and pos_all > neg_all) or (pos_all >= 3 and pos_all >= neg_all * 1.5):
        return 1
    return -1

def lf_negative_net_sentiment(text):
    import re
    t = text.lower()
    neg = ['worst', 'terrible', 'horrible', 'disgusting', 'dirty', 'filthy', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'unacceptable', 'misleading', 'rude', 'dump', 'nightmare', 'not recommend', 'never again', 'stay away', 'avoid this', 'bad experience', 'poor service', 'waste of money', 'ripped off', 'refused', 'locked', 'unable', 'not worth', 'overpriced', 'smelled', 'smells', 'stank', 'mold', 'stained', 'outdated', 'worn', 'unhelpful', 'unfriendly', 'no hot water', 'no air conditioning', 'not working', 'did not work', 'could not sleep', 'noisy', 'shabby', 'gross', 'nasty', 'sucked']
    pos = ['great', 'excellent', 'best', 'wonderful', 'loved', 'perfect', 'beautiful', 'clean', 'comfortable', 'friendly', 'helpful', 'amazing', 'fantastic', 'enjoyed', 'recommend', 'worth', 'spacious', 'convenient', 'delicious', 'lovely', 'nice', 'good', 'pleasant', 'relaxing', 'paradise']
    neg_count = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in neg)
    pos_count = sum(len(re.findall(r'\b' + re.escape(p) + r'\b', t)) for p in pos)
    if neg_count >= 2 and neg_count >= pos_count * 0.75:
        return 0
    return -1

def lf_negative_service_value(text):
    import re
    t = text.lower()
    p = r'\b(?:rude|unhelpful|unfriendly|incompetent|unaccommodating|indifferent|ignored|refused|overcharged|ripped off|waste of money|not worth (?:the|it|price|money)|poor service|bad service|worst service|terrible service|hidden charges|misleading website|not as advertised|false advertising|no apology|never again|avoid this (?:hotel|resort|place)|stay away|would not recommend|do not recommend|not recommend (?:this|the) (?:hotel|resort|place))\b'
    if re.search(p, t):
        return 0
    return -1

def lf_negative_facility_issue(text):
    import re
    t = text.lower()
    p1 = r'\b(?:no hot water|no water|no air conditioning|air conditioning (?:did not|didn.?t|was not|wasn.?t|not) ?(?:work|working)?|a/?c (?:did not|didn.?t|not) work|(?:shower|toilet|bathroom|bed|room|door|window|tv|television|fridge|refrigerator|light|lights|lamp|phone|elevator|lift)\b.{0,35}\b(?:broken|dirty|filthy|stained|smelled|stank|leaked|leaking|moldy|mouldy|uncomfortable|unusable|not working|did not work|didn.?t work|worn out|outdated|falling apart))'
    p2 = r'\b(?:broken|dirty|filthy|stained|uncomfortable|unusable|outdated|worn)\b.{0,25}\b(?:room|bed|bathroom|shower|toilet|air conditioning|a/c)\b'
    if re.search(p1, t) or re.search(p2, t):
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_positive_tail_balance, lf_negative_net_sentiment, lf_negative_service_value, lf_negative_facility_issue]
