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
    if not any(m.group(1) is None for m in re.finditer(pattern, text)):
        return ABSTAIN
    venue = re.compile(r"\b(?:restaurant|bar|cafe|trattoria|meal|breakfast|lunch|dinner|food|menu|tour|tours|excursion|museum|beach|shopping|exploring|sightseeing|touring|pub|club|spa)\b")
    neg = re.compile(
        r"\b(?:(?:not|n't|never|don't|wouldn't|won't)\s+(?:\w+\s+){0,2}(?:stay|recommend\w*|return\w*|again)"
        r"|stay away|avoid\s+(?:this\s+)?(?:hotel|resort|place)"
        r"|worst|terrible|awful|horrible|disgusting|nightmare|let[- ]?down|disappoint\w*"
        r"|(?:no|none|without)\s+(?:air|hot water|heat|water|electricity|wifi|internet|towels|toilet paper))\b"
    )
    for m in neg.finditer(text):
        frag = m.group(0)
        after = text[m.end(): m.end() + 40]
        before = text[max(0, m.start() - 30): m.start()]
        if re.search(r"\b(?:wait|hesitate)\b", frag):
            continue
        if re.search(r"\b(?:worst|terrible|awful|horrible|disgusting|nightmare|let[- ]?down)\b", frag) and re.search(r"\b(?:not|never|nothing|no|n't)\b", before[-15:]):
            continue
        if "recommend" in frag:
            if re.search(r"\b(?:enough|highl\w*|more)\b", after[:20]):
                continue
            clause = re.split(r"[.,;!?]", after)[0]
            if venue.search(clause):
                continue
        if "stay" in frag and re.search(r"\b(?:anywhere else|any other|elsewhere)\b", after[:25]):
            continue
        if "disappoint" in frag and re.search(r"\b(?:not|never|n't)\b", before[-20:]):
            continue
        return ABSTAIN
    return 1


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




def lf_pos_overall_lexicon(text):
    import re
    t = text.lower()
    strong = ["great value", "spotless", "excellent", "amazing", "fantastic", "perfect", "wonderful", "beautiful", "gorgeous", "loved", "best", "superb", "delightful", "luxurious", "plush", "gem", "top notch", "first class", "blown away", "great"]
    mild = ["good value", "lovely", "good", "nice", "comfortable", "clean", "friendly", "helpful", "courteous", "efficient", "convenient", "spacious", "quiet", "pleasant", "enjoyed", "value for money", "relaxing", "charming", "modern", "tidy", "well appointed", "well-appointed", "good deal", "fun"]
    neg = ["not great", "not good", "not clean", "not cleaned", "not comfortable", "not friendly", "not helpful", "not worth", "not recommend", "not as expected", "poor value", "bad value", "waste of money", "rip off", "hidden charge", "overcharged", "disappointed", "disappointing", "disappointment", "rude", "unhelpful", "dirty", "filthy", "moldy", "mouldy", "musty", "stained", "outdated", "broken", "noisy", "overpriced", "uncomfortable", "cramped", "worst", "terrible", "horrible", "awful", "unacceptable", "frustrating", "avoid", "never again", "poor service", "bad service", "beware"]
    strong_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(strong, key=len, reverse=True)) + r")\b")
    mild_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(mild, key=len, reverse=True)) + r")\b")
    neg_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in sorted(neg, key=len, reverse=True)) + r")\b")
    sc = len(strong_re.findall(t))
    mc = len(mild_re.findall(t))
    nc = len(neg_re.findall(t))
    if sc < 1 or (sc + mc) < 3:
        return -1
    if sc * 2 + mc - nc * 2.5 >= 3.0:
        return 1
    return -1

def lf_neg_overall_lexicon(text):
    import re
    t = text.lower()
    neg = ["would not recommend", "wouldn't recommend", "waste of money", "rip off", "not worth", "poor service", "bad service", "slow service", "hidden charge", "thin walls", "wrong room", "not cleaned", "not clean", "not comfortable", "not friendly", "not helpful", "not great", "not good", "never again", "disappointed", "disappointing", "disappointment", "unacceptable", "frustrating", "overpriced", "uncomfortable", "cramped", "neglected", "shabby", "indifferent", "unhelpful", "terrible", "horrible", "dirty", "filthy", "moldy", "mouldy", "musty", "stained", "outdated", "broken", "leaking", "noisy", "awful", "worst", "rude", "beware"]
    pos = ["good value", "great value", "well worth", "excellent", "wonderful", "amazing", "fantastic", "perfect", "beautiful", "comfortable", "friendly", "helpful", "courteous", "efficient", "convenient", "spacious", "spotless", "charming", "delightful", "pleasant", "recommend", "lovely", "great", "good", "nice", "clean", "quiet", "loved", "best", "enjoyed", "gem", "superb"]
    neg_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in sorted(neg, key=len, reverse=True)) + r")\b")
    pos_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(pos, key=len, reverse=True)) + r")\b")
    neg_total = len(neg_re.findall(t))
    if neg_total < 2:
        return -1
    pos_total = len(pos_re.findall(t))
    markers = ["but", "however", "unfortunately", "although", "though", "overall", "in summary", "bottom line", "all in all"]
    cut = 0
    for m in markers:
        idx = t.rfind(m)
        if idx > cut:
            cut = idx
    if cut < int(len(t) * 0.35):
        cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg_tail = len(neg_re.findall(tail))
    pos_tail = len(pos_re.findall(tail))
    neg_head = neg_total - neg_tail
    pos_head = pos_total - pos_tail
    score = (pos_head - neg_head) + 2 * (pos_tail - neg_tail)
    if score <= -2:
        return 0
    return -1

def lf_neg_value_service_phrase(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot worth (the |a |it\b|paying|spending|money)",
        r"\bwaste of (money|time|space)",
        r"\brip[ -]?off\b",
        r"(?<!not )\b(way |grossly |extremely |very )?overpriced\b",
        r"\b(poor|bad|terrible|awful|horrible|worst) (value|service)\b",
        r"\bnot (good|great) value\b",
        r"\bhidden (charges?|fees?|costs?)\b",
        r"\bnickel and dime\b",
        r"\b(rude|unhelpful|indifferent|unprofessional|arrogant) (staff|service|manager|front desk|reception|employee|employees)\b",
        r"\b(staff|service|manager|front desk|reception) (was|were|is|are)? ?(very |extremely |quite )?(rude|unhelpful|indifferent|unprofessional|arrogant|poor|terrible|awful|horrible)\b",
        r"\b(worst hotel|worst stay|worst experience|worst service)\b",
        r"\b(overcharged|double charged|hidden fee)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_dissatisfied_verdict(text):
    import re
    t = text.lower()
    strong = ["not what we expected", "not what i expected", "expected much more", "false advertising", "waste of money", "waste of time", "poor value", "bad value", "would not recommend", "wouldn't recommend", "do not recommend", "don't recommend", "would not stay", "wouldn't stay", "stay elsewhere", "look elsewhere", "save your money", "do not stay", "don't stay", "worst hotel", "worst stay", "worst experience", "bad experience", "let down", "letdown", "nightmare", "disappointed", "disappointing", "disappointment", "wanted to love", "hate to say", "sorry to say", "misleading", "ruined", "not worth", "rip off", "never again", "unacceptable", "frustrating", "rude", "unhelpful", "indifferent", "arrogant"]
    pos = ["excellent", "wonderful", "amazing", "fantastic", "perfect", "beautiful", "comfortable", "clean", "friendly", "helpful", "recommend", "lovely", "great", "good", "nice", "loved", "best", "enjoyed", "superb", "charming", "delightful"]
    strong_re = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in sorted(strong, key=len, reverse=True)) + r")\b")
    pos_re = re.compile(r"(?<!not )(?<!n't )\b(?:" + "|".join(re.escape(w) for w in sorted(pos, key=len, reverse=True)) + r")\b")
    strong_total = len(strong_re.findall(t))
    if strong_total < 1:
        return -1
    cut = int(len(t) * 0.60)
    tail = t[cut:]
    strong_tail = len(strong_re.findall(tail))
    pos_total = len(pos_re.findall(t))
    pos_tail = len(pos_re.findall(tail))
    pos_head = pos_total - pos_tail
    strong_head = strong_total - strong_tail
    score = (pos_head - strong_head) + 2 * (pos_tail - strong_tail)
    if (strong_tail >= 1 or strong_total >= 2) and score <= -1:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_overall_lexicon, lf_neg_overall_lexicon, lf_neg_value_service_phrase, lf_neg_dissatisfied_verdict]
