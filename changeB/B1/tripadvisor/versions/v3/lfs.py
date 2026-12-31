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




def lf_pos_lexicon_net(text):
    import re

    t = text.lower().replace("’", "'").replace("`", "'")
    t = re.sub(r"n't", " not", t)
    for a, b in (("wasnt", "was not"), ("werent", "were not"), ("didnt", "did not"), ("dont", "do not"), ("isnt", "is not"), ("arent", "are not"), ("couldnt", "could not"), ("wouldnt", "would not")):
        t = t.replace(a, b)

    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disappointed', 'disappointment', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'smelly', 'noisy', 'noise', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'misleading', 'bugs', 'bug', 'paper-thin', 'awoken', 'unaccommodating', 'not recommend', 'not return', 'not impressed', 'not pleasant', 'no excuse', 'unfortunately', 'fail', 'failure', 'refund', 'ridiculous']

    p = 0
    for w in pos:
        rw = re.escape(w)
        total = len(re.findall(r"\b" + rw + r"\b", t))
        if total:
            negated = len(re.findall(r"\b(?:not|never|no|hardly)(?:\s+\w+){0,2}\s+" + rw + r"\b", t))
            p += max(0, total - negated)

    n = 0
    for w in neg:
        rw = re.escape(w)
        if w.startswith("not ") or w.startswith("no ") or w.startswith("never "):
            n += len(re.findall(r"\b" + rw + r"\b", t))
        else:
            total = len(re.findall(r"\b" + rw + r"\b", t))
            if total:
                negated = len(re.findall(r"\b(?:not|never|no|hardly)(?:\s+\w+){0,2}\s+" + rw + r"\b", t))
                n += max(0, total - negated)

    if p < 2:
        return ABSTAIN

    tail = t[int(len(t) * 0.65):]
    p_tail = 0
    for w in pos:
        rw = re.escape(w)
        total = len(re.findall(r"\b" + rw + r"\b", tail))
        if total:
            negated = len(re.findall(r"\b(?:not|never|no|hardly)(?:\s+\w+){0,2}\s+" + rw + r"\b", tail))
            p_tail += max(0, total - negated)

    n_tail = 0
    for w in neg:
        rw = re.escape(w)
        if w.startswith("not ") or w.startswith("no ") or w.startswith("never "):
            n_tail += len(re.findall(r"\b" + rw + r"\b", tail))
        else:
            total = len(re.findall(r"\b" + rw + r"\b", tail))
            if total:
                negated = len(re.findall(r"\b(?:not|never|no|hardly)(?:\s+\w+){0,2}\s+" + rw + r"\b", tail))
                n_tail += max(0, total - negated)

    score = p + p_tail * 2 - (n + n_tail * 2)
    if score >= 3:
        return 1
    return ABSTAIN

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net]
