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
    neg = ['worst','awful','terrible','horrible','boring','stupid','ridiculous','dreadful','pathetic','lame','pointless','annoying','disappointing','disappointed','waste','crap','garbage','trash','dull','predictable','unfunny','wooden','tedious','poorly','badly','fails','failed','laughable','insulting','mess','disaster','unwatchable','forgettable','weak','cheesy','silly','contrived','nonsense','idiotic','abysmal','atrocious','bad','poor','bland','uninteresting','lousy','appalling','painful','unbearable','pity','shame','nothing','avoid']
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            i = m.start()
            pre = t[max(0, i - 28):i]
            post = t[i:i + len(w) + 28]
            if re.search(r'\b(not|never|no|hardly|barely|without)\s+$', pre) or re.search(r'n.t\s+(?:a\s+)?$', pre):
                neg_c += 1
                score -= 2
                continue
            if re.search(r'\b(great|good)\s+example\s+of\b', post):
                continue
            if w in ('great', 'good', 'excellent') and re.search(r'\byou either need\b', pre):
                continue
            pos_c += 1
            score += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', t):
            i = m.start()
            pre = t[max(0, i - 28):i]
            if re.search(r'\b(not|never|no|hardly|barely)\s+$', pre) or re.search(r'n.t\s+(?:a\s+)?$', pre):
                pos_c += 1
                score += 2
                continue
            neg_c += 1
            score -= 1
    tail = t[int(len(t) * 0.65):]
    tail_pos = sum(len(re.findall(r'\b' + w + r'\b', tail)) for w in pos)
    tail_neg = sum(len(re.findall(r'\b' + w + r'\b', tail)) for w in neg)
    score += tail_pos - tail_neg
    bad_tail = re.search(r'\b(not worth|do not bother|avoid|waste of|uninteresting|lousy|appalling|pity|shame|unbearable|cannot recommend|can not recommend)\b', tail)
    if bad_tail and tail_neg >= tail_pos:
        return -1
    if re.search(r'\b(but|however|yet|unfortunately)\b[^.]{0,120}\b(not|never|no|nothing|poorly|bad|worse|worst)\b', tail):
        if tail_neg >= tail_pos:
            return -1
    if score >= 4 and pos_c >= 4 and pos_c > neg_c and tail_pos >= tail_neg:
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
    marks = list(re.finditer(r'\b(?:but|however|although|though|unfortunately|sadly|yet|overall|in the end|all in all|bottom line)\b', t))
    if not marks:
        return -1
    start = marks[-1].end()
    concl = t[start:]
    if len(concl) < 15:
        concl = t[int(len(t) * 0.55):]
    neg = ["disappointing","disappointed","letdown","fails","failed","waste","boring","dull","bad","poor","weak","mess","predictable","forgettable","mediocre","uninspired","lifeless","flat","wooden","contrived","ridiculous","stupid","annoying","tedious","pointless"]
    pos = ["great","excellent","wonderful","amazing","brilliant","good","enjoyable","enjoyed","love","loved","best","beautiful","fun","interesting","compelling","impressive","solid","memorable","recommend","worth"]
    tn = 0
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', concl):
            idx = m.start()
            pre = concl[max(0, idx - 28):idx]
            post = concl[m.end():m.end() + 14]
            if re.search(r"\b(?:not|never|no|hardly|barely|without|far from|anything but)\b|n't", pre):
                continue
            if w == 'bad' and re.match(r'\s*(?:guys?|reviews?|review)\b', post):
                continue
            if w == 'stupid' and re.match(r"\s*(?:that s the point|that is the point|it s good|its good)", post):
                continue
            tn += 1
    tp = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', concl):
            idx = m.start()
            pre = concl[max(0, idx - 28):idx]
            if re.search(r"\b(?:not|never|no|hardly|barely|without|far from|anything but)\b|n't", pre):
                continue
            tp += 1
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
    import re
    low = text.lower()
    if re.search(r"(?:one of the worst|worst\b.{0,40}\bever|not\s+(?:all\s+|that\s+|very\s+|too\s+|so\s+)?(?:good|great|excellent|enjoyable|fun|worth|interesting)|was just (?:sad|dumb|bad|awful|terrible|boring)|just (?:dumb|sad|bad|awful|terrible|boring)\b(?!\s+(?:fun|good|entertaining|harmless|silly fun))|wretched|very poor|poorly\s+(?:made|acted|directed|written)|total waste|waste of time|do not recommend|don t recommend|could not finish|couldn t finish|little to (?:love|like|enjoy|recommend)|half[- ]assed|not worth|dont bother|do not bother)", low):
        return -1
    phrases = ['underrated','overlooked','hidden gem','cult classic','guilty pleasure','better than people think','better than people say','better than everyone says','not as bad as people','not as bad as it','not as bad as everyone','not as bad as i','deserves more credit','deserves more attention','deserves a wider audience','should be better known','why all the hate','do not understand the bad reviews','dont understand the bad reviews','ignore the bad reviews','ignore the negative reviews','despite the bad reviews','despite the negative reviews',"so bad it's good",'so bad its good','pleasantly surprised','do not be put off','dont be put off','do not let the bad reviews','dont let the bad reviews','do not let the negative reviews','give it a chance','much better than expected','better than expected','not perfect but','flawed but','it is flawed but','its flawed but','i do not know why people think this is bad','i dont know why people think this is bad','do not know why people think this is bad','dont know why people think this is bad',"do not know why people say it's bad","dont know why people say it's bad",'why this gets such bad reviews','why this got such bad reviews','why this movie gets bad reviews']
    hits = 0
    for p in phrases:
        if p in low:
            hits += 1
    special = ('not that bad' in low) or ('not as bad as' in low)
    if hits >= 1 or special:
        pos_anchor = False
        for w in ['good','great','fun','funny','entertaining','enjoyable','enjoyed','love','loved','worth','recommend','watchable','interesting','impressive','best','gem','classic','credit','chance','surprised','amazing','brilliant','solid','memorable','delightful','charming']:
            for m in re.finditer(r'\b' + w + r'\b', low):
                pre = low[max(0, m.start() - 25):m.start()]
                if re.search(r"\b(?:not|never|no|hardly|barely|without|far from|anything but)\b|n't", pre):
                    continue
                pos_anchor = True
                break
            if pos_anchor:
                break
        if pos_anchor:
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



def lf_pos_tail_enjoyment_lex(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 60:
        return -1
    tail = t[int(n * 0.62):]
    pos = r"\b(?:highly recommend\w*|strongly recommend\w*|recommended to (?:anyone|everyone|all)|i (?:highly )?recommend|a must[- ]see|must see|well worth|definitely worth|worth watching|worth seeing|worth every minute|worth the (?:time|watch)|loved (?:it|this|every minute)|loved the (?:film|movie|show)|(?:really |truly |absolutely )?(?:loved|enjoyed) (?:it|this|the film|the movie|every minute)|great fun|fun to watch|so much fun|a joy to watch|one of the best|one of my favou?rites|favou?rite (?:film|movie|of all time)|masterpiece|brilliant|superb|terrific|fantastic|excellent|outstanding|amazing|wonderful|delightful|charming|heartwarming|hilarious|gripping|riveting|captivating|entertaining|memorable|unforgettable|stellar|impressive|hidden gem|a real gem|surprisingly good|better than (?:i )?expected|blew me away|glad i (?:watched|saw|rented|gave)|thumbs up)\b"
    neg = r"\b(?:boring|dull|tedious|waste|wasted|terrible|awful|horrible|poor|bad|worst|disappointing|disappointment|fails?|failed|mess|predictable|pointless|stupid|laughable|unbearable|forgettable|contrived|mediocre|weak|ruined|dreadful|lousy|avoid|skip|not worth|isn[' ]?t worth|wasn[' ]?t worth|never worth|didn[' ]?t (?:like|enjoy)|don[' ]?t (?:like|enjoy|recommend)|wouldn[' ]?t recommend|couldn[' ]?t (?:get into|finish)|not (?:very |that |really )?(?:good|great)|no good)\b"
    pa = re.findall(pos, t)
    na = re.findall(neg, t)
    pt = re.findall(pos, tail)
    nt = re.findall(neg, tail)
    net = len(pa) - len(na)
    tnet = len(pt) - len(nt)
    if len(pa) >= 2 and net >= 2 and tnet >= 0:
        return 1
    if len(pt) >= 1 and tnet >= 2 and net >= 1:
        return 1
    return -1

def lf_pos_watch_recommendation(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 60:
        return -1
    tail = t[int(n * 0.75):]
    if re.search(r"\b(?:worst|waste of time|avoid|boring|terrible|awful|horrible|do not watch|don[' ]?t watch|skip it|not worth)\b", tail):
        return -1
    if re.search(r"\b(?:you (?:should|must|really should|definitely should|have to) (?:watch|see|check out|give)|go (?:watch|see) (?:it|this)|check (?:it|this) out|give (?:it|this) a (?:try|chance|watch|look)|don[' ]?t miss (?:it|this)|if you (?:like|love|enjoy|are a fan of)[^.!?]{0,70}you(?:[' ]?ll| will) (?:love|enjoy)|you(?:[' ]?ll| will) (?:love|enjoy) (?:it|this)|i(?:[' ]?d| would) (?:advise|suggest) (?:you to )?(?:watch|see)|worth a (?:watch|look|rental)|worth your time|a must[- ]watch|one to watch|glad i (?:watched|saw))\b", t):
        return 1
    return -1

def lf_neg_tail_balanced_lex(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 60:
        return -1
    tail = t[int(n * 0.62):]
    neg = r"\b(?:bad|worst|worse|awful|terrible|horrible|boring|dull|tedious|stupid|pointless|waste|wasted|mess|messy|disappointing|disappointment|mediocre|weak|poor|poorly|fails?|failed|failure|forgettable|contrived|unconvincing|implausible|laughable|predictable|plodding|sluggish|clumsy|sloppy|unbearable|dreadful|lousy|ruined|bland|overlong|meaningless|ridiculous|annoying|obnoxious|pathetic|half[- ]baked|amateurish|underwhelming|disjointed|incoherent)\b"
    pos = r"\b(?:good|great|excellent|amazing|wonderful|brilliant|superb|terrific|fantastic|enjoyed|enjoyable|recommend|recommended|love|loved|best|masterpiece|memorable|entertaining|fun|funny|hilarious|charming|delightful|gripping|riveting|engaging|solid|impressive|beautiful|perfect|favorite|gem)\b"
    na = re.findall(neg, t)
    pa = re.findall(pos, t)
    nt = re.findall(neg, tail)
    pt = re.findall(pos, tail)
    if len(na) < 3:
        return -1
    score = len(na) + 2 * len(nt) - len(pa) - 2 * len(pt)
    tail_net = len(nt) - len(pt)
    if score >= 4 and tail_net >= 0:
        return 0
    if len(nt) >= 2 and tail_net >= 2 and len(na) >= 2:
        return 0
    return -1

def lf_neg_avoid_verdict(text):
    import re
    t = text.lower()
    pats = [
        r"should (?:not|never) have been (?:made|released|filmed|produced)",
        r"should (?:not|never) be (?:made|released|seen|watched)",
        r"never should have been (?:made|released)",
        r"should (?:seriously |just |simply )?be forgotten",
        r"(?:best|better) (?:left )?forgotten",
        r"(?:no reason|no good reason) (?:for|to make|to watch)",
        r"(?:time|best) to (?:kill|end|stop|retire) (?:this|the) (?:series|franchise|character|sequel)",
        r"does?n[' ]?t deserve (?:to (?:exist|be made|be seen)|a (?:release|sequel|audience|dvd))",
        r"(?:one|something|film|movie) to (?:avoid|skip|miss)",
        r"(?:stay|keep) away from (?:this|it|the film|the movie)",
        r"avoid (?:this|it) at all costs",
        r"not worth (?:your|the|my) (?:time|money|effort)",
        r"(?:i|you)[ ]?(?:would|[' ]?d|will) (?:skip|avoid|pass on) (?:this|it)",
        r"give (?:this|it) a (?:miss|pass)",
        r"save (?:your|the) (?:money|time)",
        r"what (?:a|is the) point of (?:this|making|it)",
        r"why (?:would|did) (?:anyone|they|you) (?:make|release|bother)",
        r"one of the worst",
        r"among the worst"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    if re.search(r"waste of (?:my |your |the )?(?:time|money|film|celluloid|dvd|a rental)", t):
        if not re.search(r"\bnot (?:a |much of a |really a )?waste of", t):
            return 0
    return -1

def lf_neg_promise_reversal(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    if re.search(r"\b(?:never recovers?|never recovered|doesn[' ]?t recover|falls? apart|falls? flat|fizzles? out|fizzled|goes downhill|went downhill|downhill after|loses? steam|lost its way|loses its way|squanders?|squandered|wasted potential|waste of potential|wastes? (?:its|the) (?:great |good |promising )?(?:premise|potential|idea|cast)|turns? into a mess)\b", t):
        return 0
    if re.search(r"(?:start(?:s|ed)?|begin(?:s|ning)?|began|opens?|opened|first (?:half|act|part)|initially|promising)[^.!?]{0,70}\b(?:but|then|however|yet|though)\b[^.!?]{0,70}\b(?:bad|poor|boring|dull|drags?|dragged|mess|disaster|fails?|failed|wrong|worse|ruined|disappointing|disappoints|collapses?|collapsed|silly|stupid|nonsense|pointless|mediocre|weak)\b", t):
        return 0
    return -1



def lf_neg_faint_praise_lex(text):
    import re
    t = text.lower()
    t = re.sub(r'(?:not|never|far\s+from|anything\s+but|hardly)\s+(?:so\s+|very\s+|too\s+)?(?:mediocre|average|boring|dull|forgettable)', ' ', t)
    cues = ['mediocre', 'forgettable', 'nothing special', 'nothing new', 'just okay', 'just ok', 'only ok', 'only okay', 'merely okay', 'merely ok', 'passable', 'so so', 'so-so', 'middle of the road', 'run of the mill', 'lukewarm', 'half hearted', 'half-hearted', 'at best', 'barely watchable', 'hardly watchable', 'middling', 'unremarkable', 'fell short', 'falls short', 'fall short', 'missed opportunity', 'wasted potential', 'could have been better', 'could have been much better', 'not that good', 'isn t that good', 'not very good', 'not so good', 'doesn t quite work', 'just doesn t work', 'average at best', 'okay but', 'decent but', 'meh']
    praise = ['excellent', 'amazing', 'masterpiece', 'one of the best', 'brilliant', 'wonderful', 'fantastic', 'favorite', 'loved it', 'must see', 'must-see', 'perfect', 'superb', 'outstanding']
    n = len(t)
    tail = int(n * 0.65)
    score = 0
    hits = 0
    for p in cues:
        for m in re.finditer(re.escape(p), t):
            w = 2 if m.start() >= tail else 1
            score += w
            hits += 1
    pscore = 0
    for p in praise:
        for m in re.finditer(re.escape(p), t):
            pscore += 2 if m.start() >= tail else 1
    if hits >= 1 and score >= 2 and score > pscore:
        return 0
    return -1

def lf_neg_disengagement_lex(text):
    import re
    t = text.lower()
    t = re.sub(r'(?:not|never|no|isn\s?t|wasn\s?t|aren\s?t|anything\s+but|far\s+from)\s+(?:very\s+|too\s+|at\s+all\s+)?(?:boring|bored|dull|tedious|slow|a\s+chore)', ' ', t)
    strong = ['fell asleep', 'couldn t wait for it to end', 'couldn t wait for the end', 'turned it off', 'turned off the movie', 'gave up on this', 'gave up after', 'lost interest', 'lost my interest', 'kept checking the time', 'checking the time', 'a chore to sit through', 'chore to watch', 'put me to sleep', 'wanted it to end', 'wanted this to end', 'struggled to finish', 'struggled to stay awake', 'bored to tears', 'bored stiff', 'bored me to', 'unbearable', 'painfully slow', 'dragged on', 'drags on', 'drag on']
    weak = [r'\bbored\b', r'\bboring\b', r'\btedious\b', r'\bdull\b', r'\bmonotonous\b', r'\brepetitive\b', r'\blifeless\b', r'\bdisengaged\b', r'\blost me\b']
    n = len(t)
    tail = int(n * 0.65)
    neg = 0
    hits = 0
    for p in strong:
        for m in re.finditer(re.escape(p), t):
            w = 2 if m.start() >= tail else 1
            neg += 2 * w
            hits += 1
    for rx in weak:
        for m in re.finditer(rx, t):
            w = 2 if m.start() >= tail else 1
            neg += w
            hits += 1
    pos_rx = r'\b(?:great|excellent|amazing|wonderful|brilliant|loved|enjoyed|perfect|fantastic|favorite|masterpiece|best|fun|entertaining|gripping|compelling|riveting|stunning|captivating)\b'
    pos = 0
    for m in re.finditer(pos_rx, t):
        w = 2 if m.start() >= tail else 1
        pos += w
    if hits >= 1 and neg >= 3 and neg > pos:
        return 0
    return -1

def lf_pos_nostalgia_rewatch(text):
    import re
    t = text.lower()
    t = re.sub(r'(?:not|never|isn\s?t|wasn\s?t|aren\s?t|no\s+longer)\s+(?:my\s+|a\s+|the\s+)?(?:favorite|classic|gem|best|must\s+see)', ' ', t)
    retro = ['still love', 'still holds up', 'holds up today', 'holds up well', 'still holds', 'watched it again', 'watch it again', 'rewatched', 'rewatch', 'lost count', 'grew up with', 'grew up watching', 'all time favorite', 'all-time favorite', 'one of my favorites', 'one of my favorite', 'my favorite', 'favorite movie', 'favorite film', 'cult classic', 'must see', 'must-see', 'hidden gem', 'watched it several times', 'watched it many times', 'every time i watch', 'never gets old', 'never get tired', 'i remember watching', 'remember seeing', 'as a kid']
    n = len(t)
    tail = int(n * 0.65)
    score = 0
    hits = 0
    for p in retro:
        for m in re.finditer(re.escape(p), t):
            w = 2 if m.start() >= tail else 1
            score += 2 * w
            hits += 1
    pos_rx = r'\b(?:great|excellent|amazing|wonderful|brilliant|loved|enjoyed|perfect|fantastic|best|superb|outstanding|entertaining|fun|charming|captivating|gripping|memorable|beautiful|delightful)\b'
    neg_rx = r'\b(?:bad|boring|awful|worst|stupid|poor|terrible|horrible|waste|dull|mediocre|disappoint\w*|flat|fails?|fail|mess|pointless|annoying|lame|tedious|ruined)\b'
    for m in re.finditer(pos_rx, t):
        score += 2 if m.start() >= tail else 1
    for m in re.finditer(neg_rx, t):
        score -= 2 if m.start() >= tail else 1
    if hits >= 1 and score >= 3:
        return 1
    return -1

def lf_neg_wanted_to_like(text):
    import re
    t = text.lower()
    wish = re.search(r'(?:want(?:ed)?\s+to\s+(?:like|love|enjoy)|really\s+wanted\s+(?:this|it)|so\s+wanted\s+to\s+(?:like|love)|tried\s+to\s+(?:like|love)|hoping\s+(?:to\s+like|this\s+would)|had\s+high\s+hopes)', t)
    if not wish:
        return -1
    neg = re.findall(r'\b(?:bad|boring|awful|worst|stupid|poor|lame|dull|tedious|disappoint\w*|wasted|waste|terrible|horrible|flat|predictable|pointless|mess|fails?|failed|fell\s+flat|let\s+down|not\s+good|not\s+great|lacking|forgettable|didn\s?t\s+(?:like|enjoy)|couldn\s?t\s+(?:get\s+into|finish|like|enjoy)|wasn\s?t\s+(?:good|great|impressed)|miss(?:ed|es))\b', t)
    pos = re.findall(r'\b(?:great|excellent|amazing|wonderful|brilliant|love|enjoyed|perfect|fantastic|masterpiece|best)\b', t)
    if len(neg) >= len(pos) + 1 or re.search(r'want(?:ed)?\s+to\s+(?:like|love|enjoy)[^.]{0,90}\b(?:but|unfortunately|however|sadly|yet)\b', t):
        return 0
    return -1

def lf_pos_fan_conditional(text):
    import re
    t = text.lower()
    if re.search(r'(?:don\s?t|do\s+not|never)\s+(?:watch|see|bother|waste)|waste\s+of\s+time|(?:not|isn\s?t|wasn\s?t|ain\s?t)\s+worth\s+(?:a\s+look|watching|seeing|your\s+time|it)|not\s+a\s+must|isn\s?t\s+a\s+must|avoid\s+this|skip\s+this', t):
        return -1
    pats = [
        r'if\s+you\s*(?:are|\x27re|re)\s+a\s+fan\b[^.]{0,90}?\b(?:you\s*(?:\x27?ll|ll| will| would| may| might)?\s*(?:love|enjoy|like|appreciate|adore)|worth\s+(?:a\s+look|watching|seeing|your\s+time)|give\s+it\s+a\s+(?:shot|try|chance)|check\s+it\s+out|watch\s+it|recommend)',
        r'if\s+you\s+(?:like|love|enjoy|are\s+into|re\s+into)\b[^.]{0,90}?\b(?:you\s*(?:\x27?ll|ll| will| would| may| might)?\s*(?:love|enjoy|like|appreciate|adore)|worth\s+(?:a\s+look|watching|seeing|your\s+time)|give\s+it\s+a\s+(?:shot|try|chance)|check\s+it\s+out|watch\s+it|recommend)',
        r'\bfans?\s+of\b[^.]{0,70}?\b(?:will|should|would|might|must)\s+(?:love|enjoy|appreciate|like|adore|get\s+a\s+kick|watch|see|want\s+to)',
        r'\b(?:action|horror|sci\s?fi|comedy|music|drama|genre)\s+(?:buffs?|fans?|lovers?|enthusiasts?|addicts?)\b[^.]{0,70}?\b(?:should|will|would|must|need\s+to)\s+(?:watch|see|love|enjoy|appreciate|check)',
        r'\b(?:a\s+must\s+(?:see|watch)|must\s+see|worth\s+(?:a\s+look|watching|seeing|your\s+time)|well\s+worth\s+(?:a\s+look|watching|seeing))\b',
        r'\b(?:i|we)\s+(?:highly\s+)?recommend\s+(?:it|this|this\s+(?:movie|film))\b',
        r'\bgive\s+(?:it|this\s+(?:movie|film))\s+a\s+(?:shot|try|chance)\b',
        r'\bcheck\s+(?:it|this\s+(?:movie|film))\s+out\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_quality_lex_tail, lf_pos_craft_praise_lex, lf_neg_expectation_gap, lf_pos_underdog_rebuttal, lf_neg_firstperson_dislike, lf_pos_tail_enjoyment_lex, lf_pos_watch_recommendation, lf_neg_tail_balanced_lex, lf_neg_avoid_verdict, lf_neg_promise_reversal, lf_neg_faint_praise_lex, lf_neg_disengagement_lex, lf_pos_nostalgia_rewatch, lf_neg_wanted_to_like, lf_pos_fan_conditional]
