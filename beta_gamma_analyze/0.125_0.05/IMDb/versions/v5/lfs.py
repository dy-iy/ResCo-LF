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
    neg = ["boring","dull","tedious","pointless","predictable","ridiculous","stupid","awful","terrible","poor","bad","mess","waste","disappointing","lame","annoying","contrived","weak","flat","fails","failed","unfunny","silly","cheap","slow","abysmal","crap","horrible","worst"]
    pos = ["good","great","excellent","amazing","wonderful","brilliant","enjoyable","entertaining","love","loved","favorite","best","perfect","fun","nice","interesting","impressive","moving","touching","worthwhile","kudos","masterpiece","recommend","recommended","grade a","grade b","hit","captivating","fascinating","charming","delightful","solid","decent"]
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
        if pt > nt and pt >= 1:
            return -1
        if pt >= 1 and re.search(r"\b(but|though|although)\s+(a bit|a little|somewhat|slightly|minor|sort of|kind of)\b", tail):
            return -1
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



def lf_neg_craft_criticism_balance(text):
    t = text.lower()
    n = len(t)
    if n < 150:
        return -1
    tail = t[int(n * 0.55):]
    neg_phrases = ['bad acting', 'poor acting', 'wooden acting', 'lousy acting', 'wooden performances', 'stiff performances', 'lousy script', 'weak script', 'bad script', 'terrible script', 'bad dialogue', 'terrible dialogue', 'lousy dialogue', 'predictable plot', 'thin plot', 'paper-thin', 'paper thin', 'cardboard characters', 'flat characters', 'one-dimensional', 'poorly written', 'badly written', 'poorly directed', 'badly directed', 'amateurish', 'incoherent', 'makes no sense', 'doesn t make sense', 'does not make sense', 'contrived', 'cliched', 'cliche', 'formulaic', 'derivative', 'rip-off', 'ripoff', 'plagiarized', 'plagiarised', 'copy of', 'unfunny', 'not funny', 'not scary', 'not interesting', 'fails to', 'failed to', 'fails at', 'pointless', 'tedious', 'boring', 'dull', 'monotonous', 'drivel', 'crap', 'garbage', 'trash', 'sucks', 'atrocious', 'unwatchable', 'painful', 'ludicrous', 'absurd', 'ridiculous', 'stupid', 'pathetic', 'insulting', 'disaster', 'abysmal', 'dreadful']
    pos = ['good', 'great', 'excellent', 'wonderful', 'enjoyed', 'loved', 'liked', 'fun', 'interesting', 'brilliant', 'amazing', 'effective', 'talented', 'impressive', 'beautiful', 'perfect', 'well made', 'well acted', 'well written', 'solid', 'charming', 'entertaining', 'worthwhile']
    neg_tail = 0
    neg_total = 0
    for p in neg_phrases:
        c = t.count(p)
        if c:
            neg_total += c
            neg_tail += tail.count(p)
    pos_total = 0
    for w in pos:
        pos_total += t.count(w)
    pos_total -= t.count('not interesting')
    if pos_total < 0:
        pos_total = 0
    neg_score = 2 * neg_tail + neg_total
    if neg_score >= 3 and neg_tail >= 1 and neg_score >= pos_total + 1:
        return 0
    if neg_score >= 5 and neg_total >= 2 and neg_score >= pos_total:
        return 0
    return -1

def lf_pos_subjective_enjoyment(text):
    t = text.lower()
    n = len(t)
    if n < 120:
        return -1
    tail = t[int(n * 0.55):]
    pos_phrases = ['i loved', 'i really loved', 'i loved it', 'i liked it', 'i really liked', 'i liked this', 'i enjoyed', 'really enjoyed', 'i really enjoyed', 'enjoyed it', 'had fun', 'had a great time', 'i had a blast', 'was entertained', 'entertained me', 'kept me entertained', 'i was pleasantly surprised', 'pleasantly surprised', 'i was impressed', 'really impressed', 'i was hooked', 'couldn t stop watching', 'couldn t take my eyes off', 'i was really excited', 'worked for me', 'it worked for me', 'still worked for me', 'won me over', 'won me', 'thumbs up', 'worth watching', 'worth a watch', 'worth your time', 'well worth', 'definitely worth', 'i recommend', 'i would recommend', 'i would advise you to watch', 'advise you to watch', 'check it out', 'i d watch it again', 'watch it again', 'one you won t forget', 'something really cool', 'really cool', 'great fun', 'so much fun', 'a lot of fun', 'good time']
    neg_phrases = ['waste of time', 'not worth', 'don t watch', 'do not watch', 'avoid', 'worst', 'awful', 'terrible', 'boring', 'hated', 'disappointed', 'disappointing', 'not good', 'bad movie', 'bad film', 'give it a miss', 'save your time', 'watch something else', 'don t bother']
    pos_tail = 0
    pos_total = 0
    for p in pos_phrases:
        c = t.count(p)
        if c:
            pos_total += c
            pos_tail += tail.count(p)
    neg_tail = 0
    neg_total = 0
    for p in neg_phrases:
        c = t.count(p)
        if c:
            neg_total += c
            neg_tail += tail.count(p)
    pos_score = 2 * pos_tail + pos_total
    neg_score = 2 * neg_tail + neg_total
    if pos_tail >= 1 and pos_score >= 3 and pos_score >= neg_score + 2:
        return 1
    if pos_total >= 3 and neg_tail == 0 and pos_score >= neg_score + 3:
        return 1
    return -1

def lf_neg_deflation_verdict(text):
    t = text.lower()
    n = len(t)
    if n < 120:
        return -1
    tail = t[int(n * 0.55):]
    strong = ['not worth', 'isn t worth', 'wasn t worth', 'didn t live up', 'doesn t live up', 'did not live up', 'does not live up', 'waste of time', 'wasting your time', 'waste my time', 'waste of my time', 'save your time', 'save yourself', 'give it a miss', 'give this a miss', 'give this one a miss', 'watch something else', 'watch something better', 'don t bother', 'do not bother', 'missed opportunity', 'wasted opportunity', 'wasted potential', 'go to waste', 'could have been better', 'could have been great', 'could have been much', 'not a good movie', 'not a good film', 'not a great movie', 'not a great film', 'not recommend', 'wouldn t recommend', 'would not recommend', 'won t enjoy', 'will not enjoy', 'not enjoy it', 'didn t enjoy', 'did not enjoy', 'don t say i didn t warn', 'you have been warned', 'consider yourself warned', 'not what i expected', 'not what it could have been', 'aren t enough to make', 'isn t enough to make', 'not enough to make', 'falls short', 'fall short', 'fell short']
    weak = ['not enough', 'could be better', 'not very good', 'not that good', 'not so good']
    pos = ['good', 'great', 'excellent', 'wonderful', 'enjoyed', 'loved', 'liked', 'fun', 'interesting', 'brilliant', 'amazing', 'solid', 'effective', 'talented', 'impressive', 'beautiful', 'perfect', 'well made', 'well acted', 'worthwhile']
    neg = ['bad', 'awful', 'terrible', 'worst', 'boring', 'poor', 'stupid', 'dull', 'waste', 'disappointing', 'disappointed', 'lousy', 'weak', 'fails', 'failed', 'mediocre', 'predictable', 'ridiculous', 'horrible', 'nonsense', 'mess', 'flat', 'lifeless', 'pointless', 'sucks', 'garbage', 'crap', 'trash', 'atrocious', 'drivel']
    strong_tail = 0
    strong_total = 0
    for p in strong:
        c = t.count(p)
        if c:
            strong_total += c
            strong_tail += tail.count(p)
    weak_tail = 0
    weak_total = 0
    for p in weak:
        c = t.count(p)
        if c:
            weak_total += c
            weak_tail += tail.count(p)
    neg_tail = 0
    for w in neg:
        neg_tail += tail.count(w)
    pos_total = 0
    for w in pos:
        pos_total += t.count(w)
    if strong_tail >= 1 and pos_total <= 2 * strong_total + 5:
        return 0
    if strong_total >= 1 and neg_tail >= 1 and pos_total <= 2 * strong_total + 2 * neg_tail + 3:
        return 0
    if weak_tail >= 1 and neg_tail >= 1 and pos_total <= 2 * weak_total + 2 * neg_tail + 3:
        return 0
    return -1



def lf_pos_fan_recommend(text):
    t = text.lower()
    triggers = ['if you like', 'if you enjoy', 'if you love', 'if you are a fan', 'for fans of', 'fans of', 'those who enjoy', 'anyone who enjoys', 'anyone who likes', 'worth checking out', 'worth a look', 'well worth', 'you will not be disappointed', 'give it a try', 'give it a chance', 'do yourself a favor', 'not to be missed', 'must see', 'must-see', 'must watch', 'recommended']
    neg_phrases = ['do not bother', 'avoid', 'waste of time', 'worst', 'awful', 'terrible', 'boring', 'dull', 'pointless', 'not worth', 'would not recommend', 'cannot recommend', 'skip it', 'miss this', 'do not waste', 'you will not like']
    pos_phrases = ['enjoy', 'enjoyed', 'love', 'loved', 'like', 'liked', 'great', 'good', 'excellent', 'wonderful', 'fun', 'funny', 'hilarious', 'entertaining', 'worth', 'recommend', 'classic', 'gem', 'favorite', 'best', 'satisfying', 'solid', 'amazing', 'brilliant', 'charming', 'delightful']
    trig_hits = sum(1 for p in triggers if p in t)
    if trig_hits == 0:
        return -1
    pos_hits = 0
    neg_hits = 0
    score = 0
    for p in pos_phrases:
        c = t.count(p)
        if c:
            pos_hits += c
            score += c
    for p in neg_phrases:
        c = t.count(p)
        if c:
            neg_hits += c
            score -= c
    if pos_hits < 2:
        return -1
    tail = t[-max(1, int(len(t) * 0.35)):]
    score += sum(tail.count(p) for p in pos_phrases) - sum(tail.count(p) for p in neg_phrases)
    if score >= 2 and pos_hits > neg_hits:
        return 1
    return -1

def lf_neg_only_good_concession(text):
    import re
    t = text.lower()
    pat = r'\b(the only (good|redeeming|likable|likeable|enjoyable|decent|positive|saving) (thing|part|aspect|character|element|performance|scene)|only good (thing|part|scene|moment)|few (good|decent|redeeming) (things|parts|moments|scenes)|good (premise|idea|concept|lesson) (but|though|however|unfortunately)|wanted to like|really wanted to like|tried to like|had high hopes|sounded like a good|looked promising)\b'
    if not re.search(pat, t):
        return -1
    neg_terms = ['but', 'unfortunately', 'however', 'though', 'failed', 'fails', 'let down', 'disappointing', 'disappointment', 'bad', 'poor', 'awful', 'terrible', 'boring', 'dull', 'waste', 'pointless', 'annoying', 'mess', 'lacks', 'lacking', 'not good', 'did not like', 'not worth', 'could not', 'cannot', 'never']
    neg_count = sum(1 for w in neg_terms if w in t)
    if neg_count >= 2:
        return 0
    return -1

def lf_pos_nostalgia_warmth(text):
    t = text.lower()
    nostalgia = ['remember seeing', 'remember watching', 'when i was a kid', 'as a kid', 'childhood', 'grew up watching', 'grew up with', 'fond memories', 'nostalgia', 'nostalgic', 'used to watch', 'saturday morning', 'matinee', 'from my youth', 'back in the day', 'i remember', 'saw this when', 'years ago', 'still love', 'still holds up', 'my favorite', 'my favourite']
    pos = ['love', 'loved', 'enjoy', 'enjoyed', 'great', 'wonderful', 'hilarious', 'funny', 'fun', 'favorite', 'favourite', 'classic', 'charming', 'delightful', 'recommend', 'grateful', 'glad', 'happy', 'best', 'amazing', 'excellent', 'enjoyable', 'treasure', 'gem', 'satisfying', 'beautiful', 'moving', 'memorable']
    neg = ['worst', 'awful', 'terrible', 'boring', 'dull', 'hate', 'hated', 'disappointed', 'disappointing', 'waste', 'bad', 'poor', 'annoying', 'stupid', 'pointless', 'horrible']
    nost_hits = sum(1 for p in nostalgia if p in t)
    if nost_hits < 1:
        return -1
    pos_hits = 0
    neg_hits = 0
    score = 0
    for p in pos:
        c = t.count(p)
        if c:
            pos_hits += c
            score += c
    for p in neg:
        c = t.count(p)
        if c:
            neg_hits += c
            score -= c
    if pos_hits < 2:
        return -1
    tail = t[-max(1, int(len(t) * 0.35)):]
    score += sum(tail.count(p) for p in pos) - sum(tail.count(p) for p in neg)
    if score >= 2 and pos_hits > neg_hits:
        return 1
    return -1

def lf_neg_wasted_potential_balance(text):
    t = text.lower()
    neg_phrases = ['could have been', 'wasted potential', 'missed opportunity', 'fell flat', 'falls flat', 'disappointing', 'disappointment', 'let down', 'letdown', 'fails to', 'failed to', 'not worth', 'never gets', 'pointless', 'poorly', 'mediocre', 'tedious', 'boring', 'dull', 'lacks', 'lacking', 'no real', 'does not work', 'did not work', 'supposed to be', 'wasted']
    pos_phrases = ['good', 'great', 'excellent', 'wonderful', 'enjoyed', 'liked', 'love', 'best', 'recommend', 'worth watching', 'well done', 'solid', 'fun', 'entertaining', 'interesting', 'promising', 'brilliant', 'amazing', 'classic', 'satisfying', 'charming']
    neg_hits = 0
    pos_hits = 0
    score = 0
    for p in neg_phrases:
        c = t.count(p)
        if c:
            neg_hits += c
            score += c
    for p in pos_phrases:
        c = t.count(p)
        if c:
            pos_hits += c
            score -= c
    if neg_hits < 2:
        return -1
    tail = t[-max(1, int(len(t) * 0.35)):]
    tail_neg = sum(tail.count(p) for p in neg_phrases)
    tail_pos = sum(tail.count(p) for p in pos_phrases)
    score += tail_neg - tail_pos
    if score >= 2 and tail_neg >= 1:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_pos_quality_balance, lf_neg_subtle_balance, lf_neg_density_verdict, lf_neg_avoid_pattern, lf_neg_craft_criticism_balance, lf_pos_subjective_enjoyment, lf_neg_deflation_verdict, lf_pos_fan_recommend, lf_neg_only_good_concession, lf_pos_nostalgia_warmth, lf_neg_wasted_potential_balance]
