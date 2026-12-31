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

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_net_tail, lf_neg_verdict_phrase, lf_neg_mixed_balance, lf_pos_praise_balance, lf_neg_craft_balance]
