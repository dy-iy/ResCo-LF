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
    if re.search(r"\b(?:0|zero|1|one|2|two)\s*-?\s*stars?\b|-\s*\d+\s*stars?\b", t):
        return -1
    if re.match(r"\s*[^a-z]{0,4}(?:disgusting|worst|terrible|awful|horrible|rude|inedible|bland|gross|nasty|bad)\b", t):
        return -1
    for m in re.finditer(r"\b(?:avoid|skip)\s+(?:this|that)\b", t):
        pre = t[max(0, m.start() - 25):m.start()]
        if not re.search(r"\b(?:don'?t|do not|never|not)\s+(?:\w+\s+){0,2}$", pre):
            return -1
    if re.search(r"(?:never again|never coming back|won'?t be (?:back|returning)|would not (?:go back|return)|wouldn'?t go back|do not recommend|don'?t recommend|can'?t recommend|not worth|stay away|steer clear)", t):
        return -1
    if re.search(r"(?:can'?t|couldn'?t|cannot)\s+say anything nice|nothing nice|no redeeming", t):
        return -1
    pos_positions = []
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 20):m.start()]
            if re.search(r"\b(?:cannot|not|never|no|hardly|barely|without|\w+n'?t|wont|dont|cant)\s+(?:\w+\s+){0,2}$", pre):
                continue
            pos_positions.append(m.start())
    neg_positions = []
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w), t):
            neg_positions.append(m.start())
    pos_hits = len(pos_positions)
    neg_hits = len(neg_positions)
    cut = int(len(t) * 0.62)
    tp = 0
    for p in pos_positions:
        if p >= cut:
            tp += 1
    tn = 0
    for p in neg_positions:
        if p >= cut:
            tn += 1
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and tp >= 1 and tp >= tn and score >= 5:
        tail = t[cut:]
        if re.search(r"\b(?:but|however|though|although|yet)\b[^.!?]{0,120}\b(?:not|no|nothing|never|can'?t|couldn'?t|worse|avoid|disappoint)\b", tail):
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



def lf_pos_endorsement_weighted(text):
    import re
    if not text or len(text) < 60:
        return -1
    t = text.lower()
    pos = ['will be back','will go back','would go back','definitely recommend','i recommend','recommend this','recommend it','love','loved','favorite','best','amazing','delicious','tasty','friendly','great','awesome','perfect','excellent','wonderful','happy','enjoyed','fantastic','impressed','worth it','cannot wait','no complaints','always good','so good','really good','very good','pleasant']
    neg = ['not worth','never again','would not go back','did not like','did not enjoy','not good','not great','not impressed','disappointing','disappointed','bad','terrible','worst','rude','dirty','slow','overpriced','waste','horrible','awful','mediocre','inconsistent','bland','cold','wrong','issue','problem','unprofessional','ignored','refused','hate']
    pos_all = 0
    for w in pos:
        pos_all += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    neg_all = 0
    for w in neg:
        neg_all += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    tail = t[-int(len(t) * 0.35):]
    pos_tail = 0
    for w in pos:
        pos_tail += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    neg_tail = 0
    for w in neg:
        neg_tail += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    excl = t.count('!')
    score = pos_all + 1.2 * pos_tail + 0.25 * min(excl, 4) - (neg_all + 1.2 * neg_tail)
    if pos_all >= 2 and pos_all > neg_all and pos_tail >= neg_tail and score >= 2.5:
        return 1
    return -1

def lf_neg_service_friction(text):
    import re
    if not text or len(text) < 40:
        return -1
    t = text.lower()
    strong = [
        r'told (?:me|us) (?:to|that|i|we|they|it).{0,60}(?:wait|come back|call|no|cannot|could not|not)',
        r'(?:waited|waiting|wait) .{0,25}\b\d+\s*(?:min|minutes|mins|hours)\b',
        r'never (?:came|got|received|brought|answered|helped|apologized|showed)',
        r'(?:no one|nobody) (?:came|helped|answered|told|asked|showed)',
        r'had to (?:ask|call|wait|tell) .{0,40}(?:again|twice|multiple|several)',
        r'(?:wrong|missing) (?:order|item|food|drink|size|charge)',
        r'(?:overcharged|charged (?:me|us) (?:twice|extra|wrong))',
        r'(?:didn.t|did not) (?:get|receive|bring|take|come|help|care|apologize)',
        r'(?:still|left) waiting'
    ]
    weak = [r'\btold\b', r'\basked\b', r'\bminutes\b', r'\bcalled\b', r'\bwait\b', r'\bwrong\b', r'\bcharged\b', r'\bignored\b', r'\brude\b', r'\bunprofessional\b']
    for p in strong:
        if re.search(p, t):
            return 0
    hits = 0
    for p in weak:
        if re.search(p, t):
            hits += 1
    if hits >= 3 and re.search(r'\b(?:bad|poor|horrible|terrible|worst|never|not|didn.t|no)\b', t):
        return 0
    return -1

def lf_neg_contrast_weighted(text):
    import re
    if not text or len(text) < 80:
        return -1
    t = text.lower()
    neg = ['bad','horrible','terrible','awful','worst','rude','unprofessional','disappointing','disappointed','dirty','slow','overpriced','expensive','waste','problem','complaint','refused','ignored','wrong','cold','bland','tasteless','poor','unacceptable','frustrating','scam','rip off','not worth','mediocre','inconsistent']
    pos = ['good','great','delicious','friendly','nice','amazing','perfect','love','tasty','fresh','recommend','best','wonderful','excellent','happy','enjoyed','awesome','favorite','pleasant']
    neg_all = 0
    for w in neg:
        neg_all += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    pos_all = 0
    for w in pos:
        pos_all += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    parts = re.split(r'\b(?:but|however|unfortunately|although|though|yet|still|except)\b', t)
    if len(parts) > 1:
        tail = parts[-1]
    else:
        tail = t[-int(len(t) * 0.35):]
    neg_tail = 0
    for w in neg:
        neg_tail += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    pos_tail = 0
    for w in pos:
        pos_tail += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    score = neg_all + 1.5 * neg_tail - (pos_all + 0.8 * pos_tail)
    if neg_all >= 2 and neg_tail >= 1 and score >= 2.5 and neg_tail > pos_tail:
        return 0
    return -1



def lf_pos_short_praise(text):
    import re
    t = text.lower().strip()
    if len(t) > 240:
        return -1
    if re.search(r"\b(not|never|no|but|however|unfortunately|closed|except)\b", t):
        return -1
    pos = ["good", "great", "delicious", "awesome", "amazing", "best", "love", "loved", "friendly", "nice", "excellent", "fantastic", "perfect", "tasty", "wonderful", "yummy", "recommend", "clean", "fresh", "quick", "helpful", "fun", "solid"]
    hits = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            hits += 1
    if hits >= 2:
        return 1
    if hits == 1 and len(t) < 70:
        return 1
    return -1

def lf_neg_complaint_narrative(text):
    import re
    t = text.lower()
    narr = ["asked", "told", "said", "waited", "minutes", "left", "money", "nobody", "no one", "had to", "never", "didn't", "did not", "wasn't", "was not", "couldn't", "could not"]
    evalneg = ["rude", "slow", "cold", "bland", "bad", "terrible", "awful", "horrible", "worst", "disappointed", "disappointing", "mediocre", "overpriced", "dirty", "wrong", "forgot", "ignored", "unprofessional", "poor service", "bad service", "not worth", "long wait", "too long", "gross", "nasty", "soggy", "undercooked", "burnt", "small portions", "expensive", "rip off", "ripoff", "unacceptable", "nightmare"]
    poseval = ["great", "delicious", "awesome", "amazing", "love", "best", "friendly", "fantastic", "excellent", "perfect", "wonderful", "tasty", "yum", "favorite"]
    tail = t[int(len(t) * 0.65):]
    nh = 0
    for w in evalneg:
        if w in t:
            nh += 1
    if re.search(r"\b(hair|bugs?|roach|roaches)\b", t):
        nh += 1
    th = 0
    for w in evalneg:
        if w in tail:
            th += 1
    narr_hits = 0
    for w in narr:
        if w in t:
            narr_hits += 1
    t2 = t
    for ph in ["not great", "not good", "not the best", "not amazing", "not delicious", "not friendly", "not a fan", "isn't great", "wasn't great", "wasn't good", "isn't good", "not very good"]:
        t2 = t2.replace(ph, " ")
    ph2 = 0
    for w in poseval:
        if w in t2:
            ph2 += 1
    pth = 0
    tail2 = t2[int(len(t2) * 0.65):]
    for w in poseval:
        if w in tail2:
            pth += 1
    nscore = nh + 2 * th
    pscore = ph2 + 2 * pth
    if nh >= 2 and nscore >= pscore + 2 and narr_hits >= 2:
        return 0
    if nh >= 3 and narr_hits >= 1 and nscore > pscore:
        return 0
    return -1



def lf_neg_never_again_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\bnever\b[^.!?]{0,25}\b(again|back|return|returning)\b",
        r"\b(won't|will not|not)\s+(be\s+)?(coming|going|returning|back)\b",
        r"\bfirst and last time\b",
        r"\b(not|isn't|wasn't)\s+worth\s+(it|the|a|this)\b",
        r"\bwaste\s+of\s+(money|time)\b",
        r"\b(save|saving)\s+(your|my)\s+(money|time)\b",
        r"\bdon't\s+waste\b",
        r"\b(i'd|i would)\s+rather\s+(go|eat|shop)\b",
        r"\bwon't\s+be\s+(back|returning|coming)\b",
        r"\bnever\s+again\b"
    ]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        tail = t[-80:]
        for w in ["will be back", "definitely return", "love it", "highly recommend"]:
            if w in tail:
                return -1
        return 0
    return -1

def lf_pos_delight_emphasis(text):
    import re
    t = text.lower()
    pos = ["delicious", "yummy", "amazing", "awesome", "fantastic", "perfect", "wonderful", "excellent", "love", "loved", "favorite", "best", "so good", "so delicious", "highly recommend", "must try", "can't wait", "cannot wait", "looking forward", "fresh", "tasty", "delightful", "great"]
    neg = ["bad", "rude", "terrible", "horrible", "worst", "disappointed", "disappointing", "bland", "overpriced", "dirty", "mediocre", "not good", "not great"]
    pc = 0
    for w in pos:
        pc += len(re.findall(r"\b" + w + r"\b", t))
    nc = 0
    for w in neg:
        nc += len(re.findall(r"\b" + w + r"\b", t))
    for ph in ["not good", "not great", "not the best"]:
        c = len(re.findall(r"\b" + ph + r"\b", t))
        pc = max(0, pc - c)
        nc += c
    excl = t.count("!")
    intens = 0
    for w in ["so good", "so delicious", "sooo", "soooo", "really good", "absolutely"]:
        intens += len(re.findall(r"\b" + w + r"\b", t))
    if pc >= 2 and nc <= 1 and (excl >= 1 or intens >= 1) and pc - nc >= 2:
        return 1
    if pc >= 3 and nc == 0:
        return 1
    return -1

def lf_neg_meh_mediocre(text):
    import re
    t = text.lower()
    pos = ["good", "great", "nice", "friendly", "fresh", "delicious", "love", "loved", "best", "worth", "recommend", "happy", "enjoyed", "satisfied"]
    neg = ["mediocre", "bland", "dry", "soggy", "cold", "flavorless", "nothing special", "meh", "okay at best", "ok at best", "not great", "not good", "not that good", "unimpressed", "inconsistent", "small portions", "overpriced", "underwhelming", "forgettable", "disappointing", "let down", "letdown", "nothing to write home about", "just okay", "pretty okay", "pretty ok", "just ok", "sub par", "below par"]
    pc = 0
    for w in pos:
        pc += len(re.findall(r"\b" + w + r"\b", t))
    nc = 0
    for w in neg:
        nc += len(re.findall(r"\b" + w + r"\b", t))
    fix = 0
    for ph in ["not great", "not good", "not that good"]:
        fix += len(re.findall(r"\b" + ph + r"\b", t))
    pc = max(0, pc - fix)
    tail = t[int(len(t) * 0.62):]
    tnc = 0
    for w in neg:
        tnc += len(re.findall(r"\b" + w + r"\b", tail))
    tpc = 0
    for w in pos:
        tpc += len(re.findall(r"\b" + w + r"\b", tail))
    score = nc + 1.5 * tnc - pc - 1.5 * tpc
    if nc >= 2 and tnc >= 1 and score >= 2 and nc >= pc:
        return 0
    if nc >= 3 and score >= 3 and nc > pc + 1:
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_weighted, lf_neg_service_friction, lf_neg_contrast_weighted, lf_pos_short_praise, lf_neg_complaint_narrative, lf_neg_never_again_pattern, lf_pos_delight_emphasis, lf_neg_meh_mediocre]
