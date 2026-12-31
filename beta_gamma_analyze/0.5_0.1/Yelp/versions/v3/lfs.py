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

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_contrast_free_net_positive, lf_neg_lukewarm_mediocre, lf_neg_friction_cue_stack, lf_neg_tail_verdict_balance]
