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
    pos = ["delicious","amazing","friendly","love","loved","excellent","fantastic","perfect","awesome","fresh","tasty","helpful","best","wonderful","attentive","recommend","favorite","impressed","generous","great","good","enjoyed","pleasant","accommodating","knowledgeable"]
    neg = ["worst","terrible","awful","rude","disgusting","horrible","inedible","never again","not worth","overpriced","bland","soggy","disappoint","gross","nasty","unacceptable","refund","frustrat","mediocre","poor","unfriendly","waste","stay away","not recommend","don'?t recommend","wouldn'?t recommend","won'?t be back","not coming back","bad","weird","expensive","avoid"]
    pos_alt = "|".join(pos)
    pos_pat = r"\b(?:" + pos_alt + r")\b"
    neg_pat = r"\b(?:" + "|".join(neg) + r")"
    negated_pat = r"\b(?:not|never|no|isn'?t|wasn'?t|aren'?t|weren'?t|don'?t|didn'?t|can'?t|couldn'?t|wouldn'?t)\s+(?:\w+\s+){0,2}(?:" + pos_alt + r")\b"
    pos_hits = len(re.findall(pos_pat, t))
    neg_hits = len(re.findall(neg_pat, t))
    negated_pos = len(re.findall(negated_pat, t))
    neg_negated = len(re.findall(r"\b(?:not|never|isn'?t|wasn'?t|aren'?t|no)\s+(?:\w+\s+){0,1}(?:bad|worst|terrible|awful|horrible|disappointing)\b", t))
    neg_hits = max(0, neg_hits - neg_negated)
    tail = t[int(len(t) * 0.58):]
    tp = len(re.findall(pos_pat, tail)) - len(re.findall(negated_pat, tail))
    tn = len(re.findall(neg_pat, tail))
    score = (pos_hits - 2 * negated_pos - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and negated_pos == 0 and tp >= 1 and score >= 5:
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



def lf_pos_short_superlative(text):
    t = text.strip().lower()
    if len(t) > 220 or len(t) < 3:
        return -1
    if t.endswith("?"):
        return -1
    neg = ["not ", "n't", "never", "no ", "bad", "rude", "worst", "terrible", "horrible", "disappointed", "disappointing", "expensive", "overpriced", "bland", "dirty", "but ", "however", "though", "although"]
    for x in neg:
        if x in t:
            return -1
    pos_strong = ["the best", "best ", "amazing", "awesome", "perfect", "excellent", "wonderful", "fantastic", "favorite", "favourite", "delicious", "highly recommend", "definitely recommend", "love this", "loved this", "10/10", "5 stars", "five stars", "must try", "must-try", "great", "good", "nice", "tasty", "fresh", "friendly", "yummy", "so good", "very good", "pretty good"]
    for p in pos_strong:
        if p in t:
            if ("best" in t or "amazing" in t or "awesome" in t or "perfect" in t or "excellent" in t or "delicious" in t or "favorite" in t or "must try" in t or "recommend" in t or "!" in t or len(t) <= 60):
                return 1
    return -1

def lf_neg_staff_friction_balance(text):
    t = text.lower()
    n = len(t)
    tail_start = int(n * 0.6)
    contrast = ["but", "however", "though", "although", "yet", "unfortunately", "overall", "bottom line"]
    neg = ["rude", "unfriendly", "snooty", "snootiness", "bad attitude", "poor attitude", "condescending", "dismissive", "ignored us", "ignored", "no apology", "didn't apologize", "did not apologize", "poor service", "bad service", "terrible service", "horrible service", "slow service", "service was slow", "waited", "wait time", "long wait", "took forever", "forgot", "wrong order", "messed up", "complained", "unprofessional", "not friendly", "not attentive", "doesn't cut it", "does not cut it", "final notice"]
    pos = ["friendly", "attentive", "helpful", "great service", "good service", "nice staff", "welcoming", "accommodating", "fast service", "quick service", "courteous", "polite"]
    neg_score = 0.0
    pos_score = 0.0
    neg_count = 0
    for p in neg:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            w = 1.0
            if idx >= tail_start:
                w += 0.8
            seg = t[max(0, idx - 100):idx]
            for c in contrast:
                if c in seg:
                    w += 0.5
                    break
            neg_score += w
            neg_count += 1
            start = idx + len(p)
    for p in pos:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            prefix = t[max(0, idx - 20):idx]
            if "not " in prefix or "n't " in prefix or "never " in prefix or "no " in prefix:
                start = idx + len(p)
                continue
            w = 1.0
            if idx >= tail_start:
                w += 0.4
            pos_score += w
            start = idx + len(p)
    if neg_count >= 1 and neg_score >= pos_score + 1.5:
        return 0
    if neg_count >= 2 and neg_score >= pos_score + 0.5:
        return 0
    return -1

def lf_neg_ok_but_balance(text):
    t = text.lower()
    n = len(t)
    tail_start = int(n * 0.6)
    neg = ["just ok", "just okay", "only ok", "only okay", "was ok but", "was okay but", "is ok but", "ok but", "okay but", "ok, but", "okay, but", "nothing special", "not impressed", "not very good", "not that good", "not good", "not great", "expected better", "hoped for better", "expected more", "could be better", "should be much better", "better than just ok", "underwhelming", "disappointed", "disappointing", "mediocre", "meh", "overpriced", "too expensive", "over priced", "not worth", "waste of money", "charges a lot", "charge the highest", "small portion", "tiny portion", "skimpy"]
    pos = ["great", "delicious", "amazing", "awesome", "perfect", "excellent", "wonderful", "fantastic", "favorite", "best", "love", "loved", "fresh", "friendly", "tasty", "flavorful", "recommend", "satisfied", "happy"]
    neg_score = 0.0
    pos_score = 0.0
    neg_count = 0
    for p in neg:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            w = 1.0
            if idx >= tail_start:
                w += 1.0
            neg_score += w
            neg_count += 1
            start = idx + len(p)
    for p in pos:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            prefix = t[max(0, idx - 20):idx]
            if "not " in prefix or "n't " in prefix or "never " in prefix or "no " in prefix:
                start = idx + len(p)
                continue
            w = 1.0
            if idx >= tail_start:
                w += 0.5
            pos_score += w
            start = idx + len(p)
    if neg_count >= 1 and neg_score >= pos_score + 1.5:
        return 0
    if neg_count >= 2 and neg_score >= pos_score + 0.5:
        return 0
    return -1

def lf_neg_contrast_tail_balance(text):
    t = text.lower()
    n = len(t)
    tail_start = int(n * 0.65)
    contrast = ["but", "however", "unfortunately", "though", "although", "still", "yet", "sadly", "overall", "bottom line", "all in all", "in the end"]
    neg = ["disappointed", "disappointing", "underwhelming", "not impressed", "expected better", "hoped for better", "not worth", "waste of money", "overpriced", "over priced", "mediocre", "nothing special", "wasn't good", "wasn't great", "was not good", "was not great", "not very good", "not that good", "not good", "not great", "bland", "soggy", "stale", "cold food", "small portion", "tiny portion", "skimpy", "rude", "unfriendly", "slow service", "poor service", "bad service", "terrible service", "horrible service", "ignored", "forgot", "wrong order", "took forever", "never again", "never come back", "skip this", "go elsewhere", "meh", "too expensive", "a bit expensive", "kinda expensive"]
    pos = ["good", "great", "delicious", "fresh", "friendly", "nice", "love", "loved", "best", "awesome", "amazing", "perfect", "tasty", "favorite", "excellent", "wonderful", "enjoyed", "recommend", "happy", "satisfied", "helpful", "attentive", "clean", "cozy"]
    neg_score = 0.0
    pos_score = 0.0
    neg_count = 0
    for p in neg:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            w = 1.0
            if idx >= tail_start:
                w += 0.8
            seg = t[max(0, idx - 100):idx]
            for c in contrast:
                if c in seg:
                    w += 0.5
                    break
            neg_score += w
            neg_count += 1
            start = idx + len(p)
    for p in pos:
        start = 0
        while True:
            idx = t.find(p, start)
            if idx == -1:
                break
            prefix = t[max(0, idx - 20):idx]
            if "not " in prefix or "n't " in prefix or "never " in prefix or "no " in prefix:
                start = idx + len(p)
                continue
            w = 1.0
            if idx >= tail_start:
                w += 0.6
            seg = t[max(0, idx - 100):idx]
            for c in contrast:
                if c in seg:
                    w += 0.3
                    break
            pos_score += w
            start = idx + len(p)
    if neg_count >= 2 and neg_score >= pos_score + 1.2:
        return 0
    if neg_count >= 1 and neg_score >= 3.0 and pos_score <= 1.2:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_short_superlative, lf_neg_staff_friction_balance, lf_neg_ok_but_balance, lf_neg_contrast_tail_balance]
