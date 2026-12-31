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
    text = text.lower().replace("’", "'").replace("__ç_é_", "'")
    if re.search(r"\b(?:worst|terrible|horrible|disgusting|filthy|rude|awful|dreadful|unacceptable|nightmare|broken|stay away|never again|not recommend|n't recommend|do not stay)\b", text):
        return ABSTAIN
    pattern = (
        r"\b((?:not|never|hardly|n't|wasn't|weren't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b"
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




def lf_pos_quality_lexicon_balance(text):
    import re
    t = text.lower()
    pos = ["great location","good location","excellent","wonderful","perfect","clean","comfortable","friendly","helpful","beautiful","amazing","lovely","fantastic","spacious","delicious","relaxing","enjoyed","loved","best","highly recommend","pleasant","quiet","modern","immaculate","great value"]
    neg = ["dirty","disappointing","terrible","horrible","worst","rude","unhelpful","broken","uncomfortable","noisy","overpriced","not worth","unacceptable","filthy","mold","complaint","misleading"]
    turns = r"\b(?:but|however|unfortunately|yet|though|although|overall|sadly)\b"
    parts = re.split(turns, t)
    total = 0
    pc = 0
    nc = 0
    for i, p in enumerate(parts):
        weight = 2 if i > 0 else 1
        for w in pos:
            n = len(re.findall(r"\b" + re.escape(w) + r"\b", p))
            if n > 0:
                pc += n
                total += weight * n
        for w in neg:
            n = len(re.findall(r"\b" + re.escape(w) + r"\b", p))
            if n > 0:
                nc += n
                total -= weight * n
    if pc >= 3 and total >= 4 and pc >= nc + 2:
        return 1
    return -1

def lf_neg_tail_conclusion_lex(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.6):]
    neg = ["disappointed","disappointing","disappointment","worst","terrible","horrible","awful","poor","unacceptable","dirty","rude","unhelpful","noisy","overpriced","not recommend","never again","waste","complaint","broken","outdated","worn","uncomfortable","not worth","nothing special","no water","not working"]
    pos = ["great","excellent","wonderful","perfect","beautiful","comfortable","clean","friendly","helpful","amazing","loved","enjoyed","nice","pleasant","recommended"]
    nc = 0
    pc = 0
    for w in neg:
        nc += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in pos:
        pc += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    if nc >= 2 and nc >= pc + 2:
        return 0
    return -1

def lf_neg_strong_rejection_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"would\s*(?:n't|not)\s*recommend",
        r"would\s*never\s*(?:stay|return|recommend)",
        r"never\s*(?:again|stay(?:ing)?\s*(?:here|there))",
        r"do\s*(?:n't|not)\s*(?:stay|recommend|book)",
        r"worst\s+(?:hotel|stay|vacation|holiday|experience|trip)",
        r"waste\s+of\s+money",
        r"not\s+worth\s+(?:the|it|a)",
        r"far\s+from\s+(?:what|as)\s+(?:advertised|described|expected)",
        r"totally\s+unacceptable",
        r"misleading\s+(?:website|photos|pictures|description|advert)",
        r"(?:dirty|filthy|disgusting)\s+(?:room|rooms|hotel|bathroom|bed|linen|towels)",
        r"(?:rude|unhelpful|unfriendly)\s+(?:staff|service|reception|employees)",
        r"not\s+as\s+(?:advertised|described|pictured)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_value_clean_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:dirty|filthy|worst|terrible|horrible|disgusting|unacceptable|rude|misleading)\b", t):
        return -1
    good = [
        r"\b(?:good|great|excellent|fantastic|amazing)\s+value\b",
        r"\bvalue\s+for\s+money\b",
        r"\bworth\s+(?:the\s+money|every\s+penny|the\s+price)\b",
        r"\breasonably\s+priced\b",
        r"\bclean\s+(?:and|&)\s+comfortable\b",
        r"\bcomfortable\s+(?:and|&)\s+clean\b",
        r"\bclean,\s+comfortable\b",
        r"\bclean\s+(?:and|&)\s+spacious\b",
        r"\bcomfortable\s+room\b",
        r"\bcomfortable\s+bed\b"
    ]
    for p in good:
        if re.search(p, t):
            return 1
    return -1



def lf_neg_mixed_tail_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    cut = int(len(t) * 0.6)
    neg = ["seen better days", "needs updating", "needs renovation", "tired", "worn", "dated", "noise", "noisy", "could hear", "thin walls", "paper thin", "musty", "smell", "smelled", "not what we", "not what i", "disappoint", "mediocre", "average at best", "nothing special", "overpriced", "not worth", "would not stay", "wouldn't stay", "never again", "not recommend", "think twice", "rude", "unhelpful", "ignored", "refused", "complaint", "complained", "cramped", "uncomfortable", "poor", "bland", "lacking"]
    pos = ["great", "nice", "good", "lovely", "beautiful", "fabulous", "helpful", "friendly", "clean", "excellent", "enjoyed", "wonderful", "perfect"]
    neg_w = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            neg_w += 2 if m.start() >= cut else 1
    pos_w = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            c = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(not|n't|never|no)\s+$", c):
                continue
            pos_w += 1
    if neg_w >= 3 and neg_w >= pos_w + 1:
        return 0
    return -1

def lf_neg_broad_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    cut = int(len(t) * 0.65)
    neg = ["horrible", "dirty", "terrible", "worst", "broken", "uncomfortable", "disappointing", "disappointed", "disgusting", "filthy", "rude", "overpriced", "unacceptable", "musty", "noisy", "faded", "worn", "dated", "smelly", "stained", "leaking", "not worth", "mediocre", "unpleasant", "frustrating", "annoying", "letdown", "waste of money", "poor", "lacking"]
    pos = ["great", "excellent", "clean", "helpful", "friendly", "wonderful", "lovely", "perfect", "comfortable", "spacious", "delicious", "beautiful", "recommend", "enjoyed", "charming", "spotless", "nice", "good", "amazing"]
    neg_w = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            neg_w += 2 if m.start() >= cut else 1
    pos_w = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            c = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(not|n't|never|no)\s+$", c):
                continue
            pos_w += 2 if m.start() >= cut else 1
    if neg_w >= 2 and neg_w >= pos_w + 2:
        return 0
    return -1

def lf_pos_experience_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 60:
        return -1
    cut = int(len(t) * 0.6)
    pos = ["great", "excellent", "clean", "helpful", "friendly", "wonderful", "lovely", "perfect", "comfortable", "spacious", "delicious", "beautiful", "recommend", "enjoyed", "charming", "spotless", "convenient", "relaxing", "accommodating", "attentive", "pleasant", "superb", "amazing", "fabulous", "worth", "impressed", "peaceful", "gorgeous", "tastefully"]
    neg = ["dirty", "rude", "terrible", "horrible", "worst", "broken", "disappointing", "disappointed", "unacceptable", "disgusting", "overpriced", "noisy", "uncomfortable", "musty", "filthy", "smelly", "stained", "leaking"]
    pos_w = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            c = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(not|n't|never|no)\s+$", c):
                continue
            pos_w += 2 if m.start() >= cut else 1
    neg_w = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            neg_w += 2 if m.start() >= cut else 1
    if pos_w >= 3 and pos_w >= neg_w + 3:
        return 1
    return -1

def lf_neg_facility_service_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(never again|never stay again|would not stay again|wouldn't stay again|would not recommend|wouldn't recommend|do not recommend|won't be back|will not be back|not returning)", t):
        return 0
    fails = 0
    for p in ["did not work", "didn't work", "not working", "out of order", "no hot water", "no water pressure", "leaking", "broken", "blocked", "not clean", "noisy", "could hear", "musty", "smell of smoke", "smoking room", "stained", "rude", "unhelpful", "no apology", "refused"]:
        if re.search(r"\b" + re.escape(p) + r"\b", t):
            fails += 1
    if fails >= 2:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_quality_lexicon_balance, lf_neg_tail_conclusion_lex, lf_neg_strong_rejection_pattern, lf_pos_value_clean_pattern, lf_neg_mixed_tail_lexbal, lf_neg_broad_lexbal, lf_pos_experience_lexbal, lf_neg_facility_service_pattern]
