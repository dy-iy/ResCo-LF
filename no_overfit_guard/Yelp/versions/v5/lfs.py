"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1





def lf_positive_product(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:delicious|fantastic|amazing|excellent|great)\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|coffee|burger) (?:was|is) "
        r"(?:really |absolutely )?(?:delicious|excellent|fantastic)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|"
        r"can't wait to (?:go back|return)|love this place)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_negative_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|rude|unprofessional|slow)\s+"
        r"(?:service|staff|waiter|waitress|experience|customer service)\b"
        r"|\b(?:the|our) (?:service|staff|waiter|waitress) (?:is|was|were) (?:very |really )?"
        r"(?:terrible|awful|horrible|rude|unprofessional)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_quality(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:disgusting|inedible|stale|undercooked|overcooked)\s+(?:food|meal|pizza|sushi|chicken|burger)\b"
        r"|\b(?:the|my) (?:food|meal|pizza|sushi|chicken|burger) (?:was|came out) "
        r"(?:completely |still )?(?:cold|inedible|undercooked|overcooked|burnt)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_return(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:never (?:go|going|come|coming) back|will (?:not|never) (?:return|be back)|"
        r"won't be back|do not recommend|don't recommend|avoid this place|"
        r"worst (?:service|experience|restaurant))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_lex_pos_overall(text):
    import re
    t = text.lower()
    pos_words = ["great","delicious","amazing","awesome","excellent","fantastic","wonderful","friendly","love","loved","perfect","tasty","fresh","best","favorite","recommend","recommended","impressed","impressive","glad","happy","helpful","knowledgeable","professional","cozy","clean","efficient","superb","yum","yummy","gem"]
    pos_phrases = ["highly recommend","definitely recommend","would recommend","will be back","definitely be back","can't wait","worth every penny","new favorite","must try","5 star","five star","two thumbs up","hit the spot","made my day","on my radar"]
    neg_words = ["terrible","horrible","awful","bad","worst","poor","disappointing","disappointed","mediocre","rude","overpriced","inedible","bland","soggy","stale","unacceptable","gross","nasty","underwhelming","waste"]
    neg_phrases = ["not worth","not good","not great","not impressed","not happy","not a fan","don't recommend","do not recommend","wouldn't recommend","will not be back","won't be back","never again","save your money","look elsewhere","stay away","not what i expected"]
    tokens = re.findall(r"[a-z']+", t)
    pos_hits = sum(1 for w in tokens if w in pos_words)
    pos_hits += sum(2 for p in pos_phrases if p in t)
    neg_hits = sum(1 for w in tokens if w in neg_words)
    neg_hits += sum(3 for p in neg_phrases if p in t)
    tail = t[int(len(t) * 0.62):]
    ttok = re.findall(r"[a-z']+", tail)
    pos_tail = sum(1 for w in ttok if w in pos_words) + sum(2 for p in pos_phrases if p in tail)
    neg_tail = sum(1 for w in ttok if w in neg_words) + sum(3 for p in neg_phrases if p in tail)
    pos_hits += pos_tail * 2
    neg_hits += neg_tail * 2
    if pos_hits >= neg_hits + 3 and pos_hits >= 4:
        return 1
    return -1

def lf_lex_neg_overall(text):
    import re
    t = text.lower()
    neg_words = ["terrible","horrible","awful","bad","worst","poor","disappointing","disappointed","mediocre","rude","unprofessional","overpriced","inedible","bland","soggy","stale","unacceptable","ridiculous","gross","nasty","underwhelming","forgettable","waste","avoid","complaint"]
    neg_phrases = ["not worth","not good","not great","not impressed","not happy","not a fan","don't recommend","do not recommend","wouldn't recommend","will not be back","won't be back","never again","never coming back","save your money","waste of money","look elsewhere","stay away","not what i expected","poor service","bad service","bad food","bad experience","too long","too slow","took forever"]
    pos_words = ["great","delicious","amazing","awesome","excellent","fantastic","wonderful","friendly","love","loved","perfect","tasty","fresh","best","favorite","recommend","impressed","glad","happy","helpful","professional","worth","good"]
    pos_phrases = ["highly recommend","will be back","definitely be back","can't wait","worth every penny","hidden gem"]
    tokens = re.findall(r"[a-z']+", t)
    neg_hits = sum(1 for w in tokens if w in neg_words)
    neg_hits += sum(3 for p in neg_phrases if p in t)
    pos_hits = sum(1 for w in tokens if w in pos_words)
    pos_hits += sum(2 for p in pos_phrases if p in t)
    tail = t[int(len(t) * 0.62):]
    ttok = re.findall(r"[a-z']+", tail)
    neg_tail = sum(1 for w in ttok if w in neg_words) + sum(3 for p in neg_phrases if p in tail)
    pos_tail = sum(1 for w in ttok if w in pos_words) + sum(2 for p in pos_phrases if p in tail)
    neg_hits += neg_tail * 2
    pos_hits += pos_tail * 2
    if neg_hits >= pos_hits + 3 and neg_hits >= 4:
        return 0
    return -1

def lf_lex_neg_service_wait(text):
    import re
    t = text.lower()
    cue_phrases = ["told us","told me","asked for","asked us","he said","she said","they said","didn't get","didn't bring","didn't come","didn't ask","never got","never came","never brought","wrong order","forgot","forgot about","took forever","wait too long","waited too long","waited over","waited for","20 minutes","30 minutes","45 minutes","an hour","over an hour","too long","no apology","ignored","never again","not worth","will not be back","won't be back","don't waste"]
    neg_words = ["disappointing","disappointed","bad","poor","terrible","horrible","awful","rude","slow","soggy","cold","stale","bland","overpriced","unacceptable","mediocre","worst"]
    pos_words = ["great","delicious","amazing","awesome","excellent","fantastic","wonderful","friendly","love","loved","perfect","tasty","fresh","best","favorite","recommend","happy","impressed","glad"]
    tokens = re.findall(r"[a-z']+", t)
    cue_hits = sum(1 for p in cue_phrases if p in t)
    neg = sum(1 for w in tokens if w in neg_words) + cue_hits * 2
    pos = sum(1 for w in tokens if w in pos_words)
    if neg - pos >= 3 and cue_hits >= 2:
        return 0
    return -1

def lf_final_verdict_negative(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.55):]
    strong = ["save your money","save your time","don't waste","do not waste","look elsewhere","stay away","avoid this","avoid at all costs","will not be back","won't be back","will never go back","never going back","never coming back","wouldn't recommend","would not recommend","do not recommend","don't recommend","not worth the","not worth it","waste of money","waste of time","one star","1 star","give it zero","zero stars","worst place","worst experience","should have gone elsewhere","better off going somewhere else","much better places","better options"]
    hits = sum(1 for p in strong if p in tail)
    hits_all = sum(1 for p in strong if p in t)
    pos_tail_phrases = ["highly recommend","will be back","would recommend","definitely be back","can't wait","love this place","new favorite","five star","5 star"]
    pos_hits = sum(1 for p in pos_tail_phrases if p in tail)
    if hits >= 1 and pos_hits == 0:
        return 0
    if hits_all >= 2 and hits >= 1 and pos_hits == 0:
        return 0
    if hits_all >= 3 and pos_hits == 0:
        return 0
    return -1

def lf_lex_pos_staff_clean(text):
    import re
    t = text.lower().replace("’", "'")
    pos_words = ["friendly","helpful","knowledgeable","professional","clean","courteous","attentive","welcoming","accommodating","efficient","polite","wonderful","amazing","awesome","great","excellent","impressed","love","loved","happy"]
    pos_phrases = ["well stocked","super helpful","very helpful","answered all my questions","great service","excellent service","friendly staff","helpful staff","clean store","clean and well stocked","went above and beyond"]
    neg_words = ["rude","dirty","filthy","unhelpful","unprofessional","terrible","horrible","awful","bad","worst","disappointing","disappointed","unfriendly","ignored","overpriced","annoyed","frustrated","frustrating","upset","sadly","bland","crappy","mediocre","meh","slow","late","downgraded","bummer"]
    neg_phrases = ["not friendly","not helpful","not clean","poor service","bad service","won't be back","will not be back","don't recommend","do not recommend","never again","not worth","wasn't enough","was not enough","wasn't great","was not great","leaves a lot to be desired"]
    tokens = re.findall(r"[a-z']+", t)
    pos = 0
    for w in pos_words:
        for m in re.finditer(r"\b" + w + r"\b", t):
            pre = t[max(0, m.start() - 30):m.start()]
            post = t[m.end():m.end() + 15]
            if re.search(r"\b(?:not|never|no|hardly|wasn't|isn't|weren't|aren't|didn't|don't|won't|can't|couldn't|shouldn't|used to|wanted to|want to|would|wouldn't)\b(?:\s+\w+){0,2}\s*$", pre):
                continue
            if w == "happy" and post.startswith(" hour"):
                continue
            pos += 1
    pos += sum(2 for p in pos_phrases if p in t)
    neg = sum(1 for w in tokens if w in neg_words) + sum(3 for p in neg_phrases if p in t)
    neg += 2 * len(re.findall(r"\bused to (?:love|like|be great|come here|go here)\b", t))
    neg += 2 * len(re.findall(r"\b(?:wanted|want|would love) to love\b", t))
    neg += 2 * len(re.findall(r"\bdidn't do it for me\b|\bnot coming back\b", t))
    if re.search(r"\b(?:won't|will not|never)\s+(?:be|go|come)\s+back\b|\b(?:don't|do not|wouldn't) recommend\b|\bnot worth\b|\bhope to upgrade (?:this|my) review\b", t):
        return ABSTAIN
    if re.search(r"\bhighly recommend\b[^.!?]{0,40}\b(?:any other|anyone else|elsewhere|different)\b", t):
        return ABSTAIN
    if pos >= neg + 2 and pos >= 2:
        return 1
    return ABSTAIN



def lf_lex_neg_turn_final(text):
    import re
    t = text.lower()
    pos = ['great', 'good', 'delicious', 'amazing', 'friendly', 'love', 'loved', 'best', 'awesome', 'tasty', 'fresh', 'enjoyed', 'recommend', 'perfect', 'nice', 'pleasant', 'happy', 'favorite']
    neg = ['disappointed', 'disappointing', 'disappointment', 'bland', 'mediocre', 'rude', 'slow', 'overpriced', 'cold', 'dry', 'soggy', 'horrible', 'terrible', 'awful', 'worst', 'waste', 'dirty', 'unprofessional', 'ignored', 'wrong', 'never again', 'not worth', 'poor', 'lacking', 'sad', 'unfortunately', 'downhill', 'meh', 'refused', 'lied', 'overcharged']
    n = len(t)
    late = t[int(n * 0.6):]
    turn_idx = -1
    for m in re.finditer(r'\b(but|however|unfortunately|though|although|overall|bottom line|to be fair|that said|still)\b', t):
        turn_idx = max(turn_idx, m.start())
    pos_score = 0.0
    neg_score = 0.0
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        c = t.count(w)
        if c:
            pos_hits += min(c, 2)
            pos_score += c
            if w in late:
                pos_score += c * 0.5
    for w in neg:
        c = t.count(w)
        if c:
            neg_hits += min(c, 2)
            neg_score += c * 1.2
            if w in late:
                neg_score += c * 1.5
    if turn_idx >= 0:
        tail = t[turn_idx:]
        for w in pos:
            if w in tail:
                pos_score += tail.count(w) * 0.5
        for w in neg:
            if w in tail:
                neg_score += tail.count(w) * 1.5
    if neg_hits >= 2 and neg_score >= pos_score * 1.2 and (neg_score - pos_score) >= 1.5:
        return 0
    return -1

def lf_short_positive_praise(text):
    import re
    t = text.lower().strip()
    if len(t) > 220:
        return -1
    pos = re.search(r'\b(good|great|delicious|tasty|awesome|amazing|best|love|friendly|fresh|nice|perfect|recommend|favorite|excellent|wonderful|yummy|solid)\b', t)
    neg = re.search(r'\b(not|never|no|didn\'t|don\'t|wasn\'t|isn\'t|aren\'t|bad|worst|rude|slow|bland|terrible|horrible|overpriced|disappointed|disappointing|mediocre)\b', t)
    if pos and not neg:
        return 1
    return -1

def lf_pattern_neg_incident(text):
    import re
    t = text.lower()
    reported = re.search(r'\b(told|said|asked|responded|replied|claimed|informed)\b', t)
    strong_neg = re.search(r'\b(rude|refused|lied|ignored|incompetent|unhelpful|overcharged|charged twice|no apology|took forever|never (came|got|brought))\b', t)
    if strong_neg and reported:
        return 0
    if re.search(r'\b(wait|waited|waiting)\b', t) and re.search(r'\b(\d{2,3}|hour|minute|minutes)\b', t) and re.search(r'\b(never|still|no apology|rude|wrong|forgot|slow)\b', t):
        return 0
    return -1

def lf_lex_neg_regret_compare(text):
    import re
    t = text.lower()
    regret = [r'\brather (go|have|eat|be|take|spend|drive)\b', r'\bshould have (gone|went|ordered|asked|known|stayed)\b', r'\bwish i (had|would|hadn\'t|didn\'t)\b', r'\bnext time (i|we)(?:\'ll| will)? (go|try|order|eat) (somewhere|else|different)\b', r'\bnot worth (the|it|my|our)\b', r'\bwouldn\'t (go|come|return|recommend|order)\b', r'\bwould not (go|come|return|recommend)\b', r'\bnever (going|coming|returning|back)\b', r'\bmany other options\b', r'\bother options available\b']
    strong = [r'\bshould have (gone|went|ordered|asked)\b', r'\bwish i (had|hadn\'t|didn\'t)\b', r'\bnever (going|coming|returning|back)\b', r'\bwouldn\'t (go|come|return|recommend)\b', r'\bwould not (go|come|return|recommend)\b', r'\bnot worth (the|it|my|our)\b']
    neg_words = ['disappointed', 'disappointing', 'bland', 'rude', 'slow', 'overpriced', 'mediocre', 'terrible', 'horrible', 'worst', 'waste', 'cold', 'dry', 'dirty', 'awful', 'poor', 'bad']
    hits = 0
    for p in regret:
        if re.search(p, t):
            hits += 1
    strong_hit = any(re.search(p, t) for p in strong)
    neg_hits = sum(1 for w in neg_words if w in t)
    if hits >= 1 and (neg_hits >= 1 or strong_hit):
        return 0
    return -1



def lf_pattern_neg_faint_praise(text):
    import re
    t = text.lower()
    pat = r'(just\s+ok(ay)?|only\s+ok(ay)?|average\s+at\s+best|below[\s-]?average|nothing\s+special|nothing\s+to\s+write\s+home\s+about|not\s+impressed|underwhelmed|mediocre|meh\b|probably\s+not\b|wouldn\'t\s+go\s+back|would\s+not\s+go\s+back|won\'t\s+be\s+back|not\s+worth\s+(the\s+)?(price|money|it)|expected\s+more|not\s+what\s+i\s+expected|nothing\s+to\s+see\s+here|save\s+your\s+money|skip\s+this|not\s+recommend)'
    if re.search(pat, t):
        if re.search(r'(definitely\s+recommend|will\s+definitely\s+be\s+back|will\s+definitely\s+come\s+back|can\'t\s+wait\s+to\s+return)', t):
            return -1
        return 0
    return -1

def lf_lex_neg_letdown_final(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.62):]
    neg = ['disappoint', 'underwhelm', 'not worth', "wasn't worth", 'waste of', 'mediocre', 'below average', 'average at best', 'nothing special', 'not impressed', "won't be back", 'will not be back', "won't be going back", 'will not be going back', "won't return", 'will not return', 'never again', 'first and last', 'last time', 'not recommend', "wouldn't recommend", 'would not recommend', 'sorry to say', 'overpriced', 'save your money', 'skip this', 'meh', 'not good', "wasn't good", 'was not good', 'not great', "wasn't great", 'was not great', 'rude', 'dirty', 'wrong order', 'never answered', 'no one answered', 'ignored', 'gross', 'worst', 'bad experience', 'bad service', 'poor service', 'poor quality', 'not fresh', 'too salty', 'too greasy', 'expected more', 'not what i expected', "didn't match", "doesn't match", "wouldn't go back", 'would not go back', 'frustrat', 'annoy', 'unfair', 'nasty']
    pos = ['great', 'amazing', 'delicious', 'awesome', 'love', 'favorite', 'best', 'excellent', 'perfect', 'friendly', 'nice', 'good food', 'tasty', 'wonderful', 'fantastic', 'happy', 'worth it', 'will be back', 'definitely be back', 'must visit', 'good deal', 'highlight', 'enjoyed', 'impressed']
    neg_score = sum(1 for w in neg if w in t) + 1.5 * sum(1 for w in neg if w in tail)
    pos_score = sum(1 for w in pos if w in t) + 1.0 * sum(1 for w in pos if w in tail)
    if neg_score >= 2.5 and neg_score > pos_score:
        return 0
    return -1

def lf_structural_pos_exclaim_return(text):
    import re
    t = text.lower()
    if text.count('!') < 2:
        return -1
    pos = ['amazing', 'awesome', 'delicious', 'great', 'love', 'loved', 'best', 'perfect', 'favorite', 'yum', 'wow', 'fantastic', 'excellent', 'so good', 'come back', 'must try', 'must visit', 'recommend', 'definitely recommend', 'would recommend', 'i recommend', 'fun', 'happy', 'excited', "can't wait", 'will be back', 'definitely be back', 'will definitely be back', 'definitely come back', 'good deal', 'worth it', 'tasty', 'wonderful', 'friendly', 'fresh']
    neg = ['disappoint', 'rude', 'worst', 'horrible', 'terrible', 'never again', "won't be back", 'will not be back', 'not worth', 'overpriced', 'mediocre', 'bad service', 'poor', 'dirty', 'gross', 'meh', 'not good', "wasn't good", 'not great', "wasn't great", 'avoid', 'waste', 'frustrat', 'annoy', 'not recommend', 'would not recommend', "wouldn't recommend", 'not going back', 'never coming back']
    pc = sum(1 for w in pos if w in t)
    nc = sum(1 for w in neg if w in t)
    if re.search(r"(not|never|n't)\s+(recommend|be back|coming back|going back|return)", t):
        return -1
    if pc >= 2 and pc >= nc + 2:
        return 1
    return -1

def lf_lex_neg_service_billing(text):
    import re
    t = text.lower()
    neg = ['rude', 'unfriendly', 'ignored', 'never answered', 'no one answered', "didn't answer", 'did not answer', 'no response', 'never called back', "didn't call back", 'on hold', 'wait time', 'waited', 'slow service', 'bad service', 'poor service', 'worst service', 'unhelpful', 'condescending', 'attitude', 'hung up', 'lied', 'misleading', 'overcharged', 'charged me', 'extra charge', 'hidden fee', 'billing', 'refund', 'dispute', 'unfair', 'scam', 'rip off', 'ripoff', 'not what i was told', 'was told', 'told me', 'never received', "didn't receive", 'did not receive', 'still waiting', 'incompetent', 'would not recommend', "wouldn't recommend", "won't be going back", 'will not be returning', 'not going back', 'never again', 'frustrat', 'annoy', 'nasty', 'unacceptable', 'cancelled', 'double charged', 'wrong information', 'kept calling']
    pos = ['friendly', 'helpful', 'great service', 'excellent service', 'quick service', 'polite', 'professional', 'kind', 'caring', 'accommodating', 'responsive', 'fair', 'reliable', 'happy', 'pleased', 'satisfied', 'amazing service', 'good service', 'love', 'awesome']
    neg_c = sum(1 for w in neg if w in t)
    pos_c = sum(1 for w in pos if w in t)
    story = sum(1 for w in ['told', 'asked', 'said', 'money', 'pay', 'charged', 'refund', 'billing', 'customer', 'company'] if w in t)
    score = neg_c + 0.35 * story
    if neg_c >= 2 and score >= 2.4 and score > pos_c * 0.9:
        return 0
    return -1



def lf_lex_neg_transaction(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    head, tail = t[:cut], t[cut:]
    trans_neg = ["told me", "told us", "asked for", "charged", "overcharged", "double charged", "billing", "refund", "never received", "no refund", "wouldn't", "refused", "unprofessional", "unethical", "rude", "on the phone", "called", "appointment", "cancelled", "canceled", "not honor", "false advertising", "bait and switch", "scam", "joke", "never again", "will not be doing business", "won't be doing business", "stay away", "complaint", "bbb", "dispute", "waste of money", "rip off", "ripoff", "money", "pay", "paid", "price", "expensive", "closed", "hours"]
    strong_neg = ["told me", "told us", "overcharged", "double charged", "no refund", "refund", "never received", "unprofessional", "unethical", "rude", "refused", "wouldn't", "not honor", "false advertising", "bait and switch", "scam", "will not be doing business", "won't be doing business", "stay away", "waste of money", "rip off", "ripoff"]
    pos_words = ["great", "good", "friendly", "helpful", "recommend", "happy", "satisfied", "reasonable", "worth", "excellent", "love", "best", "nice", "amazing"]
    neg_head = sum(1 for p in trans_neg if p in head)
    neg_tail = sum(1 for p in trans_neg if p in tail)
    strong = sum(1 for p in strong_neg if p in t)
    pos_tokens = set(re.findall(r"[a-z']+", head)) | set(re.findall(r"[a-z']+", tail))
    pos = sum(1 for w in pos_words if w in pos_tokens)
    score = (neg_head + 2 * neg_tail) - pos
    if strong >= 1 and score >= 0:
        return 0
    if neg_head + neg_tail >= 2 and score >= 1.5:
        return 0
    return -1

def lf_lex_pos_return_intent(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    head, tail = t[:cut], t[cut:]
    intent = ["come back", "coming back", "go back", "will be back", "definitely be back", "return", "recommend", "recommended", "looking forward", "can't wait", "can not wait", "favorite", "regular", "love this place", "will visit again", "visit again", "next time"]
    pos_words = ["great", "good", "delicious", "awesome", "amazing", "excellent", "perfect", "best", "fresh", "friendly", "nice", "pleasant", "satisfying", "enjoyed", "enjoy", "happy", "glad", "love", "worth", "fun"]
    neg_words = ["bad", "horrible", "terrible", "awful", "disappointed", "disappointing", "rude", "slow", "bland", "dry", "dirty", "overpriced", "avoid", "waste", "worst", "never", "won't", "wouldn't", "not"]
    head_tokens = set(re.findall(r"[a-z']+", head))
    tail_tokens = set(re.findall(r"[a-z']+", tail))
    intent_count = sum(1 for p in intent if p in t)
    pos_head = sum(1 for w in pos_words if w in head_tokens)
    pos_tail = sum(1 for w in pos_words if w in tail_tokens)
    neg_head = sum(1 for w in neg_words if w in head_tokens)
    neg_tail = sum(1 for w in neg_words if w in tail_tokens)
    score = (pos_head + 2 * pos_tail) - (neg_head + 2 * neg_tail)
    if intent_count >= 1 and score >= 1.5:
        return 1
    if pos_tail >= 2 and score >= 2.5 and neg_tail <= 1:
        return 1
    return -1

def lf_lex_neg_faint_mixed(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    head, tail = t[:cut], t[cut:]
    neg_phrases = ["not worth", "not impressed", "wasn't impressed", "weren't impressed", "not that good", "not good", "not great", "not very good", "just ok", "just okay", "nothing special", "nothing to write home", "average at best", "used to be", "going downhill", "will not return", "won't be back", "won't return", "never again", "never return", "never coming back", "disappointed", "disappointing", "disappointment", "unfortunately", "bland", "dry", "overpriced", "rude", "slow", "dirty", "horrible", "awful", "terrible", "bad", "sucks", "waste of money", "avoid", "complaint", "problem", "wrong", "soggy", "not fresh", "long wait", "waited too long", "bad experience"]
    faint_phrases = ["not worth", "not impressed", "wasn't impressed", "weren't impressed", "not that good", "not good", "not great", "not very good", "just ok", "just okay", "nothing special", "used to be", "going downhill", "will not return", "won't be back", "won't return", "never again", "never return", "never coming back"]
    pos_words = ["good", "great", "best", "delicious", "amazing", "excellent", "love", "friendly", "nice", "fresh", "recommend", "perfect", "favorite", "enjoyed", "happy", "pleasant", "awesome"]
    head_tokens = set(re.findall(r"[a-z']+", head))
    tail_tokens = set(re.findall(r"[a-z']+", tail))
    neg_head = sum(1 for p in neg_phrases if p in head)
    neg_tail = sum(1 for p in neg_phrases if p in tail)
    neg = neg_head + neg_tail
    pos_head = sum(1 for w in pos_words if w in head_tokens)
    pos_tail = sum(1 for w in pos_words if w in tail_tokens)
    faint = sum(1 for p in faint_phrases if p in t)
    score = (neg_head + 2 * neg_tail) - (pos_head + 2 * pos_tail)
    if faint >= 1 and score >= -0.5:
        return 0
    if neg >= 2 and score >= 2.0:
        return 0
    return -1

def lf_struct_neg_service_dialogue(text):
    t = text.lower()
    cut = int(len(t) * 0.7)
    final = t[cut:]
    padded = " " + t + " "
    has_first = (" i " in padded) or (" we " in padded) or (" my " in padded)
    has_report = any(p in t for p in ["told me", "told us", "asked for", "she said", "he said", "they said", "was told", "i asked", "we asked", "called", "appointment"])
    has_quote = ('"' in t) or ("'" in t)
    neg_event = any(p in t for p in ["wouldn't", "would not", "refused", "denied", "no refund", "not honor", "never received", "wrong", "problem", "charged", "overcharged", "rude", "unprofessional", "unethical", "bad", "horrible", "awful", "terrible", "disappointed", "disappointing", "waste", "scam", "joke"])
    final_neg = any(p in final for p in ["never", "won't", "will not", "avoid", "disappointed", "horrible", "bad", "not recommend", "stay away", "unprofessional", "unethical", "waste", "refund", "complaint", "never coming back", "never return", "won't be back"])
    final_pos = any(p in final for p in ["definitely come back", "will be back", "recommend", "looking forward", "can't wait", "love", "great", "amazing", "excellent", "best", "favorite"])
    if has_first and has_report and (has_quote or neg_event) and final_neg and not final_pos:
        return 0
    return -1

LFS = [lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_lex_pos_overall, lf_lex_neg_overall, lf_lex_neg_service_wait, lf_final_verdict_negative, lf_lex_pos_staff_clean, lf_lex_neg_turn_final, lf_short_positive_praise, lf_pattern_neg_incident, lf_lex_neg_regret_compare, lf_pattern_neg_faint_praise, lf_lex_neg_letdown_final, lf_structural_pos_exclaim_return, lf_lex_neg_service_billing, lf_lex_neg_transaction, lf_lex_pos_return_intent, lf_lex_neg_faint_mixed, lf_struct_neg_service_dialogue]
