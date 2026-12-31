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
    guard = re.compile(r"\b(?:not|n't|never|hardly|barely|less|no longer|isn't|wasn't|aren't|didn't|doesn't|don't|won't|rather than)\s+(?:\w+\s+){0,2}$")
    cn = 0
    for w in neg:
        for m in re.finditer(r"\b" + w + r"\b", t):
            if guard.search(t[max(0, m.start()-30):m.start()]):
                continue
            cn += 1
            break
    cp = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            cp += 1
    cut = max(int(len(t) * 0.65), len(t) - 450)
    tail = t[cut:]
    tn = 0
    for w in neg:
        for m in re.finditer(r"\b" + w + r"\b", tail):
            if guard.search(tail[max(0, m.start()-30):m.start()]):
                continue
            tn += 1
            break
    tp = 0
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



def lf_neg_tail_reversal_lex(text):
    t = text.lower()
    pos = ['good', 'great', 'excellent', 'wonderful', 'amazing', 'beautiful', 'enjoyable', 'entertaining', 'funny', 'interesting', 'loved', 'liked it', 'well made', 'well acted', 'solid', 'nice', 'decent', 'classic', 'gem', 'terrific', 'fantastic', 'superb', 'satisfying']
    neg = ['bad', 'terrible', 'awful', 'horrible', 'boring', 'dull', 'stupid', 'ridiculous', 'lame', 'poorly', 'sloppy', 'amateurish', 'disappointed', 'disappointing', 'waste', 'wasted', 'worst', 'fails', 'failed', 'failure', 'mess', 'cheated', 'unfortunately', 'not worth', 'not good', 'not great', 'not funny', 'not scary', 'couldn', 'can t recommend', 'doesn t work', 'falls apart', 'lacks', 'flat', 'predictable', 'contrived', 'annoying', 'tedious']
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        pos_hits += t.count(w)
    for w in neg:
        neg_hits += t.count(w)
    marks = ['however', 'but', 'unfortunately', 'though', 'although', 'yet', 'overall', 'in the end', 'all in all', 'bottom line']
    idx = -1
    for m in marks:
        j = t.rfind(m)
        if j > idx:
            idx = j
    if idx >= 0:
        tail = t[idx:]
    else:
        tail = t[int(len(t) * 0.65):]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        tail_pos += tail.count(w)
    for w in neg:
        tail_neg += tail.count(w)
    net = (neg_hits + 2 * tail_neg) - (pos_hits + 2 * tail_pos)
    if net >= 3 and (neg_hits + tail_neg) >= 2 and tail_neg >= tail_pos:
        return 0
    return -1

def lf_neg_quality_defect_lex(text):
    t = ' ' + text.lower().replace('\n', ' ') + ' '
    neg = ['disjointed', 'plot holes', 'plot hole', 'contradictory', 'sloppy', 'poorly written', 'poorly made', 'bad storytelling', 'wooden acting', 'bad acting', 'amateurish', 'low budget', 'cheap', 'cardboard', 'laughable', 'unintentionally funny', 'makes no sense', 'made very little sense', 'little sense', 'doesn t make sense', 'no sense', 'wasted potential', 'falls flat', 'falls apart', 'doesn t work', 'didn t work', 'overacted', 'over the top', 'forced', 'exaggerated', 'dated', 'outdated', 'cliched', 'cliche', 'predictable', 'contrived', 'tedious', 'boring', 'dull', 'slow paced', 'too long', 'dragged', 'annoying characters', 'unlikable', 'unsympathetic', 'not scary', 'not funny', 'not interesting', 'pointless', 'painful to watch', 'hard to sit through']
    pos = ['good', 'great', 'excellent', 'enjoyed', 'loved', 'worth watching', 'recommend', 'well acted', 'well made', 'interesting', 'enjoyable', 'classic', 'masterpiece', 'wonderful', 'amazing', 'beautiful']
    neg_n = 0
    pos_n = 0
    for w in neg:
        neg_n += t.count(w)
    for w in pos:
        pos_n += t.count(w)
    if neg_n >= 2 and neg_n > pos_n + 1:
        return 0
    if neg_n >= 1 and pos_n == 0 and (t.count('painful to watch') + t.count('hard to sit through') + t.count('makes no sense')) >= 1:
        return 0
    return -1

def lf_pos_tail_endorse_lex(text):
    t = text.lower()
    pos = ['excellent', 'wonderful', 'amazing', 'fantastic', 'superb', 'brilliant', 'beautiful', 'delightful', 'charming', 'hilarious', 'funny', 'enjoyable', 'entertaining', 'gripping', 'compelling', 'satisfying', 'poignant', 'heartfelt', 'refreshing', 'impressive', 'well made', 'well acted', 'well written', 'worth watching', 'worth a watch', 'would recommend', 'must see', 'loved it', 'really liked', 'enjoyed it', 'hidden gem', 'classic', 'favorite']
    neg = ['boring', 'dull', 'terrible', 'awful', 'bad', 'worst', 'waste', 'stupid', 'ridiculous', 'lame', 'disappointed', 'disappointing', 'poorly', 'sloppy', 'annoying', 'tedious', 'predictable', 'not worth', 'not good', 'fails', 'flat', 'mess', 'cheap']
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        pos_hits += t.count(w)
    for w in neg:
        neg_hits += t.count(w)
    marks = ['overall', 'in the end', 'all in all', 'bottom line', 'final verdict', 'to sum up']
    idx = -1
    for m in marks:
        j = t.rfind(m)
        if j > idx:
            idx = j
    if idx >= 0:
        tail = t[idx:]
    else:
        tail = t[int(len(t) * 0.65):]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        tail_pos += tail.count(w)
    for w in neg:
        tail_neg += tail.count(w)
    net = (pos_hits + 2 * tail_pos) - (neg_hits + 2 * tail_neg)
    if net >= 3 and (pos_hits + tail_pos) >= 2 and tail_pos >= tail_neg:
        return 1
    return -1

def lf_neg_first_person_frustration(text):
    t = ' ' + text.lower().replace('\n', ' ') + ' '
    neg_phr = ['i was disappointed', 'i am disappointed', 'i m disappointed', 'i was so disappointed', 'i hated', 'hate this movie', 'hate this film', 'i felt cheated', 'waste of my time', 'wasted my time', 'wasted two hours', 'bored me to tears', 'bored me', 'couldn t wait for it to end', 'could not wait for it to end', 'turned it off', 'walked out', 'i regret', 'i can t recommend', 'i cannot recommend', 'i wouldn t recommend', 'i really don t get', 'i just don t get', 'i don t get', 'not what i expected', 'expected much more', 'expected better', 'wanted to like', 'fell asleep', 'two stars', '1 out of 10', '2 out of 10', 'avoid this movie', 'avoid this film', 'skip it', 'don t bother', 'save your money', 'rental at best', 'watch once']
    pos_phr = ['good', 'great', 'excellent', 'enjoyed', 'loved', 'fun', 'worth watching', 'worth a watch', 'recommend', 'beautiful', 'amazing', 'wonderful', 'favorite', 'masterpiece']
    neg = 0
    pos = 0
    for p in neg_phr:
        neg += t.count(p)
    for p in pos_phr:
        pos += t.count(p)
    strong = t.count('waste of my time') + t.count('i hated') + t.count('couldn t wait for it to end') + t.count('fell asleep')
    if neg >= 2 and neg > pos:
        return 0
    if strong >= 1 and pos <= 1:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_lexicon_long, lf_pos_lexicon_long, lf_pos_endorse_emotion, lf_neg_tail_reversal_lex, lf_neg_quality_defect_lex, lf_pos_tail_endorse_lex, lf_neg_first_person_frustration]
