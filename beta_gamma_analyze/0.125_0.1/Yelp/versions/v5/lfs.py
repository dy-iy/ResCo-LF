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
    if re.search(r"\b(?:used to|no longer)\b[^.!?]{0,40}\b(?:love|like|(?:be\s+)?(?:great|good|amazing|best))\b", t) and re.search(r"\b(?:sad|stopped|no longer|not anymore|now i don'?t|downhill)\b", t):
        return -1
    if re.search(r"\b(?:can'?t|cannot|couldn'?t|could not)\s+(?:say|think of)\s+(?:anything\s+)?nice\b|\bnothing\s+(?:nice|good)\s+to\s+say\b|\b(?:can|could|should)\s+(?:all\s+)?do\s+better\b", t):
        return -1
    if re.search(r"\bnothing\b[^.!?]{0,30}\b(?:stood out|special|impressed|to write home)\b|\bnothing in particular\b", t):
        return -1
    if re.search(r"\bcould(?:'ve| have)? been (?:a little |much )?better\b|\bcould be better\b|\bneeded to be better\b", t):
        return -1
    if re.search(r"\bif only (?:they|he|she|it|the (?:staff|service|management|owner)|you|we)\s+(?:understood|knew|cared|realized|had|would)\b", t):
        return -1
    if re.search(r"\b(?:was|were|felt|feeling|left)\s+(?:a bit |really |very |so )?let down\b|\blet down (?:by|with)\b|\bunderwhelmed\b|\bnot (?:really )?impressed\b", t):
        return -1
    if re.search(r"\bdownfall\b", t):
        return -1
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "bad", "poor", "expensive", "frustrat", "meh", "lack", "inattentive", "unfriendly", "dirty", "slow", "cold", "wrong", "worse", "complain", "waited", "waiting", "wish", "mediocre", "upset", "annoyed", "wasted", "waste", "weird", "not greeted", "problem", "issue", "mistake"]
    if re.search(r"(only reason (?:i|we|this|that|why)|would have (?:enjoyed|preferred|rather)|should have (?:gone|known better)|bad review|not worth|won'?t be back|will not be back|wouldn'?t (?:go back|return)|never again|(?:do not|don'?t|wouldn'?t) recommend|worst (?:experience|service|meal|food|place|restaurant)|frustrat\w*)", t):
        return -1
    if re.search(r"\b(sadly|breaks? my heart|heartbreaking|isn'?t (?:great|that good|good)|wasn'?t (?:helpful|good|great)|not helpful|stay home|not the (?:event|place|restaurant|hotel) for you|simply isn'?t|just isn'?t|not (?:that )?good)\b", t):
        return -1
    if re.search(r"(would i go back\? no|would we go back\? no|i don'?t think so|don'?t think i'?d go back|doubt (?:i|we|that)[^.!?]{0,20}(?:go back|return|be back))", t):
        return -1
    pos_hits = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in pos)
    neg_hits = sum(len(re.findall(r"\b" + re.escape(w), t)) for w in neg)
    tail = t[int(len(t) * 0.62):]
    tp = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", tail)) for w in pos)
    tn = sum(len(re.findall(r"\b" + re.escape(w), tail)) for w in neg)
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5:
        return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower()
    p = r"(never again|never coming back|not coming back|won'?t be (?:back|returning)(?!\s+(?:as|so)\s+(?:often|much|frequently))|will not be back(?!\s+(?:as|so)\s+(?:often|much|frequently))|would not (?:go back|return)|wouldn'?t (?:go back|return|recommend)|(?:do not|don'?t) recommend|don'?t waste (?:your )?(?:money|time)|save (?:your )?(?:money|time)|stay away|steer clear|avoid (?:this place|at all costs)|not worth (?:the |it|your |my )|worst (?:experience|service|meal|food|place|restaurant|burger|pizza)|go somewhere else|eat elsewhere|find (?:a )?better|zero stars|\b0\s*stars\b|(?<!minus )(?<!deduct )(?<!deducted )(?<!deducting )(?<!off )(?<!lose )(?<!losing )(?<!lost )(?<!taking )(?<!removing )(?<!removed )\b(?:one|1)\s*star\b|waste of (?:money|time)|can'?t recommend(?!\s+(?:\w+\s+){0,3}enough\b))"
    if re.search(p, t):
        if re.search(r"\b(?:overall|in the end|all in all|bottom line)\b[^.!?]{0,50}\b(?:great|good|excellent|amazing|wonderful|fantastic|enjoyed|loved|solid)\b", t) and re.search(r"\b(?:we'?ll|i'?ll|will|would|definitely|plan to)\s+(?:be back|return|go back|come back|visit again)\b", t) and not re.search(r"\b(?:never again|never coming back|not coming back|won'?t be back|will not be back|would not go back|wouldn'?t go back|worst|stay away|steer clear|waste of)\b", t):
            return -1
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



def lf_neg_mild_mediocrity(text):
    import re
    t = text.lower()
    neg = [
        "just ok", "just okay", "pretty ok", "pretty okay", "only ok", "nothing special",
        "not impressed", "underwhelming", "underwhelmed", "mediocre", "so-so",
        "average at best", "not great", "not good", "not very good", "wasn't good",
        "wasn't great", "not that good", "could be better", "could have been better",
        "expected better", "expected more", "hoped for better", "not worth",
        "overpriced", "over priced", "too expensive", "rip off", "rip-off",
        "disappointed", "disappointing", "disappointment", "poor", "poorly",
        "bland", "tasteless", "soggy", "too dry", "stale", "greasy",
        "meh", "unimpressed", "let down", "letdown", "subpar", "sub-par",
    ]
    pos = [
        "great", "delicious", "amazing", "best", "love", "friendly", "tasty",
        "perfect", "awesome", "favorite", "excellent", "wonderful", "fantastic",
        "highly recommend", "will be back", "coming back",
    ]
    ns = 0
    for p in neg:
        c = t.count(p)
        if c:
            ns += c * (2 if " " in p else 1)
    ps = 0
    for p in pos:
        c = t.count(p)
        if c:
            ps += c * (2 if " " in p else 1)
    markers = list(re.finditer(r"\b(but|however|though|although|unfortunately|sadly|overall|bottom line)\b", t))
    tail = t[markers[-1].end():] if markers else t[int(len(t) * 0.65):]
    for p in neg:
        ns += tail.count(p) * 2
    for p in pos:
        ps += tail.count(p)
    if ns >= 4 and ns > ps + 1:
        return 0
    if ns >= 6 and ns >= ps:
        return 0
    return -1

def lf_pos_warm_return_endorsement(text):
    import re
    t = text.lower()
    pos_patterns = [
        r"\bamazing\b", r"\bdelicious\b", r"\bwonderful\b", r"\bfantastic\b",
        r"\bexcellent\b", r"\bawesome\b", r"\blove this place\b", r"\bloved it\b",
        r"\babsolutely love\b", r"\bhighly recommend\b", r"\bdefinitely recommend\b",
        r"\bwill (definitely |surely )?be back\b", r"\b(coming|going) back\b",
        r"\bcan'?t wait to (go|come) back\b", r"\blooking forward to\b",
        r"\b(new|my) favorite\b", r"\bhidden gem\b", r"\bmust[- ]try\b",
        r"\bhit the spot\b", r"\bexceeded (my |our )?expectations\b",
        r"\bpleasantly surprised\b", r"\bgreat experience\b", r"\bwonderful experience\b",
        r"\btop notch\b", r"\bfive stars\b", r"\b5 stars\b", r"\bblew me away\b",
        r"\bspot on\b", r"\b10/10\b", r"\bbest\b[^.!?\n]{0,25}\bever\b",
    ]
    neg_patterns = [
        r"\bdisappointed\b", r"\bdisappointing\b", r"\bhorrible\b", r"\bterrible\b",
        r"\bawful\b", r"\bworst\b", r"\brude\b", r"\bdirty\b",
        r"\boverpriced\b", r"\bnever again\b", r"\bnot coming back\b",
        r"\bwon'?t be back\b", r"\bwill not be back\b", r"\bunacceptable\b",
        r"\bpoor service\b", r"\bbad service\b", r"\bwrong order\b",
        r"\bwaited forever\b", r"\bwaste of money\b", r"\bmediocre\b",
        r"\bnot impressed\b", r"\bnothing special\b",
        r"\bnot (very |that |so )?(good|great|amazing|delicious|worth)\b",
        r"\b(wasn'?t|isn'?t|weren'?t) (very |that |so )?(good|great|amazing|delicious)\b",
    ]
    ps = 0
    for p in pos_patterns:
        if re.search(p, t):
            ps += 1
    ns = 0
    for p in neg_patterns:
        ns += len(re.findall(p, t))
    m = list(re.finditer(r"\b(but|however|though|although|unfortunately|overall|bottom line)\b", t))
    tail_start = int(len(t) * 0.65)
    if m:
        tail_start = max(tail_start, m[-1].end())
    tail = t[tail_start:]
    tpos = 0
    for p in pos_patterns:
        if re.search(p, tail):
            tpos += 1
    tneg = 0
    for p in neg_patterns:
        if re.search(p, tail):
            tneg += 1
    if ns >= 2 and ns >= ps:
        return -1
    if tneg >= 1 and tneg >= tpos:
        return -1
    if ps >= 2 and ns <= 1:
        return 1
    if tpos >= 1 and ps >= 1 and ns == 0:
        return 1
    return -1

def lf_pos_best_superlative(text):
    import re
    t = text.lower().strip()
    if re.search(r"(not|n't|never|hardly|isn'?t|wasn'?t|aren'?t|weren'?t)\s+(the\s+|a\s+|one of the\s+)?best", t):
        return -1
    if "the best they could" in t or "the best we could" in t or "best of luck" in t or "do my best" in t:
        return -1
    pats = [
        r"\b(the|one of the) best\b",
        r"\bbest\b[^.!?\n]{0,40}\b(ever|around|in (town|the city|vegas|scottsdale|az|the valley|the area))\b",
        r"^\s*best\b",
        r"\bbest (breakfast|sandwiches|pizza|pizzas|food|service|place|restaurant|coffee|burger|burgers|tacos|sushi|meal|experience|brunch|dinner|lunch|drinks)\b",
        r"\bfavorite (place|restaurant|spot|food|meal)\b",
    ]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    neg_words = ["worst", "terrible", "horrible", "awful", "disappointed", "rude", "never again", "won't be back", "not worth"]
    nneg = sum(1 for w in neg_words if w in t)
    if nneg >= 1 and nneg >= hits:
        return -1
    if hits >= 1:
        return 1
    return -1

def lf_neg_turnaround_conclusion(text):
    import re
    t = text.lower()
    neg = [
        "disappointed", "disappointing", "disappointment", "rude", "unfriendly",
        "horrible", "terrible", "awful", "worst", "poor", "slow",
        "overpriced", "expensive", "dirty", "filthy", "bland", "soggy",
        "ignored", "unacceptable", "never again", "not coming back",
        "won't be back", "will not be back", "gone downhill",
        "inconsistent", "mediocre", "underwhelming", "waste", "pathetic",
        "horrendous", "gross", "frustrating", "bad experience", "bad service",
        "poor service", "wrong order", "no apology",
    ]
    pos = [
        "good", "great", "delicious", "amazing", "love", "loved", "friendly",
        "tasty", "best", "excellent", "wonderful", "perfect", "awesome",
        "recommend", "nice", "fresh", "generous", "attentive",
    ]
    neg_c = sum(t.count(p) for p in neg)
    pos_c = sum(t.count(p) for p in pos)
    markers = list(re.finditer(r"\b(but|however|though|although|unfortunately|sadly|to be fair|bottom line|final notice|in the end|after all|overall)\b", t))
    tail = t[markers[-1].end():] if markers else t[int(len(t) * 0.65):]
    tail_neg = sum(tail.count(p) for p in neg)
    tail_pos = sum(tail.count(p) for p in pos)
    if markers and tail_neg >= 1 and tail_neg > tail_pos and neg_c >= 2 and neg_c >= pos_c - 1:
        return 0
    if tail_neg >= 2 and tail_neg > tail_pos and neg_c >= 3 and neg_c >= pos_c:
        return 0
    return -1



def lf_pos_short_enthusiasm(text):
    t = text.lower()
    if len(t) > 900:
        return -1
    pos = ['love', 'loved', 'great', 'delicious', 'amazing', 'awesome', 'excellent', 'perfect', 'best', 'tasty', 'yummy', 'friendly', 'wonderful', 'fantastic', 'favorite', 'recommend', 'delish', 'yum', 'nice', 'good']
    neg = ['rude', 'terrible', 'horrible', 'awful', 'dreadful', 'disappointed', 'disappointing', 'bad', 'worst', 'slow', 'dirty', 'mediocre', 'meh', 'overpriced', 'spoiled', 'sucks', 'sucked', 'unacceptable', 'poor', 'ignored', 'non-existent', 'nonexistent', 'not good', 'not great', 'not worth', 'lackluster']
    pos_c = 0
    for w in pos:
        pos_c += t.count(w)
    neg_c = 0
    for w in neg:
        neg_c += t.count(w)
    ex = t.count('!')
    if neg_c >= 2:
        return -1
    if pos_c >= 3 and ex >= 1 and pos_c >= 2 * neg_c + 2:
        return 1
    if pos_c >= 4 and ex >= 2 and pos_c > neg_c:
        return 1
    if pos_c >= 3 and neg_c == 0 and len(t) < 400:
        return 1
    return -1

def lf_pos_consensus_good(text):
    t = text.lower()
    pos_hits = ['good food', 'great food', 'good service', 'great service', 'friendly service', 'friendly staff', 'great atmosphere', 'nice place', 'good place', 'great place', 'love this place', 'love here', 'always good', 'really good', 'highly recommend', 'definitely come back', 'definitely be back', 'definitely return', 'definitely recommend', 'will be back', 'come back again', 'great experience', 'best food', 'great prices', 'good prices', 'great price', 'tasty', 'delicious', 'amazing', 'awesome', 'excellent', 'wonderful', 'fantastic', 'loved it']
    neg_hits = ['rude', 'terrible', 'horrible', 'awful', 'disappointed', 'disappointing', 'bad service', 'bad food', 'bad experience', 'slow service', 'poor service', 'worst', 'never again', 'not coming back', 'will not be back', 'not good', 'not great', 'mediocre', 'meh', 'dirty', 'overpriced', 'unacceptable', 'ignored', 'dreadful', 'non-existent', 'nonexistent', 'inconsiderate', 'unprofessional', 'not clean']
    p = 0
    for w in pos_hits:
        p += t.count(w)
    n = 0
    for w in neg_hits:
        n += t.count(w)
    if n >= 1:
        return -1
    if p >= 2:
        return 1
    if p >= 1 and len(t) < 220:
        return 1
    return -1

def lf_neg_final_verdict_lexicon(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.62):]
    neg = ['bad', 'terrible', 'horrible', 'awful', 'rude', 'poor', 'disappointed', 'disappointing', 'meh', 'mediocre', 'inconsistent', 'waste', 'sad', 'unfortunately', 'regret', 'worst', 'not good', 'not great', 'not as good', 'not worth', 'overpriced', 'unfair', 'frustrating', 'ridiculous', 'overrated', 'lackluster', 'underwhelming']
    pos = ['great', 'delicious', 'love', 'loved', 'amazing', 'awesome', 'excellent', 'perfect', 'friendly', 'best', 'tasty', 'fresh', 'wonderful', 'fantastic', 'happy', 'enjoyed', 'nice', 'recommend', 'favorite', 'yum']
    verdict = ['never return', 'not return', 'never come back', 'not coming back', "won't be back", 'wont be back', 'never again', 'will not go back', 'not go back', 'never going back', 'first and last', 'no plans to return', 'did not enjoy', 'do not recommend', 'cannot recommend', "can't recommend", 'cant recommend', "don't get the hype", 'not worth the hype', 'would not go back', "won't go back"]
    neg_c = 0
    for w in neg:
        neg_c += tail.count(w)
    pos_c = 0
    for w in pos:
        pos_c += tail.count(w)
    v_tail = 0
    for w in verdict:
        v_tail += tail.count(w)
    v_all = 0
    for w in verdict:
        v_all += t.count(w)
    if v_all >= 1 and neg_c >= pos_c:
        return 0
    if v_tail >= 1 and pos_c <= neg_c + 1:
        return 0
    if neg_c >= 2 and neg_c >= pos_c + 2:
        return 0
    return -1

def lf_neg_goodfood_badservice(text):
    t = text.lower()
    pos_terms = ['great', 'delicious', 'tasty', 'fresh', 'amazing', 'awesome', 'excellent', 'perfect', 'flavorful', 'love', 'loved', 'good', 'nice', 'enjoyed', 'generous', 'yummy', 'best']
    neg_service = ['rude', 'terrible', 'horrible', 'awful', 'nonexistent', 'non-existent', 'slow', 'ignored', 'unhelpful', 'condescending', 'disrespectful', 'unpleasant', 'poor', 'bad service', 'inattentive', 'dismissive', 'unprofessional', 'never came', 'never brought', 'snapped', 'attitude', 'inconsiderate', 'snotty']
    neg_verdict = ['never return', 'not return', 'never come back', 'not coming back', "won't be back", 'wont be back', 'first and last time', 'never again', 'will not go back', 'not go back', 'never going back', 'last time we would', 'last time i would', 'never be back', 'not be back']
    service_ctx = ['service', 'server', 'waitress', 'waiter', 'hostess', 'staff', 'manager', 'employee', 'employees', 'front desk', 'crew']
    pos = 0
    for w in pos_terms:
        pos += t.count(w)
    neg = 0
    for w in neg_service:
        neg += t.count(w)
    ver = 0
    for w in neg_verdict:
        ver += t.count(w)
    has_service = False
    for w in service_ctx:
        if w in t:
            has_service = True
            break
    if has_service and neg >= 1 and ver >= 1:
        return 0
    if has_service and neg >= 2 and pos >= 1:
        return 0
    return -1



def lf_neg_value_mismatch_lexicon(text):
    t = text.lower()
    value_neg = ['overpriced', 'over priced', 'rip off', 'rip-off', 'not worth', 'waste of money', 'expected more', 'expected better', 'disappointed', 'disappointing', 'meh', 'mediocre', 'average at best', 'nothing special', 'not impressed', 'underwhelming', 'better options', 'better places', 'elsewhere', 'poor value', 'pricey for', 'too expensive', 'nickel and diming', 'nickel and dime', 'should have gone']
    pos = ['great', 'delicious', 'good', 'love', 'friendly', 'fresh', 'best', 'excellent', 'amazing', 'fantastic', 'recommend', 'perfect', 'satisfied']
    tail = t[int(len(t)*0.65):]
    vn_full = sum(1 for w in value_neg if w in t)
    vn_tail = sum(1 for w in value_neg if w in tail)
    pos_full = sum(1 for w in pos if w in t)
    pos_tail = sum(1 for w in pos if w in tail)
    if vn_full >= 2 and (vn_full + 2*vn_tail) >= (pos_full + pos_tail) + 2:
        return 0
    if vn_full >= 1 and vn_tail >= 1 and pos_tail == 0 and pos_full <= 1:
        return 0
    return -1

def lf_neg_postbut_verdict_lexicon(text):
    t = text.lower()
    neg = ['disappointed', 'disappointing', 'disappointment', 'downhill', 'letdown', 'underwhelming', 'mediocre', 'not worth', 'not impressed', 'poor', 'rude', 'bad service', 'slow service', 'terrible', 'horrible', 'awful', 'worst', 'overpriced', 'rip off', 'rip-off', 'waste of money', 'never again', 'will not be back', 'would not go back', 'not returning', 'meh', 'unfortunately', 'problem', 'issue']
    pos = ['great', 'good', 'love', 'loved', 'delicious', 'awesome', 'perfect', 'friendly', 'nice', 'amazing', 'excellent', 'best', 'enjoyed', 'fresh', 'recommend', 'clean', 'pleasant', 'fantastic', 'solid']
    tail = t[int(len(t)*0.65):]
    cut = max(t.rfind('but'), t.rfind('however'), t.rfind('unfortunately'), t.rfind('overall'), t.rfind('in the end'), t.rfind('bottom line'), t.rfind('to be honest'))
    seg = t[cut:] if cut > 0 else tail
    neg_full = sum(1 for w in neg if w in t)
    neg_tail = sum(1 for w in neg if w in tail)
    neg_seg = sum(1 for w in neg if w in seg)
    pos_full = sum(1 for w in pos if w in t)
    pos_tail = sum(1 for w in pos if w in tail)
    pos_seg = sum(1 for w in pos if w in seg)
    if neg_full >= 2 and (neg_tail + neg_seg) >= 1 and (neg_full + 2*neg_tail + neg_seg) >= (pos_full + pos_tail + 2*pos_seg) + 3:
        return 0
    return -1

def lf_pos_fresh_quality_lexicon(text):
    t = text.lower()
    tail = t[int(len(t)*0.65):]
    final_neg = ['wont return', 'would not return', 'will not return', 'not return', 'skip this', 'go somewhere else', 'did not enjoy', 'did not like', 'didnt enjoy', 'didnt like', 'not worth', 'not that great', 'not great', 'not good', 'not fresh', 'zero stars', 'off day', 'one more try', 'lower star', 'hate to do this', 'nauseous', 'disgusting', 'meh', 'isn']
    if any(p in tail for p in final_neg):
        return -1
    for sep in ['but', 'however', 'though', 'although']:
        idx = tail.rfind(sep)
        if idx != -1:
            after = tail[idx+len(sep):]
            if any(w in after for w in ['bad', 'disappoint', 'dry', 'bland', 'cold', 'slow', 'rude', 'expensive', 'pricey', 'meh', 'isn', 'didnt', 'did not', 'wont', 'skip', 'worst', 'poor', 'not ']):
                return -1
    if ('not fresh' in t or 'not good' in t or 'not that great' in t or 'not great' in t or 'not delicious' in t or 'not worth' in t or 'not the best' in t):
        return -1
    pos_food = ['fresh', 'delicious', 'flavorful', 'flavor', 'tender', 'cooked perfectly', 'perfectly cooked', 'generous portions', 'generous', 'homemade', 'handmade', 'quality', 'ingredients', 'options', 'variety', 'juicy', 'crispy', 'seasoned', 'yummy', 'tasty', 'best', 'great', 'amazing', 'excellent', 'favorite']
    neg = ['disappointed', 'not good', 'bad', 'terrible', 'awful', 'horrible', 'rude', 'slow', 'cold', 'dry', 'bland', 'overpriced', 'not fresh', 'not worth', 'worst', 'poor', 'meh', 'mediocre', 'unfortunately']
    pos_full = sum(1 for w in pos_food if w in t)
    pos_tail = sum(1 for w in pos_food if w in tail)
    neg_full = sum(1 for w in neg if w in t)
    neg_tail = sum(1 for w in neg if w in tail)
    score_pos = pos_full + 2*pos_tail
    score_neg = neg_full + 2*neg_tail
    if pos_full >= 3 and pos_tail >= 1 and score_pos >= score_neg + 5:
        return 1
    if score_pos >= 7 and pos_tail >= 2 and score_pos >= score_neg + 6:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_mild_mediocrity, lf_pos_warm_return_endorsement, lf_pos_best_superlative, lf_neg_turnaround_conclusion, lf_pos_short_enthusiasm, lf_pos_consensus_good, lf_neg_final_verdict_lexicon, lf_neg_goodfood_badservice, lf_neg_value_mismatch_lexicon, lf_neg_postbut_verdict_lexicon, lf_pos_fresh_quality_lexicon]
