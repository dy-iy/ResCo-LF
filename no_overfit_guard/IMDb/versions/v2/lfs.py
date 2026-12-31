"""IMDb 冷启动规则。使用明确的影片评价和推荐信号。"""

ABSTAIN = -1


def lf_positive_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|brilliant|fantastic|superb|outstanding)\s+(?:movie|film|cinema)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_enjoyment(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\bi (?:really |absolutely |thoroughly )?(?:loved|enjoyed) (?:this|the) (?:movie|film)\b"
        r"|\bi (?:really |absolutely )?loved (?:every minute|every moment) of (?:it|this film)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_negative_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|dreadful|boring|disappointing)\s+(?:movie|film|cinema)\b"
        r"|\b(?:this|the) (?:movie|film) (?:is|was) (?:just |really |very )?"
        r"(?:terrible|awful|dreadful|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_waste(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:waste of (?:my |your |the )?(?:time|money)|worst (?:movie|film)|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:avoid this (?:movie|film)|not worth (?:watching|seeing)|"
        r"i hated (?:this|the) (?:movie|film)|would not recommend (?:this|the) (?:movie|film)|"
        r"(?:do not|don't) (?:watch|see) (?:this|the) (?:movie|film))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_lex_neg_net_long(text):
    import re
    t = text.lower()
    neg = ['bad', 'worst', 'awful', 'boring', 'stupid', 'waste', 'terrible', 'horrible', 'ridiculous', 'crap', 'dull', 'poor', 'pointless', 'disappointing', 'mess', 'fails', 'annoying', 'tedious', 'predictable', 'lame', 'weak', 'uninspired', 'trash', 'disaster', 'pathetic', 'forgettable', 'mediocre', 'sloppy', 'contrived']
    pos = ['good', 'great', 'excellent', 'wonderful', 'brilliant', 'superb', 'amazing', 'enjoyable', 'entertaining', 'recommend', 'love', 'best', 'classic', 'beautiful', 'interesting', 'fun', 'clever', 'moving', 'powerful', 'perfect', 'favorite', 'enjoyed']
    n = 0
    p = 0
    for w in neg:
        n += len(re.findall(r'\b' + w + r'\b', t))
    for w in pos:
        p += len(re.findall(r'\b' + w + r'\b', t))
    if n + p < 4:
        return -1
    tail = t[int(len(t) * 0.65):]
    tn = 0
    tp = 0
    for w in neg:
        tn += len(re.findall(r'\b' + w + r'\b', tail))
    for w in pos:
        tp += len(re.findall(r'\b' + w + r'\b', tail))
    if (n + 2 * tn) >= (p + 2 * tp) + 2 and n >= 2:
        return 0
    return -1

def lf_pos_craft_praise_tail(text):
    t = text.lower()
    pos = ['well written', 'well-written', 'well acted', 'well-acted', 'great acting', 'excellent acting', 'great performance', 'excellent performance', 'beautifully shot', 'great direction', 'strong cast', 'great cast', 'highly recommend', 'worth watching', 'must see', 'one of the best', 'loved it', 'loved this', 'real gem', 'rare gem', 'masterpiece', 'brilliant film', 'great film', 'excellent film', 'wonderful film', 'superb film', 'enjoyable film', 'fantastic film']
    neg = ['bad acting', 'poorly written', 'bad script', 'bad writing', 'waste of', 'worst film', 'worst movie', 'terrible film', 'boring film', 'dull film', 'awful film']
    p = 0
    n = 0
    for w in pos:
        p += t.count(w)
    for w in neg:
        n += t.count(w)
    if p == 0:
        return -1
    tail = t[int(len(t) * 0.6):]
    tp = 0
    tn = 0
    for w in pos:
        tp += tail.count(w)
    for w in neg:
        tn += tail.count(w)
    if (p + 2 * tp) >= (n + 2 * tn) + 2:
        return 1
    return -1

def lf_lex_pos_net_long(text):
    import re
    t = text.lower()
    pos = ['excellent', 'wonderful', 'brilliant', 'superb', 'amazing', 'outstanding', 'captivating', 'compelling', 'engaging', 'memorable', 'beautiful', 'touching', 'heartwarming', 'hilarious', 'thrilling', 'clever', 'original', 'impressive', 'masterpiece', 'gem', 'enjoyable', 'entertaining', 'recommend', 'loved', 'favorite', 'perfect', 'flawless', 'delightful']
    neg = ['bad', 'worst', 'awful', 'boring', 'stupid', 'waste', 'terrible', 'horrible', 'ridiculous', 'dull', 'poor', 'pointless', 'disappointing', 'mess', 'fails', 'annoying', 'tedious', 'predictable', 'lame', 'weak', 'trash', 'disaster', 'pathetic']
    p = 0
    n = 0
    for w in pos:
        p += len(re.findall(r'\b' + w + r'\b', t))
    for w in neg:
        n += len(re.findall(r'\b' + w + r'\b', t))
    if p + n < 4:
        return -1
    tail = t[int(len(t) * 0.65):]
    tp = 0
    tn = 0
    for w in pos:
        tp += len(re.findall(r'\b' + w + r'\b', tail))
    for w in neg:
        tn += len(re.findall(r'\b' + w + r'\b', tail))
    if (p + 2 * tp) >= (n + 2 * tn) + 2 and p >= 2:
        return 1
    return -1

def lf_neg_warning_advice(text):
    import re
    t = text.lower()
    pats = [r'don\s*t\s+waste', r'save\s+your\s+(money|time|cash)', r'stay\s+(clear|away)', r'avoid\s+(this|it|the film|the movie)', r'not\s+worth\s+(watching|renting|buying|your|the|a)', r'worst\s+(movie|film|thing|one)', r'skip\s+(it|this)', r'(would|could)\s+not\s+recommend', r'cannot\s+recommend', r'waste\s+of\s+(time|money|film|life|talent)', r'do\s+yourself\s+a\s+favor\s+and\s+(avoid|skip)', r'stay\s+away\s+from']
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1

def lf_pos_concession_but_recommend(text):
    t = text.lower()
    pos = ['highly recommend', 'worth watching', 'really good', 'really enjoyed', 'loved it', 'loved this', 'a lot of fun', 'i recommend', 'must see', 'one of the best', 'well worth', 'great film', 'excellent film', 'very good', 'really liked', 'enjoyed it', 'good film', 'great movie', 'wonderful movie', 'brilliant film']
    neg = ['not worth', 'would not recommend', 'don t waste', 'waste of', 'bad film', 'worst film', 'worst movie', 'awful film', 'terrible film', 'horrible film']
    markers = ['but', 'however', 'still', 'yet', 'though', 'although']
    pos_idx = -1
    for m in markers:
        i = t.rfind(m)
        if i > pos_idx:
            pos_idx = i
    if pos_idx == -1:
        return -1
    seg = t[pos_idx:pos_idx + 250]
    p = 0
    n = 0
    for w in pos:
        p += seg.count(w)
    for w in neg:
        n += seg.count(w)
    if p >= 1 and n == 0:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_lex_neg_net_long, lf_pos_craft_praise_tail, lf_lex_pos_net_long, lf_neg_warning_advice, lf_pos_concession_but_recommend]
