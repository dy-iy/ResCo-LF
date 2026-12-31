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
    n = len(t)
    pos = ['great', 'excellent', 'wonderful', 'amazing', 'brilliant', 'superb', 'perfect', 'enjoyable', 'enjoyed', 'love', 'loved', 'favorite', 'best', 'beautiful', 'touching', 'charming', 'fun', 'funny', 'interesting', 'compelling', 'masterpiece', 'recommend', 'worth', 'impressive', 'delightful', 'memorable', 'entertaining', 'engaging', 'refreshing', 'satisfying', 'moving', 'heartwarming', 'clever', 'solid', 'powerful', 'captivating', 'fascinating', 'gem', 'nice', 'good']
    neg = ['worst', 'awful', 'terrible', 'horrible', 'boring', 'stupid', 'ridiculous', 'dreadful', 'pathetic', 'lame', 'pointless', 'annoying', 'disappoint', 'waste', 'wasted', 'crap', 'garbage', 'trash', 'dull', 'predictable', 'unfunny', 'wooden', 'tedious', 'poorly', 'badly', 'fail', 'laughable', 'insulting', 'mess', 'disaster', 'unwatchable', 'forgettable', 'weak', 'cheesy', 'silly', 'contrived', 'nonsense', 'idiotic', 'abysmal', 'atrocious', 'bad', 'poor', 'bland', 'unoriginal', 'derivative', 'formulaic', 'cliched', 'rehash', 'pretentious']
    strong = r'\b(?:would not recommend|wouldn.?t recommend|not recommend|do not recommend|don.?t recommend|cannot recommend|waste of (?:time|money)|one of the worst|worst (?:movie|film)|don.?t bother|couldn.?t be bothered|not worth (?:watching|seeing|the time|your time|it)|avoid (?:it|this))\b'
    if re.search(strong, t):
        return -1
    negp = r'(?:not|never|no|hardly|isn.?t|wasn.?t|aren.?t|weren.?t|don.?t|didn.?t|doesn.?t|won.?t|wouldn.?t|couldn.?t|shouldn.?t|cannot|can.?t|without|far from|anything but|nowhere near)\s+(?:\w+\s+){0,3}$'
    negp2 = r'(?:not|never|no|hardly|isn.?t|wasn.?t|aren.?t|don.?t|didn.?t|doesn.?t|won.?t|wouldn.?t|couldn.?t|shouldn.?t|cannot|can.?t|without|far from|anything but|nowhere near)\s+(?:\w+\s+){0,3}'
    score = 0
    pos_c = 0
    neg_c = 0
    for w in pos:
        p = r'\b' + w + r'\b'
        c = len(re.findall(p, t))
        if c:
            nn = len(re.findall(negp2 + w + r'\b', t))
            eff = c - 2 * nn
            if eff > 0:
                pos_c += eff
                score += eff
    for w in neg:
        p = r'\b' + w + r'\b'
        c = len(re.findall(p, t))
        if c:
            pn = len(re.findall(r'(?:not|never|no|hardly|isn.?t|wasn.?t|aren.?t|don.?t|didn.?t|doesn.?t|won.?t|wouldn.?t|without)\s+(?:\w+\s+){0,3}' + w + r'\b', t))
            eff = c - 2 * pn
            if eff > 0:
                neg_c += eff
                score -= eff
    tail = t[int(n * 0.6):]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', tail):
            pre = tail[max(0, m.start() - 35):m.start()]
            if re.search(negp, pre):
                continue
            tail_pos += 1
    for w in neg:
        tail_neg += len(re.findall(r'\b' + w + r'\b', tail))
    score += 2 * tail_pos - 2 * tail_neg
    last = t[int(n * 0.55):]
    if re.search(r'\b(?:not worth|wasn.?t worth|isn.?t worth|not recommend|wouldn.?t recommend|do not recommend|waste of (?:time|money)|avoid|worst|terrible|awful|horrible|boring|disappoint|not too good|not good at all|not funny at all|not interesting|not entertaining|fell flat|falls flat|doesn.?t call for|does not call for|don.?t bother|couldn.?t be bothered|absolutely no need|no need to (?:see|watch|rent))\b', last):
        return -1
    if score >= 5 and pos_c >= 4 and pos_c > neg_c and tail_pos >= tail_neg:
        return 1
    return -1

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



def lf_neg_mixed_tail_net(text):
    import re
    t = text.lower()
    n = len(t)
    cut = int(n * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg = ['worst', 'boring', 'awful', 'poor', 'horrible', 'crap', 'worse', 'waste', 'tedious', 'dull', 'mediocre', 'disappointing', 'disappointed', 'lame', 'stupid', 'ridiculous', 'nonsense', 'fails', 'failed', 'failure', 'mess', 'garbage', 'trash', 'unwatchable', 'painful', 'avoid', 'skip', 'hated', 'hate', 'cheated', 'flat', 'wooden', 'predictable', 'pointless', 'annoying', 'bland', 'forgettable', 'sucks', 'sucked', 'not worth', 'not recommend', "can't recommend", 'cannot recommend', "wouldn't recommend", 'nothing good', 'no good', 'too bad', "don't waste", 'do not waste', "don't bother", 'save your money', 'makes no sense', "doesn't make sense", "just don't get", "didn't get", 'not good', 'not very good', 'bad movie', 'bad film', 'bad acting', 'poor acting', 'terrible', 'worst movie', 'worst film']
    pos = ['great', 'excellent', 'amazing', 'wonderful', 'brilliant', 'beautiful', 'enjoyable', 'entertaining', 'fun', 'masterpiece', 'classic', 'favorite', 'loved', 'love', 'recommend', 'worth watching', 'worth seeing', 'worth your time', 'perfect', 'clever', 'witty', 'touching', 'moving', 'engaging', 'fascinating', 'compelling', 'smart', 'solid', 'superb', 'fantastic', 'impressive', 'delightful', 'charming', 'good movie', 'good film', 'pretty good', 'really good', 'very good', 'well done', 'well-made', 'well acted']
    hneg = 0
    tneg = 0
    hpos = 0
    tpos = 0
    for w in neg:
        pat = r'\b' + re.escape(w) + r'\b'
        hneg += len(re.findall(pat, head))
        tneg += len(re.findall(pat, tail))
    for w in pos:
        pat = r'\b' + re.escape(w) + r'\b'
        hpos += len(re.findall(pat, head))
        tpos += len(re.findall(pat, tail))
    neg_score = hneg + 2.0 * tneg
    pos_score = hpos + 2.0 * tpos
    net = neg_score - pos_score
    if hneg + tneg >= 2 and tneg >= 1 and net >= 2.0:
        return 0
    return -1

def lf_pos_praise_tail_net(text):
    import re
    t = text.lower()
    t = t.replace('not bad', ' notbad ').replace('not great', ' notgreat ').replace('not good', ' notgood ').replace('not very good', ' notverygood ').replace('not that good', ' notthatgood ')
    t = t.replace('not worth watching', ' notworthwatching ').replace('not worth seeing', ' notworthseeing ').replace('not worth your time', ' notworthtime ').replace('not worth it', ' notworthit ')
    n = len(t)
    cut = int(n * 0.65)
    head = t[:cut]
    tail = t[cut:]
    pos = ['excellent', 'amazing', 'wonderful', 'perfect', 'brilliant', 'beautiful', 'enjoyable', 'entertaining', 'fun', 'masterpiece', 'classic', 'favorite', 'loved', 'love', 'recommend', 'worth watching', 'worth seeing', 'worth your time', 'great', 'best', 'clever', 'witty', 'touching', 'moving', 'engaging', 'fascinating', 'compelling', 'smart', 'solid', 'superb', 'fantastic', 'impressive', 'delightful', 'charming', 'well done', 'well-made', 'well acted', 'good movie', 'good film', 'pretty good', 'really good', 'very good', 'well worth', 'must see', 'must-see', 'two thumbs up', 'give it a try', 'check it out']
    neg = ['bad', 'worst', 'boring', 'awful', 'poor', 'horrible', 'crap', 'waste', 'tedious', 'dull', 'mediocre', 'disappointing', 'disappointed', 'lame', 'stupid', 'ridiculous', 'nonsense', 'fails', 'failed', 'mess', 'garbage', 'trash', 'unwatchable', 'painful', 'avoid', 'skip', 'hated', 'hate', 'not worth', 'not recommend', "can't recommend", 'cannot recommend', "wouldn't recommend", 'nothing good', 'no good', 'too bad', "don't waste", "don't bother", 'notgreat', 'notgood', 'notverygood', 'notthatgood']
    hpos = 0
    tpos = 0
    hneg = 0
    tneg = 0
    for w in pos:
        pat = r'\b' + re.escape(w) + r'\b'
        hpos += len(re.findall(pat, head))
        tpos += len(re.findall(pat, tail))
    for w in neg:
        pat = r'\b' + re.escape(w) + r'\b'
        hneg += len(re.findall(pat, head))
        tneg += len(re.findall(pat, tail))
    pos_score = hpos + 2.0 * tpos
    neg_score = hneg + 2.0 * tneg
    net = pos_score - neg_score
    if hpos + tpos >= 2 and tpos >= 1 and net >= 2.0 and tneg <= 1:
        return 1
    return -1

def lf_neg_plot_script_fail(text):
    import re
    t = text.lower()
    t = t.replace('not bad', ' notbad ').replace('not terrible', ' notterrible ').replace('not horrible', ' nothorrible ').replace('not awful', ' notawful ').replace('not boring', ' notboring ')
    nouns = r'(plot|story|script|acting|dialogue|directing|direction|editing|screenplay|character|characters)'
    adjs = r'(bad|poor|terrible|awful|horrible|weak|thin|wooden|boring|dull|stupid|ridiculous|laughable|nonsensical|predictable|messy|flat|unconvincing|confusing|pointless|forgettable|amateurish)'
    p1 = r'\b' + adjs + r'\s+' + nouns + r'\b'
    p2 = r'\b' + nouns + r'\b[^.]{0,40}\b' + adjs + r'\b'
    combo = len(re.findall(p1, t)) + len(re.findall(p2, t))
    strong = 0
    phrases = ['makes no sense', "doesn't make sense", 'no plot', "couldn't follow", 'could not follow', 'waste of time', 'waste of my time', 'waste of two hours', 'i hated this', 'i hated it', 'nothing good', 'not worth', "can't recommend", 'cannot recommend', "wouldn't recommend", 'do not watch', "don't watch", 'avoid this movie', 'skip this movie', 'worst movie', 'worst film']
    for ph in phrases:
        if ph in t:
            strong += 1
    if strong >= 1 or combo >= 2:
        return 0
    return -1

def lf_neg_contrast_disappoint_net(text):
    import re
    t = text.lower()
    n = len(t)
    cut = int(n * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg = ['wanted to like', 'wanted to love', 'really wanted to like', 'had high hopes', 'high expectations', 'expected more', 'expected better', 'could have been', 'should have been', "could've been", "should've been", 'had potential', 'started well', 'starts well', 'started off well', 'good idea', 'great idea', 'promising', 'not what i expected', 'disappointed', 'disappointing', 'let down', 'letdown', 'fell flat', 'falls flat', 'fails to', 'failed to', 'missed the mark', 'misses the mark', 'too bad', 'unfortunately', 'sadly', 'cheated', 'ripped off', 'waste', 'not worth', 'hated', 'hate', "don't get", "didn't get", "don't understand", 'not it', 'not for me', 'not my cup of tea', 'bored', 'boring', 'bad', 'poor', 'worst', 'awful', 'horrible', 'crap', 'dull', 'mediocre', 'lame', 'stupid', 'ridiculous', 'pointless', 'forgettable', 'predictable', 'mess', 'fails', 'failed']
    pos = ['great', 'excellent', 'amazing', 'wonderful', 'enjoyed', 'loved', 'love', 'fun', 'entertaining', 'beautiful', 'brilliant', 'well done', 'worth watching', 'recommend', 'good', 'best', 'perfect', 'clever', 'witty', 'touching', 'moving', 'engaging', 'solid', 'superb', 'fantastic', 'impressive']
    cues = ['wanted to like', 'wanted to love', 'expected more', 'expected better', 'could have been', 'should have been', 'had potential', 'started well', 'starts well', 'good idea', 'great idea', 'promising', 'not what i expected', 'disappointed', 'disappointing', 'let down', 'fell flat', 'falls flat', 'fails to', 'failed to', 'missed the mark', 'misses the mark', 'too bad', 'unfortunately', 'sadly', 'cheated', 'ripped off', "don't get", "didn't get", 'not it', 'not for me', 'not my cup of tea']
    hneg = 0
    tneg = 0
    hpos = 0
    tpos = 0
    hcue = 0
    tcue = 0
    for w in neg:
        pat = r'\b' + re.escape(w) + r'\b'
        hneg += len(re.findall(pat, head))
        tneg += len(re.findall(pat, tail))
    for w in pos:
        pat = r'\b' + re.escape(w) + r'\b'
        hpos += len(re.findall(pat, head))
        tpos += len(re.findall(pat, tail))
    for w in cues:
        pat = r'\b' + re.escape(w) + r'\b'
        hcue += len(re.findall(pat, head))
        tcue += len(re.findall(pat, tail))
    neg_score = hneg + 2.0 * tneg
    pos_score = hpos + 2.0 * tpos
    net = neg_score - pos_score
    if hcue + tcue >= 1 and hneg + tneg >= 2 and tneg >= 1 and net >= 1.5:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_rehash_sequel, lf_pos_emotional_payoff, lf_neg_expectation_gap, lf_neg_mixed_tail_net, lf_pos_praise_tail_net, lf_neg_plot_script_fail, lf_neg_contrast_disappoint_net]
