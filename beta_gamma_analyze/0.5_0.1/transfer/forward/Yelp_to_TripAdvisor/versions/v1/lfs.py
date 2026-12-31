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
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "frustrat", "poor", "stay away", "not recommend", "don't recommend", "do not recommend", "waste", "complain", "bad", "mediocre", "unfresh", "slow service"]
    negpre = r"(?:not|never|no|n't|hardly|barely|isn't|wasn't|aren't|weren't|don't|didn't|doesn't|can't|couldn't|won't|wouldn't)\s+(?:\w+\s+){0,2}$"
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 30):m.start()]
            if re.search(negpre, pre):
                neg_hits += 1
            else:
                pos_hits += 1
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 30):m.start()]
            if re.search(negpre, pre):
                tn += 1
            else:
                tp += 1
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5 and tp > tn:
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



def lf_pos_contrast_free_net_positive(text):
    import re
    t = text.lower()
    if re.search(r"\b(but|however|though|although|unfortunately)\b", t):
        return -1
    if re.search(r"(not|n.t|never)\s+(a\s+|an\s+|the\s+|very\s+|that\s+|really\s+|too\s+|so\s+)?(good|great|nice|best|delicious|amazing|awesome|friendly|perfect|worth|impressed|happy|satisfied|fresh|tasty|pleasant|helpful)", t):
        return -1
    neg_words = ["disappoint", "mediocre", "underwhelming", "inconsistent", "overpriced", "bland", "soggy", "greasy", "rude", "dirty", "horrible", "terrible", "awful", "worst", "bad", "waste", "refund", "complaint", "unacceptable", "meh", "average", "okay", "ok"]
    for w in neg_words:
        if re.search(r"\b" + w + r"\b", t):
            return -1
    pos_words = ["good", "nice", "great", "delicious", "amazing", "awesome", "excellent", "fantastic", "wonderful", "favorite", "perfect", "tasty", "friendly", "love", "loved", "enjoyed", "impressed", "best", "recommend", "yummy", "fresh", "happy", "satisfied", "pleasant", "attentive", "helpful", "gem", "delightful"]
    pos = 0
    for w in pos_words:
        if re.search(r"\b" + w + r"\b", t):
            pos += 1
    if pos >= 2:
        return 1
    if pos >= 1 and len(t) <= 100:
        return 1
    return -1

def lf_neg_lukewarm_mediocre(text):
    import re
    t = text.lower()
    strong = re.search(r"\b(not impressed|was not impressed|wasn.t impressed|underwhelming|nothing special|nothing to write home|mediocre|average at best|expected better|hoped for better|have had better|better than just ok|should be much better|not very good|not that great|nothing great|subpar|sub-par|meh|ehh+)\b", t)
    if strong:
        return 0
    mild = re.search(r"\b(just ok|just okay|only ok|only okay|so-so|was ok|was okay|pretty average|fairly average|decent at best|ok at best|fine at best)\b", t)
    if not mild:
        return -1
    neg = re.search(r"(n.t\b|\bnot\b|\bnever\b|disappoint|overpriced|\bexpensive\b|\brather\b|\bunfortunately\b|\bskip\b)", t)
    if neg:
        return 0
    return -1

def lf_neg_friction_cue_stack(text):
    import re
    t = text.lower()
    anchor = re.search(r"\b(bad|worst|horrible|terrible|awful|rude|disappoint\w*|unacceptable|never again|rip.?off|scam|refund|incompetent|unprofessional)\b", t)
    if not anchor:
        return -1
    cues = 0
    if re.search(r"\b(minutes?|hours?|waited|waiting|wait)\b", t):
        cues += 1
    if re.search(r"\b(manager|server|waitress|waiter|staff|hostess|cashier|employee)\b", t):
        cues += 1
    if re.search(r"\b(told|asked|said)\b", t):
        cues += 1
    if re.search(r"\b(money|refund|charge[ds]?|overcharg\w*|bill|tip|prices?|paid)\b", t):
        cues += 1
    if re.search(r"(n.t\b|\bnot\b|\bnever\b)", t):
        cues += 1
    if cues >= 3:
        return 0
    return -1

def lf_neg_tail_verdict_balance(text):
    import re
    t = text.lower()
    neg_terms = ["disappoint", "mediocre", "underwhelming", "inconsistent", "overpriced", "over price", "bland", "soggy", "greasy", "rude", "dirty", "unacceptable", "horrible", "terrible", "awful", "worst", "not worth", "never again", "never come back", "won.t be back", "not going back", "not coming back", "skip this", "doesn.t cut it", "don.t cut it", "final notice", "don.t get the hype", "didn.t get the hype", "want to like", "fell short", "let down", "waste", "mistake", "refund", "still waiting", "should be better", "expected better", "hoped for better", "sad to say", "subpar", "sub-par", "meh", "not impressed"]
    pos_terms = ["great", "delicious", "amazing", "awesome", "favorite", "perfect", "excellent", "fantastic", "wonderful", "tasty", "recommend", "impressed", "love", "loved", "enjoyed", "will be back", "definitely", "best"]
    neg = 0
    for w in neg_terms:
        if re.search(r"\b" + w + r"\b", t):
            neg += 1
    pos = 0
    for w in pos_terms:
        if re.search(r"\b" + w + r"\b", t):
            pos += 1
    tail = t[int(len(t) * 0.6):]
    tneg = 0
    for w in neg_terms:
        if re.search(r"\b" + w + r"\b", tail):
            tneg += 1
    tpos = 0
    for w in pos_terms:
        if re.search(r"\b" + w + r"\b", tail):
            tpos += 1
    total_neg = neg + 2 * tneg
    total_pos = pos + 2 * tpos
    if tneg >= 1 and neg >= 2 and total_neg - total_pos >= 2:
        return 0
    return -1



def lf_pos_mild_caveat_net(text):
    t = text.lower().replace(chr(39), '')
    hard_neg = ['worst', 'terrible', 'awful', 'horrible', 'disgusting', 'rude', 'never again', 'not worth', 'waste of money', 'wouldnt recommend', 'would not recommend', 'do not recommend', 'dont recommend', 'not recommend', 'cant recommend', 'cannot recommend', 'avoid this', 'wont be back', 'will not be back', 'wont come back', 'wouldnt come back', 'will not come back', 'not coming back', 'never come back', 'disappointed', 'disappointing', 'underwhelmed', 'overpriced', 'not a fan', 'not a good', 'dont think i will', 'doesnt cut it', 'does not cut it', 'too bad', 'closed for good', 'not good', 'not very good', 'wasnt impressed', 'not impressed', 'hate it']
    if any(w in t for w in hard_neg):
        return -1
    pos = ['great', 'good', 'excellent', 'amazing', 'awesome', 'fantastic', 'wonderful', 'delicious', 'tasty', 'love', 'favorite', 'perfect', 'best', 'fresh', 'friendly', 'attentive', 'helpful', 'generous', 'clean', 'quick', 'recommend', 'enjoyed', 'will be back', 'definitely be back', 'come back', 'go back']
    mild_neg = ['just ok', 'only ok', 'okay but', 'pretty average', 'could use', 'could be better', 'a bit', 'a little', 'not great', 'not good', 'not very good', 'not the best', 'wasnt impressed', 'not impressed', 'not clean', 'not friendly', 'not fresh', 'not helpful', 'wish', 'waited', 'waiting', 'wait ', 'slow', 'pricey', 'small portion', 'but ', 'however']
    pc = sum(t.count(w) for w in pos)
    if pc < 1:
        return -1
    mn = sum(t.count(w) for w in mild_neg)
    tail = t[int(len(t) * 0.6):]
    tp = sum(tail.count(w) for w in pos)
    tmn = sum(tail.count(w) for w in mild_neg)
    soft = t.count('just ok') + t.count('only ok') + t.count('could use') + t.count('a little') + t.count('a bit')
    if len(t) < 120 and (mn == 0 or mn == soft):
        return 1
    net = pc + 0.5 * tp - 0.4 * (mn + 0.5 * tmn)
    if pc >= 2 and net >= 1.0 and mn <= pc + 1 and tmn <= mn:
        return 1
    return -1

def lf_neg_wanted_to_like_disappointed(text):
    t = text.lower().replace(chr(39), '')
    if ('wanted to like' in t or 'wanted so badly to like' in t or 'so wanted to like' in t or 'hoping to love' in t):
        if any(w in t for w in ('disappoint', 'let down', 'sadly', 'unfortunately', 'didnt', 'did not', 'couldnt', 'left ', 'wasnt', 'was not', 'not good', 'not great', 'not impressed', 'not worth', 'not the same', 'nothing special', 'just ok', 'average at best')):
            return 0
    if any(p in t for p in ('first and last time', 'never again', 'wont be back', 'will not be back', 'wont be coming back', 'will not be coming back', 'wont be returning', 'will not be returning', 'wont return', 'will not return', 'not coming back', 'no plans to return', 'last time i will', 'last time we will', 'not going back', 'not returning')):
        return 0
    return -1

def lf_neg_value_money_complaint(text):
    t = text.lower().replace(chr(39), '')
    neg = ['waste of money', 'wasted my money', 'rip off', 'ripoff', 'rip-off', 'overcharged', 'over charged', 'upcharge', 'upcharged', 'nickle and diming', 'nickel and diming', 'nickel and dime', 'nickel-and-dimed', 'taking advantage', 'taken advantage', 'hidden fee', 'hidden fees', 'charged me', 'charged us', 'double charged', 'out of pocket', 'not worth the price', 'not worth the money', 'not worth it', 'expect better', 'refund', 'extra charge', 'surprise charge', 'gouge', 'gouging']
    pos = ['great', 'excellent', 'delicious', 'love', 'amazing', 'friendly', 'recommend', 'good value', 'affordable', 'reasonable']
    nc = sum(t.count(w) for w in neg)
    if nc < 2:
        return -1
    pc = sum(t.count(w) for w in pos)
    tail = t[int(len(t) * 0.6):]
    tn = sum(tail.count(w) for w in neg)
    score = nc + (1.0 if tn >= 1 else 0.0) - 0.7 * pc
    if score >= 2.2:
        return 0
    return -1

def lf_pos_dismiss_negative_reviews(text):
    t = text.lower().replace(chr(39), '')
    guard = any(w in t for w in ('worst', 'terrible', 'disgusting', 'never again', 'would not recommend', 'wouldnt recommend', 'do not recommend', 'dont recommend', 'do not go here', 'dont go here', 'avoid this place'))
    if guard:
        return -1
    if any(p in t for p in ('not sure what the bad reviews', 'not sure what the negative reviews', 'not sure what all the bad reviews', 'not sure why the bad reviews', 'dont know what the bad reviews', 'dont know what the negative reviews', 'dont understand the negative reviews', 'dont understand the bad reviews', 'ignore the bad reviews', 'ignore the negative reviews', 'despite the bad reviews', 'despite the negative reviews', 'dont let the bad reviews', 'dont let the negative reviews')):
        return 1
    if any(p in t for p in ('exceeded my expectations', 'exceeded expectations', 'better than expected', 'better than i expected', 'pleasantly surprised', 'lives up to the hype', 'lived up to the hype', 'did not disappoint', 'didnt disappoint', 'never disappoints', 'never disappoint', 'blown away')):
        return 1
    return -1

def lf_neg_decline_and_lukewarm_tail(text):
    t = text.lower().replace(chr(39), '')
    neg = ['not what it used to be', 'not what it was', 'used to be better', 'used to be much better', 'gone downhill', 'went downhill', 'not the same', 'isnt what', 'is not what', 'not that good', 'not very good', 'not good', 'not great', 'not the best', 'not exactly the best', 'nothing special', 'just ok', 'simply ok', 'ok at best', 'average at best', 'pretty average', 'rather go', 'better off going', 'better options', 'no reason to return', 'nothing to draw me back', 'nothing drawing me back', 'wouldnt go back', 'wouldnt come back', 'not going back', 'not worth', 'overpriced', 'less than impressed', 'not impressed', 'fell short', 'disappointing', 'disappointed']
    pos = ['great', 'good', 'excellent', 'amazing', 'delicious', 'love', 'favorite', 'fantastic', 'wonderful', 'best', 'perfect', 'awesome', 'tasty', 'fresh', 'friendly', 'attentive', 'recommend', 'worth it']
    nc = sum(t.count(w) for w in neg)
    if nc < 2:
        return -1
    pc = sum(t.count(w) for w in pos)
    tail = t[int(len(t) * 0.55):]
    tn = sum(tail.count(w) for w in neg)
    tp = sum(tail.count(w) for w in pos)
    if tn < 1:
        return -1
    score = nc + 1.5 * tn - (pc + 1.5 * tp)
    if nc >= 3 and score >= 3.0:
        return 0
    if nc >= 2 and pc == 0 and score >= 2.0:
        return 0
    return -1



def lf_neg_food_taste_defect(text):
    import re
    t = text.lower()
    strong = r'(couldn.t eat|could not eat|not edible|inedible|tasted like (cardboard|vinegar|soap|salt|garbage|trash)|gross|disgusting|no flavor|flavorless|tasteless|too salty|way too salty|overly salty|too greasy|too oily|too much salt|full of fat|full of cartilage|rubbery|soggy|burnt|undercooked|raw inside|bad taste|bad aftertaste|worst (food|meal|dish|pizza|chicken|sushi|burger|steak))'
    for m in re.finditer(strong, t):
        pre = t[max(0, m.start()-10):m.start()]
        if re.search(r'\b(not|never|no)\s*$', pre):
            continue
        return 0
    weak = r'(bland|dry|oily|greasy|salty|cold|stale|tough|chewy|watery|mushy|tiny portion|small portion|overcooked)'
    weak_hits = re.findall(weak, t)
    food = re.search(r'\b(food|chicken|meat|fish|pizza|dish|taste|tasted|flavor|sauce|rice|noodle|salad|burger|steak|sushi|taco|burrito|sandwich|fries|soup|dessert|meal)\b', t)
    if food and len(weak_hits) >= 2:
        if not re.search(r'\b(but|however|except|overall|though).{0,80}\b(great|delicious|amazing|awesome|love|loved|excellent|perfect|recommend|return)\b', t):
            return 0
    if food and re.search(r'\b(tasted|taste|was|were|is|are)\b.{0,30}\b(not good|not great|not fresh|bad|awful|terrible|horrible|very bad|so bad)\b', t):
        for m in re.finditer(r'\b(not good|not great|not fresh|bad|awful|terrible|horrible|very bad|so bad)\b', t):
            pre = t[max(0, m.start()-12):m.start()]
            if re.search(r'\b(not|never|no)\s*$', pre):
                continue
            return 0
    return -1

def lf_neg_past_great_downhill(text):
    import re
    t = text.lower()
    past = re.search(r'\b(used to be|use to be|used to love|used to like|used to go|was once|back in the day|in the past|formerly)\b', t)
    decline = re.search(r'\b(not anymore|no longer|not the same|changed for the worse|gone downhill|went downhill|going downhill|has declined|quality has declined|service has declined|not what it used to be|different now|seems different|quality went down|service went down|food went down|has gone down|declined)\b', t)
    if re.search(r'\b(for the better|better than before|has improved|improved a lot)\b', t):
        return -1
    if past and decline:
        return 0
    if decline and re.search(r'\b(quality|service|food|place|restaurant|staff|experience|portion|menu)\b', t):
        return 0
    m = re.search(r'\b(used to be|was once|back in the day|in the past)\b.{0,80}\b(great|good|awesome|amazing|love|best)\b', t)
    if m:
        after = t[m.end():m.end()+180]
        if re.search(r'\b(but|however|now|unfortunately|sadly)\b', after) and re.search(r'\b(not|worse|bad|downhill|declined|changed|disappoint|overwhelmed|rude|slow|cold|dry|bland|expensive|no longer|overpriced)\b', after):
            return 0
    return -1

def lf_neg_contrast_tail_turn(text):
    import re
    t = text.lower()
    cues = list(re.finditer(r'\b(but|however|unfortunately|sadly|though|yet)\b', t))
    if not cues:
        return -1
    tail = t[cues[-1].end():]
    if len(tail) < 50:
        tail = t[cues[0].end():]
    if len(tail) < 50:
        return -1
    neg = ['not good', 'not great', 'not worth', 'not what', 'did not like', 'did not enjoy', 'did not come', 'did not check', 'did not return', 'did not recommend', 'no longer', 'bad', 'poor', 'rude', 'slow', 'wrong', 'forgot', 'ignored', 'disappoint', 'terrible', 'awful', 'worst', 'worse', 'unacceptable', 'problem', 'issue', 'dirty', 'cold', 'bland', 'dry', 'expensive', 'overpriced', 'downhill', 'declined', 'left waiting', 'had to wait', 'took forever', 'never came', 'never checked', 'never apologized']
    pos = ['good', 'great', 'delicious', 'amazing', 'awesome', 'love', 'loved', 'friendly', 'nice', 'best', 'excellent', 'perfect', 'enjoyed', 'recommend', 'fresh', 'tasty', 'wonderful', 'fantastic']
    neg_hits = sum(1 for c in neg if c in tail)
    pos_hits = 0
    for w in pos:
        if w in tail:
            negated = re.search(r'\bnot\s+' + re.escape(w) + r'\b', tail)
            nonneg = re.search(r'(?<!not )\b' + re.escape(w) + r'\b', tail)
            if negated and not nonneg:
                continue
            pos_hits += 1
    if neg_hits >= 2 and neg_hits - pos_hits >= 2:
        return 0
    return -1

def lf_neg_longtext_net_verdict(text):
    import re
    t = text.lower()
    if len(t) < 220:
        return -1
    neg = ['disappointed', 'disappointing', 'bad', 'terrible', 'awful', 'horrible', 'worst', 'worse', 'poor', 'rude', 'unfriendly', 'slow', 'dirty', 'filthy', 'gross', 'disgusting', 'overpriced', 'expensive', 'waste of money', 'waste of time', 'not worth', 'never again', 'will not be back', 'would not recommend', 'will not return', 'sucks', 'bland', 'dry', 'cold', 'salty', 'greasy', 'soggy', 'inconsistent', 'forgot', 'ignored', 'wrong order', 'problem', 'issue', 'complaint', 'refund', 'downhill', 'declined', 'not good', 'not great', 'no flavor', 'undercooked', 'overcooked']
    pos = ['great', 'delicious', 'amazing', 'awesome', 'good', 'love', 'loved', 'friendly', 'nice', 'best', 'excellent', 'perfect', 'enjoyed', 'recommend', 'favorite', 'fresh', 'tasty', 'wonderful', 'fantastic', 'pleasant', 'impressed']
    neg_hits = sum(1 for c in neg if c in t)
    pos_hits = 0
    for w in pos:
        if w in t:
            negated = re.search(r'\bnot\s+' + re.escape(w) + r'\b', t)
            nonneg = re.search(r'(?<!not )\b' + re.escape(w) + r'\b', t)
            if negated and not nonneg:
                continue
            pos_hits += 1
    tail = t[int(len(t)*0.65):]
    neg_tail = sum(1 for c in neg if c in tail)
    pos_tail = 0
    for w in pos:
        if w in tail:
            negated = re.search(r'\bnot\s+' + re.escape(w) + r'\b', tail)
            nonneg = re.search(r'(?<!not )\b' + re.escape(w) + r'\b', tail)
            if negated and not nonneg:
                continue
            pos_tail += 1
    score = neg_hits + 1.5 * neg_tail - (pos_hits + 1.5 * pos_tail)
    if neg_hits >= 4 and neg_tail >= 1 and score >= 3:
        return 0
    if neg_hits >= 5 and score >= 4:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_contrast_free_net_positive, lf_neg_lukewarm_mediocre, lf_neg_friction_cue_stack, lf_neg_tail_verdict_balance, lf_pos_mild_caveat_net, lf_neg_wanted_to_like_disappointed, lf_neg_value_money_complaint, lf_pos_dismiss_negative_reviews, lf_neg_decline_and_lukewarm_tail, lf_neg_food_taste_defect, lf_neg_past_great_downhill, lf_neg_contrast_tail_turn, lf_neg_longtext_net_verdict]
