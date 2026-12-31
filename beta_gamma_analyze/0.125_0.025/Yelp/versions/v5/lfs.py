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
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "not that good", "not great", "not good", "not overly impressed", "not impressed", "won't be back", "will not be back", "not coming back", "if only", "unfortunately"]
    pre = re.compile(r"(?:\bnot\b|\bno\b|\bnever\b|n't\b|\bnothing\b|\bhardly\b|\bbarely\b)[^.!?]{0,22}$")
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            if not pre.search(t[max(0, m.start() - 26):m.start()]):
                pos_hits += 1
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            if not pre.search(tail[max(0, m.start() - 26):m.start()]):
                tp += 1
    tn = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5 and tn == 0:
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



def lf_neg_mild_underwhelm(text):
    import re
    t = text.lower()
    strong = r"(not impressed|nothing special|nothing to write home|underwhelm\w*|mediocre|subpar|sub-par|\bmeh\b|hoped for better|expected better|expected more|should be (?:much )?better|not (?:very|that|all that) good|was not good|wasn't good|isn't good|not worth|not great|just ok\b|just okay\b|only ok\b|pretty average|rather average|so-so|unimpressed|not a fan|i'll pass|skip this)"
    if re.search(strong, t):
        return 0
    mild = len(re.findall(r"\b(?:ok|okay|average|decent|alright)\b", t))
    neg = len(re.findall(r"\b(?:disappoint\w*|expensive|pricey|overpriced|bland|dry|slow|rude|greasy|soggy|burnt|forgot|waited|wrong)\b", t))
    if mild >= 1 and neg >= 2 and re.search(r"\bbut\b|\bthough\b|\bhowever\b|for the price|for what", t):
        return 0
    return -1

def lf_pos_short_superlative(text):
    import re
    t = text.strip().lower()
    if len(t) > 320:
        return -1
    neg = r"\b(?:not|never|worst|bad|rude|disappoint\w*|average|mediocre|ok|okay|meh|expensive|slow|dirty|bland|overpriced?|underwhelm\w*)\b|\bbut\b|\bhowever\b|\bno\b|n't"
    if re.search(neg, t):
        return -1
    pos = r"(best|love[ds]?|amazing|awesome|favorite|favourite|perfect|delicious|excellent|wonderful|fantastic|great|yum|superb|top notch|must try|highly recommend|will be back|hands down)"
    hits = re.findall(pos, t)
    if hits and ("!" in t or len(t) < 120):
        return 1
    return -1

def lf_neg_service_narrative(text):
    import re
    t = text.lower()
    ind = len(re.findall(r"\b(?:told|asked|minutes|manager|wait\w*|hostess|cashier|server|waiter|waitress|charged|bill|refund|spoke|call(?:ed)?|employee|staff)\b", t))
    neg = len(re.findall(r"\b(?:rude|attitude|worst|horrible|terrible|awful|disappoint\w*|unacceptable|ignored|yelled|argued|refused|ridiculous|incompetent|unprofessional|condescending|disrespect|lied|scam|joke)\b", t))
    if neg >= 1 and ind >= 2:
        return 0
    return -1

def lf_pos_tail_glow(text):
    import re
    t = text.lower()
    if len(t) < 120:
        return -1
    final = t[-150:]
    final_neg = r"\b(?:won'?t|will not|would not|wouldn'?t|not|never)\s+(?:be\s+)?(?:coming|going|returning|back)\b|\b(?:avoid|skip)\s+(?:this|the)\s+(?:location|place|restaurant|spot)\b|\b(?:another|different|some\s+other)\s+(?:place|restaurant|spot|location)\b|\b(?:last choice|no thanks|never again|not worth)\b|\b(?:which|that|it)\s+(?:was|were|is|are)\s+not\b|\bnot\s+(?:good|great|perfect|special|worth|impressed|as)\b|\b(?:was|is|were|are)\s+not\s+(?:good|great|perfect|special|worth|impressed|as|what)\b"
    if re.search(final_neg, final):
        return -1
    pos_w = r"\b(?:great|good|delicious|amazing|awesome|excellent|friendly|love[ds]?|loving|best|favorite|favourite|perfect|perfectly|tasty|wonderful|fantastic|recommend\w*|fresh|cozy|clean|fun|nice|pleasant|attentive|generous|yum\w*|glad|happy|definitely|worth|superb|phenomenal|stellar)\b"
    neg_w = r"\b(?:rude|worst|horrible|terrible|awful|disappoint\w*|bland|dry|overpriced|slow|dirty|mediocre|underwhelm\w*|meh|unacceptable|stale|soggy|incompetent|ignored|bad|poor|not that good|not good|not special|not worth|expensiv\w*|never (?:receive|return|come back|go back|be back))\b"
    pre = re.compile(r"(?:\bnot\b|\bno\b|\bnever\b|n't\b|\bnothing\b|\bhardly\b|\bbarely\b)[^.!?]{0,22}$")
    cut = int(len(t) * 0.6)
    head = t[:cut]
    tail = t[cut:]
    hp = 0
    for m in re.finditer(pos_w, head):
        if not pre.search(head[max(0, m.start() - 28):m.start()]):
            hp += 1
    tp = 0
    for m in re.finditer(pos_w, tail):
        if not pre.search(tail[max(0, m.start() - 28):m.start()]):
            tp += 1
    hn = len(re.findall(neg_w, head))
    tn = len(re.findall(neg_w, tail))
    score = (tp * 3 + hp) - (tn * 3 + hn)
    if tp >= 1 and score >= 4 and (tp + hp) >= 2:
        if tn >= 1 and (tn + hn) >= tp:
            return -1
        if re.search(r"\b(?:unfortunately|but|however|yet|though)\b[^.!?]{0,40}\b(?:not|no|never|n't)\b", tail):
            return -1
        return 1
    return -1

def lf_neg_tail_contrast(text):
    import re
    t = text.lower()
    if len(t) < 150:
        return -1
    neg = r"\b(?:disappoint\w*|worst|horrible|terrible|awful|rude|bland|dry|stale|soggy|overpriced|underwhelm\w*|mediocre|dirty|slow|ignored|unfriendly|greasy|burnt|unacceptable|waste|refund|ripoff|poor|bad|sad|frustrat\w*|inconsistent|mistake\w*)\b"
    pos = r"\b(?:great|good|delicious|amazing|excellent|friendly|love[ds]?|best|awesome|perfect|favorite|tasty|wonderful|fantastic|recommend\w*|fresh|nice|fun|pleasant|attentive|happy|worth)\b"
    m = -1
    for cue in [r"\bbut\b", r"\bhowever\b", r"\bunfortunately\b", r"\bthough\b", r"\balthough\b", r"sad to say", r"bottom line", r"in the end", r"\boverall\b", r"final notice"]:
        for mm in re.finditer(cue, t):
            if mm.start() > m:
                m = mm.start()
    if m > len(t) * 0.25:
        focus = t[m:]
    else:
        focus = t[int(len(t) * 0.65):]
    hn = len(re.findall(neg, t))
    hp = len(re.findall(pos, t))
    fn = len(re.findall(neg, focus))
    fp = len(re.findall(pos, focus))
    score = (fn * 3 + hn) - (fp * 3 + hp)
    if fn >= 1 and score >= 3 and (fn + hn) >= 3:
        return 0
    return -1



def lf_neg_final_verdict_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 120:
        return -1
    tail = t[-max(200, int(len(t) * 0.35)):]
    scan = tail
    scan = re.sub(r"\b(?:will|would|can|could|do|does|did)\s+not\s+(?:be\s+)?(?:disappointed|underwhelmed)\b", ' ', scan)
    scan = re.sub(r"\b(?:won'?t|wouldn'?t|can'?t|cannot|never|not)\s+(?:be\s+)?(?:disappointed|underwhelmed)\b", ' ', scan)
    scan = re.sub(r"\bnever\s+(?:hesitate|fail)\s+to\s+(?:recommend|return|come back|go)\b", ' ', scan)
    scan = re.sub(r"\b(?:won'?t|wouldn'?t|will not|would not)\s+(?:hesitate|fail)\s+to\s+(?:recommend|return|come back|go)\b", ' ', scan)
    scan = re.sub(r"\b(?:can'?t|cannot|can not)\s+say\s+enough\s+good\b", ' ', scan)
    neg_pats = [r"\bnever\b[^.!?]{0,45}\b(?:back|return|again|recommend|go)\b", r"\bwon't\b[^.!?]{0,45}\b(?:back|return|again|recommend|go)\b", r"\bwill not\b[^.!?]{0,45}\b(?:back|return|again|recommend|go)\b", r"\bnot (?:coming|going) back\b", r"\bnot worth\b", r"\bsave (?:your|my) money\b", r"\bwaste of (?:money|time)\b", r"\bdon'?t (?:bother|waste|go)\b", r"\bwould(?:n't| not) recommend\b", r"\bskip (?:this|it)\b", r"\bavoid (?:this|it|the)\b", r"\bdisappoint(?:ed|ing|ment)\b", r"\bunderwhelm(?:ed|ing)\b", r"\bnot impressed\b", r"\bnothing special\b", r"\bno thanks\b", r"\bnever again\b"]
    neg = 0
    for p in neg_pats:
        if re.search(p, scan):
            neg += 1
    pos_pats = [r"\bgood\b", r"\bgreat\b", r"\blove\b", r"\bloved\b", r"\bdelicious\b", r"\bfriendly\b", r"\bamazing\b", r"\bawesome\b", r"\bexcellent\b", r"\benjoyed\b", r"\bperfect\b", r"\bbest\b", r"\bnice\b"]
    pos = 0
    for p in pos_pats:
        if re.search(p, scan):
            pos += 1
    if neg >= 2 and neg >= pos:
        return 0
    if neg >= 1 and pos <= 1:
        return 0
    if neg >= 1 and re.search(r"\b(?:will|would|going|come|be)\b[^.!?]{0,20}\bnot\b|\bnever\b", scan) and pos <= 2:
        return 0
    return -1

def lf_neg_escalation_complaint_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 90:
        return -1
    ctx = 0
    for p in [r"\b(?:customer )?service\b", r"\bmanager\b", r"\bemployee\b", r"\bstaff\b", r"\bappointment\b", r"\bcalled\b", r"\btold\b", r"\basked\b", r"\bcompany\b", r"\bcustomer\b"]:
        if re.search(p, t):
            ctx += 1
    neg_terms = [r"\brude\b", r"\bunprofessional\b", r"\bignored\b", r"\bunhelpful\b", r"\battitude\b", r"\bno (?:one|response|call|help)\b", r"\bnever (?:got|received|responded|called|helped)\b", r"\bforgot\b", r"\bovercharg(?:ed|ing)\b", r"\bwrong\b", r"\bhung up\b", r"\bwaited\b", r"\bwaiting\b", r"\bnot helpful\b", r"\bwouldn'?t help\b", r"\bdidn'?t (?:help|call|respond|show|care)\b", r"\bwaste of time\b", r"\bcomplaint\b", r"\brefund\b", r"\bnot (?:return|coming back|going back)\b", r"\bwill not\b", r"\bwon'?t\b"]
    neg = 0
    for p in neg_terms:
        if re.search(p, t):
            neg += 1
    generic = 0
    for p in [r"\btold\b", r"\bsaid\b", r"\basked\b", r"\bcalled\b"]:
        if re.search(p, t):
            generic += 1
    pos_terms = [r"\bfriendly\b", r"\bhelpful\b", r"\bpolite\b", r"\bprofessional\b", r"\bgreat service\b", r"\bgood service\b", r"\bquick\b", r"\bfast\b", r"\battentive\b", r"\bwelcoming\b", r"\bexcellent service\b", r"\bamazing\b"]
    pos = 0
    for p in pos_terms:
        if re.search(p, t):
            pos += 1
    score = neg * 2 + generic * 0.4 - pos * 1.5
    if ctx >= 2 and neg >= 2 and score >= 2.5:
        return 0
    if ctx >= 2 and re.search(r"\b(?:rude|unprofessional|hung up|no response|never got|ignored)\b", t) and pos <= 1:
        return 0
    return -1

def lf_pos_food_service_value_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 10:
        return -1
    pos_pats = [r"\bgood (?:food|service|prices?|value|decor|atmosphere|experience|time|place|spot|restaurant|meal|coffee|beer|sushi|pizza)\b", r"\bgreat (?:food|service|prices?|value|decor|atmosphere|experience|place|spot|restaurant|meal)\b", r"\bfriendly (?:service|staff|people|employees)\b", r"\bfair prices?\b", r"\baffordable\b", r"\breasonable prices?\b", r"\bdelicious\b", r"\bfresh\b", r"\bquick\b", r"\bfast\b", r"\bwill definitely (?:come back|return|be back)\b", r"\bdefinitely (?:come back|return|be back)\b", r"\bhighly recommend\b", r"\brecommend\b", r"\blove this place\b", r"\bnew favorite\b", r"\benjoyed\b", r"\bgreat experience\b", r"\bnice decor\b", r"\bgood vibes?\b"]
    neg_pats = [r"\bbad\b", r"\brude\b", r"\bslow\b", r"\bdirty\b", r"\boverpriced\b", r"\bdisappointed\b", r"\bhorrible\b", r"\bterrible\b", r"\bawful\b", r"\bworst\b", r"\bnever\b", r"\bwon'?t\b", r"\bnot worth\b", r"\bwaiting\b", r"\bwaited\b", r"\bnot good\b"]
    pos = 0
    for p in pos_pats:
        if re.search(p, t):
            pos += 1
    neg = 0
    for p in neg_pats:
        if re.search(p, t):
            neg += 1
    if pos >= 2 and pos >= neg + 2:
        return 1
    if len(t) <= 140 and pos >= 1 and neg == 0 and re.search(r"\b(?:good|great|delicious|friendly|nice|fresh)\b", t):
        return 1
    if re.search(r"\b(?:highly recommend|will definitely (?:come back|return|be back)|new favorite|love this place)\b", t) and neg == 0:
        return 1
    return -1



def lf_neg_comparison_diminish_lex(text):
    t = text.lower()
    cmp = ["better", "cheaper", "half the cost", "half the price", "elsewhere", "rather go", "much rather", "at home", "my backyard", "could have", "overrated", "hype", "not worth the price", "not worth the money", "for the price", "for what you pay", "rip off", "rip-off", "overpriced", "too expensive", "bland", "boring", "generic", "nothing special", "average at best", "whatever", "underwhelm", "not impressed", "no flavor", "no taste", "tasted like"]
    mild = ["n't", "not ", "nothing", "barely", "just ", "only ", "expected more", "expected better", "small portion", "tiny"]
    posi = ["good", "great", "love", "delicious", "amazing", "excellent", "nice", "best", "fresh", "recommend"]
    c = 0
    for w in cmp:
        c += t.count(w)
    m = 0
    for w in mild:
        m += t.count(w)
    p = 0
    for w in posi:
        p += t.count(w)
    if c >= 2 and (c + m) >= p + 2:
        return 0
    return -1

def lf_neg_coupon_friction_lex(text):
    t = text.lower()
    friction = ["groupon", "coupon", "voucher", "deal", "expired", "closed", "out of", "ran out", "no longer", "unavailable", "refund", "still in business", "waited", "wait ", "minutes", "told us", "told me", "asked", "called", "never came", "never got", "ignored", "forgot", "manager"]
    neg = ["n't", "not ", "never", "nothing", "bad", "rude", "terrible", "unhappy", "sorry", "poor", "problem", "wrong"]
    pos = ["good", "great", "nice", "love", "amazing", "excellent", "friendly", "delicious", "happy", "recommend", "perfect"]
    f = 0
    for w in friction:
        if w in t:
            f += 1
    sc = 0
    for w in neg:
        sc += t.count(w)
    for w in pos:
        sc -= t.count(w)
    if f >= 3 and sc >= 2:
        return 0
    return -1

def lf_pos_unqualified_praise_pattern(text):
    t = text.lower()
    phrases = ["never had anything less than", "never had a bad", "never had any bad", "never been disappointed", "never disappointed", "never let me down", "nothing to complain", "no complaints", "can't complain", "cannot complain", "not disappointed", "wasn't disappointed", "never had a problem", "never had an issue", "no issues", "never fails", "never fail", "always consistent", "never wrong", "zero complaints", "never had one bad"]
    guard = ["never got", "never came", "never again", "never received", "not coming back", "won't be back", "will not be back", "wouldn't go back", "rude", "terrible", "awful", "horrible", "disgusting", "refund", "spoke to the manager", "health"]
    praise = ["good", "great", "excellent", "exceptional", "perfect", "amazing", "awesome", "best", "love", "friendly", "delicious", "happy", "wonderful", "fantastic", "superb", "impeccable", "consistent"]
    for g in guard:
        if g in t:
            return -1
    p = 0
    for s in phrases:
        if s in t:
            p += 1
    q = 0
    for w in praise:
        if w in t:
            q += 1
    if p >= 1 and q >= 1:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_mild_underwhelm, lf_pos_short_superlative, lf_neg_service_narrative, lf_pos_tail_glow, lf_neg_tail_contrast, lf_neg_final_verdict_lex, lf_neg_escalation_complaint_lex, lf_pos_food_service_value_lex, lf_neg_comparison_diminish_lex, lf_neg_coupon_friction_lex, lf_pos_unqualified_praise_pattern]
