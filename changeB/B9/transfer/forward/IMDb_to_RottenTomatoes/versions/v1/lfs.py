"""IMDb 冷启动规则。使用明确的影片评价和推荐信号。"""

ABSTAIN = -1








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
    t = text.lower().replace('’', "'")
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    negpre = r"(?:\b(?:not|never|no|hardly|barely|nothing|isn't|wasn't|aren't|don't|doesn't|didn't|won't|wouldn't|can't|couldn't)\b|n't\b)(?:\s+\w+){0,4}\s+"
    iro = r"\b(?:great|good|best|perfect|fine) (?:example of (?:how|what) not|idea to)"
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(negpre + w + r'\b', t))
            n_iro = len(re.findall(w + r'\b[^.]{0,20}' + iro, t))
            score += c - 2 * n_neg - 2 * n_iro
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(negpre + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    tail_score = 0
    for w in pos:
        tail_score += len(re.findall(r'\b' + w + r'\b', tail))
    for w in neg:
        tail_score -= len(re.findall(r'\b' + w + r'\b', tail))
    score += tail_score
    if score >= 4 and pos_c >= 4 and pos_c > neg_c and tail_score > 0:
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
    t = text.lower().replace('’', "'")
    pats = ["worth (?:watching|seeing|your time|the time)","must see","a must see","must watch","a must watch","don.?t miss","do not miss","one of the best","loved it","loved this","loved every minute","enjoyed every minute","had a great time","a real gem","hidden gem","pleasantly surprised","blown away","highly recommend","strongly recommend","definitely recommend","well worth"]
    negpre = r"(?:\b(?:not|never|no|hardly|barely|isn't|wasn't|aren't|don't|doesn't|didn't|wouldn't|can't|couldn't|won't|far from|anything but|nowhere near)\b|n't\b)(?:\s+\w+){0,3}\s*$"
    strong_neg = r"\b(?:worst|terrible|awful|horrible|garbage|trash|crap|abysmal|atrocious|unwatchable|pointless|waste of time|disaster|how not to)\b"
    for p in pats:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 35): m.start()]
            if re.search(negpre, pre):
                continue
            seg = t[max(0, m.start() - 80): m.end() + 80]
            if re.search(strong_neg, seg):
                continue
            return 1
    return ABSTAIN



def lf_neg_disappointed_balance(text):
    import re
    t = text.lower()
    neg = ["boring", "bored", "dull", "pointless", "disappointed", "disappointing", "awful", "terrible", "horrible", "poor", "poorly", "badly", "mediocre", "stupid", "ridiculous", "waste", "wasted", "hated", "hate", "bad", "worst", "worse", "flat", "bland", "predictable", "cheesy", "forgettable", "annoying", "irritating", "lame", "mess", "messy", "contrived", "amateurish", "unbearable", "painful", "laughable", "not worth", "don't waste", "didn't like", "did not like", "not good", "not funny", "not scary", "not interesting", "not entertaining", "not recommend", "couldn't finish", "could not finish", "fell asleep", "walked out", "let down", "fell flat", "cheated", "nonsense", "drivel", "crap", "garbage", "trash", "fails", "failed", "failure", "lacks", "lacking", "ruined", "goes nowhere", "no point"]
    pos = ["good", "great", "excellent", "enjoyed", "enjoyable", "fun", "funny", "scary", "interesting", "entertaining", "recommend", "liked", "love", "loved", "best", "wonderful", "amazing", "brilliant", "perfect", "beautiful", "well made", "well acted", "worth watching", "must see", "favorite", "masterpiece", "powerful", "moving", "satisfying", "gripping", "compelling"]
    neg_pat = r"\b(?:" + "|".join(re.escape(w) for w in neg) + r")\b"
    pos_pat = r"\b(?:" + "|".join(re.escape(w) for w in pos) + r")\b"
    contrasts = list(re.finditer(r"\b(?:but|however|unfortunately|though|although|yet|overall|in the end|all in all|bottom line)\b", t))
    thr = int(len(t) * 0.65)
    if contrasts:
        thr = max(thr, contrasts[-1].start())
    neg_total = 0
    neg_hits = 0
    for m in re.finditer(neg_pat, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        w = 2 if m.start() >= thr else 1
        neg_total += w
        neg_hits += 1
    pos_total = 0
    for m in re.finditer(pos_pat, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        w = 2 if m.start() >= thr else 1
        pos_total += w
    if neg_hits >= 2 and neg_total - pos_total >= 2:
        return 0
    return -1

def lf_pos_impact_balance(text):
    import re
    t = text.lower()
    strong = ["excellent", "amazing", "wonderful", "brilliant", "perfect", "powerful", "moving", "touching", "satisfying", "gripping", "compelling", "terrific", "outstanding", "superb", "masterpiece", "remarkable", "impressive", "stunning", "captivating", "engaging", "heartwarming", "delightful", "thought-provoking", "thought provoking", "beautiful", "effective", "memorable", "fascinating", "top notch", "tour de force"]
    support = ["good", "great", "enjoyed", "enjoyable", "fun", "funny", "interesting", "entertaining", "recommend", "liked", "loved", "best", "favorite", "worth watching", "must see", "classic", "gem", "hilarious", "exciting", "thrilling", "charming", "solid", "strong", "well made", "well acted", "well directed"]
    neg = ["bad", "awful", "terrible", "boring", "dull", "worst", "waste", "disappointed", "disappointing", "poor", "mediocre", "stupid", "ridiculous", "predictable", "cheesy", "flat", "forgettable", "annoying", "mess", "contrived", "lame", "failed", "fails", "not worth", "didn't like", "did not like", "not good", "not great", "hated", "hate", "pointless", "unbearable", "painful"]
    strong_pat = r"\b(?:" + "|".join(re.escape(w) for w in strong) + r")\b"
    support_pat = r"\b(?:" + "|".join(re.escape(w) for w in support) + r")\b"
    neg_pat = r"\b(?:" + "|".join(re.escape(w) for w in neg) + r")\b"
    contrasts = list(re.finditer(r"\b(?:but|however|unfortunately|though|although|yet|overall|in the end|all in all|bottom line)\b", t))
    thr = int(len(t) * 0.65)
    if contrasts:
        thr = max(thr, contrasts[-1].start())
    pos_total = 0
    strong_hits = 0
    for m in re.finditer(strong_pat, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        w = 2 if m.start() >= thr else 1
        pos_total += 2 * w
        strong_hits += 1
    for m in re.finditer(support_pat, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        w = 2 if m.start() >= thr else 1
        pos_total += w
    neg_total = 0
    for m in re.finditer(neg_pat, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        w = 2 if m.start() >= thr else 1
        neg_total += 2 * w
    if strong_hits >= 1 and pos_total - neg_total >= 2:
        return 1
    return -1

def lf_neg_contrast_tail(text):
    import re
    t = text.lower()
    markers = list(re.finditer(r"\b(?:but|however|unfortunately|though|although|yet|still|overall|in the end|all in all|bottom line)\b", t))
    thr = int(len(t) * 0.65)
    if markers:
        start = markers[-1].start()
        if start > int(len(t) * 0.25):
            seg = t[start:]
        else:
            seg = t[thr:]
    else:
        seg = t[thr:]
    neg = ["boring", "bored", "dull", "pointless", "disappointed", "disappointing", "awful", "terrible", "horrible", "poor", "badly", "mediocre", "stupid", "ridiculous", "waste", "wasted", "hated", "bad", "worst", "worse", "flat", "bland", "predictable", "cheesy", "forgettable", "annoying", "irritating", "lame", "mess", "contrived", "amateurish", "unbearable", "painful", "laughable", "fails", "failed", "failure", "lacks", "lacking", "ruined", "nonsense", "drivel", "crap", "garbage", "trash", "not worth", "didn't like", "did not like", "not good", "not funny", "not scary", "nothing new", "same old", "falls apart", "goes nowhere", "no point", "waste of time", "cheated"]
    pos = ["good", "great", "excellent", "enjoyed", "enjoyable", "fun", "funny", "scary", "interesting", "entertaining", "recommend", "liked", "love", "loved", "best", "wonderful", "amazing", "brilliant", "perfect", "beautiful", "well made", "well acted", "worth watching", "must see", "favorite", "promising", "potential", "impressive", "solid", "strong", "powerful", "moving", "satisfying"]
    neg_pat = r"\b(?:" + "|".join(re.escape(w) for w in neg) + r")\b"
    pos_pat = r"\b(?:" + "|".join(re.escape(w) for w in pos) + r")\b"
    neg_hits = 0
    for m in re.finditer(neg_pat, seg):
        pre = seg[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        neg_hits += 1
    pos_hits = 0
    for m in re.finditer(pos_pat, seg):
        pre = seg[max(0, m.start() - 18):m.start()]
        if re.search(r"(?:not|never|no|n't|hardly|barely|without)\s+(?:\w+\s+)?$", pre):
            continue
        pos_hits += 1
    if neg_hits >= 2 and neg_hits - pos_hits >= 2:
        return 0
    return -1



def lf_neg_negation_aware_lexicon(text):
    import re
    t = text.lower()
    neg = ["bad", "awful", "worst", "boring", "dull", "tedious", "waste", "disappoint", "poor", "weak", "flawed", "lame", "mediocre", "pointless", "predictable", "amateurish", "cheesy", "silly", "ridiculous", "stupid", "terrible", "horrible", "mess", "fail", "lack"]
    pos = ["good", "great", "excellent", "brilliant", "wonderful", "enjoy", "fantastic", "superb", "love", "best", "favorite", "impressive", "moving", "funny", "entertaining", "solid", "interesting", "clever", "charming", "beautiful", "original", "convincing"]
    ns = 0
    ps = 0
    for w in neg:
        ns += t.count(w)
    prefix = r"\b(?:not|never|hardly|barely|isn'?t|wasn'?t|aren'?t|weren'?t|didn'?t|don'?t|doesn'?t|can'?t|couldn'?t|won'?t)\s+(?:\w+\s+){0,2}"
    for w in pos:
        c = t.count(w)
        if c:
            negated = len(re.findall(prefix + re.escape(w), t))
            if negated > c:
                negated = c
            ps += c - negated
            ns += negated
    tail = t[int(len(t) * 0.65):]
    for w in neg:
        ns += tail.count(w)
    for w in pos:
        ps += tail.count(w)
    if ns >= 4 and ns >= ps + 2:
        return 0
    return -1

def lf_pos_performance_humor_lexicon(text):
    t = text.lower()
    pos = ["performance", "humor", "hilarious", "funny", "charming", "charismatic", "chemistry", "delightful", "enjoy", "entertaining", "engaging", "captivating", "gripping", "touching", "heartwarming", "moving", "beautiful", "brilliant", "excellent", "superb", "outstanding", "memorable", "believable", "convincing", "well written", "well acted", "well made", "well done", "well worth"]
    neg = ["bad", "awful", "worst", "boring", "dull", "poor", "poorly", "terrible", "horrible", "waste", "disappoint", "weak", "wooden", "stiff", "lame", "mediocre", "unconvincing", "predictable", "tedious", "pointless", "amateurish", "silly", "stupid", "mess", "fail", "flawed", "lack"]
    tail = t[int(len(t) * 0.65):]
    ps = 0
    ns = 0
    distinct = 0
    for w in pos:
        c = t.count(w)
        if c:
            distinct += 1
            ps += c + tail.count(w)
    for w in neg:
        c = t.count(w)
        if c:
            ns += c + tail.count(w)
    if ps >= 5 and distinct >= 2 and ps >= ns + 2:
        return 1
    return -1

def lf_neg_quality_lexicon_balance(text):
    t = text.lower()
    neg = ["awful", "worst", "boring", "terrible", "horrible", "dull", "tedious", "waste", "disappoint", "flawed", "lame", "mediocre", "pointless", "predictable", "amateurish", "cheesy", "silly", "ridiculous", "bland", "weak", "stupid", "poor", "bad", "fail"]
    pos = ["good", "great", "excellent", "brilliant", "wonderful", "enjoy", "fantastic", "superb", "love", "best", "favorite", "impressive", "moving", "funny", "entertaining", "solid", "interesting", "clever", "charming", "beautiful"]
    tail = t[int(len(t) * 0.65):]
    ns = 0
    ps = 0
    distinct = 0
    for w in neg:
        c = t.count(w)
        if c:
            distinct += 1
            ns += c + tail.count(w)
    for w in pos:
        c = t.count(w)
        if c:
            ps += c + tail.count(w)
    if ns >= 5 and distinct >= 2 and ns >= ps + 1:
        return 0
    return -1



def lf_neg_mediocrity_balance(text):
    t = text.lower()
    neg = ["mediocre", "dull", "boring", "tedious", "bland", "lifeless", "pointless", "waste", "wasted", "lame", "poorly", "weak", "flat", "forgettable", "predictable", "generic", "uninspired", "clumsy", "sloppy", "amateurish", "cheap", "disappointing", "disappointment", "fails", "failed", "failure", "misses the mark", "missed opportunity", "not worth", "falls flat", "couldn't care"]
    pos = ["excellent", "superb", "brilliant", "masterpiece", "great", "powerful", "gripping", "compelling", "memorable", "enjoyable", "fun", "loved", "love", "best", "wonderful", "fantastic", "highly recommend", "well worth", "well made", "well acted"]
    n = sum(1 for w in neg if w in t)
    p = sum(1 for w in pos if w in t)
    for neg_phrase in ["not boring", "not dull", "not bad", "not terrible", "not awful", "isn't boring", "wasn't boring"]:
        if neg_phrase in t:
            n -= 1
    tail = t[int(len(t) * 0.65):]
    nt = sum(1 for w in neg if w in tail)
    pt = sum(1 for w in pos if w in tail)
    score = (p - n) + 2 * (pt - nt)
    if n >= 2 and score <= -2:
        return 0
    return -1

def lf_pos_mixed_caveat_balance(text):
    t = text.lower()
    pos = ['enjoy', 'enjoyed', 'enjoyable', 'love', 'loved', 'great', 'excellent', 'superb', 'brilliant', 'wonderful', 'fantastic', 'hilarious', 'fun', 'entertaining', 'gripping', 'compelling', 'captivating', 'impressive', 'masterpiece', 'favorite', 'recommend', 'worth watching', 'worth seeing', 'well worth', 'well made', 'well acted', 'charming', 'delightful', 'solid', 'clever', 'funny', 'amusing', 'beautiful', 'moving', 'touching', 'best']
    neg = ['boring', 'dull', 'terrible', 'awful', 'horrible', 'worst', 'waste', 'disappointing', 'disappointed', 'disappointment', 'lame', 'stupid', 'poor', 'bad', 'weak', 'flat', 'predictable', 'cliche', 'mess', 'pointless', 'tedious', 'mediocre', 'unfunny', 'not good', 'not great', 'not funny', 'not worth', 'not worth recommending', 'not recommend', 'flaw', 'flawed', 'problem', 'problems', 'fault', 'faults', 'could be better', 'not perfect', 'cheap', 'amateurish', 'undemanding', 'very average', 'pretty average', 'rather average', 'at best', 'mediocre at best', 'not memorable', 'not particularly', 'great disappointment', 'forgettable', 'bland', 'tiresome', 'derivative', 'contrived', 'fails', 'failed', 'failure']
    caveat = any(w in t for w in ['but', 'however', 'although', 'though', 'still', 'despite', 'flaw', 'disappointed', 'disappointment', 'problem', 'unfortunately'])
    if not caveat:
        return -1
    tail = t[int(len(t) * 0.6):]
    final = t[int(len(t) * 0.7):]
    strong_neg = ['terrible', 'awful', 'horrible', 'worst', 'boring', 'dull', 'lame', 'waste', 'disappointing', 'disappointment', 'mediocre', 'pointless', 'not worth', 'not good', 'not memorable', 'not particularly', 'amateurish', 'cheap', 'at best', 'undemanding']
    if any(w in final for w in strong_neg):
        return -1
    p = sum(1 for w in pos if w in t)
    n = sum(1 for w in neg if w in t)
    pt = sum(1 for w in pos if w in tail)
    nt = sum(1 for w in neg if w in tail)
    pf = sum(1 for w in pos if w in final)
    nf = sum(1 for w in neg if w in final)
    if p < 2 or p <= n:
        return -1
    score = (p - n) + 1.5 * (pt - nt)
    if score >= 3 and pt >= 1 and (pf > nf or pt > nt):
        return 1
    return -1

def lf_neg_avoid_recommendation(text):
    import re
    t = text.lower()
    pats = [
        r"\bavoid (?:this|it|at all costs)\b",
        r"\b(?:don't|do not) bother\b",
        r"\b(?:don't|do not) waste (?:your )?(?:time|money)\b",
        r"\b(?:don't|do not) (?:watch|see) (?:this|it)\b",
        r"\bstay away\b",
        r"\bskip (?:this|it)\b",
        r"\bgive (?:it|this) a miss\b",
        r"\bpass on (?:this|it)\b",
        r"\bsave your (?:money|time)\b",
        r"\bwatch something else\b",
        r"\bsee something else\b",
        r"\bnot worth (?:renting|watching|seeing|your time|the time)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_so_bad_funny(text):
    import re
    t = text.lower()
    pats = [
        r"\bunintentionally (?:funny|hilarious|amusing)\b",
        r"\blaughably bad\b",
        r"\bhilariously bad\b",
        r"\bcan(?:'t| not) be taken seriously\b",
        r"\bnot (?:to be|meant to be) taken seriously\b",
        r"\bworst of the (?:trilogy|series|franchise)\b",
        r"\bkeystone kops\b",
        r"\bcomedy of errors\b",
        r"\bthrown in the trash\b",
        r"\bso bad (?:it|that|i|we)\b",
        r"\bso (?:cheesy|ridiculous|stupid|silly) (?:it|that)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_disappointed_balance, lf_pos_impact_balance, lf_neg_contrast_tail, lf_neg_negation_aware_lexicon, lf_pos_performance_humor_lexicon, lf_neg_quality_lexicon_balance, lf_neg_mediocrity_balance, lf_pos_mixed_caveat_balance, lf_neg_avoid_recommendation, lf_neg_so_bad_funny]
