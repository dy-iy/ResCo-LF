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
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    n = len(t)
    tail = t[int(n * 0.65):]
    if re.search(r"(?:do not|don t|didn t|would not|wouldn t)\s+recommend|not worth|waste of|stay away|don t watch|do not watch|don t bother|never get (?:those|these|my)|skip (?:it|this)|avoid this", tail):
        return -1
    negpre = r"(?:\b(?:not|never|no|hardly|barely)\s+(?:\w+\s+){0,2}|\b(?:isn|wasn|aren|don|doesn|didn|won|couldn|shouldn|wouldn|can)\s*t\s+(?:\w+\s+){0,1})$"
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        for m in re.finditer(r"\b" + w + r"\b", t):
            i = m.start()
            pre = t[max(0, i - 28):i]
            if '.' in pre:
                pre = pre[pre.rfind('.') + 1:]
            pre = pre.replace("'", " ").replace("\u2019", " ")
            post = t[i + len(w):i + len(w) + 18]
            if re.search(negpre, pre):
                continue
            if re.match(r"\s+(?:potential|expectations|disappointment|promise|premise|idea|concept|intentions|opportunity|plan)", post):
                continue
            pos_c += 1
            score += 1
            if i >= int(n * 0.65):
                score += 1
    for w in neg:
        for m in re.finditer(r"\b" + w + r"\b", t):
            i = m.start()
            pre = t[max(0, i - 28):i]
            if '.' in pre:
                pre = pre[pre.rfind('.') + 1:]
            pre = pre.replace("'", " ").replace("\u2019", " ")
            if re.search(negpre, pre):
                score += 1
                continue
            neg_c += 1
            score -= 1
            if i >= int(n * 0.65):
                score -= 1
    if score >= 4 and pos_c >= 4 and pos_c > neg_c:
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



def lf_neg_confusion_cheated_balance(text):
    import re
    t = text.lower()
    n = len(t)
    mid = int(n * 0.5)
    tail = t[int(n * 0.72):]
    if re.search(r"(?:you ll|you will|you d|you would)\s+(?:like|love|enjoy)", tail):
        return -1
    if re.search(r"(?:i (?:strongly |highly )?recommend|worth (?:watching|seeing)|must see|a must watch|highly recommended)", tail):
        return -1
    neg_terms = ['did not get', 'do not get', 'does not make sense', 'did not make sense', 'makes no sense', 'no sense', 'bewilder', 'confus', 'lost on me', 'do not understand', 'did not understand', 'what was the point', 'felt cheated', 'cheated out', 'wasted my time', 'waste of time', 'two hours of my life', 'pointless', 'incoherent', 'muddled', 'illogical', 'contrived', 'plot hole', 'no plot', 'no story', 'nothing happens', 'self indulgent', 'pretentious', 'boring', 'dull', 'terrible', 'awful', 'horrible', 'worst', 'stupid', 'ridiculous', 'laughable', 'disappointing', 'disappointed', 'poor', 'weak', 'flat', 'wooden', 'amateurish', 'cheap', 'disaster', 'fails', 'failed', 'not interesting', 'not funny', 'not scary', 'not believable', 'not convincing', 'not entertaining', 'not enjoyable']
    pos_terms = ['great', 'excellent', 'brilliant', 'wonderful', 'amazing', 'loved', 'enjoyed', 'fun', 'entertaining', 'recommend', 'satisfying', 'masterpiece', 'perfect', 'beautiful', 'compelling', 'touching', 'moving', 'clever', 'smart', 'well acted', 'well written', 'well directed', 'effective', 'solid', 'memorable']
    negpre = r"(?:\b(?:not|never|no|hardly|barely|dont|isnt|wasnt|doesnt|cannot)\s*$)|(?:\b(?:isn|wasn|aren|don|doesn|didn|won|couldn|shouldn|wouldn|can)\s+t\s*$)"
    neg = 0
    for w in neg_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pre = t[max(0, i - 18):i]
            post = t[i + len(w):i + len(w) + 14]
            if not re.search(negpre, pre) and not re.match(r"\s*(?:event|tragedy|war|incident|history|crime|genocide|atrocit)", post):
                neg += 2 if i >= mid else 1
            start = i + len(w)
    pos = 0
    for w in pos_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pre = t[max(0, i - 18):i]
            if 'not ' not in pre and 'never ' not in pre and 'no ' not in pre:
                pos += 2 if i >= mid else 1
            start = i + len(w)
    if neg >= 4 and neg >= pos + 2:
        return 0
    return -1

def lf_pos_underrated_defense(text):
    import re
    t = text.lower()
    n = len(t)
    mid = int(n * 0.5)
    tail = t[int(n * 0.7):]
    defense = ['underrated', 'overlooked', 'hidden gem', 'cult classic', 'deserves better', 'deserves more credit', 'deserves more attention', 'better than i expected', 'pleasantly surprised', 'ignore the bad reviews', 'ignore the negative reviews', 'despite the bad reviews', 'do not let the bad reviews', 'not as bad as', 'worth a watch', 'worth checking out', 'worth seeing', 'give it a chance', 'give this a chance', 'deserves to be seen', 'why all the bad reviews', 'bad reviews are wrong', 'the bad reviews are wrong']
    comparatives = ['far better than', 'much better than', 'a lot better than']
    pos_terms = ['great', 'excellent', 'good', 'fun', 'entertaining', 'enjoyable', 'well made', 'well acted', 'solid', 'effective', 'engaging', 'interesting', 'compelling', 'satisfying', 'loved', 'recommend', 'worth', 'better', 'best', 'classic', 'gem', 'surprising', 'impressive', 'memorable', 'funny', 'clever', 'smart', 'beautiful', 'touching', 'moving']
    neg_terms = ['boring', 'dull', 'terrible', 'awful', 'horrible', 'worst', 'waste', 'pointless', 'disappointing', 'disappointed', 'stupid', 'ridiculous', 'poor', 'weak', 'a mess', 'disaster', 'fails', 'failed', 'tedious', 'predictable', 'laughable', 'forgettable', 'mediocre', 'bad acting', 'bad script', 'bad writing', 'cheap', 'amateurish']
    if re.search(r"(?:don t|dont|do not|never|won t|shouldn t)\s+(?:watch|see|bother|rent)", tail):
        return -1
    if re.search(r"(?:miss this|skip this|avoid this|miss it|skip it|pass on this)", tail):
        return -1
    if re.search(r"(?:not worth (?:watching|seeing|it|your time|the time)|waste of (?:my |your |the )?time)", tail):
        return -1
    d = 0
    for w in defense:
        if w in t:
            d += 3
    for w in comparatives:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            post = t[i + len(w):i + len(w) + 14]
            pre = t[max(0, i - 24):i]
            if not re.match(r"\s*(?:this|that)\b", post) and not re.search(r"(?:has|have|had|done|seen|made)\s+$", pre):
                d += 3
            start = i + len(w)
    p = 0
    for w in pos_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pre = t[max(0, i - 18):i]
            if 'not ' not in pre and 'never ' not in pre and 'no ' not in pre:
                p += 2 if i >= mid else 1
            start = i + len(w)
    ng = 0
    for w in neg_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pre = t[max(0, i - 18):i]
            if 'not ' not in pre and 'never ' not in pre and 'no ' not in pre:
                ng += 2 if i >= mid else 1
            start = i + len(w)
    if d >= 3 and p + d >= ng + 4:
        return 1
    return -1

def lf_neg_warning_advice(text):
    import re
    t = text.lower()
    pats = [
        r'don.?t waste (your |the |any )?(time|money|hours)',
        r'don.?t bother',
        r'save (your |the )?(time|money)',
        r'avoid (this|it|the film|the movie)',
        r'steer clear',
        r'stay away from (this|it|the film|the movie)',
        r'skip (this|it|the film|the movie)',
        r'give (this|it) a miss',
        r'not worth (your |the )?(time|money|watching|renting|seeing|buying)',
        r'waste of (my |your |the |a |two |three )?(time|hours|money)',
        r'do yourself a favou?r and (skip|avoid)',
        r'you.?ll (regret|be sorry|be disappointed)',
        r'don.?t say i didn.?t warn',
        r'not worth the (ticket|price|rental)',
        r'save yourself (the|from)'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_craft_praise_balance(text):
    t = text.lower()
    n = len(t)
    mid = int(n * 0.5)
    pos_terms = ['great acting', 'great performance', 'excellent performance', 'excellent acting', 'brilliant performance', 'brilliant acting', 'superb', 'outstanding performance', 'well acted', 'well written', 'well directed', 'well made', 'strong performance', 'powerful performance', 'convincing', 'captivating', 'compelling', 'memorable', 'standout', 'nuanced', 'wonderful performance', 'beautiful performance', 'fantastic performance', 'amazing performance', 'touching', 'moving', 'heartfelt', 'satisfying', 'effective', 'enjoyable', 'entertaining', 'fun to watch', 'worth watching', 'worth seeing', 'works well', 'a joy to watch', 'top notch', 'first rate', 'spot on', 'delivers']
    neg_terms = ['boring', 'dull', 'terrible', 'awful', 'horrible', 'worst', 'bad acting', 'poorly written', 'poorly directed', 'waste', 'pointless', 'predictable', 'stupid', 'ridiculous', 'disappointing', 'disappointed', 'tedious', 'flat', 'wooden', 'amateurish', 'a mess', 'disaster', 'fails', 'failed']
    pos = 0
    for w in pos_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pos += 2 if i >= mid else 1
            start = i + len(w)
    neg = 0
    for w in neg_terms:
        start = 0
        while True:
            i = t.find(w, start)
            if i < 0:
                break
            pre = t[max(0, i - 18):i]
            if 'not ' not in pre and 'never ' not in pre:
                neg += 2 if i >= mid else 1
            start = i + len(w)
    if pos >= 4 and pos >= neg * 2:
        return 1
    return -1



def lf_pos_tail_lexicon_balance(text):
    import re
    t = text.lower()
    pos = ['excellent','amazing','wonderful','brilliant','perfect','great','superb','fantastic','enjoyed','enjoyable','delightful','charming','hilarious','solid','impressive','recommend','worth','loved','love','favorite','favourite','classic','masterpiece','beautiful','funny','clever','touching','gripping']
    neg = ['bad','worst','awful','boring','stupid','poor','crap','worse','waste','dull','pointless','terrible','horrible','disappointed','lame','tedious','unfunny','overrated','annoying','disappointing','ruined','mediocre']
    words = t.replace('-', ' ').split()
    if len(words) < 40:
        return -1
    n_w = len(words)
    tail = ' '.join(words[int(n_w * 0.65):])
    if re.search(r"(?:do not|don t|didn t|would not|wouldn t|won t|cannot|can t)\s+(?:recommend|watch|bother|buy|rent)", tail):
        return -1
    if re.search(r"(?:not|never)\s+(?:worth|funny|good|great|interesting|entertaining|enjoyable|scary|believable)|waste of|never get (?:those|these|my)|stay away", tail):
        return -1
    nchar = len(t)
    tail_start = int(nchar * 0.65)
    negators = r"\b(?:not|never|no|hardly|barely|isn t|wasn t|aren t|don t|doesn t|didn t|won t|couldn t|shouldn t|wouldn t|can t|cannot)\b"
    score = 0.0
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        used = 0
        for m in re.finditer(r"\b" + w + r"\b", t):
            if used >= 2:
                break
            i = m.start()
            pre = t[max(0, i - 30):i]
            if '.' in pre:
                pre = pre[pre.rfind('.'):]
            pre = pre.replace("'", " ").replace("\u2019", " ")
            if re.search(negators, pre) and not re.search(r"not\s+only", pre):
                continue
            used += 1
            pos_hits += 1
            score += 2.0 if i >= tail_start else 1.0
    for w in neg:
        used = 0
        for m in re.finditer(r"\b" + w + r"\b", t):
            if used >= 2:
                break
            i = m.start()
            pre = t[max(0, i - 30):i]
            if '.' in pre:
                pre = pre[pre.rfind('.'):]
            pre = pre.replace("'", " ").replace("\u2019", " ")
            if re.search(negators, pre):
                continue
            used += 1
            neg_hits += 1
            score -= 2.0 if i >= tail_start else 1.0
    if pos_hits < 2:
        return -1
    if score >= 3.0 and pos_hits >= neg_hits + 2:
        return 1
    return -1

def lf_neg_tail_lexicon_balance(text):
    t = text.lower()
    neg = ['bad','worst','awful','boring','stupid','poor','crap','worse','waste','dull','pointless','ridiculous','mess','lame','fails','failed','disappointed','terrible','horrible','tedious','disappointing','pathetic','unfunny','bland','mediocre']
    pos = ['good','great','best','excellent','enjoy','enjoyed','love','loved','wonderful','brilliant','amazing','perfect','fun','funny','nice','fine','better']
    words = t.replace('-', ' ').split()
    if len(words) < 40:
        return -1
    n = len(words)
    tail_start = int(n * 0.65)
    score = 0.0
    neg_hits = 0
    pos_hits = 0
    for i, w in enumerate(words):
        ww = w.strip('.,!?;:()')
        if ww in neg:
            wgt = 2.0 if i >= tail_start else 1.0
            score -= wgt
            neg_hits += 1
        elif ww in pos:
            wgt = 2.0 if i >= tail_start else 1.0
            score += wgt
            pos_hits += 1
    if neg_hits < 2:
        return -1
    if score <= -3.0 and neg_hits >= pos_hits + 2:
        return 0
    return -1

def lf_neg_dull_pacing_balance(text):
    t = text.lower()
    neg = ['boring','dull','tedious','slow','dragged','drags','pointless','uninteresting','lacks','lacking','poorly','weak','flat','repetitive','predictable','confusing','incoherent','messy','amateurish','cheap','bland','forgettable','bored','boredom','waste','wasted']
    pos = ['engaging','entertaining','exciting','gripping','fun','funny','enjoyable','great','good','interesting','charming','clever','smart','solid']
    words = t.replace('-', ' ').split()
    if len(words) < 50:
        return -1
    n = len(words)
    tail_start = int(n * 0.6)
    score = 0.0
    neg_hits = 0
    pos_hits = 0
    for i, w in enumerate(words):
        ww = w.strip('.,!?;:()')
        if ww in neg:
            wgt = 2.0 if i >= tail_start else 1.0
            score -= wgt
            neg_hits += 1
        elif ww in pos:
            wgt = 2.0 if i >= tail_start else 1.0
            score += wgt
            pos_hits += 1
    if neg_hits < 2:
        return -1
    if score <= -2.5 and neg_hits >= pos_hits + 1:
        return 0
    return -1



def lf_pos_emotional_payoff_balance(text):
    t = text.lower()
    if len(t) < 80:
        return -1
    pos = ['satisfying ending', 'satisfying conclusion', 'powerful ending', 'moving', 'touching', 'heartwarming', 'heartfelt', 'beautiful', 'beautifully', 'poignant', 'memorable', 'lasting impression', 'stays with you', 'resonates', 'uplifting', 'charming', 'delightful', 'enjoyable', 'enjoyed', 'wonderful', 'excellent', 'amazing', 'fantastic', 'brilliant', 'great', 'loved', 'favorite', 'gem', 'masterpiece', 'works well', 'effective', 'well made', 'worth watching', 'worth your time', 'recommend']
    neg = ['boring', 'dull', 'tedious', 'bad', 'worst', 'awful', 'terrible', 'waste', 'disappointing', 'pointless', 'a mess', 'total mess', 'fails', 'flat', 'lifeless', 'predictable', 'forgettable', 'not worth', 'not great', 'not good', 'no good', 'do not recommend', 'don t recommend', 'dont recommend', 'avoid', 'skip']
    tail = t[int(len(t) * 0.65):]
    pos_score = 0
    neg_score = 0
    for w in pos:
        c = t.count(w)
        if c:
            pos_score += c + 2 * tail.count(w)
    for w in neg:
        c = t.count(w)
        if c:
            neg_score += c + 2 * tail.count(w)
    if pos_score >= 2 and pos_score - neg_score >= 2:
        return 1
    return -1

def lf_neg_script_logic_defects(text):
    t = text.lower()
    if len(t) < 80:
        return -1
    neg = ['plot hole', 'plot holes', 'incoherent', 'nonsensical', 'makes no sense', 'made no sense', 'does not make sense', 'did not make sense', 'contrived', 'predictable', 'formulaic', 'cliched', 'cliche', 'bad dialogue', 'poor dialogue', 'terrible dialogue', 'wooden', 'bad acting', 'poor acting', 'terrible acting', 'wooden acting', 'poorly written', 'badly written', 'bad writing', 'poor writing', 'terrible writing', 'lazy writing', 'hackneyed', 'underdeveloped', 'underwritten', 'wasted cast', 'miscast', 'weak plot', 'thin plot', 'flimsy', 'illogical', 'absurd', 'ridiculous', 'a mess', 'total mess', 'hot mess', 'disaster', 'train wreck', 'boring', 'dull', 'tedious', 'dragged', 'drags on']
    pos = ['well written', 'great script', 'brilliant script', 'clever', 'smart', 'well acted', 'great acting', 'excellent acting', 'superb acting', 'believable', 'convincing', 'tight script', 'engaging', 'gripping', 'compelling', 'well directed', 'masterpiece', 'perfect', 'flawless']
    tail = t[int(len(t) * 0.65):]
    neg_score = 0
    pos_score = 0
    for w in neg:
        c = t.count(w)
        if c:
            neg_score += c + 2 * tail.count(w)
    for w in pos:
        c = t.count(w)
        if c:
            pos_score += c + 2 * tail.count(w)
    if neg_score >= 2 and neg_score - pos_score >= 2:
        return 0
    return -1

def lf_neg_expectation_disappointment(text):
    t = text.lower()
    if len(t) < 80:
        return -1
    neg = ['sounded like a good', 'looked promising', 'looked like it could', 'expected more', 'expected better', 'not what i expected', 'not what i hoped', 'unfortunately', 'sadly', 'let down', 'let me down', 'disappointed', 'disappointing', 'disappointment', 'could have been', 'wasted potential', 'wasted opportunity', 'missed opportunity', 'falls apart', 'fell apart', 'falls short', 'fell short', 'does not live up', 'did not live up', 'never lives up', 'not worth', 'waste of time', 'waste of money', 'i regret', 'wish i had not', 'wish i hadn t', 'don t bother', 'dont bother', 'skip it']
    pos = ['lived up to', 'better than expected', 'exceeded', 'delightful surprise', 'worth watching', 'worth it', 'recommend', 'enjoyed', 'loved', 'great', 'excellent', 'wonderful', 'amazing', 'fantastic', 'satisfying', 'memorable']
    tail = t[int(len(t) * 0.65):]
    neg_score = 0
    pos_score = 0
    for w in neg:
        c = t.count(w)
        if c:
            neg_score += c + 2 * tail.count(w)
    for w in pos:
        c = t.count(w)
        if c:
            pos_score += c + 2 * tail.count(w)
    if neg_score >= 2 and neg_score - pos_score >= 2:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_confusion_cheated_balance, lf_pos_underrated_defense, lf_neg_warning_advice, lf_pos_craft_praise_balance, lf_pos_tail_lexicon_balance, lf_neg_tail_lexicon_balance, lf_neg_dull_pacing_balance, lf_pos_emotional_payoff_balance, lf_neg_script_logic_defects, lf_neg_expectation_disappointment]
