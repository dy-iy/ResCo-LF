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
    t = text.lower().replace("’", "'")
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    if re.search(r"\b(?:don'?t|do not|never)\s+(?:waste|rent|buy|watch|bother)\b", t):
        return ABSTAIN
    neg_pre = r"(?:not|never|no|hardly|barely|isn't|wasn't|aren't|don't|doesn't|didn't|won't|wouldn't|anything\s+but|far\s+from)\s+(?:\w+\s+){0,3}"
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            pos_c += c
            n_neg = len(re.findall(neg_pre + w + r"\b", t))
            score += c - 3 * n_neg
    for w in neg:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r"(?:not|never|no)\s+(?:\w+\s+){0,2}" + w + r"\b", t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    pos_t = 0
    neg_t = 0
    for w in pos:
        pos_t += len(re.findall(r"\b" + w + r"\b", tail))
    for w in neg:
        neg_t += len(re.findall(r"\b" + w + r"\b", tail))
    score += pos_t - neg_t
    if neg_t > 0 and neg_t >= pos_t:
        return ABSTAIN
    if score >= 4 and pos_c >= 4 and pos_c > neg_c * 1.5:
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
    neg_guard = r'\b(?:worst|awful|terrible|horrible|garbage|trash|waste\s+of|disappoint\w*|boring|dull|stupid|ridiculous|annoying|lame|mess|painful|couldn\x27t\s+(?:stand|finish|be\s+bothered)|wanted\s+to\s+like|not\s+worth)\b'
    for m in re.finditer(neg_guard, t):
        pre = t[max(0, m.start() - 20):m.start()]
        if not re.search(r'(?:not|never|no|isn\x27t|wasn\x27t|don\x27t|doesn\x27t|didn\x27t)\s+$', pre):
            return -1
    if re.search(r'\b(?:villain|character|actor|actress|performance|role|portrayal|cast)\b[^.]{0,50}\b(?:worth\s+(?:watching|seeing)|well\s+worth)\b', t):
        return -1
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_praise_ratio(text):
    import re
    t = text.lower()
    pos = ['excellent', 'amazing', 'wonderful', 'brilliant', 'superb', 'fantastic', 'delightful', 'masterpiece', 'classic', 'favorite', 'enjoyed', 'loved', 'i recommend', 'recommend it', 'recommend this', 'entertaining', 'captivating', 'moving', 'beautiful', 'remarkable', 'perfect', 'outstanding', 'gripping', 'charming', 'hilarious', 'memorable', 'must see', 'worth watching', 'worth seeing', 'well worth', 'terrific', 'impressive', 'great', 'best']
    neg = ['bad', 'awful', 'worst', 'boring', 'stupid', 'waste', 'crap', 'terrible', 'dull', 'pointless', 'disappointing', 'horrible', 'lame', 'tedious', 'annoying', 'poor', 'weak', 'mediocre', 'forgettable', 'painful']
    p = 0
    q = 0
    neg_pre = r'(?:not|isn\x27t|wasn\x27t|was\s+not|is\s+not|never|no|don\x27t|doesn\x27t|didn\x27t|can\x27t|cannot|hardly|rarely)\s+$'
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            s = m.start()
            pre = t[max(0, s - 16):s]
            if re.search(neg_pre, pre):
                q += 1
            else:
                p += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', t):
            s = m.start()
            pre = t[max(0, s - 16):s]
            if re.search(neg_pre, pre):
                p += 1
            else:
                q += 1
    if p >= 2 and p >= 2 * q and (p - q) >= 2:
        return 1
    return -1

def lf_neg_backhanded_praise(text):
    import re
    t = text.lower()
    strong = [
        r'does(?:n\x27t|\s+not)\s+(?:even\s+)?(?:come\s+close|make\s+up|redeem|compensate)',
        r'did(?:n\x27t|\s+not)\s+(?:even\s+)?(?:come\s+close|make\s+up|redeem|compensate)',
        r'not\s+enough\s+to\s+(?:save|make|redeem|fix|rescue)',
        r'i\s+(?:really\s+)?(?:wanted|hoped)\s+to\s+like',
        r'what\s+(?:little|few)\s+(?:good|effective|decent)',
        r'the\s+only\s+(?:good|nice|decent|effective)\s+(?:thing|part|moment|scene)',
        r'nothing\s+(?:new|original|special|good|interesting)',
        r'never\s+(?:really\s+)?(?:gets|got|goes)\s+(?:anywhere|there|off\s+the\s+ground)',
        r'no\s+(?:real\s+)?(?:plot|point|reason|substance|story)',
        r'(?:would|could)\s+have\s+been\s+(?:much\s+)?better',
        r'one\s+of\s+the\s+(?:worst|most\s+(?:boring|stupid|ridiculous|pointless))',
        r'poorly\s+(?:made|written|acted|directed|executed)'
    ]
    weak = [
        r'\btoo\s+(?:long|slow|boring|predictable|repetitive)\b',
        r'\b(?:fell\s+flat|falls\s+flat)\b',
        r'\b(?:not|isn\x27t)\s+very\s+(?:good|interesting|entertaining)\b'
    ]
    hits_strong = sum(1 for p in strong if re.search(p, t))
    if hits_strong >= 1:
        return 0
    hits_weak = sum(1 for p in weak if re.search(p, t))
    if hits_weak >= 2:
        return 0
    return -1

def lf_neg_lexicon_balance_v2(text):
    import re
    t = text.lower()
    neg_words = ['bad', 'awful', 'worst', 'boring', 'stupid', 'waste', 'crap', 'poor', 'terrible', 'dull', 'pointless', 'predictable', 'disappointing', 'ridiculous', 'annoying', 'mess', 'lame', 'cheesy', 'tedious', 'flat', 'horrible', 'mediocre', 'painful', 'insulting', 'weak', 'wooden']
    pos_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'brilliant', 'enjoyable', 'entertaining', 'loved', 'best', 'perfect', 'fine', 'interesting', 'fun', 'funny', 'charming', 'solid', 'superb', 'delightful', 'moving', 'remarkable', 'beautiful', 'fantastic', 'nice']
    n = len(t)
    tail_start = int(n * 0.65)
    score = 0
    clues = 0
    neg_pre = r'(?:not|isn\x27t|wasn\x27t|was\s+not|is\s+not|never|no|don\x27t|doesn\x27t|didn\x27t|can\x27t|cannot)\s+$'
    for w in neg_words:
        for m in re.finditer(r'\b' + w + r'\b', t):
            s = m.start()
            pre = t[max(0, s - 16):s]
            if re.search(neg_pre, pre):
                score += 1
                clues += 1
            else:
                score -= 2 if s >= tail_start else 1
                clues += 1
    for w in pos_words:
        for m in re.finditer(r'\b' + w + r'\b', t):
            s = m.start()
            pre = t[max(0, s - 16):s]
            if re.search(neg_pre, pre):
                score -= 1
                clues += 1
            else:
                score += 2 if s >= tail_start else 1
                clues += 1
    if clues >= 3 and score <= -3:
        return 0
    return -1

def lf_neg_dismissal_phrases(text):
    import re
    t = text.lower()
    pats = [
        r'\bi\s+(?:really\s+)?(?:did\s+not|didn\x27t|do\s+not|don\x27t)\s+(?:like|enjoy|care\s+for)\s+(?:this|the|it)\b',
        r'\bnot\s+worth\s+(?:the|your|a)\s+(?:time|money|watch|rental|dollars?)\b',
        r'\bwaste\s+of\s+(?:my\s+|your\s+|the\s+)?(?:time|money|hours?|minutes?|\d+\s+(?:hours?|minutes?))\b',
        r'\bcould(?:n\x27t|\s+not)\s+(?:even\s+)?(?:finish|make\s+it\s+through|sit\s+through|watch|stand)\b',
        r'\bturned\s+(?:it|this|the\s+\w+)\s+off\b',
        r'\bfell\s+asleep\b',
        r'\b(?:avoid|skip)\s+(?:this|it)\b',
        r'\bsave\s+(?:your|the)\s+(?:money|time)\b',
        r'\b(?:don\x27t|do\s+not)\s+(?:waste|bother)\b',
        r'\bnot\s+(?:a\s+)?(?:good|great|decent|worthwhile)\s+(?:movie|film|way\s+to)\b',
        r'\b(?:didn\x27t|did\s+not|doesn\x27t|does\s+not)\s+make\s+(?:a\s+lot\s+of\s+|any\s+)?sense\b',
        r'\bmakes\s+no\s+sense\b',
        r'\bi\s+(?:would\s+)?(?:never|not)\s+recommend\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_performance_praise(text):
    import re
    t = text.lower()
    adj = r'(?:excellent|amazing|wonderful|brilliant|great|strong|outstanding|superb|fantastic|phenomenal|powerful|stellar|impressive|memorable|terrific|magnificent)'
    noun = r'(?:performance|performances|acting|cast|direction|screenplay|script|story|plot|film|movie|portrayal|chemistry|cinematography|score|music)'
    pats = [
        adj + r'\s+(?:\w+\s+){0,3}' + noun,
        r'\b(?:acting|performance|direction|script|story|cast)\s+(?:is|was|are|were)\s+' + adj,
        r'\b(?:one\s+of\s+the|a)\s+(?:truly\s+)?' + adj + r'\s+' + noun,
        r'\b(?:loved|enjoyed|admired)\s+the\s+(?:\w+\s+){0,2}' + noun,
        r'\bperfectly\s+(?:played|acted|directed|written)',
        r'\bdoes\s+a\s+(?:great|wonderful|brilliant|superb)\s+job',
        r'\bone\s+of\s+the\s+(?:best|finest|greatest)\b'
    ]
    if re.search(r'\b(?:worst|awful|terrible|horrible|garbage|trash|waste\s+of)\b', t):
        return -1
    hits = 0
    for p in pats:
        hits += len(re.findall(p, t))
    if hits >= 1 and re.search(r'\b(?:i|my|we)\b', t):
        return 1
    return -1



def lf_neg_lexicon_disappointment(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.65):]
    neg = ["disappointed", "disappointing", "disappointment", "let down",
           "letdown", "falls flat", "fell flat", "falls apart", "fell apart",
           "misses the mark", "missed the mark", "does not work", "doesn t work",
           "did not work", "didn t work", "wasted", "waste of", "mediocre",
           "forgettable", "uninteresting", "bland", "regret", "cheated",
           "ripped off", "not worth", "flawed", "confusing", "mess",
           "poorly", "fails", "failed", "disaster", "boring", "dull",
           "tedious", "pointless", "predictable", "laughable", "amateurish"]
    pos = ["great", "excellent", "wonderful", "loved", "enjoyed", "amazing",
           "brilliant", "beautiful", "superb", "masterpiece", "favorite",
           "perfect", "delightful", "worth watching", "well worth", "gem",
           "charming", "funny", "entertaining", "recommend"]
    ns = 0
    for w in neg:
        ns += len(re.findall(re.escape(w), t))
    nt = 0
    for w in neg:
        nt += len(re.findall(re.escape(w), tail))
    ps = 0
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    pt = 0
    for w in pos:
        pt += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = ns + 2 * nt - ps - 2 * pt
    if (ns + nt) >= 3 and score >= 4 and (nt - pt) >= 1:
        return 0
    return -1

def lf_neg_lexicon_boring_craft(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.7):]
    neg = ["boring", "bored", "dull", "tedious", "plodding", "slow paced",
           "pointless", "predictable", "cliche", "cliched", "laughable",
           "ridiculous", "amateurish", "wooden", "cardboard", "cheesy",
           "incoherent", "convoluted", "nonsensical", "absurd", "silly",
           "stupid", "awful", "terrible", "horrible", "bad acting",
           "bad script", "poorly written", "badly written", "fell asleep",
           "turned it off", "switched it off", "wasted", "no plot",
           "no story", "doesn t make sense", "waste of time"]
    pos = ["enjoyed", "enjoyable", "entertaining", "delightful", "charming",
           "excellent", "wonderful", "brilliant", "masterpiece", "superb",
           "beautiful", "well acted", "well written", "great", "loved",
           "hilarious", "fun", "recommend", "worth watching"]
    ns = 0
    for w in neg:
        ns += len(re.findall(re.escape(w), t))
    nt = 0
    for w in neg:
        nt += len(re.findall(re.escape(w), tail))
    ps = 0
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    pt = 0
    for w in pos:
        pt += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = ns + 2 * nt - ps - 2 * pt
    if (ns + nt) >= 3 and score >= 4 and (nt - pt) >= 1:
        return 0
    return -1

def lf_pos_underrated_gem(text):
    import re
    t = text.lower()
    pats = [
        r"underrated", r"hidden gem", r"little gem", r"real gem",
        r"pleasantly surprised", r"pleasant surprise", r"wider audience",
        r"needs to be seen", r"one to watch", r"deserves more attention",
        r"worth a look", r"worth a watch", r"well worth a",
        r"give it a chance", r"you won t be disappointed",
        r"you will not be disappointed", r"don t miss", r"do not miss",
        r"should be seen"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_neg_mild_failure_gap(text):
    t = text.lower()
    negs = ["fails to", "failed to", "falls flat", "fell flat", "falls short", "fell short", "lacks", "lacked", "lacking", "doesn't deliver", "didn't deliver", "does not deliver", "doesn't work", "didn't work", "does not work", "missed opportunity", "wasted potential", "wasted talent", "underwritten", "underdeveloped", "one dimensional", "cardboard", "wooden acting", "stiff acting", "poor acting", "bad acting", "poorly acted", "dragged", "drags", "too long", "overlong", "slow paced", "slow-paced", "boring", "dull", "tedious", "cliched", "cheesy", "corny", "amateurish", "low budget", "cheap", "forgettable", "unremarkable", "mediocre", "average at best", "not worth", "couldn't finish", "could not finish", "turned it off", "fell asleep", "hard to sit through", "painful to watch", "annoying", "irritating", "unfunny", "pointless", "nothing new", "same old", "generic"]
    poss = ["masterpiece", "excellent", "brilliant", "wonderful", "amazing", "loved it", "beautiful", "moving", "hilarious", "enjoyed", "enjoyable", "impressive", "outstanding", "superb", "flawless"]
    n_total = sum(t.count(k) for k in negs)
    p_total = sum(t.count(k) for k in poss)
    tail = t[int(len(t) * 0.6):]
    n_tail = sum(tail.count(k) for k in negs)
    p_tail = sum(tail.count(k) for k in poss)
    n_score = n_total + 1.5 * n_tail
    p_score = p_total + 1.5 * p_tail
    if n_total >= 2 and n_score >= 2.5 and n_score > p_score * 1.3:
        return 0
    return -1

def lf_neg_confusion_incoherence(text):
    t = text.lower()
    negs = ["incoherent", "incomprehensible", "doesn't make sense", "does not make sense", "don't get it", "didn't get it", "just don't get", "just didn't get", "bewilders", "bewildering", "confusing", "confused me", "plot hole", "disjointed", "illogical", "contrived", "implausible", "nonsensical", "defies logic", "lacks logic", "hard to follow", "couldn't follow", "sloppy", "poorly written", "bad writing", "ridiculous", "laughable", "bad storytelling", "inconsistent", "not very good", "wasn't very good", "wasn't that good", "not that good", "much better than this", "done much better", "better than it deserves"]
    poss = ["masterpiece", "excellent", "brilliant", "wonderful", "amazing", "flawless", "superb", "outstanding", "loved it", "beautifully", "must see"]
    n = sum(t.count(k) for k in negs)
    p = sum(t.count(k) for k in poss)
    tail = t[int(len(t) * 0.65):]
    nt = sum(tail.count(k) for k in negs)
    if n >= 2 and (n + nt) > p * 1.2:
        return 0
    return -1

def lf_pos_mild_caveat_praise(text):
    t = text.lower()
    pos = ["worth a look", "worth watching", "worth checking", "worth seeing", "well worth", "definitely worth", "would recommend", "recommend it", "advise you to watch", "give it a try", "pleasantly surprised", "better than expected", "surprisingly good", "surprisingly enjoyable", "way above", "above average", "strong moments", "a lot to like", "more to like", "liked it", "enjoyed it", "enjoyable", "good watch", "solid", "charming", "heartwarming", "feel good", "feel-good", "satisfying", "impressive", "admirable", "respectable", "well made", "well-made", "well acted", "good acting", "great acting", "not bad", "pretty good", "quite good", "really good", "fan of", "win me over", "won me over", "brilliant", "excellent", "flawless", "superb", "outstanding", "masterpiece", "beautifully", "moving"]
    neg = ["not perfect", "isn't perfect", "not great", "not amazing", "not the best", "flawed", "flaws", "problems", "issues", "could be better", "not without", "minor", "slightly", "dragged", "too long", "boring", "cheesy", "corny", "silly", "dated", "not worth", "waste of"]
    p_total = sum(t.count(k) for k in pos)
    n_total = sum(t.count(k) for k in neg)
    if ("not worth" in t) or ("isn't worth" in t) or ("wasn't worth" in t) or ("can't recommend" in t) or ("cannot recommend" in t) or ("wouldn't recommend" in t):
        p_total -= 2
    tail = t[int(len(t) * 0.6):]
    p_tail = sum(tail.count(k) for k in pos)
    anchors = ["worth a look", "worth watching", "worth checking", "worth seeing", "would recommend", "recommend it", "advise you to watch", "pleasantly surprised", "better than expected", "surprisingly good", "way above", "above average", "a lot to like", "good watch", "liked it", "enjoyed it", "fan of", "win me over", "won me over"]
    anchor = False
    for a in anchors:
        if a in t:
            anchor = True
            break
    if p_total >= 2 and (p_total + p_tail) > n_total * 1.15 and anchor:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_pos_praise_ratio, lf_neg_backhanded_praise, lf_neg_lexicon_balance_v2, lf_neg_dismissal_phrases, lf_pos_performance_praise, lf_neg_lexicon_disappointment, lf_neg_lexicon_boring_craft, lf_pos_underrated_gem, lf_neg_mild_failure_gap, lf_neg_confusion_incoherence, lf_pos_mild_caveat_praise]
