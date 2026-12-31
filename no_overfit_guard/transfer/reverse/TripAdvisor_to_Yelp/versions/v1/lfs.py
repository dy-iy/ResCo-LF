"""TripAdvisor 酒店点评冷启动规则。关注开头总评、服务、客房和入住意向。"""

ABSTAIN = -1


def lf_positive_hotel_headline(text):
    import re

    text = text.lower().strip()
    if re.match(
        r"(?:great|wonderful|excellent|fantastic|amazing|lovely|perfect|fabulous) "
        r"(?:hotel|resort|stay|experience|place to stay|place stay)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_positive_helpful_staff(text):
    import re
    text = text.lower().replace("’", "'").replace("__ç_é_", "'")
    if re.search(r"\b(?:worst|terrible|horrible|disgusting|filthy|rude|awful|dreadful|unacceptable|nightmare|broken|stay away|never again|not recommend|n't recommend|do not stay|disappointed|disappointing|disappointment|frustrat\w*|overpriced|let ?down|would not (?:return|stay)|wouldn't (?:return|stay))\b", text):
        return ABSTAIN
    if re.search(r"\b(?:not|n't)\s+(?:a\s+)?(?:good|great|(?:4|5|four|five)[\s-]?star)\b", text):
        return ABSTAIN
    pattern = (
        r"\b((?:not|never|hardly|n't|wasn't|weren't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:friendly|helpful|attentive) staff|staff (?:very |really )?(?:friendly|helpful|attentive))\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN





def lf_negative_hotel_headline(text):
    import re

    text = text.lower().strip()
    if re.match(
        r"(?:worst|terrible|horrible|awful|disgusting|disappointing|overpriced|nightmare)\b"
        r"|(?:bad|poor) (?:hotel|resort|stay|experience|service)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_negative_room_condition(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|wasn't|weren't|no)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:dirty|filthy|smelly) (?:rooms?|bathrooms?|sheets|carpet)"
        r"|(?:rooms?|bathrooms?|sheets|carpet) (?:very )?(?:dirty|filthy|smelly)|bed bugs)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_avoid_or_reject(text):
    import re

    text = text.lower().replace("’", "'").replace("`", "'")
    if re.search(
        r"\b(?:(?:not|n't|don't|wouldn't|never) (?:recommend|stay here|return)"
        r"|stay away|avoid (?:this )?(?:hotel|resort|place)|never again)\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_quality_lexicon_balance(text):
    import re
    t = text.lower()
    pos = ["great location","good location","excellent","wonderful","perfect","clean","comfortable","friendly","helpful","beautiful","amazing","lovely","fantastic","spacious","delicious","relaxing","enjoyed","loved","best","highly recommend","pleasant","quiet","modern","immaculate","great value"]
    neg = ["dirty","disappointing","terrible","horrible","worst","rude","unhelpful","broken","uncomfortable","noisy","overpriced","not worth","unacceptable","filthy","mold","complaint","misleading"]
    turns = r"\b(?:but|however|unfortunately|yet|though|although|overall|sadly)\b"
    parts = re.split(turns, t)
    total = 0
    pc = 0
    nc = 0
    for i, p in enumerate(parts):
        weight = 2 if i > 0 else 1
        for w in pos:
            n = len(re.findall(r"\b" + re.escape(w) + r"\b", p))
            if n > 0:
                pc += n
                total += weight * n
        for w in neg:
            n = len(re.findall(r"\b" + re.escape(w) + r"\b", p))
            if n > 0:
                nc += n
                total -= weight * n
    if pc >= 3 and total >= 4 and pc >= nc + 2:
        return 1
    return -1

def lf_neg_tail_conclusion_lex(text):
    import re
    t = text.lower()
    tail = t[int(len(t) * 0.6):]
    neg = ["disappointed","disappointing","disappointment","worst","terrible","horrible","awful","poor","unacceptable","dirty","rude","unhelpful","noisy","overpriced","not recommend","never again","waste","complaint","broken","outdated","worn","uncomfortable","not worth","nothing special","no water","not working"]
    pos = ["great","excellent","wonderful","perfect","beautiful","comfortable","clean","friendly","helpful","amazing","loved","enjoyed","nice","pleasant","recommended"]
    nc = 0
    pc = 0
    for w in neg:
        nc += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    for w in pos:
        pc += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    if nc >= 2 and nc >= pc + 2:
        return 0
    return -1

def lf_neg_strong_rejection_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"would\s*(?:n't|not)\s*recommend",
        r"would\s*never\s*(?:stay|return|recommend)",
        r"never\s*(?:again|stay(?:ing)?\s*(?:here|there))",
        r"do\s*(?:n't|not)\s*(?:stay|recommend|book)",
        r"worst\s+(?:hotel|stay|vacation|holiday|experience|trip)",
        r"waste\s+of\s+money",
        r"not\s+worth\s+(?:the|it|a)",
        r"far\s+from\s+(?:what|as)\s+(?:advertised|described|expected)",
        r"totally\s+unacceptable",
        r"misleading\s+(?:website|photos|pictures|description|advert)",
        r"(?:dirty|filthy|disgusting)\s+(?:room|rooms|hotel|bathroom|bed|linen|towels)",
        r"(?:rude|unhelpful|unfriendly)\s+(?:staff|service|reception|employees)",
        r"not\s+as\s+(?:advertised|described|pictured)"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_value_clean_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:dirty|filthy|worst|terrible|horrible|disgusting|unacceptable|rude|misleading)\b", t):
        return -1
    good = [
        r"\b(?:good|great|excellent|fantastic|amazing)\s+value\b",
        r"\bvalue\s+for\s+money\b",
        r"\bworth\s+(?:the\s+money|every\s+penny|the\s+price)\b",
        r"\breasonably\s+priced\b",
        r"\bclean\s+(?:and|&)\s+comfortable\b",
        r"\bcomfortable\s+(?:and|&)\s+clean\b",
        r"\bclean,\s+comfortable\b",
        r"\bclean\s+(?:and|&)\s+spacious\b",
        r"\bcomfortable\s+room\b",
        r"\bcomfortable\s+bed\b"
    ]
    for p in good:
        if re.search(p, t):
            return 1
    return -1



def lf_neg_mixed_tail_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    cut = int(len(t) * 0.6)
    neg = ["seen better days", "needs updating", "needs renovation", "tired", "worn", "dated", "noise", "noisy", "could hear", "thin walls", "paper thin", "musty", "smell", "smelled", "not what we", "not what i", "disappoint", "mediocre", "average at best", "nothing special", "overpriced", "not worth", "would not stay", "wouldn't stay", "never again", "not recommend", "think twice", "rude", "unhelpful", "ignored", "refused", "complaint", "complained", "cramped", "uncomfortable", "poor", "bland", "lacking"]
    pos = ["great", "nice", "good", "lovely", "beautiful", "fabulous", "helpful", "friendly", "clean", "excellent", "enjoyed", "wonderful", "perfect"]
    neg_w = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            neg_w += 2 if m.start() >= cut else 1
    pos_w = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            c = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(not|n't|never|no)\s+$", c):
                continue
            pos_w += 1
    if neg_w >= 3 and neg_w >= pos_w + 1:
        return 0
    return -1

def lf_neg_broad_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 80:
        return -1
    cut = int(len(t) * 0.65)
    neg = ["horrible", "dirty", "terrible", "worst", "broken", "uncomfortable", "disappointing", "disappointed", "disgusting", "filthy", "rude", "overpriced", "unacceptable", "musty", "noisy", "faded", "worn", "dated", "smelly", "stained", "leaking", "not worth", "mediocre", "unpleasant", "frustrating", "annoying", "letdown", "waste of money", "poor", "lacking"]
    pos = ["great", "excellent", "clean", "helpful", "friendly", "wonderful", "lovely", "perfect", "comfortable", "spacious", "delicious", "beautiful", "recommend", "enjoyed", "charming", "spotless", "nice", "good", "amazing"]
    neg_w = 0
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            neg_w += 2 if m.start() >= cut else 1
    pos_w = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            c = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(not|n't|never|no)\s+$", c):
                continue
            pos_w += 2 if m.start() >= cut else 1
    if neg_w >= 2 and neg_w >= pos_w + 2:
        return 0
    return -1

def lf_pos_experience_lexbal(text):
    import re
    t = text.lower()
    if len(t) < 60:
        return -1
    cut = int(len(t) * 0.6)
    pos = ['great','excellent','clean','helpful','friendly','wonderful','lovely','perfect','comfortable','spacious','delicious','beautiful','recommend','enjoyed','charming','spotless','convenient','relaxing','accommodating','attentive','pleasant','superb','amazing','fabulous','worth','impressed','peaceful','gorgeous','tastefully']
    neg = ['dirty','rude','terrible','horrible','worst','broken','disappointing','disappointed','unacceptable','disgusting','overpriced','noisy','uncomfortable','musty','filthy','smelly','stained','leaking','fading','faded','dated','outdated','older','worn','tired','problem','problems','issue','issues','grievance','grievances','nepotism','unfortunately','not returning','not return','would not return','not recommend','never again','stay away','unsafe','scary','stuffy','cluttered','not fresh','not favorite','not my favorite','did not enjoy','not worth','bad','poor','slow','loud','bugs','insects','refused','avoid']
    pos_w = 0
    for w in pos:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            c = t[max(0, m.start() - 16):m.start()]
            if re.search(r"(?:not|never|no|hardly|n't)(?:\s+\w+){0,3}\s*$", c):
                continue
            pos_w += 2 if m.start() >= cut else 1
    neg_w = 0
    for w in neg:
        for m in re.finditer(r'\b' + re.escape(w) + r'\b', t):
            neg_w += 2 if m.start() >= cut else 1
    if re.search(r'\b(?:worst|terrible|horrible|disgusting|unacceptable|never again|stay away|not recommend|not returning|would not return)\b', t) and pos_w < 6:
        return -1
    if pos_w >= 3 and pos_w >= neg_w + 3:
        return 1
    return -1

def lf_neg_facility_service_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(never again|never stay again|would not stay again|wouldn't stay again|would not recommend|wouldn't recommend|do not recommend|won't be back|will not be back|not returning)", t):
        return 0
    fails = 0
    for p in ["did not work", "didn't work", "not working", "out of order", "no hot water", "no water pressure", "leaking", "broken", "blocked", "not clean", "noisy", "could hear", "musty", "smell of smoke", "smoking room", "stained", "rude", "unhelpful", "no apology", "refused"]:
        if re.search(r"\b" + re.escape(p) + r"\b", t):
            fails += 1
    if fails >= 2:
        return 0
    return -1



def lf_neg_negated_positive_pattern(text):
    import re
    t = text.lower()
    t = t.replace('couldn\x27t be better', ' ').replace('couldn\x27t have been better', ' ').replace('can\x27t be better', ' ').replace('can\x27t have been better', ' ').replace('never been better', ' ')
    t = t.replace('not only', ' ').replace('not just', ' ').replace('not simply', ' ')
    pat = r'\b(?:not|no|never|nothing|didn\x27t|doesn\x27t|don\x27t|isn\x27t|wasn\x27t|aren\x27t|weren\x27t|can\x27t|cannot|couldn\x27t|wouldn\x27t|won\x27t|haven\x27t|hasn\x27t|hadn\x27t|hardly|barely)\s+(?:\w+\s+){0,2}(?:good|great|nice|clean|friendly|helpful|worth|comfortable|happy|impressed|satisfied|special|better|best|fresh|working|available|responsive|attentive|professional|pleasant|quiet|safe|secure|adequate|acceptable|ok|okay|fine)\b'
    hits = re.findall(pat, t)
    if len(hits) >= 2:
        return 0
    if len(hits) == 1 and re.search(r'\b(?:disappointed|disappointing|dirty|poor|bad|terrible|worst|horrible|rude|unhelpful|broken|worn|overpriced|waste|avoid|complain|complaint)\b', t):
        return 0
    return -1

def lf_neg_room_facility_condition_lexbal(text):
    import re
    t = text.lower()
    for p in ['not noisy','not dirty','not smelly','not cramped','not dated','no bugs','no bed bugs','no cockroaches','no ants','no smell']:
        t = t.replace(p, ' ')
    neg = ['dirty','filthy','grimy','unclean','stained','stains','moldy','mouldy','mildew','musty','smelly','stinks','stink','bad smell','funny smell','odd smell','smelled bad','worn','worn out','dated','dingy','shabby','run down','rundown','neglected','poorly maintained','broken','out of order','leaking','leaked','leak','cracked','chipped','peeling','torn','threadbare','lumpy','cramped','tiny room','no hot water','cold water','low water pressure','no water pressure','poor water pressure','no air conditioning','no ac','not working','noisy','thin walls','cockroach','cockroaches','ants','bed bugs','bugs','uncomfortable','not clean','not fresh','not comfortable','not spacious','not modern']
    pos = ['spotless','immaculate','pristine','clean','modern','newly renovated','spacious','comfortable','luxurious','well maintained','fresh','bright','cozy','tidy']
    head = t[:int(len(t) * 0.65)]
    tail = t[int(len(t) * 0.65):]
    pn = r'\b(?:' + '|'.join(re.escape(w) for w in neg) + r')\b'
    pp = r'\b(?:' + '|'.join(re.escape(w) for w in pos) + r')\b'
    hn = len(re.findall(pn, head)); tn = len(re.findall(pn, tail))
    hp = len(re.findall(pp, head)); tp = len(re.findall(pp, tail))
    s = (hp + 2 * tp) - (hn + 2 * tn)
    hits = hn + tn
    if hits >= 2 and s <= -1:
        return 0
    if hits >= 1 and tn >= 1 and s <= 0:
        return 0
    return -1

def lf_neg_expectation_disappointment_lexbal(text):
    import re
    t = text.lower()
    pos = ['great','excellent','wonderful','amazing','beautiful','perfect','lovely','fantastic','friendly','helpful','clean','comfortable','spacious','enjoyed','loved','delicious','superb','fabulous','pleasant','impressed']
    neg = ['disappointed','disappointing','disappointment','not worth','waste of','never again','never return','not return','will not return','would not return','not recommend','wouldn\x27t recommend','overpriced','let down','rip off','ripped off','poor value','misleading','not as described','not what we','not what i','expected more','expected better','fell short','underwhelming','unacceptable','regret','avoid this','stay away','bad experience','no better than','worse than','should have been','supposed to be','not impressed','not satisfied','not happy','not pleased']
    head = t[:int(len(t) * 0.65)]
    tail = t[int(len(t) * 0.65):]
    pn = r'\b(?:' + '|'.join(re.escape(w) for w in neg) + r')\b'
    pp = r'\b(?:' + '|'.join(re.escape(w) for w in pos) + r')\b'
    hn = len(re.findall(pn, head)); tn = len(re.findall(pn, tail))
    hp = len(re.findall(pp, head)); tp = len(re.findall(pp, tail))
    s = (hp + 2 * tp) - (hn + 2 * tn)
    hits = hn + tn
    if hits >= 2 and s <= -2:
        return 0
    if hits >= 1 and tn >= 1 and s <= 0:
        return 0
    return -1

def lf_neg_service_attitude_lexbal(text):
    import re
    t = text.lower()
    neg = ['rude','unhelpful','unfriendly','incompetent','incompetence','ignored','ignorant','clueless','crabby','abrupt','condescending','dismissive','argumentative','argued','attitude','no apology','didn\x27t apologize','didn\x27t help','not helpful','refused','refuse to help','couldn\x27t be bothered','no one cared','nobody cared','not interested','slow service','poor service','bad service','no service','terrible service','horrible service','awful service','unprofessional','inattentive','indifferent','surly','sullen','snobby','snotty','patronizing','slow check in','slow check-in','long wait','waited forever','unresponsive','not responsive','never responded','no response','not friendly','ignored us']
    pos = ['friendly','helpful','attentive','courteous','polite','gracious','welcoming','accommodating','professional','efficient','went out of their way','nothing too much','always smiling']
    head = t[:int(len(t) * 0.65)]
    tail = t[int(len(t) * 0.65):]
    pn = r'\b(?:' + '|'.join(re.escape(w) for w in neg) + r')\b'
    pp = r'\b(?:' + '|'.join(re.escape(w) for w in pos) + r')\b'
    hn = len(re.findall(pn, head)); tn = len(re.findall(pn, tail))
    hp = len(re.findall(pp, head)); tp = len(re.findall(pp, tail))
    s = (hp + 2 * tp) - (hn + 2 * tn)
    hits = hn + tn
    if hits >= 2 and s <= -1:
        return 0
    if hits >= 1 and tn >= 1 and s <= 0:
        return 0
    return -1



def lf_neg_hygiene_comfort_lexbal(text):
    t = text.lower()
    strong = ['dirty', 'filthy', 'mold', 'mould', 'smelled', 'smell', 'stained', 'unclean', 'not clean', 'cockroach', 'bed bugs', 'bugs', 'no hot water', 'broken', 'leaking', 'worn out', 'uncomfortable', 'noisy', 'thin walls']
    weak = ['disappointing', 'disappointed', 'terrible', 'horrible', 'worst', 'poor', 'bad', 'tiny', 'hard bed', 'old', 'needs repair', 'unable']
    pos = ['clean room', 'spotless', 'very clean', 'clean and', 'clean hotel', 'comfortable', 'great location', 'nice staff', 'helpful staff', 'good breakfast', 'excellent', 'beautiful', 'lovely']
    s = sum(t.count(x) for x in strong)
    w = sum(t.count(x) for x in weak)
    p = sum(t.count(x) for x in pos)
    tail = t[int(len(t) * 0.65):]
    st = sum(tail.count(x) for x in strong)
    wt = sum(tail.count(x) for x in weak)
    pt = sum(tail.count(x) for x in pos)
    if s >= 1 and (s + 0.5 * w + st) > (p * 0.5 + pt):
        return 0
    if s >= 2:
        return 0
    if st >= 1 and (st + 0.5 * wt) >= pt:
        return 0
    return -1

def lf_neg_overall_verdict_tail_lexbal(text):
    t = text.lower()
    markers = ['overall', 'all in all', 'in conclusion', 'bottom line', 'to sum up', 'would not', 'wouldnt', 'never again', 'do not stay', 'dont stay', 'not worth', 'waste of money', 'disappointed', 'disappointing']
    neg = ['not worth', 'would not recommend', 'wouldnt recommend', 'never again', 'do not stay', 'dont stay', 'waste of money', 'disappointed', 'disappointing', 'terrible', 'horrible', 'worst', 'do not go', 'not return', 'wont be back', 'will not return', 'poor', 'bad experience']
    pos = ['highly recommend', 'would recommend', 'recommend this', 'loved', 'excellent', 'fantastic', 'amazing', 'perfect', 'best', 'beautiful', 'enjoyed', 'happy with']
    idx = -1
    for m in markers:
        j = t.rfind(m)
        if j > idx:
            idx = j
    tail = t[idx:] if idx >= 0 else t[int(len(t) * 0.7):]
    n = sum(tail.count(x) for x in neg)
    p = sum(tail.count(x) for x in pos)
    if n >= 1 and n > p:
        return 0
    if idx >= 0 and n >= 1 and p == 0:
        return 0
    return -1

def lf_neg_no_resolution_pattern(text):
    import re
    t = text.lower()
    pats = [r'\bno\s+(?:apology|refund|resolution|response|help|compensation)\b', r'\b(?:did|would|will)\s+not\s+(?:help|fix|refund|apologize|apologise|resolve|care)\b', r'\b(?:didnt|wouldnt|couldnt|wont)\s+(?:help|fix|refund|apologize|apologise|resolve|care)\b', r'\b(?:never|not)\s+(?:fixed|resolved|refunded|answered)\b', r'\bnothing\s+(?:was|were)\s+(?:done|fixed|resolved)\b', r'\brefused\s+to\s+(?:help|fix|refund|move|change)\b', r'\b(?:unable|unwilling)\s+to\s+(?:help|fix|resolve|refund)\b', r'\bno\s+one\s+(?:cared|helped|answered)\b']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_multiaspect_net_lexbal(text):
    t = text.lower()
    neg_phrases = ['not worth', 'waste of money', 'would not recommend', 'wouldnt recommend', 'never again', 'do not stay', 'dont stay', 'not as expected', 'not what we expected', 'poor service', 'rude staff', 'unhelpful', 'dirty room', 'dirty sheets', 'smelled', 'mold', 'broken', 'no hot water', 'disappointing', 'disappointed', 'terrible', 'horrible', 'worst', 'overpriced', 'unacceptable']
    pos_phrases = ['great location', 'great service', 'nice staff', 'good breakfast', 'clean room', 'comfortable', 'excellent', 'fantastic', 'loved', 'beautiful', 'perfect', 'best', 'overall good', 'good hotel', 'great hotel', 'nice hotel', 'great time', 'great trip', 'no qualms', 'highly recommend', 'would recommend', 'wonderful']
    tail = t[int(len(t) * 0.65):]
    seg = t.split('but')
    after_but = seg[-1] if len(seg) > 1 else ''
    neg = 0
    pos = 0
    neg_tail = 0
    pos_tail = 0
    neg_bt = 0
    pos_bt = 0
    for p in neg_phrases:
        c = t.count(p)
        if not p.startswith('not '):
            c -= t.count('not ' + p) + t.count('no ' + p) + t.count('never ' + p)
        if c > 0:
            neg += c
        ct = tail.count(p)
        if not p.startswith('not '):
            ct -= tail.count('not ' + p) + tail.count('no ' + p) + tail.count('never ' + p)
        if ct > 0:
            neg_tail += ct
        cb = after_but.count(p)
        if not p.startswith('not '):
            cb -= after_but.count('not ' + p) + after_but.count('no ' + p) + after_but.count('never ' + p)
        if cb > 0:
            neg_bt += cb
    for p in pos_phrases:
        pos += t.count(p)
        pos_tail += tail.count(p)
        pos_bt += after_but.count(p)
    score = neg + 2 * neg_tail + 2 * neg_bt - (pos + 1.5 * pos_tail + 1.5 * pos_bt)
    if neg >= 2 and score >= 2.0:
        return 0
    if neg >= 1 and neg_tail >= 2 and neg_tail > pos_tail:
        return 0
    return -1

LFS = [lf_positive_hotel_headline, lf_positive_helpful_staff, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_quality_lexicon_balance, lf_neg_tail_conclusion_lex, lf_neg_strong_rejection_pattern, lf_pos_value_clean_pattern, lf_neg_mixed_tail_lexbal, lf_neg_broad_lexbal, lf_pos_experience_lexbal, lf_neg_facility_service_pattern, lf_neg_negated_positive_pattern, lf_neg_room_facility_condition_lexbal, lf_neg_expectation_disappointment_lexbal, lf_neg_service_attitude_lexbal, lf_neg_hygiene_comfort_lexbal, lf_neg_overall_verdict_tail_lexbal, lf_neg_no_resolution_pattern, lf_neg_multiaspect_net_lexbal]
