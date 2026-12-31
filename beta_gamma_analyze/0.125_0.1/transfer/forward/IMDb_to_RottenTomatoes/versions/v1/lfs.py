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
    neg = ['worst','awful','terrible','horrible','boring','stupid','ridiculous','dreadful','pathetic','lame','pointless','annoying','disappointing','disappointed','waste','crap','garbage','trash','dull','predictable','unfunny','wooden','tedious','poorly','badly','fails','failed','laughable','insulting','mess','disaster','unwatchable','forgettable','weak','cheesy','silly','contrived','nonsense','idiotic','abysmal','atrocious','bad','poor','bland']
    neg_pat = r'\b(?:not|never|no|isn.?t|wasn.?t|aren.?t|don.?t|doesn.?t|didn.?t|can.?t|couldn.?t|won.?t|wouldn.?t|hardly|barely)\s+(?:\w+\s+){0,2}'
    tail_neg = t[int(len(t) * 0.65):]
    if re.search(r'\b(?:worst|waste of|awful|terrible|horrible|disappointment|not (?:too |very |that |so )?good|not funny|not worth|stinker|cheated|boring|dull|mediocre|sucks|pathetic|pointless)\b', tail_neg):
        return ABSTAIN
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(neg_pat + w + r'\b', t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(neg_pat + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    if score >= 4 and pos_c >= 4 and pos_c > neg_c:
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



def lf_pos_tail_resolution(text):
    import re
    t = text.lower().replace("'", '').replace('’', '')
    for r in ['don t', 'doesn t', 'isn t', 'wasn t', 'didn t', 'couldn t', 'wouldn t', 'shouldn t', 'can t', 'haven t', 'hasn t', 'i m', 'that s', 'it s', 'there s', 'they re', 'you re', 'we re', 'i ve', 'i ll', 'it ll', 'let s', 'we ve', 'you ve']:
        t = t.replace(r, r.replace(' ', ''))
    neg_phrases = ['not good', 'not great', 'not very good', 'not that good', 'not so good', 'not a good', 'not the best', 'not worth', 'not worth seeing', 'not worth watching', 'not worth your time', 'not worth the time', 'nothing worth', 'not funny', 'not interesting', 'not enjoyable', 'not entertaining', 'not scared', 'not impressive', 'not for me', 'not recommended', 'isnt good', 'wasnt good', 'didnt like', 'dont like', 'didnt enjoy', 'dont enjoy', 'didnt work', 'doesnt work', 'not believable', 'not convincing', 'dont recommend', 'wouldnt recommend', 'waste of time', 'waste of money', 'not even', 'not worth it', 'dont see it', 'do not see it', 'skip it', 'skip this', 'avoid it', 'not my cup', 'no good', 'worthless']
    tail = t[int(len(t) * 0.6):]
    if len(tail) < 60:
        return -1
    tailc = tail
    tn = 0
    for p in neg_phrases:
        if p in tailc:
            tn += 2
            tailc = re.sub(re.escape(p), ' ', tailc)
    tpos = ['worth', 'recommend', 'enjoy', 'enjoyed', 'loved', 'love it', 'love this', 'great', 'good', 'fun', 'funny', 'funniest', 'interesting', 'brilliant', 'excellent', 'wonderful', 'powerful', 'beautiful', 'touching', 'works', 'solid', 'charming', 'memorable', 'satisfying', 'rewarding', 'favorite', 'favourite', 'gem', 'underrated', 'overlooked', 'impressive', 'entertaining', 'hilarious', 'effective', 'engaging', 'delightful', 'fascinating', 'gripping', 'stunning', 'cool', 'see it', 'watch it', 'well made', 'well written', 'well acted', 'well done', 'moving']
    tneg = ['bad', 'boring', 'waste', 'poor', 'terrible', 'awful', 'stupid', 'dull', 'pointless', 'mess', 'worst', 'worse', 'annoying', 'disappointing', 'ridiculous', 'pathetic', 'crap', 'lame', 'tedious', 'sucks', 'nonsense', 'predictable', 'generic', 'forgettable', 'weak', 'fails', 'flawed', 'cheap', 'contrived', 'wooden', 'incoherent', 'uninteresting', 'worthless', 'lacks', 'lacking', 'manipulative', 'glib', 'presentational', 'disservice', 'stinker', 'unfortunate', 'shallow', 'uneven', 'unconvincing']
    strong = ['worth', 'recommend', 'enjoy', 'enjoyed', 'loved', 'love it', 'love this', 'great', 'fun', 'funny', 'funniest', 'brilliant', 'excellent', 'wonderful', 'powerful', 'beautiful', 'touching', 'works', 'solid', 'charming', 'memorable', 'satisfying', 'rewarding', 'favorite', 'favourite', 'gem', 'underrated', 'overlooked', 'impressive', 'entertaining', 'hilarious', 'effective', 'engaging', 'delightful', 'fascinating', 'gripping', 'stunning', 'see it', 'watch it', 'well made', 'well written', 'well acted', 'well done', 'moving']
    neg_marker = re.compile(r'\b(?:not|never|no|nothing|none|nobody|hardly|barely|dont|doesnt|isnt|wasnt|werent|didnt|couldnt|wouldnt|shouldnt|cant|cannot)\b')
    tp = 0
    strong_tp = 0
    for w in tpos:
        pat = r'\b' + re.escape(w).replace(r'\ ', r'\s+') + r'\b'
        cnt = 0
        for m in re.finditer(pat, tailc):
            prefix = tailc[max(0, m.start() - 55):m.start()]
            prefix = re.split(r'[.!?;,:]|\b(?:but|however|although|though|yet)\b', prefix)[-1]
            if neg_marker.search(prefix):
                continue
            cnt += 1
            if cnt >= 2:
                break
        tp += cnt
        if w in strong:
            strong_tp += cnt
    for w in tneg:
        pat = r'\b' + re.escape(w).replace(r'\ ', r'\s+') + r'\b'
        cnt = 0
        for m in re.finditer(pat, tailc):
            prefix = tailc[max(0, m.start() - 30):m.start()]
            prefix = re.split(r'[.!?;,:]|\b(?:but|however|although|though|yet)\b', prefix)[-1]
            if neg_marker.search(prefix):
                continue
            cnt += 1
            if cnt >= 2:
                break
        tn += cnt
    contrast = False
    for cw in ['but', 'however', 'although', 'though', 'yet', 'still', 'overall', 'in the end', 'all in all']:
        if cw in tail:
            contrast = True
    if tp >= 2 and tp - tn >= 2:
        return 1
    if contrast and tp >= 1 and strong_tp >= 1 and tn == 0:
        return 1
    return -1

def lf_neg_negated_praise(text):
    t = text.lower().replace("'", '').replace('\u2019', '')
    for r in ['don t', 'doesn t', 'isn t', 'wasn t', 'aren t', 'weren t', 'didn t', 'couldn t', 'wouldn t', 'shouldn t', 'won t', 'can t', 'haven t', 'hasn t', 'i m', 'that s', 'it s', 'there s', 'they re', 'you re', 'we re', 'i ve', 'i ll', 'you ll', 'it ll', 'let s']:
        t = t.replace(r, r.replace(' ', ''))
    strong = ['waste of time', 'save your', 'money back', 'couldnt finish', 'didnt finish', 'fell asleep', 'turned it off', 'couldnt make it', 'wouldnt recommend', 'dont recommend', 'not worth', 'not for me', 'not my cup', 'not a good', 'stop watching']
    for s in strong:
        if s in t:
            return 0
    weak = ['not good', 'not very good', 'not that good', 'not so good', 'not great', 'isnt good', 'wasnt good', 'not funny', 'not scary', 'not interesting', 'not entertaining', 'not enjoyable', 'not impressed', 'not believable', 'not convincing', 'dont like', 'didnt like', 'dont get', 'didnt get', 'dont understand', 'didnt understand', 'dont care', 'didnt care', 'didnt work', 'doesnt work', 'not very']
    c = 0
    for s in weak:
        if s in t:
            c += 1
    if c >= 2:
        return 0
    return -1

def lf_pos_aspect_praise(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    t2 = t.replace("'", '').replace('\u2019', '')
    for r in ['don t', 'doesn t', 'isn t', 'wasn t', 'didn t', 'couldn t', 'wouldn t', 'shouldn t', 'can t', 'haven t', 'hasn t', 'i m', 'that s', 'it s', 'there s', 'they re', 'you re', 'we re', 'i ve', 'i ll', 'it ll', 'let s']:
        t2 = t2.replace(r, r.replace(' ', ''))
    neg_phrases = ['not very good', 'not that good', 'not so good', 'not a good', 'not good', 'not great', 'not bad', 'not terrible', 'not worth', 'not funny', 'not interesting', 'not enjoyable', 'not entertaining', 'not impressed', 'not recommended', 'wouldnt recommend', 'dont recommend', 'not recommend', 'would not recommend', 'do not recommend', 'cant recommend', 'cannot recommend', 'didnt like', 'dont like', 'didnt enjoy', 'dont enjoy', 'not believable', 'not convincing', 'not effective', 'not solid', 'not memorable', 'not as good', 'not even', 'not special']
    for p in neg_phrases:
        t2 = t2.replace(p, ' ')
    pos = ['excellent', 'amazing', 'wonderful', 'brilliant', 'outstanding', 'superb', 'perfect', 'great', 'strong', 'powerful', 'memorable', 'believable', 'convincing', 'charming', 'touching', 'hilarious', 'beautiful', 'stunning', 'impressive', 'solid', 'effective', 'thoughtful', 'clever', 'engaging', 'compelling', 'gripping', 'enjoyable', 'funny', 'fantastic', 'remarkable', 'delightful', 'fascinating', 'rewarding', 'satisfying', 'masterful', 'subtle', 'nuanced', 'intriguing', 'enjoyed', 'loved', 'favorite', 'favourite', 'recommend', 'gem', 'underrated', 'impressed']
    neg = ['bad', 'terrible', 'awful', 'horrible', 'worst', 'boring', 'dull', 'stupid', 'waste', 'poor', 'crap', 'disappointing', 'pointless', 'ridiculous', 'mess', 'pathetic', 'annoying', 'mediocre', 'weak', 'lame', 'tedious', 'incoherent', 'predictable', 'forgettable', 'generic', 'silly', 'nonsense', 'fails', 'flawed', 'confusing', 'contrived', 'overlong']
    pos_count = 0
    for w in pos:
        pos_count += min(t2.count(w), 2)
    neg_count = 0
    for w in neg:
        neg_count += min(t2.count(w), 2)
    pos_adj = '(excellent|amazing|wonderful|brilliant|outstanding|superb|perfect|great|strong|powerful|memorable|believable|convincing|charming|touching|hilarious|beautiful|stunning|impressive|solid|effective|thoughtful|clever|engaging|compelling|gripping|enjoyable|funny|fantastic|remarkable|delightful|fascinating|rewarding|satisfying|masterful|subtle|nuanced|intriguing)'
    asp = '(acting|performances|performance|direction|director|cast|script|screenplay|writing|dialogue|cinematography|score|music|soundtrack|visuals|effects|storyline|story|plot|characters|character|ending|scenes|scene|film|movie)'
    asp_hits = 0
    for m in re.finditer('\\b' + pos_adj + '\\b', t2):
        pre = t2[max(0, m.start() - 14):m.start()]
        if 'not ' in pre or 'isnt' in pre or 'wasnt' in pre or 'arent' in pre or 'werent' in pre or 'dont' in pre or 'didnt' in pre:
            continue
        win = t2[max(0, m.start() - 70):m.end() + 70]
        if re.search('\\b' + asp + '\\b', win):
            asp_hits += 1
    if asp_hits == 0:
        return -1
    tail = t2[int(len(t2) * 0.6):]
    tail_pos = 0
    for w in pos:
        tail_pos += min(tail.count(w), 2)
    tail_neg = 0
    for w in neg:
        tail_neg += min(tail.count(w), 2)
    score = pos_count + 2 * asp_hits - neg_count
    if score >= 4 and tail_pos - tail_neg >= 1 and pos_count >= 3:
        return 1
    return -1

def lf_neg_expectation_letdown(text):
    t = text.lower().replace("'", '').replace('\u2019', '')
    for r in ['don t', 'doesn t', 'isn t', 'wasn t', 'didn t', 'couldn t', 'wouldn t', 'shouldn t', 'can t', 'haven t', 'hasn t', 'i m', 'that s', 'it s', 'there s', 'they re', 'you re', 'we re', 'i ve', 'i ll', 'it ll', 'let s', 'we ve', 'you ve']:
        t = t.replace(r, r.replace(' ', ''))
    strong = ['i wanted to like', 'really wanted to like', 'tried to like', 'wanted to love', 'wanted to enjoy', 'so much potential', 'a lot of potential', 'what a letdown', 'let me down', 'wasted potential', 'missed opportunity', 'missed the mark', 'falls apart', 'fell apart', 'falls flat', 'fell flat', 'went downhill', 'doesnt work', 'didnt work', 'what a waste', 'could have been much', 'could have been so much', 'should have been better', 'could have been better', 'did not turn out', 'didnt turn out', 'not turn out']
    weak = ['could have been', 'should have been', 'supposed to be', 'promising', 'started out', 'starts out', 'starts well', 'starts promisingly', 'the premise', 'sounded like', 'looked like', 'expected more', 'expected much', 'hoped for more', 'wanted more', 'in theory', 'on paper', 'had potential', 'unfortunately', 'sadly']
    s = 0
    for p in strong:
        if p in t:
            s += 1
    if s >= 2:
        return 0
    if s >= 1:
        for p in weak:
            if p in t:
                return 0
    return -1



def lf_neg_aspect_critique_balance(text):
    import re
    t = text.lower()
    aspect_re = re.compile(r'\b(acting|performance|performances|plot|script|writing|direction|directing|dialogue|storyline|story|characters|cast|lead)\b')
    crit_re = re.compile(r'\b(bad|awful|terrible|horrible|poor|weak|wooden|stiff|flat|bland|lame|cheesy|predictable|boring|dull|tedious|pointless|cheap|cheaply|stupid|ridiculous|unconvincing|disappointing|waste|mess|failed|fails)\b')
    hits = set()
    for m in aspect_re.finditer(t):
        start = max(0, m.start() - 45)
        end = min(len(t), m.end() + 45)
        seg = t[start:end]
        if crit_re.search(seg):
            if re.search(r'\bnot\s+(bad|awful|terrible|boring|weak)\b', seg):
                continue
            hits.add(m.start())
    if len(hits) >= 2:
        return 0
    if len(hits) >= 1 and re.search(r'\b(worst|unwatchable|garbage|disgrace|waste of)\b', t):
        return 0
    return -1

def lf_neg_personal_dislike_verdict(text):
    import re
    t = text.lower()
    pats = [
        r'\bi\s+(really\s+)?(hated|disliked|detested)\b',
        r'\bi\s+(did not|didn.t|do not|don.t)\s+(like|enjoy)\s+(this|it|the)\b',
        r'\bi\s+was\s+(so\s+)?(bored|disappointed|let down)\b',
        r'\bi\s+(almost\s+|nearly\s+)?(fell asleep|walked out)\b',
        r'\bi\s+(couldn.t|could not|can.t|cannot)\s+(stand|recommend)\b',
        r'\b(wouldn.t|would not|can.t|cannot|don.t|do not)\s+recommend\b',
        r'\b(save your money|don.t waste your time|do not waste your time|waste of (my )?time)\b',
        r'\bi\s+(regret|wish i hadn.t|wish i had not)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_tail_balance_v2(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.55):]
    neg = ['bad', 'awful', 'worst', 'boring', 'waste', 'wasted', 'disappointing', 'disappointed', 'dull', 'tedious', 'pointless', 'ridiculous', 'stupid', 'terrible', 'poor', 'lame', 'cheesy', 'predictable', 'annoying', 'horrible', 'garbage', 'mess', 'failure', 'failed', 'weak', 'bland', 'flat', 'pathetic', 'unfunny', 'unwatchable', 'crap', 'cheated', 'letdown', 'let down', 'avoid', 'skip', 'regret', 'not worth', "don't bother", "didn't enjoy", 'did not enjoy', 'not funny', 'not scary', 'not good', 'waste of time', 'waste of my time']
    pos = ['good', 'great', 'excellent', 'wonderful', 'enjoyable', 'enjoyed', 'fun', 'funny', 'clever', 'brilliant', 'impressive', 'solid', 'nice', 'love', 'loved', 'liked', 'like', 'amazing', 'perfect', 'best', 'recommend', 'entertaining', 'charming', 'hilarious', 'well done', 'effective', 'satisfying']
    neg_c = 0
    pos_c = 0
    for w in neg:
        if re.search(r'\b' + re.escape(w) + r'\b', tail):
            neg_c += 1
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            pre = tail[max(0, m.start() - 12):m.start()]
            if re.search(r'\bnot\s+$', pre) or re.search(r'\bno\s+$', pre):
                neg_c += 1
            else:
                pos_c += 1
            break
    if neg_c >= 2 and neg_c >= pos_c + 2 and neg_c > pos_c * 1.4:
        return 0
    return -1

def lf_pos_positive_surprise(text):
    import re
    t = text.lower()
    strong = [
        r'\bbetter than (i )?(had )?(expected|anticipated|thought|feared)\b',
        r'\bmuch better than (i )?(expected|anticipated|thought)\b',
        r'\bsurprisingly (good|great|entertaining|enjoyable|fun|well made|effective|solid|nice)\b',
        r'\bpleasantly surprised\b',
        r'\bexceeded (my|all) expectations\b',
        r'\bdidn.t expect to (enjoy|like|love)\b',
        r'\bdid not expect to (enjoy|like|love)\b',
        r'\bnot as bad as i (thought|expected|feared)\b',
    ]
    weak = [
        r'\bwent in with (very |really )?low expectations\b',
        r'\bwasn.t expecting much\b',
    ]
    for p in strong:
        if re.search(p, t):
            return 1
    pos_re = re.compile(r'\b(good|great|enjoyed|liked|loved|entertaining|fun|recommend|worth)\b')
    for p in weak:
        if re.search(p, t) and pos_re.search(t):
            return 1
    return -1



def lf_neg_confusion_pointless_lex(text):
    import re
    t = text.lower()
    neg = ["pointless", "no sense", "nonsense", "confusing", "confused", "boring", "dull", "stupid", "ridiculous", "laughable", "terrible", "awful", "waste", "poorly", "badly", "horrible", "pathetic", "disaster", "fails", "failed", "unfunny", "not funny", "annoying", "lame", "mediocre", "predictable", "wooden"]
    pos = ["great", "excellent", "wonderful", "amazing", "brilliant", "entertaining", "enjoyable", "enjoyed", "loved", "best", "perfect", "recommend", "worth watching", "well made", "well acted"]
    n = sum(t.count(w) for w in neg)
    p = sum(t.count(w) for w in pos)
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    n += sum(tail.count(w) for w in neg)
    p += sum(tail.count(w) for w in pos)
    if n >= 3 and n - p >= 3:
        return 0
    return -1

def lf_pos_classic_appreciation_lex(text):
    import re
    t = text.lower()
    pos = ["classic", "masterpiece", "great", "excellent", "brilliant", "amazing", "wonderful", "favorite", "best", "loved", "enjoyed", "memorable", "iconic", "must see", "worth watching", "recommend", "well made", "timeless", "superb", "terrific", "impressive", "flawless", "remarkable", "entertaining", "enjoyable"]
    neg = ["bad", "awful", "terrible", "boring", "dull", "waste", "worst", "disappointing", "poor", "stupid", "ridiculous", "annoying", "fails", "mess", "disaster", "unfunny", "weak", "flat", "predictable", "pointless"]
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    p += sum(tail.count(w) for w in pos)
    n += sum(tail.count(w) for w in neg)
    if p >= 3 and p - n >= 3:
        return 1
    return -1

def lf_neg_mixed_contrast_verdict_lex(text):
    import re
    t = text.lower()
    ms = list(re.finditer(r"\b(but|however|although|unfortunately|overall|ultimately|in the end|all in all)\b", t))
    if not ms:
        return -1
    tail = t[ms[-1].start():]
    neg = ["disappointing", "disappointment", "dull", "boring", "mediocre", "flat", "wooden", "predictable", "silly", "weak", "fails", "failed", "doesn't work", "didn't work", "not good", "not very good", "poor", "poorly", "bad", "awful", "terrible", "waste", "mess", "lacks", "lacking", "forgettable", "amateurish", "clumsy", "ridiculous", "stupid", "annoying", "pointless"]
    pos = ["great", "excellent", "wonderful", "amazing", "brilliant", "enjoyable", "enjoyed", "loved", "recommend", "best", "perfect", "entertaining", "fun", "funny", "interesting", "well made", "well acted", "superb", "terrific", "not bad"]
    n = sum(tail.count(w) for w in neg)
    p = sum(tail.count(w) for w in pos)
    if n >= 2 and n > p:
        return 0
    return -1

def lf_pos_engagement_acclaim_lex(text):
    import re
    t = text.lower()
    pos = ["great performance", "excellent performance", "good performance", "superb performance", "great performances", "excellent performances", "well acted", "great acting", "excellent acting", "beautifully", "compelling", "captivating", "touching", "moving", "heartfelt", "charming", "hilarious", "clever", "smart", "thought-provoking", "poignant", "engaging", "gripping", "exciting", "enjoyed every minute", "highly recommend", "must see", "worth a watch", "loved it", "really enjoyed", "one of the best", "not bad"]
    neg = ["bad", "awful", "terrible", "boring", "dull", "waste", "worst", "disappointing", "poor", "stupid", "ridiculous", "annoying", "fails", "mess", "disaster", "unfunny", "weak", "flat", "predictable", "pointless", "not good", "doesn't work"]
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    cut = int(len(t) * 0.65)
    tail = t[cut:]
    p += sum(tail.count(w) for w in pos)
    n += sum(tail.count(w) for w in neg)
    if p >= 3 and p - n >= 2:
        return 1
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_pos_tail_resolution, lf_neg_negated_praise, lf_pos_aspect_praise, lf_neg_expectation_letdown, lf_neg_aspect_critique_balance, lf_neg_personal_dislike_verdict, lf_neg_tail_balance_v2, lf_pos_positive_surprise, lf_neg_confusion_pointless_lex, lf_pos_classic_appreciation_lex, lf_neg_mixed_contrast_verdict_lex, lf_pos_engagement_acclaim_lex]
