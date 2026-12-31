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
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "ruined", "arrogant", "shrewd attitude", "unprofessional", "disrespectful", "condescending", "underwhelming", "meh", "nothing special", "just okay", "just ok", "not great", "not good", "not as good", "sad to write", "pains me to write", "went downhill", "not what it used to be", "do not match", "does not match", "did not match", "never return", "never coming back", "never going back", "would not return", "wouldn't return", "won't be back", "won't return", "not worth it", "no flavor", "without flavor", "not a fan", "unfortunately", "off putting", "off-putting", "wasn't anything particularly", "wasn't anything special", "nothing particularly"]
    neg_pos_pat = r"\b(?:not|never|isn'?t|wasn'?t|aren'?t|didn'?t|doesn'?t|don'?t|no|wouldn'?t|would not|will not|won'?t|can'?t|cannot)\s+(?:(?:as|really|very|so|too|that|much|particularly|quite)\s+){0,2}(?:good|great|nice|fresh|friendly|clean|helpful|tasty|delicious|amazing|awesome|love|loved|recommend|best|perfect|wonderful|enjoyed|pleasant)\b"
    pt = re.sub(neg_pos_pat, ' ', t)
    pos_hits = 0
    for w in pos:
        pos_hits += len(re.findall(r"\b" + re.escape(w) + r"\b", pt))
    neg_hits = 0
    for w in neg:
        neg_hits += len(re.findall(r"\b" + re.escape(w), t))
    extra_pat = r"\b(?:recommend|suggest|advise)\s+(?:going\s+to\s+|to\s+go\s+to\s+)?(?:a\s+)?(?:different|another|other)\s+(?:location|place|store|shop|branch|restaurant|salon|spot)\b"
    extra_pat2 = r"\b(?:this|the)\s+(?:location|place|one|branch|store|shop|restaurant|salon)\s+is\s+(?:a\s+)?different\s+story\b"
    extra_hits = len(re.findall(extra_pat, t)) + len(re.findall(extra_pat2, t))
    neg_hits += extra_hits
    tail = t[int(len(t) * 0.62):]
    tail_pt = pt[int(len(pt) * 0.62):] if len(pt) > 0 else ''
    tp = 0
    tn = 0
    for w in pos:
        tp += len(re.findall(r"\b" + re.escape(w) + r"\b", tail_pt))
    for w in neg:
        tn += len(re.findall(r"\b" + re.escape(w), tail))
    tn += len(re.findall(extra_pat, tail)) + len(re.findall(extra_pat2, tail))
    score = (pos_hits - neg_hits) + (tp - tn)
    strong_neg = re.search(r"\b(?:ruined|arrogant|unprofessional|disrespectful|condescending|never again|not worth|went downhill|never return|never coming back|never going back|would not return|won't be back|won't return|do not recommend|don't recommend|off putting|off-putting)\b", t)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5:
        if neg_hits == 0:
            return 1
        if score >= 7 and not strong_neg and extra_hits == 0:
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
    pos = ['great','delicious','friendly','love','loved','definitely','amazing','awesome','fun','atmosphere','favorite','tasty','perfect','excellent','wonderful','best','recommend','satisfied','happy','glad','worth','must try','will be back','come back','looking forward',"can't wait",'thank','thanks','no complaints','good experience','good food','good service','very good','pretty good','nice','fresh','helpful','clean','flavorful','generous']
    neg = ['bad','poor','terrible','horrible','awful','worst','disappointed','disappointing','rude','slow','dirty','overpriced','bland','cold','stale','soggy','mediocre','not good','not great','not worth','never again','waste','problem','issue','wrong','missing','refund','unfortunately','not impressed','expected better','fell short','nothing special','just ok','crappy','dissatisfied','disrespected','insulted','inconvenient','avoid','lacking','rushed','poor service','poor customer service','not even nice',"don't recommend","do not recommend","wouldn't recommend","can't recommend",'not returning','will not be returning','long wait','long time','disorganized','blah','greasy','fishy','not a lot','no flavor','without much flavor','do not match','does not match','did not match','never return','never eating','never coming back','never going back','will never',"won't be back","won't return",'would not return','bad taste','not a fan','not as clean','not clean','unclean','not very pleasant',"wasn't very pleasant",'underwhelming','meh','nothing particularly','just kinda','not coming back','no thanks','different story','prices do not match']
    neg_score = 0
    for w in neg:
        neg_score += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    neg_pos_pat = r"\b(?:not|never|isn'?t|wasn'?t|aren'?t|didn'?t|doesn'?t|don'?t|no|wouldn'?t|would not|will not|won'?t|can'?t|cannot)\s+(?:(?:even|really|very|so|that|too|much|a bit|the|be|as|quite|particularly)\s+){0,2}(?:good|great|nice|worth|fresh|friendly|clean|quick|helpful|tasty|delicious|fun|amazing|awesome|recommend|be back|come back|return|returning|shopping here)\b"
    pos_text = re.sub(neg_pos_pat, ' ', t)
    pos_score = 0
    for w in pos:
        pos_score += len(re.findall(r'\b' + re.escape(w) + r'\b', pos_text))
    tail = t[int(len(t) * 0.65):]
    tail_pos_text = re.sub(neg_pos_pat, ' ', tail)
    tail_pos = 0
    for w in pos:
        tail_pos += len(re.findall(r'\b' + re.escape(w) + r'\b', tail_pos_text))
    tail_neg = 0
    for w in neg:
        tail_neg += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    markers = [' but ', ' however ', ' unfortunately ', ' though ', ' although ', ' overall ', ' bottom line ', ' all in all ', ' in the end ', ' moral ', ' avoid ', ' skip ', ' tho ', ' never return', ' never eating', ' never coming back', ' never going back', ' will never', ' never again']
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
            after_neg += len(re.findall(r'\b' + re.escape(w) + r'\b', after))
        after_pos_text = re.sub(neg_pos_pat, ' ', after)
        for w in pos:
            after_pos += len(re.findall(r'\b' + re.escape(w) + r'\b', after_pos_text))
    pos_total = pos_score + 2 * tail_pos + 2 * after_pos
    neg_total = neg_score + 2 * tail_neg + 2 * after_neg
    strong_neg = re.search(r"\b(?:avoid (?:this|the) (?:location|place|restaurant|hotel|spot)|never (?:again|coming back|return|returning|eating|going|recommend|suggest)|not coming back|won'?t be back|won'?t return|will not be (?:back|returning)|will never (?:return|be back|come back|go back)|(?:do not|don'?t|wouldn'?t|would not|can'?t|cannot) recommend|not worth|save your (?:time|money)|stay away|steer clear|bad taste in|never\b[^.!?]{0,25}\b(?:again|return|back))\b", t)
    last_seg = t[-220:]
    tail_strong = re.search(r"(?:never\s+(?:eating|coming|going|returning|back|again|recommend|suggest)|never\s+(?:eat|come|go|return|recommend)\b|will\s+never\s+(?:return|be\s+back|come\s+back|go\s+back)|won'?t\s+(?:be\s+back|return|go\s+back)|wouldn'?t\s+(?:go\s+back|return)|not\s+(?:going|coming)\s+back|(?:do\s+not|don'?t|wouldn'?t|would\s+not|can'?t|cannot)\s+recommend|not\s+worth|save\s+your\s+(?:time|money)|stay\s+away|steer\s+clear|avoid\s+(?:this|the)\s+(?:location|place|restaurant|hotel|spot)|bad\s+taste\s+in)", last_seg)
    if tail_strong and not re.search(r"\b(?:great|excellent|amazing|wonderful|delicious|best|favorite|love|loved|recommend\s+(?:this|it|them|people))\b", last_seg):
        return -1
    if strong_neg and pos_total < neg_total + 4:
        return -1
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



def lf_neg_wont_return(text):
    import re
    t = text.lower()
    pats = [
        r"won'?t (be )?(going |coming )?back",
        r"won'?t (be )?return(ing)?",
        r"will not (be )?(going |coming )?back",
        r"will not (be )?return",
        r"never (be )?(going |coming )?back",
        r"never again",
        r"not (going|coming) back",
        r"no plans to (return|come back|go back)",
        r"not worth (a|the|my|our|your) (visit|time|money|trip|penny)",
        r"save (your|my|our) (money|time)",
        r"don'?t (waste|bother)",
        r"skip (this|that|it)",
        r"would not recommend",
        r"wouldn'?t recommend",
        r"not recommend (this|it|them|the place)",
        r"i'?d rather (go|eat|order) (somewhere|elsewhere)",
        r"better (options|places|restaurants) (across|down|nearby|elsewhere|out there|in the area)",
        r"little to nothing to (draw|bring|make)",
        r"no reason to (return|go back|come back)",
        r"long time before i (give|return|come)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_wait_narrative(text):
    import re
    t = text.lower()
    sig = 0
    if re.search(r"\b(waited|waiting|wait|took (forever|so long|over|nearly|about|\d+)|sat (there|for))\b", t):
        sig += 1
    if re.search(r"\b\d+\s*(minutes?|mins?|hours?|hrs?)\b", t):
        sig += 1
    if re.search(r"\b(told|said|asked|manager|called|left|pay|bill|check|refund)\b", t):
        sig += 1
    if re.search(r"\b(didn'?t|never|no one|nobody|not)\b", t):
        sig += 1
    ev = re.search(r"\b(never (came|got|brought|arrived|showed|returned|asked)|still (waiting|nothing)|had to (ask|wait|call|remind|flag)|took (forever|so long)|wrong (order|drink|item|food|entree)|missing (from|items?)|no (one|body) (came|asked|checked|bothered)|didn'?t (get|bring|come|ask|check)|nobody (came|asked|checked|told)|sat (there|for)|not once)\b", t)
    if ev and sig >= 2:
        return 0
    return -1

def lf_neg_closed_business(text):
    import re
    t = text.lower()
    if re.search(r"\b(place|restaurant|business|company|it) (is|was|'s) (closed|shut|out of business)\b", t):
        return 0
    if re.search(r"\b(permanently closed|never open|no longer (open|in business)|out of business|shut down)\b", t):
        return 0
    sig = 0
    if re.search(r"\b(closed|not open|phone number doesn'?t work|doesn'?t answer|no answer|can'?t reach)\b", t):
        sig += 1
    if re.search(r"\b(groupon|reservation|reserved|drove|drove all|hours|sign on the door|website)\b", t):
        sig += 1
    if re.search(r"\b(angry|frustrat|upset|disappoint|waste of (time|trip|money)|ridiculous|unbelievable|terrible|awful)\b", t):
        sig += 1
    if sig >= 2:
        return 0
    return -1

def lf_neg_contrast_lex(text):
    import re
    t = text.lower()
    n = len(t)
    if not t:
        return -1
    negs = ["not great", "not good", "not worth", "not impressed", "wasn't impressed", "nothing special", "average at best", "at best average", "just ok", "just okay", "only okay", "mediocre", "meh", "so-so", "underwhelming", "disappointing", "disappointed", "fell short", "lacked flavor", "little to nothing", "no reason to return", "better options", "bland", "dry", "overcooked", "undercooked", "slow service", "long wait", "still waiting", "never came", "never got", "not going back", "won't be back"]
    poss = ["good", "great", "delicious", "amazing", "fantastic", "awesome", "excellent", "wonderful", "friendly", "fresh", "tasty", "yummy", "love", "loved", "perfect", "best", "favorite", "recommend", "impressive", "enjoyed", "enjoy", "nice"]
    ms = list(re.finditer(r"\b(but|however|unfortunately|though|although|overall|sadly|regrettably|bottom line|in the end)\b", t))
    cut = ms[-1].end() if ms else 0
    score = 0.0
    neg_hits = 0
    pos_hits = 0
    for term in negs:
        pat = r"\b" + re.escape(term) + r"\b"
        for m in re.finditer(pat, t):
            w = 1.0
            if cut and m.start() >= cut:
                w = 2.0
            elif m.start() >= n * 0.65:
                w = 1.5
            score -= w
            neg_hits += 1
    for term in poss:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            pre = t[max(0, m.start() - 24):m.start()]
            w = 1.0
            if cut and m.start() >= cut:
                w = 2.0
            elif m.start() >= n * 0.65:
                w = 1.5
            if re.search(r"(?:n't|not|never|no|hardly)\s+(?:\w+\s+){0,3}$", pre):
                score -= w
                neg_hits += 1
            else:
                score += w
                pos_hits += 1
    if neg_hits >= 2 and score <= -2.5:
        return 0
    return -1



def lf_neg_low_star_explicit(text):
    import re
    t = text.lower()
    if re.search(r'\b(not|never)\s+(give|giving|rate|rating|award)\b[^.!?]{0,20}\b(one|1|two|2)[\s-]*stars?\b', t):
        return -1
    if re.search(r'\b(zero|0|one|1|two|2)[\s-]*stars?\b', t):
        return 0
    if re.search(r'\b(zero|0|one|1|two|2)\s*out\s*of\s*(five|5)\b', t):
        return 0
    return -1

def lf_pos_friendly_overall_balance(text):
    import re
    t = text.lower()
    if len(t) < 35:
        return -1
    pos_words = ["great", "good", "friendly", "delicious", "amazing", "awesome", "love", "enjoyed", "tasty", "fresh", "excellent", "nice", "helpful", "attentive", "welcoming", "favorite", "worth", "recommend", "perfect", "pleasant", "cozy"]
    neg_words = ["bad", "poor", "slow", "waited", "wait", "disappointing", "disappointed", "terrible", "awful", "horrible", "worst", "unfriendly", "inattentive", "ignored", "cold", "expensive", "pricey", "mediocre", "average", "avoid", "waste", "hate", "bland", "rude", "dirty", "overpriced"]
    pos_pat = r"(?:great|good|friendly|delicious|amazing|awesome|love|enjoyed|tasty|fresh|excellent|nice|helpful|attentive|welcoming|favorite|worth|recommend|perfect|pleasant|cozy)"
    neg_pos_pat = r"\b(?:not|no|never|hardly|isn't|wasn't|aren't|weren't|don't|doesn't|didn't|cannot|can't|cant|won't)\s+(?:[a-z']+\s+){0,2}" + pos_pat + r"\b"
    neg_pos_hits = len(re.findall(neg_pos_pat, t))
    pos_hits = sum(t.count(w) for w in pos_words) - neg_pos_hits
    neg_hits = sum(t.count(w) for w in neg_words) + neg_pos_hits
    if "not bad" in t:
        neg_hits -= t.count("not bad")
    for p in ["can't wait", "cant wait", "cannot wait", "short wait", "little wait"]:
        if p in t:
            neg_hits -= t.count(p)
    strong_negative = ["never return", "never coming back", "won't be back", "will not be back", "not going back", "would not go back", "wouldn't go back", "avoid this place", "do not recommend", "don't recommend", "not recommend", "go elsewhere", "not worth", "not impressed", "beware", "waste of money", "waste of time", "hate to rain", "rain on the parade", "not it"]
    strong_neg_hit = any(p in t for p in strong_negative)
    if ("disappointed" in t or "disappointing" in t) and not re.search(r"\b(?:not|never|hardly|no)\s+(?:[a-z']+\s+){0,2}(?:disappointed|disappointing)\b", t):
        strong_neg_hit = True
    tail = t[int(len(t) * 0.65):]
    tail_clean = re.sub(neg_pos_pat, " ", tail)
    end_pos = ["would go back", "will be back", "definitely", "recommend", "worth", "love this place", "loved", "enjoyed", "great", "good", "favorite", "go back", "will return"]
    end_hits = sum(1 for p in end_pos if p in tail_clean)
    tail_neg_signals = ["might be a better choice", "may be a better choice", "would be a better choice", "not worth", "not impressed", "sadly", "criticisms", "criticism", "hate to rain", "rain on the parade", "not it", "go elsewhere", "avoid this place"]
    tail_neg_hit = any(p in tail for p in tail_neg_signals)
    if strong_neg_hit:
        if pos_hits < 3 or end_hits < 2 or neg_hits >= pos_hits:
            return -1
    if tail_neg_hit and pos_hits < 3:
        return -1
    if pos_hits >= 2 and pos_hits >= neg_hits * 1.5 and end_hits >= 1 and not tail_neg_hit:
        return 1
    if len(t) < 160 and "friendly" in t and "not friendly" not in t and any(w in t for w in ["good", "great", "nice", "delicious"]) and neg_hits <= 1 and not strong_neg_hit and not tail_neg_hit:
        return 1
    return -1

def lf_neg_accountability_narrative(text):
    t = text.lower()
    if len(t) < 100:
        return -1
    if "never had a problem" in t or "never have a problem" in t:
        return -1
    account_terms = ["told", "asked", "called", "said", "spoke with", "manager", "customer service", "company", "representative", "employee"]
    neg_outcomes = [
        "never return", "never coming back", "never again", "never receive",
        "never got", "never came", "never answered", "never responded",
        "never called", "no response", "didn't", "did not", "wouldn't",
        "would not", "not helpful", "unhelpful", "blame", "wrong",
        "problem", "issue", "complaint", "avoid", "elsewhere",
        "unacceptable", "ridiculous", "incompetent", "lied", "excuse",
        "upset", "frustrat", "joke"
    ]
    positive_resolution = ["helpful", "resolved", "fixed", "apologized", "friendly", "great", "good", "quick", "happy", "recommend", "will return", "go back"]
    account_hits = sum(1 for p in account_terms if p in t)
    neg_hits = sum(t.count(p) for p in neg_outcomes)
    pos_hits = sum(t.count(p) for p in positive_resolution)
    if "no problem" in t:
        neg_hits -= t.count("no problem")
    if "not a problem" in t:
        neg_hits -= t.count("not a problem")
    if account_hits < 1:
        return -1
    explicit_negative = ["no response", "unhelpful", "blame", "wrong", "problem", "issue", "complaint", "avoid", "unacceptable", "ridiculous", "incompetent", "lied", "upset", "frustrat", "never return", "never coming back", "never receive", "never got", "never came", "never answered", "never responded", "never called"]
    if neg_hits >= 2 and neg_hits > pos_hits + 1 and any(p in t for p in explicit_negative):
        return 0
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_endweighted_lex, lf_neg_mixed_expectation, lf_pos_endweighted_lex, lf_neg_food_service_failure, lf_pos_short_superlative, lf_neg_wont_return, lf_neg_wait_narrative, lf_neg_closed_business, lf_neg_contrast_lex, lf_neg_low_star_explicit, lf_pos_friendly_overall_balance, lf_neg_accountability_narrative]
