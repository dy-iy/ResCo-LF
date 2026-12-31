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
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "bad", "poor", "expensive", "frustrat", "meh", "lack", "inattentive", "unfriendly", "dirty", "slow", "cold", "wrong", "worse", "complain", "waited", "waiting", "wish", "mediocre", "upset", "annoyed", "wasted", "waste", "weird", "not greeted", "problem", "issue", "mistake"]
    pos_hits = sum(len(re.findall(r"\b" + re.escape(w) + r"\b", t)) for w in pos)
    neg_hits = sum(len(re.findall(r"\b" + re.escape(w), t)) for w in neg)
    if re.search(r"(only reason (?:i|we|this|that|why)|would have (?:enjoyed|preferred|rather)|should have gone|bad review|not worth|won'?t be back|will not be back|never again|(?:do not|don'?t|wouldn'?t) recommend|worst (?:experience|service|meal|food|place|restaurant)|frustrat\w*)", t):
        return -1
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

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_mild_mediocrity, lf_pos_warm_return_endorsement, lf_pos_best_superlative, lf_neg_turnaround_conclusion]
