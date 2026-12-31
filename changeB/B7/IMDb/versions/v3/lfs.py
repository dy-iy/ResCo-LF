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
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        score += len(re.findall(r'\b' + w + r'\b', tail))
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
    t = text.lower().replace('’', chr(39))
    pats = ['worth (?:watching|seeing|your time|the time)','must see','a must see','must watch','a must watch','don.?t miss','do not miss','one of the best','loved it','loved this','loved every minute','enjoyed every minute','had a great time','a real gem','hidden gem','pleasantly surprised','blown away','highly recommend','strongly recommend','definitely recommend','well worth']
    neg_pre = re.compile(r'(?:\b(?:not|never|no|hardly|barely|far from|anything but|nowhere near)\b|n.t)(?:\s+\w+){0,5}\s*$')
    neg_ctx = re.compile(r'\b(?:worst|awful|terrible|horrible|waste|garbage|trash|crap|disaster|unwatchable|pass on|avoid|skip|boring|dull|bad|poor)\b')
    for p in pats:
        for m in re.finditer(p, t):
            start, end = m.span()
            pre = t[max(0, start - 55):start]
            post = t[end:end + 110]
            if 'miss' not in p and neg_pre.search(pre):
                continue
            if re.search(r'\bhow not to\b', pre[-70:] + ' ' + post[:110]):
                continue
            if re.search(r'\bif\s+you\s+(?:enjoy|like|love|want|are in the mood for)\b', post) and neg_ctx.search(post):
                continue
            if re.search(r'\b(?:but|however|though|yet|although)\b', post[:80]) and neg_ctx.search(post[:130]):
                continue
            if neg_ctx.search(pre[-45:]):
                continue
            return 1
    return -1



def lf_neg_quality_lex_tail(text):
    low = text.lower()
    neg = ['boring','bored','dull','tedious','pointless','stupid','ridiculous','dumb','lame','predictable','cheesy','mess','disaster','awful','terrible','horrible','dreadful','painful','waste','wasted','disappoint','disappointed','disappointing','uninspired','lifeless','flat','weak','poor','bad','badly','worse','worst','annoying','irritating','pretentious','nonsensical','incoherent','sucks','crap','garbage','fail','failed','failure']
    pos = ['good','great','best','love','loved','enjoyed','excellent','amazing','wonderful','brilliant','perfect','fun','funny','entertaining','impressive','recommend','interesting','compelling','moving','touching','clever','smart','well made','well acted']
    cut = int(len(low) * 0.62)
    neg_score = 0.0
    pos_score = 0.0
    neg_hits = 0
    for term in neg:
        start = 0
        while True:
            idx = low.find(term, start)
            if idx == -1:
                break
            end = idx + len(term)
            if (idx == 0 or not low[idx - 1].isalpha()) and (end == len(low) or not low[end].isalpha()):
                pre = low[max(0, idx - 25):idx]
                if not (' not ' in pre or ' never ' in pre or ' no ' in pre or "n't" in pre):
                    w = 2.0 if idx >= cut else 1.0
                    neg_score += w
                    neg_hits += 1
            start = idx + len(term)
    for term in pos:
        start = 0
        while True:
            idx = low.find(term, start)
            if idx == -1:
                break
            end = idx + len(term)
            if (idx == 0 or not low[idx - 1].isalpha()) and (end == len(low) or not low[end].isalpha()):
                pre = low[max(0, idx - 25):idx]
                if not (' not ' in pre or ' never ' in pre or ' no ' in pre or "n't" in pre):
                    w = 2.0 if idx >= cut else 1.0
                    pos_score += w
            start = idx + len(term)
    if neg_hits >= 2 and neg_score - pos_score >= 2.0:
        return 0
    if neg_hits >= 3 and neg_score >= 5.0 and neg_score > pos_score * 1.5:
        return 0
    return -1

def lf_pos_craft_praise_lex(text):
    low = text.lower()
    pos = ['excellent','outstanding','superb','brilliant','amazing','wonderful','fantastic','marvelous','flawless','masterful','impressive','compelling','gripping','engaging','riveting','moving','touching','heartfelt','charming','delightful','satisfying','memorable','clever','smart','well written','well acted','well directed','great performance','great acting','strong performance','beautiful','stunning','powerful','refreshing','entertaining','enjoyable','hilarious','suspenseful','perfect']
    neg = ['bad','awful','terrible','horrible','boring','dull','pointless','stupid','ridiculous','lame','mess','disaster','waste','disappoint','poor','weak','fail','annoying','predictable','flat','lifeless']
    cut = int(len(low) * 0.65)
    pos_score = 0.0
    neg_score = 0.0
    pos_hits = 0
    for term in pos:
        start = 0
        while True:
            idx = low.find(term, start)
            if idx == -1:
                break
            end = idx + len(term)
            if (idx == 0 or not low[idx - 1].isalpha()) and (end == len(low) or not low[end].isalpha()):
                pre = low[max(0, idx - 25):idx]
                if not (' not ' in pre or ' never ' in pre or ' no ' in pre or "n't" in pre):
                    w = 2.0 if idx >= cut else 1.0
                    pos_score += w
                    pos_hits += 1
            start = idx + len(term)
    for term in neg:
        start = 0
        while True:
            idx = low.find(term, start)
            if idx == -1:
                break
            end = idx + len(term)
            if (idx == 0 or not low[idx - 1].isalpha()) and (end == len(low) or not low[end].isalpha()):
                pre = low[max(0, idx - 25):idx]
                if not (' not ' in pre or ' never ' in pre or ' no ' in pre or "n't" in pre):
                    w = 2.0 if idx >= cut else 1.0
                    neg_score += w
            start = idx + len(term)
    if pos_hits >= 2 and pos_score - neg_score >= 2.5:
        return 1
    if pos_score >= 4.0 and neg_score <= 1.0:
        return 1
    return -1

def lf_neg_expectation_gap(text):
    low = text.lower()
    phrases = ['waste of time','waste of my time','wasted potential','waste of potential','let down','letdown','not worth watching','not worth the','could not wait for it to end',"couldn't wait for it to end",'i wanted to like','so wanted to like','really wanted to like','was disappointed','were disappointed','i was disappointed','really disappointed','very disappointed','utterly disappointed','extremely disappointed','disappointed with','disappointing movie','disappointing film','a disappointment','big disappointment','huge disappointment','total disappointment','falls flat','fell flat','fails to deliver','failed to deliver',"doesn't deliver","didn't deliver",'do not bother',"don't bother",'dont bother','not what i expected','not what i was expecting','expected more','expected much more','not as good as','worse than']
    cut = int(len(low) * 0.6)
    hits = 0
    score = 0
    tail_hit = 0
    for p in phrases:
        start = 0
        while True:
            idx = low.find(p, start)
            if idx == -1:
                break
            hits += 1
            if idx >= cut:
                score += 3
                tail_hit = 1
            else:
                score += 2
            start = idx + len(p)
    if tail_hit and score >= 3:
        return 0
    if hits >= 2 and score >= 4:
        return 0
    return -1

def lf_pos_underdog_rebuttal(text):
    low = text.lower()
    phrases = ['underrated','overlooked','hidden gem','cult classic','guilty pleasure','better than people think','better than people say','better than everyone says','not as bad as people','not as bad as it','not as bad as everyone','not as bad as i','deserves more credit','deserves more attention','deserves a wider audience','should be better known','why all the hate','do not understand the bad reviews','dont understand the bad reviews','ignore the bad reviews','ignore the negative reviews','despite the bad reviews','despite the negative reviews',"so bad it's good",'so bad its good','pleasantly surprised','do not be put off','dont be put off','do not let the bad reviews','dont let the bad reviews','do not let the negative reviews','give it a chance','much better than expected','better than expected','not perfect but','flawed but','it is flawed but','its flawed but','i do not know why people think this is bad','i dont know why people think this is bad','do not know why people think this is bad','dont know why people think this is bad',"do not know why people say it's bad","dont know why people say it's bad",'why this gets such bad reviews','why this got such bad reviews','why this movie gets bad reviews']
    hits = 0
    for p in phrases:
        if p in low:
            hits += 1
    if hits >= 1:
        return 1
    if 'not that bad' in low or 'not as bad as' in low:
        for w in ['fun','funny','entertaining','enjoyable','good','great','worth','watchable','interesting']:
            if w in low:
                return 1
    return -1

def lf_neg_firstperson_dislike(text):
    low = text.lower()
    strong = ['i hated this movie','i hated this film','i hate this movie','i hate this film','i want my money back','i want my time back','worst movie i have ever seen','worst film i have ever seen','i regret watching','i regret seeing','i could not finish','i couldnt finish',"i couldn't finish",'i could not get through','i couldnt get through',"i couldn't get through",'i cannot recommend','i can not recommend','i cant recommend',"i can't recommend",'i would not recommend','i wouldnt recommend',"i wouldn't recommend",'i wasted my time','wasted my time']
    medium = ['i did not like','i didnt like',"i didn't like",'i do not like','i dont like',"i don't like",'i did not enjoy','i didnt enjoy',"i didn't enjoy",'i could not stand',"i couldn't stand",'i was bored','i was disappointed','i found it boring','i found it dull','i found it stupid','i found it pointless','i found it awful','i found it terrible','i could not wait for it to end',"i couldn't wait for it to end"]
    cut = int(len(low) * 0.6)
    hits = 0
    score = 0
    strong_tail = 0
    for p in strong:
        start = 0
        while True:
            idx = low.find(p, start)
            if idx == -1:
                break
            hits += 1
            if idx >= cut:
                score += 3
                strong_tail = 1
            else:
                score += 2
            start = idx + len(p)
    for p in medium:
        start = 0
        while True:
            idx = low.find(p, start)
            if idx == -1:
                break
            hits += 1
            if idx >= cut:
                score += 2
            else:
                score += 1
            start = idx + len(p)
    if strong_tail and score >= 3:
        return 0
    if hits >= 2 and score >= 4:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_quality_lex_tail, lf_pos_craft_praise_lex, lf_neg_expectation_gap, lf_pos_underdog_rebuttal, lf_neg_firstperson_dislike]
