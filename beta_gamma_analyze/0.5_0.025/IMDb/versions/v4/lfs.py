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
    score = 0
    pos_c = 0
    neg_c = 0
    for w in pos:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            pos_c += c
            n_neg = len(re.findall(r"(?:not|never|no|hardly|isn't|wasn't|aren't|don't|didn't|doesn't|cannot|can't|without)\s+(?:\w+\s+){0,2}" + w + r"\b", t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r"(?:not|never|no|hardly|isn't|wasn't|aren't|don't|didn't|doesn't|without)\s+(?:\w+\s+){0,2}" + w + r"\b", t))
            score -= c - 2 * p_neg
    tail_start = int(len(t) * 0.6)
    tail = t[tail_start:]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        tail_pos += len(re.findall(r"\b" + w + r"\b", tail))
    for w in neg:
        tail_neg += len(re.findall(r"\b" + w + r"\b", tail))
    score += 2 * tail_pos - 2 * tail_neg
    last = t[int(len(t) * 0.75):]
    if re.search(r"\b(?:not worth|wasn't worth|isn't worth|not recommend|wouldn't recommend|do not recommend|waste of (?:time|money)|avoid|worst|terrible|awful|horrible|boring|disappointing|not too good|not good at all|not funny at all)\b", last):
        return ABSTAIN
    if score >= 5 and pos_c >= 4 and pos_c > neg_c and tail_pos >= tail_neg:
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
    pats = [r'worth (?:watching|seeing|your time|the time)', r'must see', r'a must see', r'must watch', r'a must watch', r'don.?t miss', r'do not miss', r'one of the best', r'loved it', r'loved this', r'loved every minute', r'enjoyed every minute', r'had a great time', r'a real gem', r'hidden gem', r'pleasantly surprised', r'blown away', r'highly recommend', r'strongly recommend', r'definitely recommend', r'well worth']
    neg_guard = r'(?:not|never|no|hardly|isn.?t|wasn.?t|aren.?t|don.?t|didn.?t|doesn.?t|cannot|can.?t|wouldn.?t|won.?t|barely|scarcely|without)\s+(?:\w+\s+){0,3}$'
    strong_neg = r'\b(?:waste of (?:time|money)|not worth|wasn.?t worth|isn.?t worth|not recommend|wouldn.?t recommend|do not recommend|avoid|worst|terrible|awful|horrible|boring|disappointing|disappointed|dreadful|pathetic|pointless|stupid|ridiculous|mess|disaster|shame on|not good|not funny|fails?|lacking)\b'
    found = False
    for p in pats:
        for m in re.finditer(p, t):
            before = t[max(0, m.start() - 30):m.start()]
            after = t[m.end():min(len(t), m.end() + 30)]
            if re.search(neg_guard, before):
                continue
            if re.search(r'^\s*(?:once|but|if|unless)\b', after):
                continue
            if re.search(r'\bbest thing (?:you|i) can say\b', t[max(0, m.start() - 20):m.end() + 20]):
                continue
            found = True
    if not found:
        return -1
    last = t[int(len(t) * 0.65):]
    if re.search(strong_neg, last):
        return -1
    return 1



def lf_neg_rehash_sequel(text):
    import re
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.55):]
    crit = [r"unnecessary (sequel|remake)", r"needless (sequel|remake)", r"rehash", r"recycl", r"re[- ]?used footage", r"cash grab", r"cash[- ]in", r"redundant", r"no (real )?plot", r"lacks? (a )?plot", r"plotless", r"should never have been made", r"shouldn'?t have been made", r"worse than the original", r"not as good as the original", r"pales? in comparison", r"ruin(s|ed)? (the|my)", r"botch", r"flub", r"disaster", r"mess", r"embarrass", r"laughable", r"ridiculous", r"waste", r"pointless", r"stupid", r"idiotic", r"dire", r"awful", r"terrible"]
    positive = [r"better than", r"best (one|sequel|film|movie)", r"loved", r"enjoyed", r"excellent", r"great", r"brilliant", r"masterpiece", r"classic", r"recommend", r"worth watching"]
    c = sum(1 for p in crit if re.search(p, t))
    ct = sum(1 for p in crit if re.search(p, tail))
    pos = sum(1 for p in positive if re.search(p, t))
    sc = c + ct - pos
    if c >= 2 and sc >= 3:
        return 0
    if c >= 3 and sc >= 2:
        return 0
    return -1

def lf_pos_emotional_payoff(text):
    import re
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.55):]
    cues = [r"tears? (to|in) my eyes", r"brought tears", r"moved me", r"touching", r"heartfelt", r"heart[- ]warming", r"powerful", r"haunting", r"haunted me", r"stays with (you|me)", r"satisfying ending", r"satisfying conclusion", r"perfect ending", r"brilliant ending", r"unexpected ending", r"great ending", r"beautiful(ly)?", r"masterpiece", r"loved (it|every|this|the)", r"loved it", r"enjoyed (every|it|this)", r"really enjoyed", r"one of the best", r"best (movie|film|i'?ve seen)", r"favorite", r"favourite", r"memorable", r"unforgettable", r"classic", r"gem", r"chills", r"goosebumps", r"blew me away", r"gripping", r"riveting", r"compelling", r"captivating", r"superb", r"outstanding", r"brilliant", r"excellent", r"amazing", r"wonderful", r"perfect", r"phenomenal", r"stunning", r"impressive"]
    neg = [r"boring", r"terrible", r"awful", r"horrible", r"worst", r"waste of time", r"pointless", r"stupid", r"ridiculous", r"dull", r"disappoint", r"mess", r"avoid", r"don'?t bother", r"not worth", r"bad", r"poor", r"weak", r"fail", r"lacks?"]
    c = sum(1 for p in cues if re.search(p, t))
    ct = sum(1 for p in cues if re.search(p, tail))
    nc = sum(1 for p in neg if re.search(p, t))
    nt = sum(1 for p in neg if re.search(p, tail))
    score = c + 1.5 * ct - (nc + 1.5 * nt)
    if c >= 2 and score >= 2.5 and ct >= 1:
        return 1
    if c >= 3 and score >= 2.0:
        return 1
    return -1

def lf_neg_expectation_gap(text):
    import re
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.6):]
    neg_phrases = [r"didn'?t turn out", r"not what i expected", r"fell flat", r"falls flat", r"could have been", r"wasted potential", r"waste of potential", r"didn'?t live up to", r"did not live up to", r"disappoint(ed|ing)", r"not as good", r"worse than", r"cheated out of", r"didn'?t get", r"don'?t get", r"didn'?t understand", r"don'?t understand", r"makes no sense", r"didn'?t make (a lot of )?sense", r"not worth", r"pointless", r"dragged", r"too long", r"redundant", r"unnecessary", r"ridiculous", r"laughable", r"bewilder", r"baffl", r"confus", r"flub", r"botch", r"squander"]
    pos_phrases = [r"loved", r"enjoyed", r"excellent", r"amazing", r"great", r"wonderful", r"brilliant", r"masterpiece", r"best", r"favorite", r"must see", r"gem", r"classic"]
    neg_cnt = sum(1 for p in neg_phrases if re.search(p, t))
    neg_tail = sum(1 for p in neg_phrases if re.search(p, tail))
    pos_cnt = sum(1 for p in pos_phrases if re.search(p, t))
    pos_tail = sum(1 for p in pos_phrases if re.search(p, tail))
    score = neg_cnt + 1.5 * neg_tail - (pos_cnt + 1.5 * pos_tail)
    if neg_cnt >= 2 and score >= 2.5 and neg_tail >= 1:
        return 0
    if neg_cnt >= 3 and score >= 2.0:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_rehash_sequel, lf_pos_emotional_payoff, lf_neg_expectation_gap]
