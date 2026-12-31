"""Yelp 冷启动规则。使用服务、商品和回访意向的明确表达。"""

ABSTAIN = -1


def lf_positive_service(text):
    import re

    text = text.lower().replace('’', chr(39))
    negative = r'\b(?:horrible|terrible|awful|worst|rude|unfriendly|unhelpful|slow|disappointing|disappointed|bad service|poor service|not helpful|not friendly|not attentive|never return|will not be back|won\W?t be back|stay away|avoid|1 star|2 stars)\b'
    if re.search(negative, text):
        return ABSTAIN
    pattern = (
        r'\b((?:not|never|hardly|wasn\W?t|isn\W?t)(?:\s+\w+){0,2}\s+)?'
        r'(?:excellent|wonderful|amazing|great|outstanding)\s+(?:service|staff|experience|customer service)\b'
        r'|\b(?:the|our) (?:staff|waiter|waitress) (?:was|were) '
        r'(?:very |really )?(?:friendly|helpful|attentive)\b'
    )
    for match in re.finditer(pattern, text):
        if match.group(1) is not None:
            continue
        tail = text[match.end():match.end() + 80]
        if re.search(r'\b(?:but|however|although|though)\b', tail):
            continue
        return 1
    return ABSTAIN


def lf_positive_product(text):
    import re

    text = text.lower().replace('’', chr(39))
    negative = r'\b(?:horrible|terrible|awful|worst|rude|downhill|not recommend|cannot recommend|can\W?t recommend|do not recommend|don\W?t recommend|disappointed|disappointing|food poisoning|stale|inedible|bland|overpriced)\b|hair (?:in|on) (?:my|the|our)? ?(?:food|plate)'
    if re.search(negative, text):
        return ABSTAIN
    pattern = (
        r'\b((?:not|never|hardly|wasn\W?t|isn\W?t)(?:\s+\w+){0,2}\s+)?'
        r'(?:delicious|fantastic|amazing|excellent|great)\s+(?:food|meal|pizza|sushi|coffee|burger|haircut|repair)\b'
        r'|\b(?:the|my) (?:food|meal|pizza|sushi|coffee|burger) (?:was|is) '
        r'(?:really |absolutely )?(?:delicious|excellent|fantastic)\b'
    )
    for match in re.finditer(pattern, text):
        if match.group(1) is not None:
            continue
        tail = text[match.end():match.end() + 80]
        if re.search(r'\b(?:but|however|although|though)\b', tail):
            continue
        return 1
    return ABSTAIN


def lf_positive_return(text):
    import re

    text = text.lower().replace('’', chr(39))
    negative = r'\b(?:stay away|avoid this|never (?:again|return|come back)|will not be back|won\W?t be back|not recommend|cannot recommend|can\W?t recommend|do not recommend|don\W?t recommend|used to love|worst|terrible|horrible|awful|rude|bad experiences?|ripped off|disappointed|disappointing|shame|downhill)\b'
    if re.search(negative, text):
        return ABSTAIN
    pattern = (
        r'\b((?:not|never|wouldn\W?t|don\W?t)(?:\s+\w+){0,2}\s+)?'
        r'(?:highly recommend|will (?:definitely |certainly )?(?:be back|return)|'
        r'can\W?t wait to (?:go back|return)|love this place)\b'
    )
    for match in re.finditer(pattern, text):
        if match.group(1) is not None:
            continue
        tail = text[match.end():match.end() + 60]
        if re.search(r'\b(?:stay away|avoid|not|never|but|however)\b', tail):
            continue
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
    t = text.lower().replace('’', "'")
    if re.search(r"(?:won'?t|will not|never)\s+(?:be\s+)?(?:coming|going|returning|return|back)|never\s+(?:\w+\s+){0,3}(?:go|come|return|be)\s+back|stay away|no stars|negative stars|last choice|not taste|not distinctive|getting annoyed", t):
        return -1
    pos = ['delicious', 'amazing', 'friendly', 'love', 'loved', 'excellent', 'fantastic', 'perfect', 'awesome', 'fresh', 'tasty', 'helpful', 'best', 'wonderful', 'attentive', 'recommend', 'favorite', 'impressed', 'generous', 'great', 'good', 'enjoyed', 'pleasant', 'accommodating', 'knowledgeable']
    neg = ['worst', 'terrible', 'awful', 'rude', 'disgusting', 'horrible', 'inedible', 'never again', 'not worth', 'overpriced', 'bland', 'soggy', 'disappoint', 'gross', 'nasty', 'unacceptable', 'refund', 'waste', 'unprofessional', 'closed minded', "won't be back", "won't return", 'not going back', 'poorly', 'annoyed', 'last choice', 'not taste', 'not distinctive']
    if re.search(r"\b(?:one|[0-3])\s*stars?\s+(?:for|to)\b", t) or re.search(r"-\s?[1-4]\s*stars?\b", t):
        return -1
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    negators = r"(?:\bnot|\w+n'?t|\bnever|\bno longer|\bhardly|\bnothing)\s*$"
    pos_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            before = t[max(0, m.start() - 24):m.start()]
            after = t[m.end():m.end() + 24]
            if re.search(negators, before):
                neg_hits += 1
                continue
            if re.search(r"\bas\s*$", before) and re.match(r"\s+as\b", after):
                neg_hits += 1
                continue
            pos_hits += 1
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 4 and neg_hits == 0 and tn == 0 and score >= 6 and not re.search(r"\b(?:but|though|however|although|yet)\b[^.]{0,80}\b(?:not|no|won'?t|never|disappoint|bland|annoyed|last choice)\b", t):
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



def lf_pos_short_dense_praise(text):
    import re
    t = text.lower()
    if len(t) > 260:
        return -1
    t = t.replace("can't wait", " ").replace("cannot wait", " ").replace("no wait", " ").replace("worth the wait", " ")
    words = re.findall(r"[a-z']+", t)
    if not words:
        return -1
    pos = {"great", "good", "love", "loved", "best", "awesome", "amazing", "delicious", "tasty",
           "friendly", "nice", "clean", "perfect", "excellent", "wonderful", "fantastic", "yum",
           "yummy", "favorite", "recommend", "recommended", "fresh", "cute", "cozy", "helpful",
           "attentive", "phenomenal", "superb", "stellar", "generous"}
    neg = {"bad", "worst", "horrible", "terrible", "rude", "dirty", "overpriced", "disappointing",
           "disappointed", "poor", "awful", "mediocre", "slow", "wait", "waited", "meh", "okay", "ok",
           "fine", "average", "nothing", "not", "never", "didn't", "wasn't", "isn't", "don't", "won't",
           "but", "however", "though", "although", "unfortunately", "sadly", "except", "expensive",
           "pricey", "subpar", "lacking", "disappoint"}
    pc = 0
    nc = 0
    for w in words:
        if w in pos:
            pc += 1
        if w in neg:
            nc += 1
    if nc > 0:
        return -1
    if pc >= 2:
        return 1
    if pc == 1 and len(words) <= 12:
        return 1
    return -1

def lf_neg_tepid_mediocrity(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 30:
        return -1
    sh = len(re.findall(r"\b(nothing special|mediocre|underwhelming|unimpressed|not impressed|average at best|ok at best|okay at best|just ok(ay)?|just average|meh|take it or leave it|nothing to write home|not worth the hype|don'?t (get|understand|see) the hype|not in a hurry|no desire to return|won'?t rush back|wouldn'?t rush back|nothing amazing|nothing great|not bad but|wasn'?t bad but|pretty average|very average|fair at best|subpar|so-so|nothing to rave|not that impressed)\b", t))
    if sh == 0:
        return -1
    nv = len(re.findall(r"(won'?t be back|not coming back|never again|not worth|disappoint|overpriced|too expensive|expected more|let down)", t))
    pe = len(re.findall(r"(definitely be back|definitely come back|will be back|will come back|highly recommend|definitely recommend|(my|new) favorite|love this place|amazing|best ever|must try|can'?t wait|cannot wait)", t))
    if pe >= 2 and nv == 0 and sh < 2:
        return -1
    if sh >= 2 and sh >= pe:
        return 0
    if sh >= 1 and nv >= 1 and nv >= pe:
        return 0
    tail = t[int(n * 0.6):]
    if pe == 0 and re.search(r"(nothing special|mediocre|just ok(ay)?|underwhelming|meh|average at best|ok at best|not worth the hype|don'?t (get|understand|see) the hype|not in a hurry|won'?t rush back|nothing to write home)", tail):
        return 0
    return -1

def lf_pos_positive_narrative(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 80:
        return -1
    if re.search(r"(?:won'?t|will not|never)\s+(?:be\s+)?(?:coming|going|returning|return|back)|never\s+(?:\w+\s+){0,3}(?:go|come|return|be)\s+back|stay away|no stars|negative stars|would\s*n'?t\s+(?:recommend|suggest|go back|return)|would not\s+(?:recommend|suggest|go back|return)|never\s+(?:take|recommend)|don'?t waste|waste of (?:money|time)|worst\s+(?:experience|service|meal|food|place|restaurant)", t):
        return -1
    for g in ["not bad", "can't wait", "cannot wait", "worth the wait", "no wait", "not expensive", "not too expensive", "slow cooked", "slow-cooked", "slow roasted", "slow-smoked", "cold brew", "dry rub"]:
        t = t.replace(g, " ")
    t = t.replace("not impressed", " disappointed ")
    pos = ['great', 'delicious', 'amazing', 'awesome', 'favorite', 'tasty', 'fresh', 'friendly', 'love', 'best', 'excellent', 'wonderful', 'fantastic', 'perfect', 'attentive', 'helpful', 'recommend', 'yummy', 'flavorful', 'generous', 'cozy', 'clean', 'consistent', 'impressed', 'phenomenal', 'incredible', 'superb', 'solid', 'delightful']
    neg = ['bad', 'worst', 'horrible', 'terrible', 'rude', 'dirty', 'overpriced', 'disappoint', 'mediocre', 'poor', 'awful', 'bland', 'soggy', 'stale', 'undercooked', 'burnt', 'expensive', 'waited', 'long wait', 'too long', 'wrong order', 'never again', 'not good', 'not great', 'nothing special', 'not worth', 'waste', 'meh', 'unfortunately']
    ps = 0
    for w in pos:
        ps += t.count(w)
    ns = 0
    for w in neg:
        ns += t.count(w)
    if ps < 3 or ns >= ps:
        return -1
    tail = t[int(n * 0.65):]
    tp = 0
    for w in pos:
        tp += tail.count(w)
    tn = 0
    for w in neg:
        tn += tail.count(w)
    if tp - tn >= 1 and ps - ns >= 2 and ps >= ns * 2:
        return 1
    if ps - ns >= 4 and ns <= 1 and ps >= 4:
        return 1
    return -1

def lf_neg_price_value_complaint(text):
    t = text.lower()
    if len(t) < 20:
        return -1
    for g in ["not overpriced", "not too overpriced", "not expensive", "not too expensive",
              "not pricey", "not too pricey", "never overpriced", "isn't overpriced", "isn't expensive",
              "wasn't overpriced", "wasn't expensive", "aren't expensive", "not badly priced",
              "not that expensive", "not that pricey"]:
        t = t.replace(g, " ")
    neg = ["overpriced", "over priced", "rip off", "ripoff", "rip-off", "waste of money",
           "too expensive", "way too expensive", "too pricey", "pricey for", "expensive for what",
           "prices are high", "price is high", "prices were high", "prices seem high",
           "too much money", "cost too much", "costs too much", "charged too much", "charge too much",
           "not worth the money", "not worth the price", "not worth the cost", "not worth it",
           "not worth checking", "not worth the hype", "not worth my money", "poor value",
           "price high", "high prices", "steep prices", "ridiculous prices", "outrageous prices",
           "high for the quality", "not worth the wait"]
    strong = ["overpriced", "over priced", "rip off", "ripoff", "rip-off", "waste of money",
              "too expensive", "way too expensive", "not worth", "pricey for", "charged too much",
              "charge too much", "cost too much", "costs too much", "poor value"]
    pos = ["worth it", "worth every penny", "well worth", "great value", "good value", "reasonably priced",
           "reasonable price", "affordable", "great price", "good price", "great deal", "good deal",
           "worth the price", "worth the money", "worth the wait", "good prices", "great prices",
           "not too bad price", "cheap eats"]
    nc = 0
    for w in neg:
        nc += t.count(w)
    pc = 0
    for w in pos:
        pc += t.count(w)
    if nc == 0:
        return -1
    if nc >= 2 and nc >= pc:
        return 0
    tail = t[int(len(t) * 0.55):]
    if pc <= nc and any(w in tail for w in strong):
        return 0
    if pc == 0 and any(w in t for w in strong):
        return 0
    return -1

def lf_neg_mixed_verdict_balance(text):
    t = text.lower()
    n = len(t)
    if n < 50:
        return -1
    neg = ["not worth", "overpriced", "disappoint", "won't be back", "will not be back", "never again",
           "not coming back", "not impressed", "nothing special", "mediocre", "not good", "not great",
           "fell short", "expected more", "waste of money", "poor service", "bad service", "slow service",
           "too expensive", "let down", "no flavor", "lacked flavor", "not fresh", "not the same",
           "underwhelming", "inconsistent", "nothing great", "don't get the hype", "wanted to like",
           "want to like", "too long", "took forever", "wrong order", "never got", "not what i expected",
           "not as good"]
    pos = ["good", "great", "love", "delicious", "tasty", "friendly", "enjoyed", "awesome", "amazing",
           "best", "nice", "fresh", "perfect", "favorite", "yum"]
    ps = 0
    for w in pos:
        ps += t.count(w)
    tail = t[int(n * 0.55):]
    ns_all = 0
    ns_tail = 0
    for w in neg:
        c = t.count(w)
        if c:
            ns_all += c
            if w in tail:
                ns_tail += c
    if ns_all == 0:
        return -1
    if ns_all >= 2 and ns_tail >= 1 and ns_all * 2 >= ps:
        return 0
    if ns_tail >= 2 and ps <= ns_all * 2:
        return 0
    return -1



def lf_pos_final_affirm_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    n = len(t)
    start = int(n * 0.60)
    marks = [t.rfind(x) for x in [" but ", " however", " although", " though ", " though.", " yet ", " overall", " all in all"] if t.rfind(x) >= start]
    cut = max(marks) if marks else start
    focus = t[cut:] if cut >= start else t[start:]
    if re.search(r"\b(?:[0-2](?:\.\d)?|[0-2]\s*(?:to|/)\s*[0-3])\s*stars?\b", focus) or re.search(r"\bbump(?:ed)?\s+(?:them\s+)?(?:from\s+)?[12]\s+to\s+[23]\s+stars?\b", t):
        return -1
    if re.search(r"\b(?:could|would|should)\s+have\s+been\s+better\b|\bwould\s+(?:get|have|be|make|need)\b|\bif only\b|\blooking forward to (?:going home|leaving)\b|\boh well\b", focus):
        return -1
    if re.search(r"\b(?:pretty\s+)?disappointed\b|\bwhat a disappointment\b", focus) and not re.search(r"\b(?:but|however|though|although)\b[^.]{0,80}\b(?:great|delicious|love|excellent|recommend|worth it)\b", focus):
        return -1
    if re.search(r"\b(?:will|would|'ll)\s+(?:definitely\s+)?be\s+(?:a\s+)?drive[ -]?thru\s+(?:visit\s+)?only\b", focus):
        return -1
    pos = ["great", "delicious", "love", "loved", "friendly", "awesome", "amazing", "enjoyed", "fun", "favorite", "definitely", "recommend", "happy", "good", "nice", "excellent", "best", "perfect", "pleasant", "quick", "worth it", "will be back", "will return", "go back", "glad"]
    neg = ["bad", "horrible", "worst", "terrible", "rude", "slow", "waited", "disappointing", "disappointed", "overpriced", "not good", "mediocre", "awful", "poor", "problem", "issue", "unfortunately", "never return", "won't be back"]
    pos_all = sum(t.count(w) for w in pos)
    neg_all = sum(t.count(w) for w in neg)
    pos_focus = sum(focus.count(w) for w in pos)
    neg_focus = sum(focus.count(w) for w in neg)
    score = pos_all - neg_all + 2 * (pos_focus - neg_focus)
    if pos_focus >= 2 and pos_all >= 3 and score >= 4 and pos_focus > neg_focus:
        return 1
    return -1

def lf_neg_staff_attitude_balance(text):
    t = text.lower()
    n = len(t)
    tail = t[int(n * 0.65):]
    marks = [t.rfind(x) for x in [" but ", " however", " unfortunately", " although", " though", " yet "]]
    cut = max(marks)
    focus = t[cut:] if cut >= 0 else tail
    neg = ["terrible", "horrible", "awful", "worst", "rude", "unfriendly", "bad service", "poor service", "ignored us", "never came", "argued with me", "not helpful", "didn't care", "did not care", "hate", "uncomfortable", "disappointing", "disappointed", "mediocre", "overpriced", "not worth", "never return", "never coming back", "won't be back", "will not be back", "lost our business", "not good"]
    pos = ["great", "good", "nice", "friendly", "helpful", "love", "loved", "delicious", "amazing", "awesome", "excellent", "best", "recommend", "happy", "pleasant", "enjoyed", "fantastic", "perfect"]
    neg_all = sum(t.count(w) for w in neg)
    pos_all = sum(t.count(w) for w in pos)
    neg_focus = sum(focus.count(w) for w in neg)
    pos_focus = sum(focus.count(w) for w in pos)
    score = neg_all - pos_all + 2 * (neg_focus - pos_focus)
    if neg_all + neg_focus >= 3 and score >= 3:
        return 0
    return -1

def lf_pos_loyal_repeat_pattern(text):
    import re
    t = text.lower()
    loyalty = [r"been (?:coming|going) here (?:for|since)", r"regular (?:customer|here|s)", r"my go[- ]to", r"never (?:had a bad|been disappointed|disappointed)", r"always (?:great|good|fresh|friendly|consistent|delicious)", r"keep up the good work", r"my favorite (?:place|spot|restaurant|store)", r"look forward to (?:coming|returning|my next|our next)", r"have been a (?:customer|fan)", r"long time (?:customer|fan)"]
    good = [r"\bgreat\b", r"\bgood\b", r"\bdelicious\b", r"\bfriendly\b", r"\blove\b", r"\bamazing\b", r"\bexcellent\b", r"\bawesome\b"]
    if any(re.search(p, t) for p in loyalty) and any(re.search(p, t) for p in good):
        return 1
    return -1

def lf_neg_billing_policy_pattern(text):
    import re
    t = text.lower()
    pats = [r"overcharg", r"double[- ]charg", r"charg(?:ed|ing) (?:me|us) (?:twice|wrong|again|extra)", r"unfair (?:charge|billing|policy|fee)", r"billing (?:issue|problem|error|dispute)", r"refund (?:was )?(?:never|denied|refused)", r"refused (?:to refund|to honor|to fix|to return)", r"wouldn't honor", r"would not honor", r"won't honor", r"hidden (?:fee|charge)", r"closed (?:without|early) (?:notice|unexpectedly)", r"for lease"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_final_verdict_shift(text):
    t = text.lower()
    n = len(t)
    start = int(n * 0.65)
    marks = [t.rfind(x) for x in [" but ", " however", " unfortunately", " although", " though", " yet "] if t.rfind(x) >= int(n * 0.5)]
    cut = max(marks) if marks else start
    focus = t[cut:] if cut >= start else t[start:]
    neg_focus_terms = ["not recommend", "do not recommend", "cannot recommend", "won't be back", "will not be back", "never return", "never coming back", "not going back", "find another", "find a different", "take my business", "lost my business", "save your money", "not worth", "bad experience", "poor experience", "disappointing", "disappointed", "overall bad", "all in all bad", "unfortunately", "mediocre", "would avoid", "avoid this"]
    pos_focus_terms = ["great", "good", "love", "loved", "delicious", "friendly", "recommend", "happy", "best", "excellent", "amazing", "worth it", "will return", "be back", "enjoyed"]
    neg_f = sum(focus.count(w) for w in neg_focus_terms)
    pos_f = sum(focus.count(w) for w in pos_focus_terms)
    neg_all = sum(t.count(w) for w in neg_focus_terms)
    if neg_f >= 1 and neg_f > pos_f and (neg_all >= 2 or "not recommend" in focus or "never return" in focus or "won't be back" in focus):
        return 0
    return -1



def lf_pos_overall_endorse_balance(text):
    import re
    t = text.lower()
    pos = ["great", "delicious", "amazing", "awesome", "excellent", "love", "loved", "friendly", "best", "fantastic", "perfect", "highly recommend", "would recommend", "will be back", "go back", "must visit", "favorite", "wonderful", "yummy", "tasty", "enjoyed", "enjoy", "fun", "worth it", "impressed", "happy", "glad"]
    neg = ["rude", "terrible", "horrible", "worst", "awful", "disappointing", "mediocre", "bland", "overpriced", "never again", "will not return", "would not recommend", "wouldn't recommend", "won't recommend", "not worth", "poor service", "bad service", "waste", "wrong order", "unprofessional", "unethical", "not good", "do not come", "don't come", "do not go", "don't go", "do not return", "won't be back", "wouldn't be back", "too bad", "out of the way", "bad:", "isn't", "wasn't", "aren't", "weren't", "cannot", "can't", "won't", "wouldn't", "couldn't", "don't", "didn't", "doesn't", "not authentic", "not fresh", "not clean", "not friendly", "not impressed", "not happy", "not satisfied"]
    n = len(t)
    cut = int(n * 0.6)
    neg_pat = r"\b(?:not|no|never|isn't|wasn't|aren't|weren't|don't|didn't|doesn't|won't|wouldn't|couldn't|can't|cannot|hardly|barely|without)\b"
    pc = 0
    pt = 0
    nc = 0
    nt = 0
    for w in pos:
        pat = r"(?<![a-z])" + re.escape(w) + r"(?![a-z])"
        for m in re.finditer(pat, t):
            pre = t[max(0, m.start() - 28):m.start()]
            if re.search(neg_pat, pre):
                continue
            pc += 1
            if m.start() >= cut:
                pt += 1
    for w in neg:
        pat = r"(?<![a-z])" + re.escape(w) + r"(?![a-z])"
        for m in re.finditer(pat, t):
            nc += 1
            if m.start() >= cut:
                nt += 1
    low = r"\b(?:1|2|one|two)(?:\s*[-.]\s*\d(?:/\d)?)?\s*stars?\b"
    if re.search(low, t):
        nc += 2
        if re.search(low, t[cut:]):
            nt += 1
    score = pc + 2 * pt - nc - 2 * nt
    if nt == 0 and pt >= 1 and score >= 3 and nc <= 1:
        return 1
    if nt == 0 and pc >= 4 and nc == 0:
        return 1
    return -1

def lf_neg_long_narrative_balance(text):
    t = text.lower()
    neg = ["not satisfied", "bland", "disappointing", "disappointed", "mediocre", "nothing special", "not that good", "not very good", "wasn't good", "was not good", "never again", "not coming back", "not going back", "won't be back", "would not recommend", "first and last", "kinda was", "just ok", "pretty ok", "unethical", "unprofessional", "poor service", "bad service", "rude", "not worth", "waste of money", "no flavor", "soggy", "had to ask", "never came", "took forever", "overpriced", "horrible", "terrible", "awful", "worst", "meh", " eh "]
    pos = ["great", "delicious", "amazing", "awesome", "excellent", "love", "loved", "friendly", "best", "fantastic", "perfect", "highly recommend", "will be back", "must visit", "favorite", "wonderful", "yummy", "tasty"]
    negc = 0
    for w in neg:
        if w in t:
            negc += 1
    posc = 0
    for w in pos:
        if w in t:
            posc += 1
    tail = t[int(len(t) * 0.65):]
    negt = 0
    for w in neg:
        if w in tail:
            negt += 1
    post = 0
    for w in pos:
        if w in tail:
            post += 1
    score = negc + 1.5 * negt - posc - 1.5 * post
    if negc >= 2 and score >= 2:
        return 0
    return -1

def lf_neg_service_wait_friction(text):
    t = text.lower()
    neg_phr = ["never came", "never checked", "had to ask", "had to flag", "took forever", "took way too long", "waited over", "waited 20", "waited 30", "waited an hour", "ignored", "rude", "unfriendly", "wrong order", "forgot about", "slow service", "poor service", "bad service", "terrible service", "worst service", "no one came", "didn't come", "did not come", "had to get up", "had to go find", "unprofessional", "disengaged", "chaotic", "attitude"]
    pos_phr = ["friendly", "attentive", "excellent service", "great service", "no complaints", "prompt", "fast service", "welcoming", "helpful"]
    n = 0
    for w in neg_phr:
        if w in t:
            n += 1
    p = 0
    for w in pos_phr:
        if w in t:
            p += 1
    if n >= 3:
        return 0
    if n >= 2 and p == 0:
        return 0
    return -1

def lf_neg_cancel_appointment_pattern(text):
    import re
    t = text.lower()
    if re.search(r"appointment|appt|groupon|schedul|reserv|booking", t) is None:
        return -1
    cancels = len(re.findall(r"cancel", t))
    if cancels >= 2:
        return 0
    if cancels >= 1 and re.search(r"unprofessional|unethical|terrible|horrible|ruin|scam|never (go|going|come) back|will not be doing business|refund|no show", t):
        return 0
    if re.search(r"do not buy|don't buy|never (use|buy|recommend)|will not be doing business|won't be doing business", t):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_pos_short_dense_praise, lf_neg_tepid_mediocrity, lf_pos_positive_narrative, lf_neg_price_value_complaint, lf_neg_mixed_verdict_balance, lf_pos_final_affirm_lexicon, lf_neg_staff_attitude_balance, lf_pos_loyal_repeat_pattern, lf_neg_billing_policy_pattern, lf_neg_final_verdict_shift, lf_pos_overall_endorse_balance, lf_neg_long_narrative_balance, lf_neg_service_wait_friction, lf_neg_cancel_appointment_pattern]
