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



def lf_pos_tail_turnaround_net(text):
    t = text.lower()
    n = len(t)
    split = int(n * 0.65)
    head = t[:split]
    tail = t[split:]
    pos = ['excellent', 'wonderful', 'amazing', 'brilliant', 'fantastic', 'superb', 'masterpiece', 'gem', 'classic', 'outstanding', 'remarkable', 'impressive', 'captivating', 'compelling', 'riveting', 'gripping', 'memorable', 'delightful', 'charming', 'heartfelt', 'touching', 'moving', 'enjoyed', 'loved', 'favorite', 'recommend', 'worth watching', 'well worth', 'must see', 'must-see', 'great', 'good', 'perfect', 'best', 'beautiful', 'powerful', 'poignant', 'hilarious', 'funny', 'entertaining', 'clever', 'smart', 'solid', 'strong']
    neg = ['terrible', 'awful', 'horrible', 'dreadful', 'boring', 'dull', 'tedious', 'slow', 'worst', 'bad', 'poor', 'weak', 'stupid', 'ridiculous', 'pointless', 'waste', 'messy', 'disaster', 'fails', 'failure', 'disappointing', 'predictable', 'cliched', 'cheesy', 'lame', 'annoying', 'painful', 'incoherent', 'confusing', 'sloppy', 'wooden', 'flat']
    hp = tp = hn = tn = 0
    for w in pos:
        hp += head.count(w)
        tp += tail.count(w)
    for w in neg:
        hn += head.count(w)
        tn += tail.count(w)
    score = hp + 3 * tp - hn - 3 * tn
    if tp - tn >= 1 and tp >= 1 and score >= 3 and hp + tp >= 2:
        return 1
    return -1

def lf_pos_craft_emotion_lex(text):
    t = text.lower()
    n = len(t)
    split = int(n * 0.65)
    head = t[:split]
    tail = t[split:]
    pos = ['masterpiece', 'tour de force', 'phenomenal', 'sublime', 'exquisite', 'brilliant', 'dazzling', 'artful', 'poignant', 'heart-wrenching', 'heartwarming', 'touching', 'moving', 'hilarious', 'charming', 'delightful', 'memorable', 'unforgettable', 'captivating', 'riveting', 'compelling', 'superb', 'outstanding', 'remarkable', 'flawless', 'genius', 'triumph', 'breathtaking', 'stunning', 'beautiful', 'powerful', 'emotional', 'enjoyable', 'entertaining', 'excellent', 'wonderful', 'amazing', 'great', 'perfect', 'favorite']
    neg = ['terrible', 'awful', 'boring', 'dull', 'tedious', 'worst', 'bad', 'poor', 'stupid', 'ridiculous', 'pointless', 'waste', 'messy', 'disappointing', 'predictable', 'cheesy', 'lame', 'confusing', 'sloppy', 'wooden']
    hp = tp = hn = tn = 0
    for w in pos:
        hp += head.count(w)
        tp += tail.count(w)
    for w in neg:
        hn += head.count(w)
        tn += tail.count(w)
    score = hp + 2 * tp - hn - 2 * tn
    if hp + tp >= 2 and score >= 2 and tp - tn >= 0:
        return 1
    return -1

def lf_neg_disappoint_drag_lex(text):
    t = text.lower()
    n = len(t)
    split = int(n * 0.7)
    head = t[:split]
    tail = t[split:]
    neg = ['disappointing', 'disappointed', 'let down', 'letdown', 'not as good as', 'doesn t live up', 'didn t live up', 'falls flat', 'fell flat', 'fails to', 'failed to', 'couldn t wait for it to end', 'couldn t finish', 'fell asleep', 'boring', 'bored', 'dull', 'tedious', 'slow', 'dragged', 'dragging', 'overlong', 'too long', 'pointless', 'predictable', 'mediocre', 'forgettable', 'waste of time', 'wasted', 'not worth', 'never get back', 'should have skipped', 'lame', 'weak', 'cheesy']
    pos = ['great', 'excellent', 'wonderful', 'amazing', 'brilliant', 'enjoyed', 'loved', 'best', 'good', 'funny', 'entertaining', 'recommend', 'worth']
    hneg = tneg = hpos = tpos = 0
    for w in neg:
        hneg += head.count(w)
        tneg += tail.count(w)
    for w in pos:
        hpos += head.count(w)
        tpos += tail.count(w)
    score = hneg + 2 * tneg - hpos - 2 * tpos
    neg_total = hneg + tneg
    pos_total = hpos + tpos
    if neg_total >= 2 and score >= 2 and neg_total > pos_total:
        return 0
    return -1

def lf_neg_incoherent_mess_lex(text):
    t = text.lower()
    n = len(t)
    split = int(n * 0.65)
    head = t[:split]
    tail = t[split:]
    neg = ['incoherent', 'confusing', 'bewildered', 'bewildering', 'doesn t make sense', 'didn t make sense', 'nonsensical', 'plot holes', 'sloppy', 'bad storytelling', 'poor writing', 'bad writing', 'terrible script', 'bad script', 'weak script', 'wooden acting', 'bad acting', 'terrible acting', 'poor acting', 'bad direction', 'poor direction', 'terrible direction', 'cheap looking', 'amateurish', 'messy', 'disjointed', 'unfocused', 'half-baked', 'underdeveloped', 'contrived', 'absurd', 'ridiculous', 'baffling']
    pos = ['good', 'great', 'excellent', 'enjoyed', 'loved', 'funny', 'entertaining', 'recommend', 'worth', 'solid', 'decent']
    hneg = tneg = hpos = tpos = 0
    for w in neg:
        hneg += head.count(w)
        tneg += tail.count(w)
    for w in pos:
        hpos += head.count(w)
        tpos += tail.count(w)
    score = hneg + 2 * tneg - hpos - 2 * tpos
    neg_total = hneg + tneg
    pos_total = hpos + tpos
    if neg_total >= 2 and score >= 2 and neg_total > pos_total:
        return 0
    return -1

def lf_pos_critics_reversal(text):
    import re
    t = text.lower()
    patterns = [
        r'don.?t (?:listen|believe|trust) (?:to )?the critics',
        r'ignore the critics',
        r'not as bad as (?:the critics|most|people|everyone) say',
        r'not as bad as (?:it|they) (?:say|claim|think)',
        r'better than (?:its|the) reputation',
        r'better than (?:people|critics|most) say',
        r'underrated',
        r'hidden gem',
        r'overlooked gem',
        r'pleasantly surprised',
        r'surprisingly good',
        r'surprisingly (?:well|entertaining|funny|decent)',
        r'give (?:it|this) a (?:chance|shot)',
        r'don.?t be put off',
        r'don.?t let the (?:bad reviews|critics|title|cover) (?:fool|put off)',
        r'deserves? (?:more|better) (?:credit|recognition|attention)',
        r'worth (?:a|another) (?:look|watch|chance)',
        r'cult classic',
        r'(?:a|the) real (?:gem|treat)',
        r'much better than expected'
    ]
    hits = 0
    for p in patterns:
        if re.search(p, t):
            hits += 1
    if hits == 0:
        return -1
    pos_words = ['good', 'great', 'excellent', 'wonderful', 'enjoyable', 'entertaining', 'funny', 'decent', 'solid', 'worth', 'recommend', 'charming', 'classic', 'gem', 'pleasant', 'nice']
    pos_hits = 0
    for w in pos_words:
        if w in t:
            pos_hits += 1
    strong_neg = ['terrible', 'worst', 'awful', 'garbage', 'crap', 'horrible', 'dreadful', 'disaster']
    neg_hits = 0
    for w in strong_neg:
        if w in t:
            neg_hits += 1
    if pos_hits >= 1 and neg_hits < 2:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_lex_neg_net_long, lf_pos_craft_praise_tail, lf_lex_pos_net_long, lf_neg_warning_advice, lf_pos_concession_but_recommend, lf_pos_tail_turnaround_net, lf_pos_craft_emotion_lex, lf_neg_disappoint_drag_lex, lf_neg_incoherent_mess_lex, lf_pos_critics_reversal]
