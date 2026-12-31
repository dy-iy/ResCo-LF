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





def lf_positive_recommend_or_return(text):
    import re

    text = text.lower().replace("’", "'").replace("`", "'")
    pattern = (
        r"\b((?:not|never|n't|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:(?:highly|strongly|definitely) recommend|definitely (?:stay(?! away)|return|come back))\b"
        r"(?:\s+(not|n't|avoid|against|elsewhere))?"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is None and m.group(2) is None:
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




def lf_pos_lexicon_net(text):
    t = text.lower().replace("’", "'").replace("`", "'")
    for phrase in ("not recommend", "wouldn't recommend", "don't recommend", "cannot recommend", "can't recommend"):
        t = t.replace(phrase, "not_rec")
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'spacious', 'good value', 'value for money', 'well located', 'great location', 'pleasant', 'fantastic', 'delightful', 'impeccable', 'spotless', 'attentive', 'courteous']
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'rude', 'overpriced', 'smell', 'noisy', 'avoid', 'not worth', 'never again', 'poor', 'mediocre', 'shabby', 'stained', 'filthy', 'problem', 'complaint', 'unhelpful', 'unfriendly', 'unsafe', 'not_rec', 'not impressed', 'bad experience', 'poor service', 'worst service', 'disappointed', 'atrocious']
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    if p < 2:
        return ABSTAIN
    tail = t[int(len(t) * 0.65):]
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg)
    score = p + p_tail * 2 - (n * 2 + n_tail * 3)
    if score >= 4 and n <= p:
        return 1
    return ABSTAIN

def lf_neg_lexicon_net(text):
    t = text.lower()
    neg = ['dirty', 'horrible', 'worst', 'terrible', 'broken', 'uncomfortable', 'disappointing', 'disgusting', 'unacceptable', 'nightmare', 'filthy', 'stained', 'rude', 'overpriced', 'smell', 'smelled', 'noisy', 'leak', 'mold', 'cockroach', 'bug', 'avoid', 'beware', 'waste of money', 'never again', 'not worth', 'poor', 'mediocre', 'shabby', 'outdated', 'tired', 'worn', 'damp', 'cold water', 'no hot water', 'problem', 'complaint', 'unhelpful', 'indifferent', 'ripoff', 'rip off', 'misleading', 'not as described', 'not as pictured', 'not as expected', 'false advertising', 'bait and switch']
    pos = ['great', 'excellent', 'clean', 'comfortable', 'friendly', 'helpful', 'wonderful', 'loved', 'best', 'perfect', 'beautiful', 'amazing', 'superb', 'enjoyed', 'lovely', 'recommend', 'quiet', 'spacious', 'value', 'worth']
    n = sum(t.count(w) for w in neg)
    p = sum(t.count(w) for w in pos)
    if n < 2:
        return -1
    tail = t[int(len(t) * 0.6):]
    n_tail = sum(tail.count(w) for w in neg)
    p_tail = sum(tail.count(w) for w in pos)
    score = n + n_tail * 2 - (p + p_tail * 2)
    if score >= 2:
        return 0
    return -1

def lf_neg_tired_room(text):
    t = text.lower()
    neg = ['small', 'tired', 'dated', 'worn', 'shabby', 'outdated', 'needs renovation', 'needs updating', 'need renovation', 'seen better days', 'stained', 'broken', 'leaking', 'leak', 'mold', 'dirty', 'uncomfortable', 'loud', 'noisy', 'poor lighting', 'thin walls', 'hard bed', 'lumpy', 'smelly', 'smell', 'musty', 'damp', 'cracked', 'peeling', 'shower curtain', 'budget hotel', 'not worth']
    good = ['great', 'excellent', 'clean', 'comfortable', 'spacious', 'beautiful', 'perfect', 'wonderful', 'amazing', 'renovated', 'modern', 'new', 'lovely', 'delightful']
    n = sum(t.count(w) for w in neg)
    g = sum(t.count(w) for w in good)
    if n < 2:
        return -1
    score = n - g
    if score >= 2:
        return 0
    return -1

def lf_neg_service_failure(text):
    import re
    t = text.lower()
    patterns = ["no hot water", "no water for", "cold water", "did n'?t work", "did not work", "not working", "air ?condition(?:ing)? (?:was |did )?(?:not|n'?t|broken)", "broken air", "front desk (?:was |were )?(?:rude|unhelpful|indifferent)", "rude staff", "unhelpful staff", "waited .* (?:hour|hours)", "never (?:came|arrived|responded)", "no apology", "double (?:charged|billed)", "overcharged", "extra charge", "hidden (?:fees|charges)", "not cleaned", "never cleaned", "no (?:maid|housekeeping|clean) service", "ignored (?:our|my) complaint", "nothing was done"]
    strong = ["no hot water", "no water for", "cold water", "double (?:charged|billed)", "overcharged", "not cleaned", "never cleaned"]
    neg = sum(1 for p in patterns if re.search(p, t))
    strong_hit = sum(1 for p in strong if re.search(p, t))
    pos_words = ['great', 'excellent', 'wonderful', 'perfect', 'loved', 'best']
    p = sum(t.count(w) for w in pos_words)
    if neg >= 2:
        return 0
    if strong_hit >= 1 and p <= 1:
        return 0
    return -1



def lf_neg_not_quality_explicit(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot (a |very |really |that |so )?(good|great|clean|comfortable|nice|happy|impressed|satisfied|worth|recommend|recommended|acceptable)\b",
        r"\bnot (what we|what i|as|up to) (expected|expect|standard|advertised)\b",
        r"\b(?:wasn't|weren't|isn't|aren't|didn't|don't|doesn't|couldn't|wouldn't)\s+(?:a |very |really |that |so )?(?:good|great|clean|comfortable|nice|happy|impressed|satisfied|worth|recommend|recommended|acceptable)\b",
        r"\bnever (felt )?(good|comfortable|happy|clean)\b",
        r"\bfar from (good|great|clean|comfortable|satisfactory)\b",
        r"\bnowhere near (good|great|clean|comfortable|standard)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_rude_service_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|no|isn't|wasn't|aren't|weren't)\s+(rude|unhelpful|unprofessional|unfriendly|ignored|refused)\b", t):
        return -1
    terms = ["rude", "rudely", "unhelpful", "unprofessional", "inefficient", "unfriendly", "indifferent", "dismissive", "condescending", "ignored", "refused", "incompetent", "clueless", "nightmare", "attitude problem", "bad attitude", "no apology", "terrible service", "horrible service", "awful service", "poor service", "not helpful", "not interested"]
    score = 0
    hits = 0
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                continue
            score += 1
            hits += 1
    strong_terms = ["rude", "rudely", "unhelpful", "unprofessional", "incompetent", "clueless", "nightmare", "refused", "ignored"]
    for term in strong_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if not re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                return 0
    if score >= 2:
        return 0
    return -1

def lf_neg_sanitary_filth_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|no|isn't|wasn't|aren't|weren't)\s+(dirty|filthy|smelly|stained|moldy|dusty|unclean)\b", t):
        return -1
    terms = ["dirty", "filthy", "unclean", "unsanitary", "moldy", "mold", "mildew", "stained", "cockroach", "roach", "roaches", "bugs", "bedbugs", "odor", "odour", "smelly", "grimy", "dusty", "grubby", "soiled", "disgusting"]
    score = 0
    hits = 0
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            before = t[max(0, m.start() - 18):m.start()]
            if re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                continue
            score += 1
            hits += 1
    if re.search(r"\bsanitary issues?\b", t):
        score += 2
        hits += 1
    if re.search(r"\bnot clean\b", t):
        score += 2
        hits += 1
    strong_terms = ["filthy", "cockroach", "roach", "roaches", "bedbugs", "disgusting", "unsanitary", "unclean", "mold", "moldy", "not clean", "sanitary issues"]
    strong = False
    for term in strong_terms:
        for m in re.finditer(re.escape(term), t):
            before = t[max(0, m.start() - 18):m.start()]
            if not re.search(r"(not|never|no|isn't|wasn't|aren't|weren't)\s+$", before):
                strong = True
                break
        if strong:
            break
    if strong or score >= 2:
        return 0
    return -1

def lf_neg_value_starrating_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"not worth (the |a )?(money|price|cost|rate|stay)",
        r"waste of (money|time)",
        r"over[ -]?priced",
        r"rip[ -]?off",
        r"not (a )?(4|5|four|five)[ -]?star",
        r"does not warrant",
        r"not up to (a )?(4|5|four|five)[ -]?star",
        r"poor value",
        r"bad value",
        r"expected (much )?more for",
        r"not what (we|i) paid for",
        r"certainly does not warrant",
        r"not worth staying"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_pos_discourse_balance(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|never|do not|don't|would not|wouldn't)\s+(?:return|recommend|stay|book|again)\b", t):
        return -1
    if re.search(r"\b(?:beware|avoid|never again|worst|nightmare|unacceptable)\b", t):
        return -1
    pos = ["great", "excellent", "wonderful", "beautiful", "perfect", "amazing", "love", "loved", "clean", "comfortable", "friendly", "helpful", "nice", "best", "enjoyed", "recommend", "delicious", "spacious", "relaxing", "fantastic", "good", "convenient", "pleasant", "spotless", "superb", "impressed", "delightful"]
    neg = ["dirty", "horrible", "terrible", "worst", "broken", "ruined", "rude", "noisy", "cramped", "disappointing", "disappointed", "poor", "awful", "unacceptable", "overpriced", "smelled", "leak", "stained", "nightmare", "frustrating", "waste", "filthy", "nasty", "regretably", "regrettably", "unfortunately", "beware", "avoid", "dated", "tired", "bugs", "bites", "mold", "mould", "paper walls", "renovation"]
    pos_hit = 0
    neg_hit = 0
    for w in pos:
        pos_hit += len(re.findall(r"\b" + w + r"\b", t))
    for w in neg:
        neg_hit += len(re.findall(r"\b" + w + r"\b", t))
    neg_pos = re.findall(r"(?:not|no|never|n't)\s+(?:very\s+)?(great|good|clean|comfortable|friendly|helpful|nice|worth|impressed|recommend|best|return|stay|as expected|what we expected)", t)
    pos_hit -= 3 * len(neg_pos)
    pos_hit += 2 * len(re.findall(r"\bnot bad\b", t))
    n = len(t)
    tail = t[int(n * 0.65):] if n > 200 else t
    for w in pos:
        pos_hit += 2 * len(re.findall(r"\b" + w + r"\b", tail))
    for w in neg:
        neg_hit += 2 * len(re.findall(r"\b" + w + r"\b", tail))
    if pos_hit - neg_hit >= 5 and pos_hit >= 5:
        return 1
    return -1

def lf_neg_discourse_balance(text):
    import re
    t = text.lower()
    neg = ["dirty", "horrible", "disappointing", "disappointed", "terrible", "worst", "broken", "ruined", "mistake", "unable", "poor", "bad", "awful", "nasty", "unacceptable", "overpriced", "rude", "unhelpful", "noisy", "cramped", "filthy", "smelled", "smell", "leak", "leaking", "stained", "refund", "complaint", "complained", "nightmare", "frustrating", "waste", "lacking", "outdated", "dated"]
    pos = ["great", "excellent", "wonderful", "beautiful", "perfect", "amazing", "love", "loved", "clean", "comfortable", "friendly", "helpful", "nice", "best", "enjoyed", "delicious", "spacious", "relaxing", "fantastic", "good"]
    neg_hit = 0
    pos_hit = 0
    for w in neg:
        neg_hit += len(re.findall(r"\b" + w + r"\b", t))
    for w in pos:
        pos_hit += len(re.findall(r"\b" + w + r"\b", t))
    negated = re.findall(r"(?:not|n't|no|never)\s+(?:very\s+)?(clean|good|great|nice|helpful|friendly|comfortable|worth|happy|impressed|recommend|working|work)", t)
    neg_hit += 3 * len(negated)
    neg_hit += 3 * len(re.findall(r"\bno\s+(?:hot water|air conditioning|housekeeping|towels|service|apology|response|parking)\b", t))
    n = len(t)
    tail = t[int(n * 0.65):] if n > 200 else t
    for w in neg:
        neg_hit += 2 * len(re.findall(r"\b" + w + r"\b", tail))
    for w in pos:
        pos_hit += 2 * len(re.findall(r"\b" + w + r"\b", tail))
    if neg_hit - pos_hit >= 4 and neg_hit >= 3:
        return 0
    return -1

def lf_pos_verdict_phrases(text):
    import re
    t = text.lower()
    strong = ["home away from home", "home from home", "felt like home", "exceeded expectations", "exceeded my expectations", "exceeded our expectations", "did not disappoint", "didn't disappoint", "can't wait to go back", "cannot wait to go back", "can't wait to return", "cannot wait to return", "loved every minute", "worth every penny", "no complaints", "no regrets", "would stay again", "would stay here again", "would definitely stay again", "would return", "would go back", "would come back", "not a single complaint", "nothing to complain", "can't complain", "cannot complain", "will definitely be back", "will be back", "location location"]
    mild = ["didn't mind", "did not mind", "no problem", "no problems", "no issue", "no issues", "no big deal"]
    sc = 0
    for p in strong:
        if p in t:
            sc += 2
    for p in mild:
        if p in t:
            sc += 1
    if sc >= 2:
        return 1
    return -1

def lf_neg_verdict_phrases(text):
    import re
    t = text.lower()
    pats = [r"would\s+not\s+recommend", r"wouldn't\s+recommend", r"would\s+not\s+stay", r"wouldn't\s+stay", r"would\s+never\s+stay", r"will\s+not\s+be\s+back", r"won't\s+be\s+back", r"will\s+not\s+return", r"won't\s+return", r"never\s+again", r"do\s+not\s+stay", r"don't\s+stay", r"stay\s+away", r"not\s+worth\s+the\s+(money|price)", r"not\s+worth\s+it", r"not\s+worth\s+a", r"waste\s+of\s+(money|time)", r"not\s+as\s+advertised", r"not\s+what\s+we\s+(expected|booked|paid\s+for)", r"deeply\s+disappointed", r"extremely\s+disappointed", r"totally\s+disappointed", r"very\s+disappointed", r"big\s+mistake", r"worst\s+(hotel|stay|experience|vacation|resort)", r"avoid\s+this\s+(hotel|place|resort)", r"false\s+advertising"]
    sc = 0
    for p in pats:
        if re.search(p, t):
            sc += 2
    if sc >= 2:
        return 0
    return -1



def lf_neg_food_dining_lex(text):
    import re
    t = text.lower()
    neg = ["food was awful", "food was terrible", "food was horrible", "food was bad", "food was poor", "food was mediocre", "food was disappointing", "food was bland", "food was cold", "food was inedible", "food was not good", "food was not great", "food terrible", "food horrible", "food awful", "food bad", "food poor", "food mediocre", "food disappointing", "bad food", "terrible food", "horrible food", "awful food", "poor food", "mediocre food", "disappointing food", "worst food", "inedible", "horrendous food", "food quality poor", "food quality bad", "food lacked", "buffet was poor", "buffet poor", "buffet disappointing", "restaurant was poor", "dining disappointing", "dining poor", "meals were poor", "meal was poor", "food cold"]
    pos = ["food was great", "food was good", "food was excellent", "food was amazing", "food was delicious", "food was wonderful", "great food", "good food", "excellent food", "delicious", "amazing food", "wonderful food", "loved the food", "food delicious", "food excellent", "food great", "food good", "food amazing", "best food"]
    net = 0
    cnt = 0
    n = len(t)
    cut = int(n * 0.65)
    for p in neg:
        idx = t.find(p)
        while idx != -1:
            w = 2 if idx >= cut else 1
            net += w
            cnt += 1
            idx = t.find(p, idx + 1)
    for p in pos:
        idx = t.find(p)
        while idx != -1:
            w = 2 if idx >= cut else 1
            pre = t[max(0, idx - 4):idx]
            if "not" in pre or "n't" in pre:
                net += w
            else:
                net -= w
            cnt += 1
            idx = t.find(p, idx + 1)
    if net >= 2 and cnt >= 1:
        return 0
    if net >= 1 and ("inedible" in t or "horrendous" in t or "worst food" in t):
        return 0
    return -1

def lf_neg_noise_comfort_lex(text):
    import re
    t = text.lower()
    neg = ["noisy", "noise", "thin walls", "paper thin walls", "could not sleep", "couldn't sleep", "could not get to sleep", "woken up", "wake up", "traffic noise", "street noise", "banging", "shouting", "loud music", "loud until", "uncomfortable bed", "uncomfortable", "lumpy mattress", "lumpy", "hard mattress", "hard bed", "sagging", "stuffy", "no air conditioning", "broken air conditioning", "air conditioning broken", "no heating", "too hot", "too cold", "cold room", "hot room", "earplugs", "dripping", "creaking", "sleepless", "no sleep", "kept us awake", "woken by", "thin wall"]
    pos = ["quiet", "peaceful", "comfortable bed", "comfortable", "slept well", "great sleep", "good night's sleep", "no noise", "quiet room", "soundproof", "relaxing", "very quiet", "nice and quiet"]
    net = 0
    cnt = 0
    n = len(t)
    cut = int(n * 0.65)
    for p in neg:
        idx = t.find(p)
        while idx != -1:
            w = 2 if idx >= cut else 1
            net += w
            cnt += 1
            idx = t.find(p, idx + 1)
    for p in pos:
        idx = t.find(p)
        while idx != -1:
            w = 2 if idx >= cut else 1
            pre = t[max(0, idx - 4):idx]
            if "not" in pre or "n't" in pre:
                net += w
            else:
                net -= w
            cnt += 1
            idx = t.find(p, idx + 1)
    strong = ["could not sleep", "couldn't sleep", "woken up", "paper thin walls", "thin walls", "uncomfortable bed", "no air conditioning", "broken air conditioning", "no heating", "kept us awake", "earplugs", "sleepless", "no sleep"]
    if net >= 2 and cnt >= 1:
        return 0
    if net >= 1 and any(s in t for s in strong):
        return 0
    return -1

def lf_neg_mixed_disappointment_markers(text):
    import re
    t = text.lower()
    pats = [r"good news[^.]{0,50}bad news", r"bad news[^.]{0,50}good news", r"hate to (say|think|admit)", r"wanted to (like|love) (this|the|our|that)", r"(what a|such a|big|huge|real|massive|total) let[- ]?down", r"(was|were|felt|feeling) (a )?let down", r"let down by", r"(what a|such a|big|huge|massive|total|real) disappoint", r"(very|really|extremely|bitterly|deeply|rather|quite|so) disappoint", r"disappointing (stay|experience|hotel|room|holiday|vacation|trip|visit)", r"disappointed (with|in|by) (the|this|our|their|my)", r"(did ?n't|did not|does not|doesn't) (live up to|match)", r"not live up to", r"failed to (meet|live up)", r"(not|n't) what (we|i) (expected|hoped|wanted)", r"expected more (from|of) (the|this|our)"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_strict_verdict_global(text):
    import re
    t = text.lower()
    verdict = ["would not stay", "will not stay", "wont stay", "won't stay", "would never stay", "will never stay", "would not return", "will not return", "wouldn't return", "wont return", "won't be back", "will not be back", "never again", "do not stay", "don't stay", "do not book", "don't book", "not recommend", "cannot recommend", "can't recommend", "stay somewhere else", "stay elsewhere", "choose another hotel", "look elsewhere", "save your money", "save yourself", "avoid this hotel", "avoid this place", "should have stayed", "wish we had stayed", "wish i had stayed", "worst hotel", "worst stay", "worst experience", "worst place"]
    pos_completion = ["anywhere else", "any place else", "elsewhere", "enough", "more highly", "recommend more", "it more", "highly recommend", "anywhere", "other hotel", "longer", "sooner", "here"]
    defect = ["dirty", "filth", "rude", "noise", "noisy", "broken", "disappoint", "poor", "terrible", "awful", "horrible", "uncomfortable", "cold", "smell", "bad", "worst", "not worth", "overpriced", "unfriendly", "unhelpful", "ignor", "fail", "problem", "issue", "complaint", "stain", "worn", "shabby", "damp", "dated", "tiny", "mediocre", "closed", "cancel", "overbook", "unacceptable"]
    found = False
    for p in verdict:
        idx = t.find(p)
        while idx != -1:
            window = t[idx + len(p): idx + len(p) + 18]
            if not any(pc in window for pc in pos_completion):
                found = True
                break
            idx = t.find(p, idx + 1)
        if found:
            break
    if not found:
        return -1
    if not any(d in t for d in defect):
        return -1
    return 0

LFS = [lf_positive_hotel_headline, lf_positive_recommend_or_return, lf_negative_hotel_headline, lf_negative_room_condition, lf_negative_avoid_or_reject, lf_pos_lexicon_net, lf_neg_lexicon_net, lf_neg_tired_room, lf_neg_service_failure, lf_neg_not_quality_explicit, lf_neg_rude_service_lex, lf_neg_sanitary_filth_lex, lf_neg_value_starrating_pattern, lf_pos_discourse_balance, lf_neg_discourse_balance, lf_pos_verdict_phrases, lf_neg_verdict_phrases, lf_neg_food_dining_lex, lf_neg_noise_comfort_lex, lf_neg_mixed_disappointment_markers, lf_neg_strict_verdict_global]
