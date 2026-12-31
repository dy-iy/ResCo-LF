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




def lf_pos_net_tail(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland","stinker","cheated","regret","avoid","skip","pretentious"]
    negator = re.compile(r"\b(?:not|never|no|hardly|barely|isn't|wasn't|aren't|weren't|don't|didn't|doesn't|can't|cannot|won't|wouldn't)\b(?:\s+\w+){0,2}\s*$")
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 30):m.start()]
            if negator.search(pre):
                score -= 2
            else:
                pos_c += 1
                score += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 30):m.start()]
            if negator.search(pre):
                score += 1
            else:
                neg_c += 1
                score -= 1
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', tail):
            pre = tail[max(0, m.start() - 30):m.start()]
            if negator.search(pre):
                score -= 1
            else:
                score += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', tail):
            pre = tail[max(0, m.start() - 30):m.start()]
            if negator.search(pre):
                score += 1
            else:
                score -= 2
    verdicts = [r"\bnot\s+(?:too|that|very)\s+good\b", r"\bnot\s+funny\b", r"\bnot\s+worth\b", r"\bwaste\s+of\s+(?:my\s+|your\s+)?time\b", r"\bwould\s+not\s+recommend\b", r"\bdo\s+not\s+recommend\b", r"\bdon't\s+recommend\b", r"\bpass\s+on\s+this\b", r"\bsave\s+it\s+for\b", r"\bleft\s+me\s+feeling\s+cheated\b"]
    for p in verdicts:
        for m in re.finditer(p, tail):
            pre = tail[max(0, m.start() - 12):m.start()]
            if not re.search(r"\bnot\s+(?:a\s+)?$", pre):
                score -= 3
    if score >= 4 and pos_c >= 4 and pos_c > neg_c + 1:
        return 1
    return ABSTAIN

def lf_neg_net_tail(text):
    import re
    t = text.lower()
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","solid","powerful","memorable","nice","good"]
    neg_c = 0
    pos_c = 0
    score = 0
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            n_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score += c - 2 * n_neg
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            p_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in neg:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    if score >= 4 and neg_c >= 4 and neg_c > pos_c:
        return 0
    return -1

def lf_neg_verdict_phrase(text):
    import re
    t = text.lower()
    pats = ["not worth (?:watching|seeing|your time|the time)","save your (?:money|time)","don.?t bother","do not bother","stay away","avoid (?:this|it)","skip (?:this|it)","waste of (?:time|money)","one of the worst","complete waste","utter waste","total waste","not worth it","would not recommend","wouldn.?t recommend","cannot recommend","can.?t recommend","do not recommend","don.?t recommend","not recommend","never watch again","wouldn.?t watch again"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_contrast_conclusion(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:but|however|although|though|unfortunately|sadly|yet|overall|in the end|all in all|bottom line)\b', t):
        return -1
    neg = ["disappointing","disappointed","letdown","fails","failed","waste","boring","dull","bad","poor","weak","mess","predictable","forgettable","mediocre","uninspired","lifeless","flat","wooden","contrived","ridiculous","stupid","annoying","tedious","pointless"]
    pos = ["great","excellent","wonderful","amazing","brilliant","good","enjoyable","enjoyed","love","loved","best","beautiful","fun","interesting","compelling","impressive","solid","memorable","recommend","worth"]
    tail = t[int(len(t) * 0.55):]
    tn = 0
    for w in neg:
        tn += len(re.findall(r'\b' + w + r'\b', tail))
    tp = 0
    for w in pos:
        tp += len(re.findall(r'\b' + w + r'\b', tail))
    if tn >= 2 and tn - tp >= 2:
        return 0
    return -1

def lf_pos_verdict_phrase(text):
    import re
    t = text.lower()
    pats = ["worth (?:watching|seeing|your time|the time)","must see","a must see","must watch","a must watch","don.?t miss","do not miss","one of the best","loved it","loved this","loved every minute","enjoyed every minute","had a great time","a real gem","hidden gem","pleasantly surprised","blown away","highly recommend","strongly recommend","definitely recommend","well worth"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_quality_balance(text):
    import re
    t = text.lower()
    if len(t) < 300:
        return -1
    pos = ["excellent","amazing","wonderful","brilliant","great","perfect","superb","fantastic","enjoyable","entertaining","loved","favorite","best","engaging","compelling","moving","charming","hilarious","impressive","solid","delightful","beautiful","memorable"]
    neg = ["boring","dull","tedious","pointless","bad","awful","terrible","worst","stupid","ridiculous","waste","disappointing","poor","weak","mess","lame"]
    split = int(len(t) * 0.65)
    body = t[:split]
    tail = t[split:]
    pb = sum(len(re.findall(r"\b" + w + r"\b", body)) for w in pos)
    nb = sum(len(re.findall(r"\b" + w + r"\b", body)) for w in neg)
    pt = sum(len(re.findall(r"\b" + w + r"\b", tail)) for w in pos)
    nt = sum(len(re.findall(r"\b" + w + r"\b", tail)) for w in neg)
    total_pos = pb + pt
    score = (pb - nb) + 2 * (pt - nt)
    if total_pos >= 2 and score >= 2.5:
        return 1
    return -1

def lf_neg_subtle_balance(text):
    import re
    t = text.lower()
    if len(t) < 300:
        return -1
    neg = ["boring","dull","tedious","pointless","predictable","ridiculous","stupid","awful","terrible","poor","bad","mess","waste","disappointing","lame","annoying","contrived","weak","flat","fails","failed","unfunny","silly","cheap","slow"]
    pos = ["good","great","excellent","amazing","wonderful","brilliant","enjoyable","entertaining","love","loved","favorite","best","perfect","fun","nice","interesting","impressive"]
    split = int(len(t) * 0.65)
    body = t[:split]
    tail = t[split:]
    nb = sum(len(re.findall(r"\b" + w + r"\b", body)) for w in neg)
    pb = sum(len(re.findall(r"\b" + w + r"\b", body)) for w in pos)
    nt = sum(len(re.findall(r"\b" + w + r"\b", tail)) for w in neg)
    pt = sum(len(re.findall(r"\b" + w + r"\b", tail)) for w in pos)
    total_neg = nb + nt
    score = (nb - pb) + 2 * (nt - pt)
    if total_neg >= 2 and score >= 3:
        return 0
    return -1

def lf_neg_density_verdict(text):
    import re
    t = text.lower()
    if len(t) < 250:
        return -1
    strong_neg = ["awful","terrible","horrible","worst","garbage","crap","waste","stupid","ridiculous","boring","dull","painful","mess","disaster","failure","disappointing","laughable","predictable","pointless","tedious","pathetic","atrocious","fails","failed","poorly"]
    pos_words = ["excellent","amazing","wonderful","brilliant","great","perfect","superb","fantastic","enjoyable","entertaining","loved","favorite"]
    neg = sum(len(re.findall(r"\b" + w + r"\b", t)) for w in strong_neg)
    pos = sum(len(re.findall(r"\b" + w + r"\b", t)) for w in pos_words)
    if neg >= 3 and neg >= 2 * pos:
        return 0
    return -1

def lf_neg_avoid_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\b(avoid|skip|stay away from|steer clear of)\s+(this|it|the (film|movie|sequel|remake))\b",
        r"\b(don'?t|do not|never)\s+(waste|bother|watch|rent|see)\b",
        r"\bnot worth\s+(watching|seeing|renting|your time|the time|a (look|rent|watch))\b",
        r"\b(waste|wasted)\s+(of\s+)?(my|your|two|2|an?|the)\s*(hours?|time|money|life|film|movie)?\b",
        r"\bwaste\s+(time|money)\b",
        r"\b(can'?t|couldn'?t|wouldn'?t)\s+recommend\b",
        r"\b(i|would|do)\s+(not|n't)\s+recommend\b",
        r"\bwarned?\s+(you|you\s+all)\b",
        r"\bsave\s+(your|the)\s+(time|money)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_pos_quality_balance, lf_neg_subtle_balance, lf_neg_density_verdict, lf_neg_avoid_pattern]
