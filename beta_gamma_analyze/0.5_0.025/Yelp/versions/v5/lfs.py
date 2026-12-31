"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re
    text = text.lower().replace("’", "'")
    if re.search(r"(won'?t be (?:back|coming|returning)|will not be back|won'?t (?:come|return|go) (?:back|again)?|wouldn'?t (?:go back|return)|never again|never coming back|not coming back|don'?t think i'?ll be|disappointed|terrible|horrible|awful|worst|sucks|not worth|waste of|stay away|steer clear|missed the boat|took away (?:one|a|\d) stars?|less than great|should have stopp|cannot deliver|not so great|not the best)", text):
        return ABSTAIN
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
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "bad", "poor", "expensive", "frustrat", "weird", "complaint", "slow", "dirty", "unfriendly", "wrong", "waited", "waiting", "long wait", "not greeted", "no one", "wished", "problem", "issue", "too much"]
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(?:\b(?:not|no|never|hardly|barely|isn't|wasn't|didn't|doesn't|don't|can't|cannot)\b(?:\s+\w+){0,2}\s*$)", pre):
                continue
            pos_hits += 1
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    tail = t[int(len(t) * 0.62):]
    tp = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 18):m.start()]
            if re.search(r"(?:\b(?:not|no|never|hardly|barely|isn't|wasn't|didn't|doesn't|don't|can't|cannot)\b(?:\s+\w+){0,2}\s*$)", pre):
                continue
            tp += 1
    tn = 0
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5:
        final = t[-240:]
        if re.search(r"\b(?:bad|poor|worst|terrible|awful|rude|disgust|disappoint|frustrat|weird|expensive|overpriced|not worth|never again|no one|not greeted|wished|should have|too much|problem|issue|wait|slow|dirty|unfriendly|wrong)\b", final):
            return -1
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



def lf_neg_mediocrity_phrase(text):
    t = text.lower()
    strong = ["not impressed", "less than impressed", "nothing special", "underwhelming", "mediocre", " meh", "not worth", "overpriced", "over-priced", "expected better", "hoped for better", "expected more", "not that good", "not very good", "wasn't very good", "wasn't great", "was not great", "isn't great", "fell short", "not up to par", "not what i expected", "disappointing", "disappointed with", "disappointed in", "was disappointed", "am disappointed", "so disappointed", "really disappointed", "very disappointed", "left disappointed", "nothing to write home about", "won't be back", "not coming back", "just ok", "just okay", "only ok", "only okay", "so-so", "not a fan", "lacked flavor", "need to step it up"]
    weak = ["was ok", "was okay", "is ok", "is okay", "could be better", "should be better", "not the best", "not as good", "not my favorite", "nothing fancy", "not great", "ok but", "okay but", "ok, but", "okay, but"]
    s = 0
    for p in strong:
        if p in t:
            s += 1
    if s >= 1:
        return 0
    w = 0
    for p in weak:
        if p in t:
            w += 1
    if w >= 2:
        return 0
    return -1

def lf_pos_short_enthusiasm(text):
    import re
    t = text.lower()
    if len(text) > 420:
        return -1
    if re.search(r"n't\b|\bnot\b|\bnever\b|\bno\b", t):
        return -1
    if re.search(r"\b(but|however|though|disappoint\w*|rude|slow|worst|terrible|awful|horrible|waste|overpriced|dirty|bland|meh|ok|okay|mediocre|wish|problem|wrong|expensive)\b", t):
        return -1
    strong = ["best", "amazing", "awesome", "delicious", "perfect", "wonderful", "fantastic", "excellent", "favorite", "love", "loved", "great", "highly recommend", "must try", "blown away", "phenomenal", "fabulous", "obsessed", "gem", "yum", "the bomb"]
    weak = ["good", "nice", "friendly", "fresh", "tasty", "recommend", "worth", "happy", "enjoyed", "cozy", "attentive", "generous", "flavorful", "fun", "cute", "clean", "solid", "decent"]
    s = 0
    for x in strong:
        s += t.count(x)
    w = 0
    for x in weak:
        w += t.count(x)
    score = 2 * s + w
    if "!" in text:
        score += 1
    thresh = 2 if len(text) <= 260 else 3
    if s >= 1 and score >= thresh:
        return 1
    return -1

def lf_neg_structural_complaint(text):
    t = text.lower()
    if len(text) < 420:
        return -1
    cues = ["told", "asked", "minutes", "waited", "waiting", "manager", "charged", "overcharged", "bill", "called", "reservation", "refund", "never came", "no one", "had to", "attitude", "forgot", "another server", "our server"]
    c = 0
    for w in cues:
        if w in t:
            c += 1
    strong = ["terrible", "horrible", "awful", "worst", "rude", "refused", "unprofessional", "never again", "not worth", "ignored", "wrong order", "unacceptable", "ridiculous", "bad service", "bad experience", "poor service", "was bad", "is bad", "got our order wrong", "overcharged us"]
    s = 0
    for w in strong:
        if w in t:
            s += 1
    if s < 1:
        return -1
    if c >= 3 or (c >= 2 and s >= 2):
        if "?" in text or " but " in t or "$" in text or "minutes" in t:
            return 0
    return -1

def lf_pos_contrast_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    poss = ['great', 'excellent', 'amazing', 'awesome', 'delicious', 'tasty', 'loved it', 'love', 'friendly', 'perfect', 'wonderful', 'fantastic', 'best', 'fresh', 'flavorful', 'highly recommend', 'favorite', 'cozy', 'attentive', 'generous', 'yummy', 'enjoyed', 'worth it', 'good', 'nice', 'happy', 'satisfied', 'gem', 'must try', 'will be back', 'be back', 'definitely', 'coming back', 'looking forward', 'blown away', 'pleasantly surprised', 'delightful', 'phenomenal', 'fabulous', 'a treat', "can't wait", 'new favorite', 'top notch', 'on point']
    negs = ['disappointed', 'disappointing', 'rude', 'slow', 'awful', 'terrible', 'horrible', 'worst', 'overpriced', 'bland', 'dirty', 'ignored', 'not worth', 'waste', 'never again', 'unfriendly', 'inconsistent', 'waited', 'cold', 'expensive', 'mediocre', 'meh', 'soggy', 'stale', 'mistake', 'unprofessional', 'refused', 'wrong order', 'too long', 'not good', 'not great', 'dissatisfied', 'battle', 'nightmare', 'bad day', 'not happy', 'rip off', 'ripoff', 'killed it for me']
    nguard = r"\b(?:not|never|no|hardly|isn'?t|wasn'?t|aren'?t|weren'?t|don'?t|didn'?t|doesn'?t|won'?t|can'?t|couldn'?t)\b(?:\s+\w+){0,2}\s*$"
    if re.search(r"(won'?t be (?:back|returning|coming|renting|going)|will not be back|never again|never coming back|not coming back|stay away|steer clear|not worth|waste of|save your|different story|killed it for me|battle over|get me out of|didn'?t like|look elsewhere|food poisoning|worse than|dissatisfied)", t):
        return -1
    ps = 0
    for w in poss:
        for m in re.finditer(re.escape(w), t):
            pre = t[max(0, m.start() - 22):m.start()]
            if re.search(nguard, pre):
                continue
            ps += 1
    ns = 0
    for w in negs:
        ns += t.count(w)
    marks = [' but ', ' but,', ' however', ' though ', ' although', ' unfortunately', ' sadly', 'overall', 'bottom line']
    idx = -1
    for mk in marks:
        p0 = t.rfind(mk)
        if p0 > idx:
            idx = p0
    if idx < 0 or idx < len(t) * 0.2:
        idx = int(len(t) * 0.6)
    tail = t[idx:]
    tp = 0
    for w in poss:
        for m in re.finditer(re.escape(w), tail):
            pre = tail[max(0, m.start() - 22):m.start()]
            if re.search(nguard, pre):
                continue
            tp += 1
    tn = 0
    for w in negs:
        tn += tail.count(w)
    pw = ps + 2 * tp
    nw = ns + 2 * tn
    if re.search(r"(?:service|food|place|staff)\s+(?:was|is|were)?\s*(?:great|good|nice|amazing)\s+(?:until|but)\b", t) and not re.search(r"(highly recommend|will be back|coming back|loved it|love this|new favorite|must try|worth checking out|definitely worth|look forward)", t):
        return -1
    if tp >= 1 and pw >= 4 and pw - nw >= 3 and tn <= tp:
        return 1
    return -1



def lf_neg_numeric_grievance_struct(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 250:
        return -1
    num_money = len(re.findall(r"\$\s?\d+", t))
    num_time = len(re.findall(r"\b\d{1,3}\s*(min|mins|minutes|hour|hours|days|weeks|months|miles|k)\b", t))
    num_other = len(re.findall(r"\b\d{2,}\b", t))
    neg = [
        r"\bwaited\b", r"\bwait(ing)? (was|over|for|time)\b",
        r"\bcharg(e|es|ed|ing)\b", r"\btold (me|us)\b", r"\basked (me|us)\b",
        r"\bnever (called|got|came|received|answered)\b",
        r"\bstill (not|no|waiting)\b", r"\bwrong\b", r"\bmistake\b",
        r"\brude\b", r"\bunprofessional\b", r"\bignored\b", r"\brefused\b",
        r"\bupsell\w*\b", r"\bhidden (fee|fees|charge|charges)\b",
        r"\bmisleading\b", r"\brun around\b", r"\bgave up\b",
        r"\bwaste\b", r"\bnot worth\b", r"\bproblem\b", r"\bissue\b",
        r"\bterrible\b", r"\bhorrible\b", r"\bawful\b", r"\bbad\b", r"\bpoor\b"
    ]
    pos = [
        r"\bgreat\b", r"\bfriendly\b", r"\bdelicious\b", r"\bamazing\b",
        r"\bawesome\b", r"\bexcellent\b", r"\bwonderful\b",
        r"\bperfect\b", r"\bworth every penny\b", r"\blove(d)?\b"
    ]
    n_neg = 0
    for p in neg:
        if re.search(p, t):
            n_neg += 1
    n_pos = 0
    for p in pos:
        if re.search(p, t):
            n_pos += 1
    num_hits = 0
    if num_money >= 1:
        num_hits += 1
    if num_time >= 2:
        num_hits += 1
    if num_other >= 2:
        num_hits += 1
    if num_hits < 1:
        return -1
    first = 0
    if re.search(r"\bi\b|\bmy\b|\bwe\b|\bour\b", t):
        first = 1
    score = n_neg + num_hits + first - 1.5 * n_pos
    if n_neg >= 2 and n_neg - n_pos >= 2 and score >= 3.0:
        return 0
    return -1

def lf_neg_service_narrative_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 180:
        return -1
    svc = [
        r"\bcustomer service\b", r"\bservice (department|manager|was|is)\b",
        r"\bthe manager\b", r"\bmanager (was|at|told|said|refused|did)\b",
        r"\bstaff (was|were|member|members)\b", r"\bcashier\b",
        r"\bwaiter\b", r"\bwaitress\b", r"\bserver\b", r"\breceptionist\b",
        r"\bscheduling\b", r"\bappointment\b", r"\bemployees?\b"
    ]
    neg = [
        r"\btold (me|us)\b", r"\basked (me|us)\b", r"\bsaid (that|they|he|she)\b",
        r"\brude\b", r"\bunhelpful\b", r"\bnot helpful\b", r"\bno apology\b",
        r"\bnever (called|got|received|fixed|answered|responded)\b",
        r"\bignored\b", r"\brefused\b", r"\bargued\b", r"\battitude\b",
        r"\bhung up\b", r"\bmistake\b", r"\bwrong\b", r"\bcharged (me|us)\b",
        r"\bupsell\w*\b", r"\bwaited\b", r"\bwait(ing)? (was|over|for)\b",
        r"\b\d{1,3} ?(min|mins|minutes|hours?)\b", r"\bslow\b",
        r"\bcouldn'?t care less\b", r"\bunprofessional\b", r"\bgave up\b",
        r"\bno one (answered|helped|called)\b", r"\bdisorganized\b", r"\bclueless\b"
    ]
    pos = [
        r"\bgreat\b", r"\bfriendly\b", r"\bdelicious\b", r"\bamazing\b",
        r"\bawesome\b", r"\bexcellent\b", r"\bhelpful\b", r"\bwonderful\b",
        r"\bperfect\b", r"\bkind\b", r"\blove(d)?\b"
    ]
    n_svc = 0
    for p in svc:
        if re.search(p, t):
            n_svc += 1
    n_neg = 0
    for p in neg:
        if re.search(p, t):
            n_neg += 1
    n_pos = 0
    for p in pos:
        if re.search(p, t):
            n_pos += 1
    if n_svc < 1 or n_neg < 2:
        return -1
    if n_neg - n_pos >= 2:
        return 0
    return -1

def lf_neg_tail_verdict_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 150:
        return -1
    neg = [
        r"\bnever (return|coming back|go back|coming here|again)\b",
        r"\bwill not (return|be back|come back|go back)\b",
        r"\bwon'?t (be back|return|come back|go back)\b",
        r"\bnot worth\b",
        r"\bwaste of (money|time)\b",
        r"\brip[- ]?off\b",
        r"\bgo elsewhere\b",
        r"\blook elsewhere\b",
        r"\bavoid (this|that|here|it)\b",
        r"\bsave your (money|time)\b",
        r"\b(would not|wouldn'?t|do not|don'?t) recommend\b",
        r"\bso much for\b",
        r"\bno thanks\b",
        r"\bterrible\b",
        r"\bawful\b",
        r"\bhorrible\b",
        r"\bworst\b",
        r"\brude\b",
        r"\bunprofessional\b",
        r"\bdisgusting\b",
        r"\bshady\b",
        r"\bnot good\b",
        r"\b(bad|poor|terrible|awful|horrible|slow) (service|customer service|experience)\b",
        r"\bnever again\b",
        r"\blast time\b"
    ]
    pos = [
        r"\bdelicious\b", r"\bgreat\b", r"\bamazing\b", r"\bexcellent\b",
        r"\bawesome\b", r"\bfantastic\b", r"\bbest\b", r"\bwonderful\b",
        r"\bfriendly\b", r"\blove(d)?\b"
    ]
    tail = t[int(len(t) * 0.62):]
    n_all = 0
    for p in neg:
        if re.search(p, t):
            n_all += 1
    n_tail = 0
    for p in neg:
        if re.search(p, tail):
            n_tail += 1
    p_all = 0
    for p in pos:
        if re.search(p, t):
            p_all += 1
    p_tail = 0
    for p in pos:
        if re.search(p, tail):
            p_tail += 1
    if n_all < 2 or n_tail < 1:
        return -1
    score = n_all + 2 * n_tail - (p_all + 1.5 * p_tail)
    if score >= 2.5:
        return 0
    return -1

def lf_neg_price_value_lex(text):
    import re
    if not isinstance(text, str):
        return -1
    t = text.lower()
    if len(t) < 120:
        return -1
    price = [
        r"\bprices?\b", r"\bpriced\b", r"\bcharg(e|es|ed|ing)\b",
        r"\bpaid\b", r"\bpay\b", r"\bmoney\b", r"\$\s?\d+",
        r"\bcost(s)?\b", r"\bbill\b", r"\bexpensive\b",
        r"\bovercharg\w*\b", r"\bfees?\b"
    ]
    neg = [
        r"\bnot worth\b", r"\bwaste of (money|cash)\b", r"\brip[- ]?off\b",
        r"\bripoff\b", r"\btoo (expensive|much|high)\b",
        r"\bway too (much|expensive|high)\b", r"\bhighway robbery\b",
        r"\bgouging\b", r"\bsave your money\b",
        r"\bmore than (it'?s|it is) worth\b", r"\bcheaper elsewhere\b",
        r"\bfeel (robbed|ripped)\b", r"\bpretty steep\b", r"\bnot worth the\b",
        r"\bpricey\b"
    ]
    pos = [
        r"\bworth every penny\b", r"\bwell worth\b", r"\bgood deal\b",
        r"\bgreat (price|prices|value|deal)\b",
        r"\bprices? (were|was|are|is) (great|good|awesome|reasonable|fair|cheap|low)\b",
        r"\baffordable\b", r"\breasonable\b", r"\bbargain\b",
        r"\bcheap\b", r"\binexpensive\b"
    ]
    strong = [
        r"\bnot worth\b", r"\brip[- ]?off\b", r"\bripoff\b",
        r"\bwaste of (money|cash)\b", r"\bgouging\b", r"\bhighway robbery\b",
        r"\bway too (much|expensive|high)\b"
    ]
    n_price = 0
    for p in price:
        if re.search(p, t):
            n_price += 1
    if n_price < 1:
        return -1
    n_neg = 0
    for p in neg:
        if re.search(p, t):
            n_neg += 1
    n_pos = 0
    for p in pos:
        if re.search(p, t):
            n_pos += 1
    if n_neg < 1 or n_neg - n_pos < 1:
        return -1
    has_strong = False
    for p in strong:
        if re.search(p, t):
            has_strong = True
            break
    if has_strong or n_neg >= 2:
        return 0
    return -1



def lf_neg_order_food_fail(text):
    import re
    t = text.lower()
    pats = [r"wrong order", r"order (?:was|is|came) (?:wrong|incorrect|messed|missing)", r"got (?:my|our|the) order wrong", r"messed up (?:my|our|the) order", r"never got (?:my|our|the)", r"forgot (?:about )?(?:my|our|the) (?:order|food|drink|sides?)", r"missing (?:the|my|our|a|an|from|out of)", r"(?:was|were) (?:ice )?cold\b", r"(?:was|were) (?:bland|dry|tasteless|soggy|burnt|undercooked|overcooked|raw)\b", r"took (?:forever|so long|for ?ever|over \d+ ?minutes|too long)", r"wait(?:ed|ing)? (?:for )?(?:\d+|ten|fifteen|twenty|thirty|forty|an hour|so long|forever|too long)", r"never (?:came|arrived|showed up)", r"had to (?:ask|remind)(?: again| twice| them| for)", r"had to (?:send|take) (?:it|the \w+) back", r"sent (?:it|the \w+) back"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 0
    if hits == 1 and re.search(r"\b(?:not|never|won't|will not|nothing|no)\b", t):
        return 0
    return -1

def lf_neg_service_escalation(text):
    import re
    t = text.lower()
    strong = [r"\brude\b", r"\bignored\b", r"\brefused\b", r"\bunhelpful\b", r"\bnot helpful\b", r"\battitude\b", r"\bhung up\b", r"\byelled\b", r"\bshut down\b", r"\bunprofessional\b", r"\bdisrespect", r"\bpathetic\b", r"\bnever (?:called back|got back|answered|received)\b", r"\bhad no (?:idea|clue)\b"]
    context = [r"\bmanager\b", r"\bcustomer service\b", r"\btold (?:me|us)\b", r"\basked (?:me|us)\b", r"\bwait(?:ed|ing)?\b", r"\bminutes\b", r"\bwrong\b", r"\bforgot\b", r"\bcomplaint\b", r"\bhad to (?:ask|wait|call|go back)\b", r"\breturn(?:ed|ing)?\b", r"\bexchange\b"]
    negw = [r"\bbad\b", r"\bworst\b", r"\bhorrible\b", r"\bterrible\b", r"\bawful\b", r"\bfrustrat", r"\bupset\b", r"\bwaste\b", r"\bloss of\b", r"\bnever again\b", r"\bwill not\b", r"\bwon't\b", r"\bnot\b", r"\bnothing\b", r"\bno\b"]
    posw = [r"\bgreat\b", r"\bexcellent\b", r"\bamazing\b", r"\bawesome\b", r"\blove\b", r"\bdelicious\b", r"\bfriendly\b", r"\bperfect\b", r"\bwonderful\b", r"\bhelpful\b", r"\bfantastic\b"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    c = 0
    for p in context:
        if re.search(p, t):
            c += 1
    ng = 0
    for p in negw:
        if re.search(p, t):
            ng += 1
    ps = 0
    for p in posw:
        if re.search(p, t):
            ps += 1
    if s >= 2 and ng >= 1 and (s + c + ng) >= ps + 2:
        return 0
    if s >= 1 and c >= 2 and ng >= 1 and (s + c + ng) >= ps + 2:
        return 0
    return -1

def lf_pos_recommend_return(text):
    import re
    t = text.lower()
    if re.search(r"(?:don't|do not|wouldn't|would not|won't|will not|not|cannot|can't)\b[^.]{0,25}recommend", t):
        return -1
    rec = [r"would (?:definitely )?recommend", r"definitely recommend", r"recommend (?:this|it|them|the place)", r"worth (?:every penny|the wait|it|a try|a visit)", r"outweighed", r"never disappoints", r"never fails", r"new favorite", r"my favorite", r"best (?:i've|i have|in the|around)", r"will definitely be back", r"definitely coming back", r"will be returning"]
    ret = [r"\bwill be back\b", r"\bcome back\b", r"\bcoming back\b", r"\bgoing back\b", r"\bgo back\b", r"\bvisit again\b", r"\breturn\b"]
    nneg = [r"\bworst\b", r"\bhorrible\b", r"\bterrible\b", r"\bawful\b", r"\brude\b", r"\bnever (?:again|going back|coming back)\b", r"\bnot worth\b", r"\bwaste of\b", r"\bwon't be back\b", r"\bwill not be back\b", r"\bnot coming back\b", r"\bnot recommend\b", r"(?:wouldn't|would not|won't|will not|not) (?:go|come|be) back", r"(?:wouldn't|would not|won't|will not) (?:return|be returning)"]
    posw = [r"\bgreat\b", r"\bexcellent\b", r"\bamazing\b", r"\bawesome\b", r"\blove\b", r"\bdelicious\b", r"\bfriendly\b", r"\bfantastic\b", r"\bwonderful\b", r"\bperfect\b", r"\bgood\b"]
    rc = 0
    for p in rec:
        if re.search(p, t):
            rc += 1
    rt = 0
    for p in ret:
        if re.search(p, t):
            rt += 1
    nn = 0
    for p in nneg:
        if re.search(p, t):
            nn += 1
    ps = 0
    for p in posw:
        if re.search(p, t):
            ps += 1
    if nn >= 1:
        return -1
    if rc >= 1:
        return 1
    if rt >= 1 and ps >= 3:
        return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_mediocrity_phrase, lf_pos_short_enthusiasm, lf_neg_structural_complaint, lf_pos_contrast_lexicon, lf_neg_numeric_grievance_struct, lf_neg_service_narrative_lex, lf_neg_tail_verdict_lex, lf_neg_price_value_lex, lf_neg_order_food_fail, lf_neg_service_escalation, lf_pos_recommend_return]
