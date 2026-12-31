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
    neg = ['worst','awful','terrible','horrible','boring','stupid','ridiculous','dreadful','pathetic','lame','pointless','annoying','disappointing','disappointed','waste','crap','garbage','trash','dull','predictable','unfunny','wooden','tedious','poorly','badly','fails','failed','laughable','insulting','mess','disaster','unwatchable','forgettable','weak','cheesy','silly','contrived','nonsense','idiotic','abysmal','atrocious','bad','poor','bland','stinker','cheated','sucks','sucked','hated','disappointment','unbearable','overrated','confusing']
    neg_pat = r'(?:not|never|no|hardly|barely|isn.?t|wasn.?t|aren.?t|weren.?t|don.?t|doesn.?t|didn.?t|can.?t|couldn.?t|won.?t|wouldn.?t)(?:\s+\w+){0,3}\s*$'
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(neg_pat, pre):
                score -= 1
                neg_c += 1
            else:
                score += 1
                pos_c += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start()-40):m.start()]
            if re.search(neg_pat, pre):
                score += 1
                pos_c += 1
            else:
                score -= 1
                neg_c += 1
    tail_start = int(len(t) * 0.65)
    tail = t[tail_start:]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', tail):
            g = tail_start + m.start()
            pre = t[max(tail_start, g - 40):g]
            if re.search(neg_pat, pre):
                tail_neg += 1
            else:
                tail_pos += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', tail):
            g = tail_start + m.start()
            pre = t[max(tail_start, g - 40):g]
            if re.search(neg_pat, pre):
                tail_pos += 1
            else:
                tail_neg += 1
    score += tail_pos
    score -= tail_neg
    if tail_neg > tail_pos and tail_neg > 0:
        return ABSTAIN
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
    pats = ['worth (?:watching|seeing|your time|the time)', 'must see', 'a must see', 'must watch', 'a must watch', 'don.?t miss', 'do not miss', 'one of the best', 'loved it', 'loved this', 'loved every minute', 'enjoyed every minute', 'had a great time', 'a real gem', 'hidden gem', 'pleasantly surprised', 'blown away', 'highly recommend(?:ed)?', 'strongly recommend(?:ed)?', 'definitely recommend(?:ed)?', 'well worth']
    neg_tail = r'(?:not\s+worth|don.?t\s+watch|do\s+not\s+watch|avoid\s+(?:it|this)|waste\s+of\s+(?:time|money)|skip\s+(?:it|this)|complete\s+waste|big\s+waste)'
    tail_bad = r'\b(?:waste|awful|terrible|boring|worst|disappoint\w*|not\s+worth|avoid|don.?t\s+watch|skip\s+(?:it|this))\b'
    neg_after = r'\b(?:bad|awful|terrible|boring|waste|not\s+worth|don.?t|doesn.?t|worst|poor|weak|disappoint\w*|avoid)\b'
    tail_start = int(len(t) * 0.62)
    for p in pats:
        for m in re.finditer(p, t):
            st = m.start()
            en = m.end()
            before = t[max(0, st - 80):st]
            after = t[en:en + 90]
            if re.search(r'(?:\b(?:not|never|no|hardly|barely)\b|\b(?:isn|wasn|aren|weren|don|doesn|didn|can|couldn|won|wouldn).?t\b)(?:\s+\w+){0,2}\s*$', before):
                continue
            if re.search(r'\b(?:said|says|stating|stated|claim(?:s|ed)?|according\s+to|could\s+possibly|could\s+be|might\s+be)\b', before):
                continue
            if re.search(neg_tail, after):
                continue
            if m.group(0).startswith('worth') and re.match(r'\s+once\b', after):
                continue
            if re.search(r'recommend(?:ed)?\s+(?:to\s+be|as)\b', t[max(0, st - 10):en + 30]):
                continue
            if re.search(r'\bbut\b.{0,70}' + neg_after, after):
                continue
            if st < tail_start:
                tail = t[tail_start:]
                if re.search(tail_bad, tail) and not re.search(r'(?:loved\s+(?:it|this)|highly\s+recommend|must\s+(?:see|watch)|one\s+of\s+the\s+best|real\s+gem|worth\s+(?:watching|seeing))', tail):
                    continue
            return 1
    return -1



def lf_neg_bal_dismiss(text):
    import re
    t = " " + text.lower() + " "
    n = len(t)
    strong_neg = ["awful", "terrible", "horrible", "dreadful", "atrocious", "abysmal", "worst", "waste", "wasted", "pointless", "stupid", "ridiculous", "lame", "mess", "pathetic", "nonsense", "fails", "failed", "failure", "garbage", "trash", "insulting", "torture", "painful", "unfunny", "unbearable", "disaster", "boring"]
    mild_neg = ["dull", "bad", "worse", "weak", "poor", "poorly", "silly", "predictable", "forgettable", "tedious", "cheesy", "mediocre", "shallow", "contrived", "confusing", "incoherent", "pretentious", "amateurish", "laughable", "annoying", "irritating", "disappointing", "disappointed", "bland", "stale", "lifeless", "wooden", "generic", "derivative", "redundant", "disjointed", "uninteresting", "unconvincing", "cheated", "dragged"]
    strong_pos = ["excellent", "amazing", "wonderful", "brilliant", "masterpiece", "superb", "outstanding", "flawless", "phenomenal", "extraordinary", "stellar", "unforgettable", "mesmerizing", "captivating", "riveting", "fantastic"]
    mild_pos = ["good", "great", "enjoyable", "entertaining", "fun", "funny", "hilarious", "interesting", "charming", "touching", "memorable", "smart", "clever", "original", "refreshing", "solid", "love", "loved", "enjoyed", "favorite", "favourite", "beautiful", "powerful", "moving", "impressive", "best", "worth", "cool"]
    nscore = 0.0
    pscore = 0.0
    groups = ((strong_neg, 1.5, 0), (mild_neg, 1.0, 0), (strong_pos, 1.5, 1), (mild_pos, 1.0, 1))
    for terms, base, kind in groups:
        pat = re.compile(r"\b(?:" + "|".join(terms) + r")\b")
        for m in pat.finditer(t):
            st = m.start()
            wt = base * (1.8 if st > 0.62 * n else 1.0)
            before = t[max(0, st - 22):st]
            negated = bool(re.search(r"(?:\b(?:not(?!\s+only)|never|hardly)\b|\bn t\b|\bisn t\b|\bwasn t\b|\bdidn t\b|\bdon t\b|\bdoesn t\b)(?:\s+\w+){0,2}\s*$", before))
            if kind == 0:
                if negated:
                    pscore += 0.6 * wt
                else:
                    nscore += wt
            else:
                if negated:
                    nscore += 0.7 * wt
                else:
                    pscore += wt
    if nscore + pscore < 3.5:
        return -1
    if nscore >= 2.5 and nscore >= pscore * 1.25 + 0.8:
        return 0
    return -1

def lf_pos_bal_impact(text):
    import re
    t = " " + text.lower() + " "
    n = len(t)
    strong_pos = ["masterpiece", "brilliant", "excellent", "amazing", "wonderful", "superb", "outstanding", "stellar", "phenomenal", "extraordinary", "flawless", "perfect", "unforgettable", "riveting", "gripping", "captivating", "mesmerizing", "breathtaking", "delightful", "enchanting", "terrific", "marvelous", "magnificent", "fantastic"]
    mild_pos = ["enjoyable", "entertaining", "fun", "funny", "hilarious", "interesting", "charming", "touching", "memorable", "smart", "clever", "original", "refreshing", "solid", "love", "loved", "enjoyed", "favorite", "favourite", "beautiful", "powerful", "moving", "impressive", "best", "cool", "satisfying", "believable", "convincing", "nuanced", "talented"]
    phrases_pos = ["well worth", "worth watching", "worth seeing", "a must see", "must see", "don t miss", "one of the best", "one of my fav", "loved it", "love this movie", "love this film", "blew me away", "tour de force", "edge of my seat", "still holds up", "holds up well", "a joy to watch", "great fun", "so much fun", "pure fun", "underrated", "overlooked", "hidden gem", "real gem", "a classic", "true classic", "cult classic", "top notch", "made me cry", "tears to my eyes", "stayed with me", "left me wanting more", "strongly recommend", "would recommend", "well acted", "well written", "well made", "beautifully shot", "beautifully made", "worth every minute", "enjoyed every minute", "loved every minute"]
    strong_neg = ["awful", "terrible", "horrible", "dreadful", "atrocious", "abysmal", "worst", "waste", "wasted", "pointless", "stupid", "ridiculous", "lame", "mess", "pathetic", "nonsense", "fails", "failed", "failure", "garbage", "trash", "insulting", "torture", "painful", "unfunny", "unbearable", "disaster", "boring", "overrated"]
    mild_neg = ["dull", "bad", "worse", "weak", "silly", "predictable", "forgettable", "tedious", "cheesy", "mediocre", "shallow", "contrived", "confusing", "incoherent", "pretentious", "amateurish", "laughable", "annoying", "irritating", "disappointing", "disappointed", "bland", "stale", "lifeless", "wooden", "generic", "derivative", "redundant", "disjointed", "uninteresting", "unconvincing", "bored"]
    nscore = 0.0
    pscore = 0.0
    groups = ((strong_pos, 1.5, 1), (mild_pos, 1.0, 1), (strong_neg, 1.5, 0), (mild_neg, 1.0, 0))
    for terms, base, kind in groups:
        pat = re.compile(r"\b(?:" + "|".join(terms) + r")\b")
        for m in pat.finditer(t):
            st = m.start()
            wt = base * (1.7 if st > 0.62 * n else 1.0)
            before = t[max(0, st - 22):st]
            negated = bool(re.search(r"(?:\b(?:not(?!\s+only)|never|hardly)\b|\bn t\b|\bisn t\b|\bwasn t\b|\bdidn t\b|\bdon t\b|\bdoesn t\b)(?:\s+\w+){0,2}\s*$", before))
            if kind == 1:
                if negated:
                    nscore += 0.7 * wt
                else:
                    pscore += wt
            else:
                if negated:
                    pscore += 0.5 * wt
                else:
                    nscore += wt
    phr_alt = "|".join(p.replace(" ", r"[ \-]?") for p in phrases_pos)
    pat_phr = re.compile(r"\b(?:" + phr_alt + r")\b")
    for m in pat_phr.finditer(t):
        st = m.start()
        wt = 1.5 * (1.7 if st > 0.62 * n else 1.0)
        before = t[max(0, st - 22):st]
        negated = bool(re.search(r"(?:\b(?:not(?!\s+only)|never|hardly)\b|\bn t\b|\bisn t\b|\bwasn t\b|\bdidn t\b|\bdon t\b|\bdoesn t\b)(?:\s+\w+){0,2}\s*$", before))
        if negated:
            nscore += 0.8 * wt
        else:
            pscore += wt
    if pscore + nscore < 3.0:
        return -1
    if pscore >= 2.5 and pscore >= nscore * 1.5 + 0.8:
        return 1
    return -1

def lf_neg_promise_fail(text):
    import re
    t = " " + text.lower() + " "
    promise = ["good premise", "great premise", "interesting premise", "promising", "sounded like", "looked like", "had potential", "had the potential", "wanted to like", "really wanted to like", "could have been", "should have been", "i expected", "was expecting", "started out", "starts out", "starts off", "begins well", "first half", "first hour", "in theory", "good idea", "great idea"]
    fail_single = ["but", "unfortunately", "however", "though", "yet", "failed", "fails", "flat", "apart", "disappointment", "disappointed", "mess", "boring", "dull", "pointless", "ruined", "wasted", "waste", "stupid", "lame", "awful", "terrible", "bland", "slow", "dragged", "nowhere"]
    fail_multi = ["falls flat", "fell flat", "falls apart", "fell apart", "did not", "didn t", "does not", "doesn t", "let down", "goes nowhere", "went nowhere", "turned into", "ends up", "turns into"]
    hits = 0
    for p in promise:
        pat = re.compile(r"\b" + p.replace(" ", r"\s+") + r"\b")
        for m in pat.finditer(t):
            st = m.start()
            win = t[st:st + 260]
            cnt = 0
            for f in fail_multi:
                if re.search(f.replace(" ", r"\s+"), win):
                    cnt += 1
            for f in fail_single:
                if re.search(r"\b" + f + r"\b", win):
                    cnt += 1
            if cnt >= 2:
                hits += 1
    nscore = len(re.findall(r"\b(?:awful|terrible|horrible|boring|bored|dull|pointless|stupid|ridiculous|lame|waste|wasted|mess|disappointing|disappointed|fails|failed|flat|bad|worst|worse|weak|pathetic|nonsense|atrocious|mediocre|shallow|contrived|tedious|bland|stale|predictable|forgettable|unfunny|ruined)\b", t))
    pscore = len(re.findall(r"\b(?:excellent|amazing|wonderful|brilliant|masterpiece|superb|outstanding|perfect|love|loved|enjoyed|favorite|favourite|great|entertaining|enjoyable|fun|funny|best|beautiful|powerful|moving|impressive|memorable|gripping|compelling|riveting|captivating|delightful|terrific)\b", t))
    if hits >= 2 and nscore >= 2:
        return 0
    if hits == 1 and nscore >= 2 and nscore >= pscore:
        return 0
    if nscore >= 4 and nscore >= pscore * 1.5 + 1:
        return 0
    return -1



def lf_neg_sentiment_lexicon(text):
    import re
    t = text.lower()
    t = re.sub(r'\bnot (?:that |too |so |really )?(?:bad|terrible|awful|boring|worst)\b', ' ', t)
    neg_pat = re.compile(r'\b(?:bad|awful|worst|terrible|boring|stupid|crap|poor|disappointing|disappointed|waste|dull|weak|pointless|mess|cheesy|predictable|ridiculous|annoying|lame|mediocre|horrible|pathetic|tedious|fails|failed|failure|contrived|unfunny|lifeless|amateurish|incoherent|implausible)\b')
    pos_pat = re.compile(r'\b(?:good|great|excellent|amazing|wonderful|enjoyed|brilliant|superb|fun|best|love|loved|interesting|solid|worth|nice|cool)\b')
    n = len(neg_pat.findall(t))
    p = len(pos_pat.findall(t))
    tail = t[int(len(t) * 0.6):]
    nt = len(neg_pat.findall(tail))
    pt = len(pos_pat.findall(tail))
    score = n - p + 2 * (nt - pt)
    if n >= 2 and score >= 3 and nt >= 1:
        return 0
    return -1

def lf_neg_overrated_didnt_enjoy(text):
    import re
    t = text.lower()
    pat = re.compile(r'\b(?:overrated|over hyped|overhyped|not as good as|didn.?t live up to|doesn.?t live up to|not my (?:cup of tea|kind of|type of)|not for me|didn.?t (?:like|enjoy|care for)|don.?t (?:like|enjoy)|couldn.?t (?:get into|finish|stand|sit through|take)|can.?t (?:recommend|say i (?:like|liked|enjoyed))|wouldn.?t recommend|not worth|failed to (?:impress|entertain|deliver)|fails to (?:impress|entertain|deliver))\b')
    if pat.search(t):
        return 0
    return -1

def lf_pos_craft_praise_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:not|wouldn.?t|don.?t|can.?t|do not)\s+recommend\b', t):
        return -1
    adj = r'(?:great|excellent|superb|outstanding|brilliant|strong|solid|wonderful|amazing|convincing|believable|compelling|fantastic|memorable|impressive|effective|engaging|perfect|flawless|beautiful)'
    noun = r'(?:acting|performances?|cast|screenplay|script|direction|directing|writing|story|plot|characters?|dialogue|cinematography|soundtrack|pacing|chemistry)'
    pat = re.compile(r'\b' + adj + r'\s+(?:\w+\s+){0,2}' + noun + r'\b|\b' + noun + r'\s+(?:is|are|was|were)?\s*(?:\w+\s+){0,2}' + adj + r'\b')
    hits = len(pat.findall(t))
    if hits == 0:
        return -1
    if re.search(r'\b(?:not|isn.?t|wasn.?t|never)\s+(?:\w+\s+){0,2}\b' + adj, t):
        return -1
    tail = t[int(len(t) * 0.6):]
    if hits >= 2 or re.search(r'\b(?:worth (?:watching|seeing|a look)|recommend|must see|must-see|check it out|give it a try|thumbs up|don.?t miss)\b', tail):
        return 1
    return -1

def lf_pos_entertainment_lexicon(text):
    import re
    t = text.lower()
    t = re.sub(r'\b(?:not|isn.?t|wasn.?t|aren.?t|is not|was not|are not|never|hardly|barely|scarcely|far from|anything but)\s+(?:that\s+|very\s+|so\s+|really\s+|as\s+|too\s+|much\s+|particularly\s+|especially\s+|only\s+|mildly\s+|somewhat\s+|slightly\s+)?(?:good|great|funny|entertaining|interesting|worth|impressive|well|scary|exciting|enjoyable|amusing|engaging|clever|witty|moving|touching|gripping|thrilling|memorable|charming|refreshing|recommend|decent)\b', ' ', t)
    t = re.sub(r'\b(?:only|just|mildly|somewhat|slightly|barely|hardly|fairly|rather|kind of|sort of)\s+(?:mildly\s+|slightly\s+|somewhat\s+)?(?:entertaining|amusing|funny|interesting|good|decent|enjoyable|engaging|clever|scary|exciting|moving|touching)\b', ' ', t)
    t = re.sub(r'\b(?:not|never|wouldn.?t|would not|don.?t|do not|can.?t|cannot|didn.?t|did not)\s+(?:really\s+|ever\s+)?(?:recommend|suggest|advise)\b', ' ', t)
    t = re.sub(r'\b(?:wouldn.?t|would not|don.?t|do not|can.?t|cannot|didn.?t|did not|never)\s+(?:really\s+|ever\s+)?(?:watch|see|buy|rent|bother)\b', ' ', t)
    t = re.sub(r'\b(?:excellent|great|good|brilliant|wonderful|amazing|superb|impressive)\s+(?:actor|actress|cast|performance|acting|director|cinematography|effects|music|score|soundtrack)\b', ' ', t)
    t = re.sub(r'\b(?:just\s+so|so)\s+(?:you|one|we)\s+can\s+(?:appreciate|see)\s+(?:how|what)\b[^.!?]*', ' ', t)
    t = re.sub(r'\brecommend\s+(?:watching|seeing)\s+(?:this|the)\s+(?:film|movie)\s+(?:just\s+)?(?:to|so)\b[^.!?]*', ' ', t)
    t = re.sub(r'\bif\s+you(?:.?re|\s+are)?\s+(?:in\s+the\s+mood|want|looking)[^.!?]*?\brecommend\b[^.!?]*', ' ', t)
    t = re.sub(r'\brecommend\s+(?!this\b|it\b|that\b|the\s+(?:movie|film)\s+(?:to|for|if|because|highly)|watching\s+this\b|seeing\s+this\b)[^.!?]*', ' ', t)
    t = re.sub(r'\bnot\s+(?:at\s+all\s+|very\s+|too\s+)?(?:boring|bad|dull|predictable|terrible|awful|stupid|lame|mediocre|annoying|disappointing|unoriginal|weak)\b', ' ', t)
    pos_list = ['enjoyable', 'entertaining', 'amazing', 'excellent', 'wonderful', 'brilliant', 'superb', 'delightful', 'heartwarming', 'captivating', 'suspenseful', 'well acted', 'well written', 'well made', 'well directed', 'clever', 'witty', 'hilarious', 'funny', 'moving', 'touching', 'gripping', 'thrilling', 'impressive', 'memorable', 'charming', 'engaging', 'refreshing', 'underrated', 'gem', 'classic', 'favorite', 'masterpiece', 'worth watching', 'worth seeing', 'worth a look', 'fun to watch', 'recommend this', 'recommend it', 'highly recommend', 'strongly recommend', 'would recommend']
    neg_list = ['bad', 'awful', 'worst', 'terrible', 'boring', 'stupid', 'crap', 'poor', 'waste', 'dull', 'pointless', 'mess', 'lame', 'mediocre', 'horrible', 'tedious', 'predictable', 'annoying', 'ridiculous', 'disappointing', 'disappointed', 'unoriginal', 'unfortunately', 'humorless', 'amateurish', 'bland', 'forgettable', 'incoherent', 'wooden', 'laughable', 'failure', 'fails', 'failed', 'weak', 'poorly', 'rehash', 'derivative', 'contrived', 'overlong', 'underdeveloped', 'unfunny', 'low budget', 'endurance test', 'no humor', 'waste of time', 'by the numbers']
    pos_pat = re.compile(r'\b(?:' + '|'.join(pos_list) + r')\b')
    neg_pat = re.compile(r'\b(?:' + '|'.join(neg_list) + r')\b')
    p = len(pos_pat.findall(t))
    n = len(neg_pat.findall(t))
    tail = t[int(len(t) * 0.6):]
    pt = len(pos_pat.findall(tail))
    nt = len(neg_pat.findall(tail))
    score = (p - n) + 2 * (pt - nt)
    if p >= 2 and score >= 3 and pt >= 1 and pt >= nt:
        return 1
    return -1



def lf_neg_pacing_plot_lex(text):
    import re
    t = text.lower()
    neg = ["boring","bored","dull","slow paced","too slow","drags","dragged","tedious","overlong","too long","predictable","contrived","paper thin","nonsensical","confusing","convoluted","pointless","lame","cheesy","stupid","ridiculous","falls apart","fell apart","goes nowhere","went nowhere","nothing happens","couldn't wait","could not wait","fell asleep","turned it off","walked out","not funny","lacks"]
    pos = ["fun","exciting","engaging","gripping","interesting","great","love","loved","enjoyed","enjoy","best","awesome","clever","witty","charming","fantastic","superb","excellent"]
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    n = sum(head.count(w) for w in neg) + 2 * sum(tail.count(w) for w in neg)
    p = sum(head.count(w) for w in pos) + 2 * sum(tail.count(w) for w in pos)
    if n >= 2 and n - p >= 2:
        return 0
    return -1

def lf_pos_watch_recommend_lex(text):
    import re
    t = text.lower()
    pos = ["watch it again","watch this again","watch it twice","worth watching","well worth","worth a look","must see","must-see","pleasantly surprised","loved it","loved this","enjoyed every","enjoyed it","great fun","so much fun","hidden gem","a gem","heartwarming","delightful","fantastic","wonderful","thumbs up","highly recommend","recommend it","recommend this","give it a try","check it out","won't be disappointed","didn't disappoint","don't miss"]
    neg = ["don't bother","not worth","waste of time","waste of money","boring","dull","terrible","awful","worst","hated","disappointed","recommend against","avoid this","skip this"]
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    p = sum(head.count(w) for w in pos) + 2 * sum(tail.count(w) for w in pos)
    n = sum(head.count(w) for w in neg) + 2 * sum(tail.count(w) for w in neg)
    if p >= 2 and p - n >= 2:
        return 1
    return -1

def lf_neg_craft_disappoint_lex(text):
    import re
    t = text.lower()
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","enjoyed","enjoyable","loved","love","best","good","fun","perfect","impressive","recommend","favorite","masterpiece","delightful","charming","well done","solid"]
    neg = ["disappointing","disappointed","disappointment","letdown","let down","fell flat","falls flat","fails to","failed to","lacks","lacking","missed opportunity","wasted","poorly written","poorly made","bad acting","wooden","predictable","forgettable","pointless","mediocre","unfunny","doesn't work","does not work","didn't work","did not work","could have been","what a mess","cheap","bland","flat","uninspired"]
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    p = sum(head.count(w) for w in pos) + 2 * sum(tail.count(w) for w in pos)
    n = sum(head.count(w) for w in neg) + 2 * sum(tail.count(w) for w in neg)
    if n >= 2 and n - p >= 2:
        return 0
    return -1

def lf_pos_performance_praise_lex(text):
    import re
    t = text.lower()
    pos = ['great acting','excellent acting','good acting','well acted','great performance','excellent performance','amazing performance','wonderful performance','solid performance','outstanding','superb','brilliant','captivating','compelling','impressive','masterpiece','well written','well directed','great direction','standout','tour de force','breathtaking','stunning','memorable','powerful','top notch','first rate']
    neg = ['bad acting','wooden','terrible acting','poorly written','boring','dull','awful','horrible','waste','disappointing','laughable','stiff','amateurish','unconvincing','forgettable','disjointed','fails','failure','poorly']
    strong_neg = ['not recommended','not recommend','not worth','waste of time','too bad','nowhere near','falls flat','falls apart','ultimately fails','fails miserably','do not bother','don t bother','avoid this','skip this','worst movie','poorly conceived','poorly made','poorly directed','poorly acted','not a good','not very good','not that good']
    for s in strong_neg:
        if s in t:
            return -1
    cut = int(len(t) * 0.7)
    p = 0
    for w in pos:
        pat = r'\b' + re.escape(w) + r'\b'
        for m in re.finditer(pat, t):
            pre = t[max(0, m.start() - 32):m.start()]
            if re.search(r'(?:not|no|never|hardly|barely|without|isn.?t|wasn.?t|aren.?t|weren.?t|doesn.?t|don.?t|didn.?t|cannot|can.?t|won.?t|wouldn.?t)(?:\s+\w+){0,4}\s*$', pre):
                continue
            if re.search(r'(?:call|calls|called|say|says|said|claim|claims|claimed)(?:\s+\w+){0,5}\s*$', pre):
                continue
            p += 2 if m.start() >= cut else 1
    n = sum(t.count(w) for w in neg)
    if p >= 2 and p - n >= 3:
        return 1
    return -1

def lf_neg_warning_imperative(text):
    import re
    t = text.lower()
    pats = ["don'?t bother","do not bother","stay away","avoid this","skip this","save your money","save your time","can'?t recommend","cannot recommend","not recommend","wouldn'?t recommend","don'?t watch","do not watch","don'?t see this","don'?t rent","be afraid to miss","feel free to miss","not worth your time","not worth the price","at your own risk","my money back"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_bal_dismiss, lf_pos_bal_impact, lf_neg_promise_fail, lf_neg_sentiment_lexicon, lf_neg_overrated_didnt_enjoy, lf_pos_craft_praise_pattern, lf_pos_entertainment_lexicon, lf_neg_pacing_plot_lex, lf_pos_watch_recommend_lex, lf_neg_craft_disappoint_lex, lf_pos_performance_praise_lex, lf_neg_warning_imperative]
