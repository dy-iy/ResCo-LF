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
    t = text.lower()
    pos = ["delicious", "amazing", "friendly", "love", "loved", "excellent", "fantastic", "perfect", "awesome", "fresh", "tasty", "helpful", "best", "wonderful", "attentive", "recommend", "favorite", "impressed", "generous", "great", "good", "enjoyed", "pleasant", "accommodating", "knowledgeable"]
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund"]
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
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



def lf_neg_endweighted_lex(text):
    import re
    t = text.lower()
    neg = ["bad","poor","disappointed","disappointing","terrible","horrible","awful","worst","bland","cold","dry","overcooked","undercooked","rude","dirty","overpriced","mediocre","average","just ok","only ok","not good","not great","not worth","wrong order","missing","stale","soggy","greasy","noisy","cramped","problem","issue","refund","never again","waste of money","unfortunately","fell short","nothing special","too long","too much","not impressed","expected better"]
    pos = ["good","great","delicious","tasty","fresh","friendly","attentive","nice","amazing","awesome","love","loved","favorite","perfect","excellent","wonderful","best","recommend","satisfied","happy","clean","quick","helpful","generous","flavorful","solid","will be back","come back","looking forward","worth it"]
    neg_score = 0
    for w in neg:
        neg_score += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    t_pos = re.sub(r"\b(?:not|never|isn't|wasn't|aren't|didn't|doesn't|don't)\s+(?:very\s+)?(?:good|great|nice|worth|fresh|friendly|clean|quick|helpful|tasty|delicious)\b", " ", t)
    pos_score = 0
    for w in pos:
        pos_score += len(re.findall(r"\b" + re.escape(w) + r"\b", t_pos))
    tail = t[int(len(t) * 0.65):]
    tail_neg = 0
    for w in neg:
        tail_neg += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    tail_pos = 0
    for w in pos:
        tail_pos += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    markers = [" but ", " however ", " unfortunately ", " though ", " although ", " overall ", " bottom line ", " all in all ", " in the end "]
    idx = -1
    for m in markers:
        p = t.rfind(m)
        if p > idx:
            idx = p
    after_neg = 0
    after_pos = 0
    if idx >= 0:
        after = t[idx:]
        for w in neg:
            after_neg += len(re.findall(r"\b" + re.escape(w) + r"\b", after))
        after_pos_text = re.sub(r"\b(?:not|never|isn't|wasn't|aren't|didn't|doesn't|don't)\s+(?:very\s+)?(?:good|great|nice|worth|fresh|friendly|clean|quick|helpful|tasty|delicious)\b", " ", after)
        for w in pos:
            after_pos += len(re.findall(r"\b" + re.escape(w) + r"\b", after_pos_text))
    neg_total = neg_score + 2 * tail_neg + 2 * after_neg
    pos_total = pos_score + 2 * tail_pos + 2 * after_pos
    if neg_total >= pos_total + 2 and neg_total >= 3:
        return 0
    if neg_total >= pos_total + 1 and neg_total >= 2 and tail_neg >= 1:
        return 0
    return -1

def lf_neg_mixed_expectation(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:just|only|pretty|kind of|kinda)\s+(?:ok|okay|average|mediocre)\b",
        r"\bnothing\s+(?:special|great|to write home about)\b",
        r"\bnot\s+(?:very\s+)?(?:good|great|impressed|worth|what it used to be)\b",
        r"\bexpected\s+(?:much\s+)?better\b",
        r"\bshould\s+(?:have\s+been|be)\s+(?:much\s+)?better\b",
        r"\baverage\s+at\s+best\b",
        r"\bnot\s+impressed\b",
        r"\b(?:was|used to be)\s+a\s+fan\b",
        r"\bhit\s+or\s+miss\b",
        r"\boff\s+day\b",
        r"\b(?:never|won't|will not)\s+(?:be\s+)?(?:doing\s+this|coming\s+back|return(?:ing)?|going\s+back)\b",
        r"\b(?:very|so|really)\s+disappointed\b",
        r"\bnot\s+enough\b",
        r"\b(?:wanted|want)\s+to\s+(?:like|love)\b",
        r"\bon\s+(?:final\s+)?notice\b",
        r"\b(?:inconsistent|gone\s+downhill|not\s+the\s+same)\b",
        r"\b(?:overpriced|too\s+expensive)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_endweighted_lex(text):
    import re
    t = text.lower()
    pos = ["great","delicious","friendly","love","loved","definitely","amazing","awesome","fun","atmosphere","favorite","tasty","perfect","excellent","wonderful","best","recommend","satisfied","happy","glad","worth","must try","will be back","come back","looking forward","can't wait","thank","thanks","no complaints","good experience","good food","good service","very good","pretty good","nice","fresh","helpful","clean","flavorful","generous"]
    neg = ["bad","poor","terrible","horrible","awful","worst","disappointed","disappointing","rude","slow","dirty","overpriced","bland","cold","stale","soggy","mediocre","not good","not great","not worth","never again","waste","problem","issue","wrong","missing","refund","unfortunately","not impressed","expected better","fell short","nothing special","just ok"]
    neg_score = 0
    for w in neg:
        neg_score += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    pos_text = re.sub(r"\b(?:not|never|isn't|wasn't|aren't|didn't|doesn't|don't|no)\s+(?:very\s+)?(?:good|great|nice|worth|fresh|friendly|clean|quick|helpful|tasty|delicious|fun|amazing|awesome)\b", " ", t)
    pos_score = 0
    for w in pos:
        pos_score += len(re.findall(r"\b" + re.escape(w) + r"\b", pos_text))
    tail = t[int(len(t) * 0.65):]
    tail_pos = 0
    for w in pos:
        tail_pos += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    tail_neg = 0
    for w in neg:
        tail_neg += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    markers = [" but ", " however ", " unfortunately ", " though ", " although ", " overall ", " bottom line ", " all in all ", " in the end "]
    idx = -1
    for m in markers:
        p = t.rfind(m)
        if p > idx:
            idx = p
    after_pos = 0
    after_neg = 0
    if idx >= 0:
        after = t[idx:]
        for w in neg:
            after_neg += len(re.findall(r"\b" + re.escape(w) + r"\b", after))
        after_pos_text = re.sub(r"\b(?:not|never|isn't|wasn't|aren't|didn't|doesn't|don't|no)\s+(?:very\s+)?(?:good|great|nice|worth|fresh|friendly|clean|quick|helpful|tasty|delicious|fun|amazing|awesome)\b", " ", after)
        for w in pos:
            after_pos += len(re.findall(r"\b" + re.escape(w) + r"\b", after_pos_text))
    pos_total = pos_score + 2 * tail_pos + 2 * after_pos
    neg_total = neg_score + 2 * tail_neg + 2 * after_neg
    if pos_total >= neg_total + 2 and pos_total >= 3:
        return 1
    if pos_total >= neg_total + 1 and pos_total >= 2 and tail_pos >= 1:
        return 1
    return -1

def lf_neg_food_service_failure(text):
    import re
    t = text.lower()
    pats = [
        r"\bfood\s+poisoning\b",
        r"\bgot\s+sick\b",
        r"\bwrong\s+(?:order|drink|item|food|entree)\b",
        r"\b(?:forgot|forgotten|missing)\b",
        r"\bnot\s+enough\s+(?:food|to eat|rice|chicken|meat|sauce)\b",
        r"\b(?:small|tiny)\s+portion\b",
        r"\b(?:raw|undercooked|burnt)\b",
        r"\b(?:stale|soggy|greasy)\b",
        r"\b(?:food|it)\s+(?:was|arrived|came)\s+(?:cold|lukewarm)\b",
        r"\b(?:hair|dirty|unclean)\b",
        r"\b(?:long\s+wait|waited\s+(?:over|more\s+than)?\s*\d*\s*(?:minutes|min|hour|hours)|over\s+an\s+hour)\b",
        r"\bnever\s+(?:got|came|received)\b",
        r"\b(?:rude|unfriendly)\b",
        r"\bdouble\s+charged\b",
        r"\b(?:so|very|really)\s+disappointed\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_short_superlative(text):
    import re
    t = text.lower().strip()
    words = re.findall(r"[a-z']+", t)
    if len(words) > 30:
        return -1
    if re.search(r"\b(?:not|never|worst|bad|terrible|awful|disappointed|disappointing|rude|dirty|overpriced|but|however|unfortunately)\b", t):
        return -1
    if re.search(r"\b(?:best|amazing|awesome|delicious|perfect|favorite|excellent|wonderful|must\s+try|highly\s+recommend|can't\s+wait|will\s+be\s+back|definitely\s+be\s+back)\b", t):
        return 1
    if len(words) <= 8 and re.search(r"\b(?:good|great|nice|love|loved|tasty|friendly|satisfied|happy)\b", t):
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_endweighted_lex, lf_neg_mixed_expectation, lf_pos_endweighted_lex, lf_neg_food_service_failure, lf_pos_short_superlative]
