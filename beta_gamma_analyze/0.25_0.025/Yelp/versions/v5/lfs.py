"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wasn't|isn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b"
        r"|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) "
        r"(?:very |really )?(?:friendly|helpful|attentive)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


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




def lf_pos_lexicon_weighted(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ['delicious', 'amazing', 'friendly', 'love', 'loved', 'excellent', 'fantastic', 'perfect', 'awesome', 'fresh', 'tasty', 'helpful', 'best', 'wonderful', 'attentive', 'recommend', 'favorite', 'impressed', 'generous', 'great', 'good', 'enjoyed', 'pleasant', 'accommodating', 'knowledgeable']
    neg = ['worst', 'terrible', 'awful', 'rude', 'disgusting', 'horrible', 'inedible', 'never again', 'not worth', 'overpriced', 'bland', 'soggy', 'disappoint', 'gross', 'nasty', 'unacceptable', 'refund']
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r'\b' + re.escape(w), t))
    neg_hits += len(re.findall(r"(?:n't|not|never|no|hardly|barely)\s+(?:\w+\s+){0,2}(?:good|great|best|amazing|fantastic|perfect|worth|impressed|thrilled|recommend|love|like)\b", t))
    neg_hits += len(re.findall(r'\bunfortunately\b', t))
    skip = r"(?:n't|not|never|no|hardly|barely|used to|use to|usually|normally)\s+(?:\w+\s+){0,2}$"
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            pre = t[max(0, m.start() - 28):m.start()]
            if re.search(skip, pre):
                continue
            pos_hits += 1
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', tail):
            pre = tail[max(0, m.start() - 28):m.start()]
            if re.search(skip, pre):
                continue
            tp += 1
    for w in neg:
        tn += len(re.findall(r'\b' + re.escape(w), tail))
    if re.search(r'\b[12]\s*stars?\b', t) and not re.search(r'\b[45]\s*stars?\b', t):
        return -1
    dismiss = r"(?:won'?t|will not|wouldn'?t|never)\s+(?:\w+\s+){0,3}(?:be back|return|come back|go back|recommend)|(?:do not|don'?t|can'?t)\s+recommend\b(?!.{0,30}\b(?:enough|more)\b)"
    if re.search(dismiss, t):
        return -1
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5 and tp >= 1 and tp >= tn:
        return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower()
    p = r"(never again|never coming back|not coming back|won'?t be (?:back|returning)|will not be back|would not (?:go back|return)|wouldn'?t (?:go back|return|recommend)|(?:do not|don'?t) recommend|don'?t waste (?:your )?(?:money|time)|save (?:your )?(?:money|time)|stay away|steer clear|avoid (?:this place|at all costs)|not worth (?:the |it|your |my )|worst (?:experience|service|meal|food|place|restaurant|burger|pizza)|go somewhere else|eat elsewhere|find (?:a )?better|zero stars|0 stars|one star|waste of (?:money|time)|can'?t recommend)"
    if re.search(p, t):
        return 0
    return -1

def lf_neg_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["disappoint", "rude", "overpriced", "bland", "soggy", "burnt", "dirty", "worst", "terrible", "awful", "mediocre", "unimpressed", "incompetent", "stale", "greasy", "ignored", "unprofessional", "undercooked", "ripoff", "rip off", "gross", "nasty", "lukewarm", "slow", "unacceptable", "inedible"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous"]
    neg_phr = ["not good", "not great", "not impressed", "not a fan", "nothing special", "not worth", "didn't like", "did not like", "do not recommend", "don't recommend", "wouldn't recommend", "won't be back", "not coming back", "never again", "not fresh", "no flavor", "not what i expected", "too long", "waited"]
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    for p in neg_phr:
        neg_hits += 2 * t.count(p)
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    tail = t[int(len(t) * 0.62):]
    tn = 0
    tp = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    score = (neg_hits - pos_hits) + (tn - tp)
    if neg_hits >= 2 and score >= 3:
        return 0
    return -1

def lf_pos_endorsement_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(never again|not coming back|won'?t be back|one star|0 stars|zero stars)", t):
        return -1
    p = r"(highly recommend|definitely recommend|would definitely recommend|can'?t wait to (?:go back|return|come back)|will definitely be back|definitely be back|definitely coming back|will be back|new favorite|one of my favorites?|love this place|love it here|never disappoints?|never had a bad|worth every penny|blown away|go-?to (?:spot|place|joint)|5 stars|five stars|10 ?/ ?10|top notch|hidden gem|can'?t go wrong|didn'?t disappoint|did not disappoint)"
    if re.search(p, t):
        return 1
    return -1

def lf_neg_service_friction(text):
    import re
    t = text.lower()
    strong = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "unacceptable", "incompetent", "never again", "not worth", "inedible", "disappoint", "frustrating", "unprofessional", "attitude"]
    weak = ["wait", "minutes", "hour", "never", "told", "asked", "said", "forgot", "ignored", "wrong", "cold", "slow", "remade", "refund", "complain", "manager", "left"]
    pos = ["great", "good", "delicious", "amazing", "friendly", "love", "excellent", "perfect", "awesome", "recommend", "favorite"]
    s = 0
    for w in strong:
        s += len(re.findall(r"\b" + re.escape(w), t))
    k = 0
    for w in weak:
        k += len(re.findall(r"\b" + re.escape(w), t))
    p = 0
    for w in pos:
        p += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if s >= 2 and k >= 5 and p <= 2:
        return 0
    return -1



def lf_pos_end_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ["great", "delicious", "amazing", "awesome", "friendly", "love", "loved", "best", "perfect", "tasty", "favorite", "excellent", "wonderful", "fantastic", "fresh", "attentive", "yummy", "recommend", "must try", "must-try", "will be back", "look forward", "glad", "happy", "impressed", "satisfied", "worth it"]
    neg = ["worst", "terrible", "horrible", "rude", "disappointed", "disappointing", "mediocre", "overpriced", "awful", "bad service", "bad food", "never again", "not worth", "waste of", "dirty", "stale", "bland", "unfriendly", "ignored", "refund", "food poisoning", "not impressed", "wrong order", "won't be back", "will not be back", "not return", "don't recommend", "not recommend", "nothing special", "nothing out of this world", "better elsewhere", "avoid"]
    p = 0
    n = 0
    for w in pos:
        p += t.count(w)
    for w in neg:
        n += t.count(w)
    if p < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    if re.search(r"\b(won't|will not|wouldn't|would not|probably won't|probably wont|not)\s+(?:be\s+)?(?:back|return|recommend)\b", t):
        return -1
    if re.search(r"\b(never again|not worth|avoid this|better .* elsewhere|nothing (?:special|spectacular|out of this world)|not impressed|food poisoning)\b", t):
        return -1
    if re.search(r"\b(hair|insect|bug|plastic|foreign object)\b.{0,30}\b(food|plate|dish|drink)\b", t):
        return -1
    if re.search(r"\b(but|however|although|though|yet|except)\b", tail) and re.search(r"\b(bad|poor|rude|disappointed|disappointing|mediocre|overpriced|dirty|stale|bland|unfriendly|ignored|wrong|awful|terrible|worst|not|never|closed)\b", tail):
        return -1
    tp = 0
    tn = 0
    for w in pos:
        tp += tail.count(w)
    for w in neg:
        tn += tail.count(w)
    if tn >= 1 and tp <= tn:
        return -1
    p2 = p + 2 * tp
    n2 = n + 2 * tn
    if p2 >= 4 and p2 - n2 >= 3 and p2 >= 1.5 * n2 + 1 and tp > tn:
        return 1
    return -1

def lf_neg_decline_arc(text):
    import re
    t = text.lower()
    if not re.search(r"(so disappointed|very disappointed|really disappointed|disappointed|what a letdown|was a letdown|huge letdown|let down|never again|never come back|will not be back|won't be back|not coming back|not what it used to be|isn't what it used to be|used to be better|gone downhill|food poisoning|want to like|wanted to like|wanted to love|don't get the hype|don't understand the hype)", t):
        return -1
    if re.search(r"(but|however|although|still)\s+(i|we|my)\s+(love|like|enjoy|will)", t):
        return -1
    if re.search(r"not disappointed|never disappointed|couldn't be happier", t):
        return -1
    return 0

def lf_pos_short_superlative(text):
    import re
    t = text.lower().strip()
    if len(t) < 4 or len(t) > 170:
        return -1
    if re.search(r"(\bnot\b|\bnever\b|\bworst\b|\bhate\b|\bdisappoint|n't|\bnothing\b|\bbut\b|\bhowever\b)", t):
        return -1
    if re.search(r"\b(best|favorite|favourite|love|loved|amazing|awesome|perfect|delicious|excellent|great|wonderful|fantastic|must try|must-try|go-to|top notch|yum)\b", t):
        return 1
    return -1

def lf_neg_lukewarm_price(text):
    import re
    t = text.lower()
    if not re.search(r"\b(ok|okay|average|mediocre|alright|nothing special)\b", t):
        return -1
    if not re.search(r"(not impressed|wasn't impressed|was not impressed|expected better|hoped for better|have had better|not worth|overpriced|pricey|too expensive|for the price|underwhelm|not very good|kind of bland|a bit bland|just ok|just okay|was ok|was okay)", t):
        return -1
    if re.search(r"(not disappointed|no complaints|couldn't be happier|can't complain)", t):
        return -1
    return 0

def lf_neg_balanced_lexicon(text):
    import re
    t = text.lower()
    neg = ["disappoint", "worst", "terrible", "horrible", "awful", "rude", "overpriced", "expensive", "mediocre", "not worth", "waste of", "unfriendly", "nothing special", "poor service", "bad service", "bad food", "never again", "let down", "letdown", "frustrat", "sucked", "sucks", "stale", "bland", "soggy", "dirty", "ignored", "wrong order", "long wait", "waited", "slow service", "cold food", "not fresh", "no flavor", "tasteless", "rip off", "rip-off", "not impressed", "expected better"]
    pos = ["great", "delicious", "amazing", "awesome", "friendly", "loved", "love", "best", "perfect", "tasty", "favorite", "excellent", "wonderful", "fantastic", "fresh", "clean", "attentive", "yummy", "recommend", "good"]
    n = 0
    p = 0
    for w in neg:
        n += t.count(w)
    for w in pos:
        p += t.count(w)
    if n < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    for w in neg:
        n += 2 * tail.count(w)
    for w in pos:
        p += 2 * tail.count(w)
    if n >= 4 and n - p >= 3 and n >= 1.4 * p + 1:
        return 0
    return -1



def lf_neg_narrative_evidence(text):
    import re
    t = text.lower()
    signals = ('told','said','asked','did not','manager','called','minutes','left','money','charged','refund','bill')
    negwords = ('rude','horrible','terrible','awful','worst','bad','disappointing','disappointed','unprofessional','ignored','refused','overcharged','wrong','unacceptable','dirty','gross','disgusting','avoid','waste','not worth','never again','not coming back','poor service','poor customer','scam','lied','argued','yelled','hung up','charged')
    sig = 0
    for w in signals:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            sig += 1
    nneg = 0
    for w in negwords:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            nneg += 1
    if (sig >= 2 and nneg >= 2) or (nneg >= 3 and sig >= 1):
        return 0
    return -1

def lf_neg_praise_then_pivot(text):
    import re
    t = text.lower()
    pos = ('good','great','love','loved','like','liked','nice','delicious','friendly','amazing','decent','fine','tasty','fresh','awesome','excellent','best','enjoy','enjoyed','pleasant','cute','clean','helpful','attentive')
    neg = ('rude','horrible','terrible','awful','worst','disappointing','disappointed','bad','slow','cold','dirty','overpriced','expensive','wrong','ignored','forgot','mediocre','lukewarm','bland','greasy','dry','soggy','unfriendly','unprofessional','never again','not worth','waste','avoid','not coming back','poor','subpar','sucked','gross','disgusting','unacceptable','failed','problem')
    m = re.search(r'\b(but|however|unfortunately|though|although|yet|that said|on the other hand|in the end|overall)\b', t)
    if not m:
        return -1
    i = m.start()
    pre = t[max(0, i - 400):i]
    post = t[i:]
    pre_pos = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', pre):
            pre_pos += 1
    post_neg = 0
    for w in neg:
        if re.search(r'\b' + re.escape(w) + r'\b', post):
            post_neg += 1
    post_pos = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', post):
            post_pos += 1
    if pre_pos >= 1 and post_neg >= 2 and post_neg > post_pos:
        return 0
    return -1

def lf_pos_value_deal(text):
    import re
    t = text.lower()
    if re.search(r'\b(not|never|is not|was not|hardly)\s+(really\s+|very\s+|that\s+)?(worth|a good deal|good value|worth it|satisfied|pleasantly surprised)\b', t):
        return -1
    pat = re.search(r'\b(worth it|worth every penny|great deal|good deal|great value|good value|more than fair|fair deal|reasonable price|reasonably priced|money well spent|well worth|satisfied|pleasantly surprised|exceeded my expectations|exceeded expectations)\b', t)
    if not pat:
        return -1
    if re.search(r'\b(not worth|waste of money|overpriced|rip off|ripoff|too expensive|way too expensive|disappointed|disappointing|terrible|horrible|worst)\b', t):
        return -1
    return 1

def lf_neg_wait_service_failure(text):
    import re
    t = text.lower()
    wait = re.search(r'(waited|wait|took|takes|take|sat there for|stood there for)[^.!?]{0,40}\b(\d{1,3}|ten|fifteen|twenty|thirty|forty|an hour|over an hour|hours)\b[^.!?]{0,20}(minute|minutes|min|mins|hour|hours)', t)
    if not wait:
        return -1
    neg = re.search(r'\b(rude|horrible|terrible|awful|worst|ignored|refused|wrong|overcharged|unprofessional|disrespectful|unacceptable|mess|dirty|forgot|forgotten|lost|argued|yelled|screamed|hung up|walked out|nothing)\b', t)
    if not neg:
        return -1
    if re.search(r'\b(service|server|waitress|waiter|staff|manager|host|hostess|cashier|counter|employee|employees|order|food|drink|table|check|bill)\b', t):
        return 0
    return -1



def lf_pos_mitigated_praise(text):
    import re
    t = text.lower()
    pos = ["great", "good", "delicious", "friendly", "amazing", "awesome", "love", "loved", "excellent", "fantastic", "tasty", "best", "perfect", "fresh", "nice", "wonderful", "attentive", "clean", "favorite", "recommend", "helpful", "reasonable", "worth", "solid"]
    neg = ["bad", "rude", "terrible", "horrible", "awful", "disappointed", "disappointing", "slow", "dirty", "overpriced", "cold", "bland", "worst", "poor", "mediocre", "unfriendly", "ignored"]
    pos_s = 0
    neg_s = 0
    for w in pos:
        pos_s += t.count(w)
    for w in neg:
        neg_s += t.count(w)
    strong_neg = re.search(r"\b(disappoint(?:ed|ing)?|sadly|unfortunately|shame|used to (?:love|be|like)|no longer|not recommend|would not recommend|won't recommend|cannot recommend|can't recommend|little to recommend|waste of|never again|worst|terrible|horrible|awful|rude|dirty|overpriced|mediocre|step up their game|half frozen|paper thin|stop working|gossip(?:ing)?|so slow|too slow|very slow|not worth|won't be back|won't return|do not recommend|don't recommend|wanted to like)\b", t)
    negated_pos = re.search(r"\b(?:not|never|no|hardly|barely|little)\s+(?:\w+\s+){0,2}(?:recommend|good|great|worth|nice|love|like|best|fresh|clean|friendly|delicious)\b", t)
    if strong_neg or negated_pos:
        return -1
    mitig = bool(re.search(r"\b(but|however|only thing|wish|could use|would be nice|a bit|slightly|minor|small complaint)\b", t))
    if pos_s >= 2 and pos_s > neg_s * 1.5 and mitig and neg_s <= 1:
        return 1
    if pos_s >= 3 and neg_s == 0 and len(t) < 260:
        return 1
    return -1

def lf_neg_never_again_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"won'?t be (going|coming|returning|back|visiting)",
        r"will never (go|come|return|recommend|visit|be back)",
        r"never (going|coming) back",
        r"not (coming|going) back",
        r"first and last time",
        r"last time (i|we) (will|'ll)? ?(ever )?(go|come|visit|be)",
        r"won'?t return",
        r"never recommend",
        r"done with this place",
        r"no intention of (returning|going back|coming back)",
        r"won'?t ever (go|return|come) back",
        r"(place|restaurant|business|store) (is|was) (permanently )?closed",
        r"permanently closed",
        r"not worth (it|a return|the money|coming back)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_final_lexicon_deep(text):
    t = text.lower()
    neg_w = ["disappointed", "disappointing", "horrible", "terrible", "awful", "rude", "mediocre", "bland", "cold", "overpriced", "dirty", "filthy", "waste", "mistake", "underwhelming", "unimpressed", "tasteless", "greasy", "soggy", "inedible", "worst", "gross", "poor", "stale", "ignored", "unfriendly"]
    pos_w = ["great", "delicious", "friendly", "amazing", "awesome", "love", "loved", "excellent", "fantastic", "tasty", "best", "perfect", "fresh", "nice", "good", "wonderful", "attentive", "clean", "favorite", "recommend"]
    neg_p = ["not worth", "wouldn't go", "would not go", "won't be back", "never again", "not impressed", "do not recommend", "not good", "not great", "not fresh"]
    tail = t[int(len(t) * 0.65):]
    neg_s = 0
    pos_s = 0
    for w in neg_w:
        neg_s += t.count(w) + 2 * tail.count(w)
    for w in pos_w:
        pos_s += t.count(w) + 2 * tail.count(w)
    for p in neg_p:
        neg_s += 3 * t.count(p) + 3 * tail.count(p)
    if neg_s >= 4 and neg_s >= pos_s * 1.4:
        return 0
    if neg_s >= 6 and neg_s > pos_s:
        return 0
    return -1

def lf_neg_friction_sequence(text):
    import re
    t = text.lower()
    context = re.search(r"\b(rude|unfriendly|ignored|forgot|wrong order|messed up|terrible service|horrible service|bad service|poor service|worst service|unhelpful|attitude|incompetent|cold food|wrong)\b", t)
    if not context:
        return -1
    hits = 0
    if re.search(r"\b(waited|wait|waiting)\b.{0,25}\b\d+\s*(min|minute|minutes|hour|hours)", t):
        hits += 2
    words = ["told", "asked", "called", "manager", "minutes", "never came", "never brought", "had to ask", "still waiting", "took forever", "no one came", "nobody came"]
    for w in words:
        if w in t:
            hits += 1
    if re.search(r"\b(best|amazing|wonderful|fantastic|excellent|perfect|highly recommend)\b", t):
        hits -= 1
    if hits >= 4:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_end_lexicon, lf_neg_decline_arc, lf_pos_short_superlative, lf_neg_lukewarm_price, lf_neg_balanced_lexicon, lf_neg_narrative_evidence, lf_neg_praise_then_pivot, lf_pos_value_deal, lf_neg_wait_service_failure, lf_pos_mitigated_praise, lf_neg_never_again_pattern, lf_neg_final_lexicon_deep, lf_neg_friction_sequence]
