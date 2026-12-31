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
    pos = ['great','excellent','wonderful','amazing','brilliant','superb','perfect','enjoyable','enjoyed','love','loved','favorite','best','beautiful','touching','charming','fun','funny','interesting','compelling','masterpiece','recommend','worth','impressive','delightful','memorable','entertaining','engaging','refreshing','satisfying','moving','heartwarming','clever','solid','powerful','captivating','fascinating','gem','nice','good']
    neg = ['worst','awful','terrible','horrible','boring','stupid','ridiculous','dreadful','pathetic','lame','pointless','annoying','disappointing','disappointed','waste','crap','garbage','trash','dull','predictable','unfunny','wooden','tedious','poorly','badly','fails','failed','laughable','insulting','mess','disaster','unwatchable','forgettable','weak','cheesy','silly','contrived','nonsense','idiotic','abysmal','atrocious','bad','poor','bland','stinker','sucks','cheated','cheat','depressing','offensive','confusing','unpleasant']
    pos_c = 0
    neg_c = 0
    score = 0
    neg_pat = r"(?:\b(?:not|never|no|hardly|barely)\b|\b(?:don|doesn|didn|isn|wasn|aren|weren|wouldn|couldn|shouldn|can|won)(?:'|\s)?t\b|\bcannot\b)(?:\s+\w+){0,5}\s+"
    for w in pos:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            pos_c += c
            n_neg = len(re.findall(r"\b" + neg_pat + w + r"\b", t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r"\b" + w + r"\b", t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r"\b" + neg_pat + w + r"\b", t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    tail_pos = 0
    tail_neg = 0
    for w in pos:
        c = len(re.findall(r"\b" + w + r"\b", tail))
        n_neg = len(re.findall(r"\b" + neg_pat + w + r"\b", tail))
        tail_pos += c
        tail_neg += n_neg
    for w in neg:
        c = len(re.findall(r"\b" + w + r"\b", tail))
        p_neg = len(re.findall(r"\b" + neg_pat + w + r"\b", tail))
        tail_neg += c
        tail_pos += p_neg
    score += tail_pos
    score -= tail_neg
    strong_neg_tail = r"\b(?:not(?:\s+\w+){0,2}\s+(?:good|great|funny|interesting|entertaining|worth|recommend(?:ed)?)|not\s+worth|wasn'?t\s+worth|isn'?t\s+worth|wouldn'?t\s+recommend|would\s+not\s+recommend|do\s+not\s+recommend|don'?t\s+recommend|waste\s+of|worst|awful|terrible|horrible|sucks|cheated|stinker|disappointment|disappointed|boring|abysmal|trash|garbage|only\s+(?:good|funny|redeeming)\s+part|proceed\s+with\s+caution|maybe\s+not|then\s+again\s+maybe\s+not|doesn'?t\s+make\s+(?:a\s+lick\s+of\s+)?sense|no\s+sense|avoid\s+(?:this|it)|skip\s+(?:this|it)|pass\s+on\s+this)\b"
    strong_override = r"\b(?:waste\s+of\s+(?:film|time|money|effort)|only\s+(?:good|funny|redeeming)\s+part|proceed\s+with\s+caution|maybe\s+not|then\s+again\s+maybe\s+not|doesn'?t\s+make\s+(?:a\s+lick\s+of\s+)?sense|no\s+sense|avoid\s+(?:this|it)|skip\s+(?:this|it)|pass\s+on\s+this|not\s+worth\s+(?:watching|seeing|it|the))\b"
    if re.search(strong_neg_tail, tail):
        if tail_neg >= tail_pos or re.search(strong_override, tail):
            return ABSTAIN
    if score >= 4 and pos_c >= 4 and pos_c > neg_c and tail_pos >= tail_neg:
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



def lf_neg_lowquality_balance(text):
    import re
    t = text.lower()
    n = len(t)
    tail = int(n * 0.55)
    negs = ['boring', 'awful', 'terrible', 'horrible', 'poor', 'bad', 'stupid', 'dull', 'pointless', 'tedious', 'disappointing', 'disappointed', 'lame', 'ridiculous', 'mess', 'crap', 'worst', 'worse', 'fails', 'useless', 'annoying', 'predictable', 'weak', 'dumb', 'sucks', 'wasted']
    poss = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'brilliant', 'enjoyable', 'interesting', 'fun', 'funny', 'impressive', 'perfect', 'fantastic', 'solid', 'decent', 'recommend', 'loved', 'liked', 'best', 'beautiful', 'powerful', 'touching']
    neg_score = 0.0
    pos_score = 0.0
    neg_hits = 0
    pos_hits = 0
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            wt = 2.0 if m.start() >= tail else 1.0
            neg_score += wt
            neg_hits += 1
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 14):m.start()]
            wt = 2.0 if m.start() >= tail else 1.0
            if re.search(r'\b(?:not|no|never|cannot)\b', pre) or re.search(r'n.?t', pre):
                neg_score += wt
                neg_hits += 1
            else:
                pos_score += wt
                pos_hits += 1
    if neg_hits >= 2 and neg_score >= 3.0 and neg_score >= pos_score + 1.5:
        return 0
    return -1

def lf_pos_quality_balance(text):
    import re
    t = text.lower()
    n = len(t)
    tail = int(n * 0.6)
    poss = ['excellent','brilliant','amazing','wonderful','outstanding','superb','fantastic','perfect','memorable','powerful','touching','moving','hilarious','charming','enjoyable','entertaining','gripping','compelling','impressive','masterpiece','recommend','recommended','loved','great','best']
    negs = ['bad','awful','boring','terrible','poor','dull','stupid','waste','worst','disappointing','ridiculous','pointless','lame','mess','horrible','bitter','bitterness','depressing','avoid','sadly','too seriously']
    neg_before = re.compile(r'\b(?:not|never|no|nothing|hardly|barely|isn.?t|wasn.?t|aren.?t|weren.?t|don.?t|doesn.?t|didn.?t|cannot|can.?t|won.?t|far from|anything but)\b(?:\W+\w+){0,3}\W*$')
    pos_score = 0.0
    neg_score = 0.0
    pos_hits = 0
    neg_hits = 0
    for w in poss:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 45):m.start()]
            if neg_before.search(pre):
                continue
            wt = 2.0 if m.start() >= tail else 1.0
            pos_score += wt
            pos_hits += 1
    for w in negs:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 45):m.start()]
            if neg_before.search(pre):
                continue
            wt = 2.0 if m.start() >= tail else 1.0
            neg_score += wt
            neg_hits += 1
    final = t[int(n * 0.7):]
    final_neg = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', final)) for w in negs)
    final_pos = sum(len(re.findall(r'\b' + re.escape(w) + r'\b', final)) for w in poss)
    if final_neg >= 2 and final_neg > final_pos:
        return -1
    if pos_hits >= 2 and pos_score >= 2.5 and pos_score >= neg_score + 2.0 and final_neg <= final_pos:
        return 1
    return -1

def lf_neg_abandon_viewing(text):
    import re
    t = text.lower()
    pats = [
        r'couldn.?t (?:even )?(?:finish|sit through|make it through|get through|get past|watch)',
        r'could not (?:even )?(?:finish|sit through|make it through|get through|get past|watch)',
        r'(?:turned|turn) it off',
        r'fell asleep',
        r'stopped watching',
        r'walked out',
        r'gave up (?:on|after|watching|halfway)',
        r'lost interest',
        r'barely (?:made it|got) (?:through|to the end)',
        r'not worth (?:the|my|your) time',
        r'want(?:ed)? my money back',
        r'couldn.?t wait (?:for it to end|for the end)',
        r'could not wait (?:for it to end|for the end)'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_expectation_reversal(text):
    import re
    t = text.lower()
    expect = [
        r'wanted to like',
        r'really wanted to like',
        r'had high hopes',
        r'high expectations',
        r'looked promising',
        r'sounded like a good',
        r'good premise',
        r'good idea',
        r'could have been',
        r'had potential',
        r'started (?:out )?(?:well|good|great)',
        r'began (?:well|good|great)'
    ]
    neg = ['boring', 'awful', 'terrible', 'disappointing', 'disappointed', 'poor', 'waste', 'wasted', 'mess', 'fails', 'failed', 'dull', 'stupid', 'lame', 'pointless', 'worse', 'worst', 'tedious', 'predictable', 'ridiculous']
    has_exp = False
    for p in expect:
        if re.search(p, t):
            has_exp = True
            break
    if not has_exp:
        return -1
    neg_hits = 0
    for w in neg:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            neg_hits += 1
    contrast = re.search(r'\b(?:but|however|unfortunately|though|yet|although)\b', t)
    if neg_hits >= 1 and contrast:
        return 0
    return -1



def lf_neg_disappoint_tail_balance(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.62):]
    neg = ('disappoint', 'letdown', 'let down', 'waste of time', 'wasted my time', 'not worth', 'mediocre', 'forgettable', 'boring', 'dull', 'terrible', 'awful', 'poor', 'predictable', 'contrived', 'annoying', 'unfunny', 'ridiculous', 'pointless', 'falls flat', 'fell flat', 'failed', 'failure', 'bad', 'weak', 'garbage', 'trash', 'avoid', 'no real story', 'nothing happens')
    pos = ('enjoy', 'great', 'excellent', 'wonderful', 'gripping', 'compelling', 'fun', 'loved', 'brilliant', 'memorable', 'impressive', 'hidden gem', 'a gem', 'classic', 'masterpiece', 'superb', 'fantastic', 'delightful')
    nh = sum(t.count(w) for w in neg)
    ph = sum(t.count(w) for w in pos)
    tnh = sum(tail.count(w) for w in neg)
    tph = sum(tail.count(w) for w in pos)
    if nh + tnh < 2:
        return -1
    negscore = nh + 1.5 * tnh
    posscore = ph + 1.5 * tph
    if negscore >= posscore + 2:
        return 0
    return -1

def lf_pos_craft_praise_balance(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.62):]
    pos = ('excellent', 'amazing', 'wonderful', 'brilliant', 'superb', 'fantastic', 'terrific', 'impressive', 'remarkable', 'masterpiece', 'hidden gem', 'a gem', 'real gem', 'a classic', 'classic film', 'classic movie', 'delightful', 'charming', 'hilarious', 'powerful', 'heartfelt', 'satisfying', 'beautifully', 'well-crafted', 'well written', 'well acted', 'great performance', 'strong performance', 'standout', 'memorable', 'perfect', 'top-notch', 'first-rate', 'a joy to watch')
    neg = ('terrible', 'awful', 'horrible', 'dreadful', 'boring', 'dull', 'bad', 'poor', 'weak', 'a mess', 'complete mess', 'total mess', 'disaster', 'garbage', 'trash', 'waste', 'disappoint', 'unwatchable', 'pointless', 'predictable', 'contrived', 'amateur', 'wooden')
    ph = sum(t.count(w) for w in pos)
    nh = sum(t.count(w) for w in neg)
    tph = sum(tail.count(w) for w in pos)
    tnh = sum(tail.count(w) for w in neg)
    if ph + tph < 2:
        return -1
    posscore = ph + 1.5 * tph
    negscore = nh + 1.5 * tnh
    if posscore >= negscore + 2:
        return 1
    return -1

def lf_neg_frustration_pattern(text):
    import re
    t = text.lower()
    pat = r'''i (really )?hated (this|it|the movie|the film|every minute)|i (didn't|did not|don't|do not) (really )?like (this|it|the movie|the film)|i (couldn't|could not|can't|cannot) stand|i was (so |really )?bored|(nearly |almost )?fell asleep|want(s|ed)? (my|the) money back|waste of (my )?time|wasted (my )?(time|two hours|a couple of hours|hours)|regret (watching|seeing)|avoid (this|the) (movie|film)|stay away from (this|the)|do(n't| not) bother|turn (it|this) off|unwatchable|not worth (watching|seeing|your time)|one of the worst|worst (movie|film) i|(absolute|complete|total) (garbage|trash|mess|disaster)|wish i (hadn't|didn't)|forget (this|the) (movie|film)'''
    if re.search(pat, t):
        return 0
    return -1



def lf_neg_dismissive_tone_balance(text):
    t = text.lower()
    strong = ["hated", "hate this", "awful", "terrible", "horrible", "worst", "stupidest", "stupid", "incompetent", "ridiculous", "laughable", "disaster", "abysmal", "pathetic", "atrocious", "garbage", "trash"]
    soft = ["boring", "dull", "slow", "predictable", "pointless", "sloppy", "incoherent", "mess", "plot holes", "contradictory", "uninteresting", "tedious", "cliche", "cliched", "formulaic", "flat", "lifeless", "shallow", "forgettable", "monotonous", "overlong", "doesn't work", "does not work", "falls flat", "fell flat", "not funny", "not scary", "not enough", "didn't care", "don't care", "never comes together", "just don't get", "felt cheated"]
    s = 0
    for w in strong:
        if w in t:
            s += 2
    for w in soft:
        if w in t:
            s += 1
    pos = ["masterpiece", "excellent", "wonderful", "brilliant", "fantastic", "superb", "loved", "highly recommend", "must see", "one of the best"]
    p = 0
    for w in pos:
        if w in t:
            p += 1
    tail = t[int(len(t) * 0.7):]
    for w in ["disappoint", "waste", "boring", "hated", "bad", "worse", "dull", "not worth"]:
        if w in tail:
            s += 1
            break
    if s >= 3 and s > p * 2:
        return 0
    return -1

def lf_pos_endorsement_balance(text):
    t = text.lower()
    pos = ["really liked", "loved this", "loved the movie", "loved this film", "highly recommend", "strongly recommend", "must see", "must-see", "one of the best", "a classic", "masterpiece", "excellent", "wonderful", "brilliant", "fantastic", "superb", "enjoyed", "enjoyable", "great performance", "great acting", "great story", "great movie", "great film", "well worth", "worth watching", "favorite", "favourite", "stands up", "holds up", "charming", "delightful", "moving", "impressive", "memorable", "a gem"]
    neg = ["hated", "boring", "dull", "terrible", "awful", "worst", "waste", "disappointed", "pointless", "ridiculous", "predictable", "sloppy", "incoherent"]
    p = 0
    for w in pos:
        if w in t:
            p += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    tail = t[int(len(t) * 0.6):]
    for w in ["really liked", "loved", "highly recommend", "excellent", "wonderful", "enjoyed", "great", "favorite", "one of the best", "worth watching", "masterpiece", "must see"]:
        if w in tail:
            p += 1
    if p >= 2 and p >= n * 2:
        return 1
    return -1

def lf_pos_personal_rating_pattern(text):
    import re
    t = text.lower()
    pats = [r"\bi (?:really |highly |strongly )?recommend\b", r"\bthumbs up\b", r"\b(?:8|9|10)\s*/\s*10\b", r"\b(?:8|9|10) out of 10\b", r"\bi loved (?:it|this)\b", r"\bi really liked\b", r"\bworth (?:watching|seeing|a look)\b", r"\bmust (?:watch|see)\b", r"\bone of my (?:all time )?favou?rites?\b", r"\bglad i (?:watched|saw|rented)\b"]
    hits = 0
    for pat in pats:
        if re.search(pat, t):
            hits += 1
    neg = ["hated it", "waste of", "dont bother", "don't bother", "not worth", "avoid this", "worst", "boring", "disappointed", "fell asleep"]
    nh = 0
    for w in neg:
        if w in t:
            nh += 1
    if hits >= 1 and nh == 0:
        return 1
    if hits >= 2 and nh <= 1:
        return 1
    return -1

def lf_neg_regret_value_balance(text):
    t = text.lower()
    neg = ["waste of time", "waste of money", "wasted", "money back", "refund", "rip off", "ripped off", "cheated", "hours of my life", "don't bother", "dont bother", "avoid this", "not worth", "isn't worth", "is not worth", "wasn't worth", "never get back", "skip it", "turned it off", "fell asleep", "couldn't finish", "could not finish", "walked out", "rental store", "wanted my money"]
    pos = ["worth watching", "well worth", "worth a look", "worth seeing", "worth it", "money well spent", "highly recommend", "must see"]
    hits = 0
    for p in neg:
        if p in t:
            hits += 1
    ph = 0
    for p in pos:
        if p in t:
            ph += 1
    tail = t[int(len(t) * 0.65):]
    for p in neg:
        if p in tail:
            hits += 1
    if hits >= 2 and hits > ph * 2:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_contrast_conclusion, lf_pos_verdict_phrase, lf_neg_lowquality_balance, lf_pos_quality_balance, lf_neg_abandon_viewing, lf_neg_expectation_reversal, lf_neg_disappoint_tail_balance, lf_pos_craft_praise_balance, lf_neg_frustration_pattern, lf_neg_dismissive_tone_balance, lf_pos_endorsement_balance, lf_pos_personal_rating_pattern, lf_neg_regret_value_balance]
