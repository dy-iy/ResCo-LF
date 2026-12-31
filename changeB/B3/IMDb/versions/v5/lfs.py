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


def lf_positive_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b"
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
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland","flaws","flawed","uninteresting","lacking","hated","worse","mediocre","lousy","shallow","unbearable","unnecessary","unconvincing"]
    contrast = re.compile(r'\b(?:but|however|though|although|yet)\b')
    negpre = re.compile(r"(?:\b(?:not|never|no|hardly|without)|n't)\s+(?:\w+\s+){0,2}$")
    pos_c = 0
    neg_c = 0
    score = 0.0
    for w in pos:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pos_c += 1
            pre = t[max(0, m.start() - 22):m.start()]
            if negpre.search(pre):
                score -= 1
                continue
            aft = t[m.end():m.end() + 90]
            bef = t[max(0, m.start() - 90):m.start()]
            if contrast.search(aft) and not contrast.search(bef):
                score += 0.5
            else:
                score += 1
    for w in neg:
        for m in re.finditer(r'\b' + w + r'\b', t):
            neg_c += 1
            pre = t[max(0, m.start() - 22):m.start()]
            if negpre.search(pre):
                score += 0.5
                continue
            aft = t[m.end():m.end() + 90]
            bef = t[max(0, m.start() - 90):m.start()]
            if contrast.search(bef) and not contrast.search(aft):
                score -= 1.5
            else:
                score -= 1
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    for w in neg:
        score -= len(re.findall(r'\b' + w + r'\b', tail))
    if re.search(r"\b(?:worst|waste|avoid|skip|pass on|not worth|save your)\b", tail):
        return -1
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



def lf_neg_mixed_balance(text):
    import re
    t = text.lower()
    neg = r'(awful|terrible|horrible|dreadful|atrocious|boring|tedious|pointless|stupid|ridiculous|lame|bland|mediocre|poor|poorly|bad|badly|worst|worse|waste[a-z]*|disappoint[a-z]*|predictable|uninteresting|annoying|unfunny|fails|failed|failing|lacking|cheated|dull|weak|pathetic|cliched|contrived|forgettable|mistake[s]?|flaw[s]?|hate|hated|hates|hating|not good)'
    pos = r'(excellent|amazing|wonderful|brilliant|perfect|outstanding|superb|fantastic|terrific|great|enjoyable|enjoyed|compelling|gripping|memorable|touching|moving|powerful|masterpiece|delightful|charming|stellar|recommend[a-z]*|loved)'
    n = len(t)
    tail = t[int(0.65*n):]
    markers = [m.start() for m in re.finditer(r'(but|however|unfortunately|overall|though|although|yet)[ ,.;:!?]', t)]
    seg = t[markers[-1]:] if markers else tail
    neg_all = len(re.findall(neg, t))
    pos_all = len(re.findall(pos, t))
    neg_seg = len(re.findall(neg, seg))
    pos_seg = len(re.findall(pos, seg))
    score = (neg_all - pos_all) + 2*(neg_seg - pos_seg)
    if neg_all >= 2 and neg_seg >= 1 and score >= 3:
        return 0
    return -1

def lf_pos_praise_balance(text):
    import re
    t = text.lower()
    pos = r'(excellent|amazing|wonderful|brilliant|perfect|outstanding|superb|fantastic|terrific|great|enjoyable|enjoyed|compelling|gripping|memorable|touching|moving|powerful|masterpiece|delightful|charming|stellar|impressive|stunning|beautiful|flawless|phenomenal|marvelous|loved|best|worth (watching|seeing|your time|the time)|must see|must-see|well worth|two thumbs up|one of the best|highly recommended|strongly recommend|i recommend|recommend it|recommend this)'
    neg = r'(awful|terrible|horrible|dreadful|boring|tedious|pointless|stupid|ridiculous|lame|bland|mediocre|worst|waste[a-z]*|disappoint[a-z]*|dull|uninteresting|annoying|pathetic|cliched|contrived|forgettable|predictable|lacking|fails|failed)'
    n = len(t)
    tail = t[int(0.6*n):]
    markers = [m.start() for m in re.finditer(r'(but|however|unfortunately|overall|though|although|yet)[ ,.;:!?]', t)]
    seg = t[markers[-1]:] if markers else tail
    pos_all = len(re.findall(pos, t))
    neg_all = len(re.findall(neg, t))
    pos_seg = len(re.findall(pos, seg))
    neg_seg = len(re.findall(neg, seg))
    score = (pos_all - neg_all) + 2*(pos_seg - neg_seg)
    if pos_all >= 2 and pos_seg >= 1 and score >= 3:
        return 1
    return -1

def lf_neg_craft_balance(text):
    import re
    t = text.lower()
    craft = r'(plot|story|script|screenplay|writing|written|dialogue|dialogues|acting|actors|cast|direction|directed|pacing|pace|characters?|ending|scenes?|narrative)'
    neg = r'(weak|bad|poor|poorly|terrible|awful|horrible|boring|bland|flat|lame|wooden|stiff|predictable|contrived|cliched|nonsensical|ridiculous|pointless|uninteresting|tedious|dull|messy|incoherent|unconvincing|unbelievable|forgettable|amateurish|overlong|too long|slow|dragging|thin|underdeveloped|lacking|fails|failed|disappointing)'
    pos = r'(excellent|brilliant|superb|outstanding|wonderful|great|perfect|stellar|masterful|impressive|compelling|gripping|memorable|beautiful|amazing|fantastic|terrific)'
    n = len(t)
    tail_start = int(0.6*n)
    score = 0
    clues = 0
    for m in re.finditer(craft, t):
        w_start = m.start() - 70
        if w_start < 0:
            w_start = 0
        w_end = m.end() + 70
        window = t[w_start:w_end]
        has_neg = re.search(neg, window) is not None
        has_pos = re.search(pos, window) is not None
        if has_neg and not has_pos:
            weight = 2 if m.start() >= tail_start else 1
            score += weight
            clues += 1
        elif has_pos and not has_neg:
            weight = 2 if m.start() >= tail_start else 1
            score -= weight
    if clues >= 2 and score >= 3:
        return 0
    return -1



def lf_pos_mild_endorsement_balance(text):
    import re
    t = text.lower()
    words = re.findall(r'[a-z]+', t)
    if len(words) < 40:
        return -1
    mild = {'good','nice','solid','decent','fine','fun','funny','enjoyable','entertaining','interesting','clever','likable','likeable','liked','likes','love','loved','enjoy','enjoyed','better','best','well','pretty','quite','recommend','recommended','worth','worthy','charming','pleasant','satisfying','watchable','fresh','smart','effective','impressive','superior','cool'}
    harsh = {'awful','terrible','horrible','worst','waste','wasted','stupid','pointless','boring','bored','dull','tedious','unwatchable','hated','hate','cheated','mess','disaster','crap','garbage','atrocious','pathetic','lame','ridiculous','annoying','incoherent','nonsense','insulting','failed','fails','sucks','dreadful','abysmal','vapid','painful','bad','ugly','confusing'}
    neg_phrases = ['not good','not great','not very good','not that good','not a good','not funny','not worth','don t like','didn t like','did not like','not recommended','would not recommend','wouldn t recommend','don t recommend','waste of time','waste of my','no good','not enjoyable','not interesting']
    mild_n = sum(1 for w in words if w in mild)
    harsh_n = sum(1 for w in words if w in harsh)
    ph = 0
    for p in neg_phrases:
        ph += t.count(p)
    mild_n = max(0, mild_n - 2 * ph)
    harsh_n = max(0, harsh_n - t.count('not bad'))
    endorse = 0
    for p in ['i liked','i really liked','liked it','liked this','i enjoyed','enjoyed it','enjoyed this','i recommend','recommend it','highly recommend','worth watching','worth seeing','worth a look','worth checking','pretty good','very good','good movie','good film','good plot','good action','good story','nice entry','better than','much better','a lot better','solid','fun to watch','funny and','in good form','pleasant surprise','still nice','still good']:
        endorse += t.count(p)
    tail = t[int(len(t) * 0.65):]
    tail_words = re.findall(r'[a-z]+', tail)
    tail_harsh = sum(1 for w in tail_words if w in harsh)
    tail_ph = 0
    for p in neg_phrases:
        tail_ph += tail.count(p)
    if tail_ph >= 1 or tail_harsh >= 2:
        return -1
    if harsh_n == 0 and ph == 0 and mild_n >= 3 and endorse >= 1:
        return 1
    if harsh_n <= 1 and ph == 0 and mild_n >= 5 and mild_n >= 4 + harsh_n and endorse >= 1:
        return 1
    return -1

def lf_neg_engagement_failure(text):
    t = text.lower()
    if len(t) < 200:
        return -1
    neg_phrases = ['i did not like','i didn t like','i dont like','i don t like','i really didn t like','i really did not like','i hated this','i hated the','i hated it','hated every minute','i can t recommend','i cannot recommend','would not recommend','wouldn t recommend','couldn t finish','could not finish','didn t finish','turned it off','fell asleep','walked out','gave up on','wanted my money back','wish i had','two hours of my life','felt cheated','just don t get','just dont get','just didn t get','i didn t get','i don t get','i dont get','why did i watch','i regret watching','regret watching','never watch again','would not watch again','avoid this','skip this','don t bother','do not bother','don t waste','waste of my time','waste of two hours','waste of time','exercise in patience','not worth my time','waste of a']
    pos_phrases = ['highly recommend','must see','loved it','loved this','one of the best','masterpiece','a gem','favorite movie','favorite film','absolutely brilliant','perfect film','perfect movie','worth every minute','a classic','great film','great movie','excellent film','excellent movie']
    np = 0
    for p in neg_phrases:
        np += t.count(p)
    pp = 0
    for p in pos_phrases:
        pp += t.count(p)
    if np >= 1 and pp == 0:
        return 0
    if np >= 2 and np > pp:
        return 0
    return -1



def lf_pos_flawed_but_endorsed_balance(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.60):] if n else t
    final = t[int(n * 0.75):] if n else t
    pos = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'perfect', 'best', 'love', 'loved', 'enjoyed', 'enjoyable', 'fun', 'funny', 'entertaining', 'satisfying', 'solid', 'superior', 'worth watching', 'worth seeing', 'worth a look', 'worth checking out', 'recommend', 'favorite', 'classic', 'impressive', 'beautiful', 'memorable', 'well done', 'really good', 'very good', 'pretty good', 'decent']
    neg = ['bad', 'awful', 'terrible', 'worst', 'boring', 'bored', 'dull', 'weak', 'weakest', 'weaker', 'flaw', 'flaws', 'flawed', 'fails', 'failed', 'failure', 'misses', 'missed', 'missing', 'waste', 'disappoint', 'mess', 'sloppy', 'poor', 'stupid', 'ridiculous', 'tedious', 'slow', 'too bad', 'unfortunately', 'problem', 'problems', 'not perfect', "isn't perfect", 'could have been', 'could be good', 'would be good if', 'could be good if', 'not very good', 'not that good', 'not good', 'not worth', 'not interesting', 'not that interesting', "aren't that interesting", 'aren t that interesting', "isn't that interesting", 'isn t that interesting', 'no humor', 'lacks humor', 'lack of humor', 'endurance test', 'look elsewhere', 'not classic', 'not a masterpiece', 'content myself', "don't expect", 'don t expect', 'do not expect', 'too long', 'kill a couple of hours']
    strong_neg = ['bad', 'awful', 'terrible', 'worst', 'waste', 'disappoint', 'failure', 'failed', 'fails', 'mess', 'sloppy', 'stupid', 'ridiculous', 'endurance test', 'look elsewhere', 'not worth', 'not classic', 'not a masterpiece', 'would be good if', 'could be good if', 'content myself', "don't expect", 'don t expect', 'do not expect', 'no humor', 'lacks humor', 'lack of humor', 'too long', 'kill a couple of hours']
    contrast = (' but ' in t) or (' however' in t) or ('still' in t) or ('overall' in t) or (' yet ' in t) or (' despite ' in t) or (' though' in t) or (' although' in t)
    pos_hits = sum(t.count(w) for w in pos)
    pos_score = pos_hits + sum(tail.count(w) for w in pos)
    neg_score = sum(t.count(w) for w in neg) + sum(tail.count(w) for w in neg)
    pos_tail_hits = sum(tail.count(w) for w in pos)
    final_pos = sum(final.count(w) for w in pos)
    final_strong_neg = sum(final.count(w) for w in strong_neg)
    if final_strong_neg > 0 and final_strong_neg >= final_pos:
        return -1
    if contrast and pos_hits >= 2 and pos_tail_hits >= 1 and pos_score >= neg_score + 3:
        return 1
    return -1

def lf_neg_expectation_gap_balance(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.65):] if n else t
    neg = ['disappoint', 'letdown', 'let down', 'expected more', 'expected better', 'higher hopes', 'fails', 'failed', 'failure', 'falls apart', 'fell apart', "didn't work", "doesn't work", 'not worth', 'waste of', 'wasted', 'not very good', 'not that good', 'not good', 'sloppy', 'bad storytelling', 'bad story', 'mess', 'poor', 'bad', 'awful', 'terrible', 'horrible', 'boring', 'dull', 'tedious', 'stupid', 'ridiculous', 'hated', 'crap', 'lousy']
    pos = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'perfect', 'best', 'love', 'loved', 'enjoy', 'enjoyed', 'fun', 'funny', 'interesting', 'entertaining', 'satisfying', 'solid', 'well done', 'worth watching', 'recommend', 'favorite', 'classic', 'charming', 'impressive', 'beautiful', 'decent', 'okay', 'fine', 'very good', 'really good']
    neg_hits = sum(t.count(w) for w in neg)
    neg_score = neg_hits + sum(tail.count(w) for w in neg)
    pos_score = sum(t.count(w) for w in pos) + sum(tail.count(w) for w in pos)
    if neg_hits >= 2 and neg_score >= pos_score + 2:
        return 0
    return -1

def lf_neg_tail_disqualifier_verdict(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.60):] if n else t
    neg = ['not worth', 'not worth watching', 'not worth seeing', "don't bother", 'dont bother', 'do not bother', 'skip it', 'skip this', "i wouldn't recommend", 'would not recommend', "wouldn't recommend", 'not recommended', 'cannot recommend', "can't recommend", 'not recommend', 'waste of time', 'save your time', 'save yourself', 'turn it off', 'turned it off', "couldn't finish", 'could not finish', "couldn't watch", 'no reason to watch', "don't waste", 'do not waste', 'not very good', 'not that good', 'not good at all', 'not good enough', "wasn't very good", 'was not very good', "isn't very good", 'is not very good', 'hated it', 'hated this', 'worst movie', 'worst film', 'much better than it deserves', 'falls flat', 'fails to deliver']
    pos = ['great', 'excellent', 'amazing', 'wonderful', 'best', 'love', 'loved', 'enjoyed', 'must see', 'masterpiece', 'favorite']
    neg_hits = sum(tail.count(w) for w in neg)
    pos_hits = sum(tail.count(w) for w in pos)
    if neg_hits >= 1 and neg_hits >= pos_hits + 1:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_mixed_balance, lf_pos_praise_balance, lf_neg_craft_balance, lf_pos_mild_endorsement_balance, lf_neg_engagement_failure, lf_pos_flawed_but_endorsed_balance, lf_neg_expectation_gap_balance, lf_neg_tail_disqualifier_verdict]
