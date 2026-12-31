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
    t = text.lower()
    pos = ['great','excellent','wonderful','amazing','brilliant','superb','perfect','enjoyable','enjoyed','love','loved','favorite','best','beautiful','touching','charming','fun','funny','interesting','compelling','masterpiece','recommend','worth','impressive','delightful','memorable','entertaining','engaging','refreshing','satisfying','moving','heartwarming','clever','solid','powerful','captivating','fascinating','gem','nice','good']
    neg = ['worst','awful','terrible','horrible','boring','stupid','ridiculous','dreadful','pathetic','lame','pointless','annoying','disappointing','disappointed','waste','crap','garbage','trash','dull','predictable','unfunny','wooden','tedious','poorly','badly','fails','failed','laughable','insulting','mess','disaster','unwatchable','forgettable','weak','cheesy','silly','contrived','nonsense','idiotic','abysmal','atrocious','bad','poor','bland','stinker','cheated','letdown','sucks','suck']
    neg_pre = r'\b(?:not|never|no|isn.?t|wasn.?t|aren.?t|weren.?t|ain.?t|hardly|barely|without)(?:\s+\w+){0,2}\s+'
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(neg_pre + w + r'\b', t))
            score += c - 3 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(neg_pre + w + r'\b', t))
            score -= c - 3 * p_neg
    tail = t[int(len(t) * 0.65):]
    tail_score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', tail))
        if c:
            n_neg = len(re.findall(neg_pre + w + r'\b', tail))
            tail_score += c - 3 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', tail))
        if c:
            p_neg = len(re.findall(neg_pre + w + r'\b', tail))
            tail_score -= c - 3 * p_neg
    score += tail_score
    final = t[int(len(t) * 0.6):]
    if re.search(r'(?:not too good|not (?:that |very )?good|not funny at all|not worth|isn.?t worth|wasn.?t worth|waste of (?:time|my time)|feeling cheated|felt cheated|stinker|wouldn.?t recommend|would not recommend|don.?t recommend|do not recommend|cannot recommend|can.?t recommend|pass on this|avoid this)', final):
        return ABSTAIN
    if score >= 4 and pos_c >= 4 and pos_c > neg_c and tail_score >= 0:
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



def lf_neg_lexicon_long(text):
    import re
    t = text.lower()
    neg = ["awful","worst","boring","stupid","waste","crap","terrible","horrible","dreadful","disappointing","pointless","dull","ridiculous","mess","lifeless","tedious","lame","atrocious","incoherent","predictable","unfunny","annoying","forced","flat","fails","failed","worse","poor"]
    pos = ["excellent","amazing","wonderful","perfect","brilliant","beautiful","powerful","moving","compelling","engaging","enjoyable","entertaining","fascinating","impressive","memorable","delightful","superb","hilarious"]
    cn = 0
    cp = 0
    for w in neg:
        if re.search(r"\b" + w + r"\b", t):
            cn += 1
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            cp += 1
    cut = max(int(len(t) * 0.65), len(t) - 450)
    tail = t[cut:]
    tn = 0
    tp = 0
    for w in neg:
        if re.search(r"\b" + w + r"\b", tail):
            tn += 1
    for w in pos:
        if re.search(r"\b" + w + r"\b", tail):
            tp += 1
    score = cn + 1.5 * tn - cp - 1.5 * tp
    if cn + tn >= 2 and score >= 1.5:
        return 0
    return -1

def lf_pos_lexicon_long(text):
    import re
    t = text.lower()
    pos = ["excellent","amazing","wonderful","perfect","brilliant","beautiful","powerful","moving","touching","compelling","engaging","enjoyable","entertaining","fascinating","gripping","impressive","memorable","delightful","superb","hilarious","stunning","masterful","charming","heartwarming","well-acted","well-written","worth watching","worth seeing","great fun","a lot of fun"]
    neg = ["awful","worst","boring","stupid","waste","crap","terrible","horrible","dreadful","disappointing","pointless","dull","ridiculous","mess","lifeless","tedious","lame","atrocious","incoherent","predictable","unfunny","annoying","fails","failed","worse","poor"]
    cp = 0
    cn = 0
    for w in pos:
        if " " in w:
            if w in t:
                cp += 1
        else:
            if re.search(r"\b" + w + r"\b", t):
                cp += 1
    for w in neg:
        if re.search(r"\b" + w + r"\b", t):
            cn += 1
    cut = max(int(len(t) * 0.65), len(t) - 450)
    tail = t[cut:]
    tp = 0
    tn = 0
    for w in pos:
        if " " in w:
            if w in tail:
                tp += 1
        else:
            if re.search(r"\b" + w + r"\b", tail):
                tp += 1
    for w in neg:
        if re.search(r"\b" + w + r"\b", tail):
            tn += 1
    score = cp + 1.5 * tp - cn - 1.5 * tn
    if cp + tp >= 2 and score >= 1.5:
        return 1
    return -1

def lf_pos_endorse_emotion(text):
    import re
    t = text.lower()
    pats = [
        r"\bloved (it|this|the film|the movie)\b",
        r"\breally enjoyed\b",
        r"\bthoroughly enjoyed\b",
        r"\bpleasantly surprised\b",
        r"\bone of the best\b",
        r"\bmust[- ]see\b",
        r"\bworth a (watch|look|see)\b",
        r"\ba joy to watch\b",
        r"\bhad a great time\b",
        r"\btears to my eyes\b",
        r"\breally cool\b",
        r"\bvery satisfying\b",
        r"\bsatisfying ending\b",
        r"\bgreat (performance|acting)\b",
        r"\bwell worth\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_lexicon_long, lf_pos_lexicon_long, lf_pos_endorse_emotion]
