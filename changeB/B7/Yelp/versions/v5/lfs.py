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
    t = text.lower().replace("’", "'")
    phrase_re = (
        r"\b((?:not|never|wouldn'?t|don'?t|won'?t)(?:\s+\w+){0,2}\s+)?"
        r"(highly recommend|will (?:definitely |certainly )?(?:be back|return)|"
        r"can'?t wait to (?:go back|return)|love this place)\b"
    )
    override = re.compile(
        r"\b(?:won'?t be back|will not be back|will not be going back|won'?t be going back|"
        r"never coming back|never again|(?:do not|don'?t|wouldn'?t) recommend|"
        r"worst (?:service|experience|meal|food|place|restaurant)|"
        r"will not return|won'?t return)\b"
    )
    hedge_before = re.compile(
        r"\b(?:used to|normally|usually|wanted to|want to|would love to|hope to|hoped to|"
        r"tried to|expected to|thought i(?:'d| would)|previously|earlier|last time|in the past|"
        r"(?:left|wrote|posted)\s+(?:a\s+)?review\s+before)\b(?:\s+\w+){0,5}\s*$"
    )
    rec_other = re.compile(
        r"\b(?:any other|another|other (?:place|service|company|restaurant|salon|shop|vendor|professional)|"
        r"somewhere else|someone else|not to|against|avoid)\b"
    )
    tentative = re.compile(
        r"\b(?:hope|hoping|hopefully)\s+(?:to\s+)?(?:upgrade|improve|update)\b|"
        r"\bif\s+(?:they|it|service|the service)\s+improv(?:e|es|ed)\b"
    )
    for m in re.finditer(phrase_re, t):
        if m.group(1) is not None:
            continue
        phrase = m.group(2)
        before = t[max(0, m.start() - 55):m.start()]
        after = t[m.end():m.end() + 55]
        if phrase == "love this place":
            if hedge_before.search(before):
                continue
            if override.search(t):
                continue
        elif phrase == "highly recommend":
            if rec_other.search(after):
                continue
            if override.search(t):
                continue
        elif phrase.startswith("will"):
            if tentative.search(after):
                continue
            if override.search(t):
                continue
        else:
            if override.search(t):
                continue
        return 1
    return -1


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
    neg = ["worst", "terrible", "awful", "rude", "disgusting", "horrible", "inedible", "never again", "not worth", "overpriced", "bland", "soggy", "disappoint", "gross", "nasty", "unacceptable", "refund", "frustrat", "expensive", "poor quality", "poor service", "bad", "worse", "mediocre", "unfriendly", "slow service", "too slow", "dirty place", "dirty bathroom", "dirty floor", "waste", "not good", "not great", "complain", "complaint", "sucks", "sucked", "annoying", "annoyed", "unprofessional", "understaff", "under staffed"]
    sn = re.compile(
        r"\b(?:frustrat\w*|disappoint\w*|worst (?:service|experience|meal|food|place|restaurant)|"
        r"never again|too expensive|poor quality|poor service|bad review|mediocre|inedible|"
        r"disgusting|horrible|terrible|awful|rude|refund|overpriced|"
        r"not (?:that |very )?good|not great|wasn't (?:that )?good|"
        r"(?:way|much|far) better(?! than)|"
        r"(?:won'?t|wont)\s+(?:\w+\s+){0,3}(?:give|be back|return|recommend|come back|go back|eat)|"
        r"(?:don'?t|do not|never)\s+waste\b|"
        r"wish(?:ed)?\s+(?:that\s+)?(?:the|it|they|this|my|our|their)\b[^.]{0,30}\b(?:was|were|had|would|could)\b|"
        r"complain\w*|unprofessional|under ?staff\w*|get a clue|"
        r"can(?: all)? do better|death trap|absent[- ]?minded|unsafe|negligent|"
        r"(?:won'?t|cannot|can'?t|will not|not)\s+(?:say(?!\s+enough)|recommend|endorse)\b|"
        r"don'?t\s+think\b[^.]{0,40}\b(?:go back|return|recommend)\b|"
        r"meh|eh)\b"
    )
    neg_cue = re.compile(
        r"\b(?:not|never|no|isn'?t|wasn'?t|aren'?t|weren'?t|don'?t|doesn'?t|didn'?t|won'?t|wouldn'?t|can'?t|hardly|barely)\b(?:\s+\w+){0,2}\s*$"
    )
    for m in sn.finditer(t):
        pre = t[max(0, m.start() - 20):m.start()]
        if neg_cue.search(pre):
            continue
        return -1
    pos_hits = 0
    neg_hits = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            pre = t[max(0, m.start() - 18):m.start()]
            if neg_cue.search(pre):
                neg_hits += 1
            else:
                pos_hits += 1
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w), t):
            pre = t[max(0, m.start() - 18):m.start()]
            if neg_cue.search(pre):
                continue
            neg_hits += 1
    tail = t[int(len(t) * 0.62):]
    tp = 0
    tn = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", tail):
            pre = tail[max(0, m.start() - 18):m.start()]
            if neg_cue.search(pre):
                tn += 1
            else:
                tp += 1
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w), tail):
            pre = tail[max(0, m.start() - 18):m.start()]
            if neg_cue.search(pre):
                continue
            tn += 1
    if tn > 0 and tp == 0:
        return -1
    if tn >= 2 and tn > tp:
        return -1
    if neg_hits >= 2:
        return -1
    score = (pos_hits - neg_hits) + (tp - tn)
    if pos_hits >= 3 and neg_hits <= 1 and score >= 5 and (tp >= 1 or tn == 0):
        return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower().replace("’", "'")
    t = re.sub(r"(?:can'?t|cannot|won'?t|wouldn'?t)\s+recommend[^.!?]{0,40}\b(?:enough|highly)\b", " ", t)
    p = r"(never again|never coming back|not coming back|won'?t be (?:back|returning)|will not be back|would not (?:go back|return)|wouldn'?t (?:go back|return|recommend)|(?:do not|don'?t) recommend|don'?t waste (?:your )?(?:money|time)|save (?:your )?(?:money|time)|stay away|steer clear|avoid (?:this place|at all costs)|not worth (?:the |it|your |my )|worst (?:experience|service|meal|food|place|restaurant|burger|pizza)|go somewhere else|eat elsewhere|find (?:a )?better|zero stars|0 stars|one star|waste of (?:money|time)|can'?t recommend)"
    m = re.search(p, t)
    if not m:
        return -1
    strong_pos = re.compile(r"\b(?:recommend\w*|love\w*|favorite|favourite|awesome|amazing|fantastic|excellent|perfect|best|wonderful|great|good|friendly|impressed|enjoyed)\b")
    venue = {"place", "restaurant", "hotel", "joint", "spot", "business", "company", "clinic", "salon", "shop", "here", "there", "it", "this", "that", "them"}
    after = t[m.end():m.end() + 45]
    scope = re.match(r"\s*(?:of|from)\s+(?:the\s+|a\s+|an\s+|their\s+|that\s+|this\s+)?([a-z]+)", after)
    if scope and scope.group(1) not in venue and strong_pos.search(t):
        return -1
    if m.group(1) in ("stay away", "steer clear", "avoid this place") and strong_pos.search(t[int(len(t) * 0.55):]):
        return -1
    return 0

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



def lf_neg_service_wait_lex(text):
    t = text.lower()
    neg = ["waited", "waiting", "wait ", "wait,", "minutes", "hour", "told", "asked", "ignored", "forgot", "never came", "wrong order", "rude", "unfriendly", "inattentive", "hostess", "waitress", "waiter", "server", "manager", "overcharged", "charged twice", "no apology", "poor service", "bad service", "service was slow", "service is slow", "took forever", "attitude", "forgotten", "had to ask", "had to wait"]
    pos = ["food was good", "food is good", "good food", "delicious", "friendly", "great", "love", "amazing", "tasty", "fresh", "nice", "recommend", "best", "awesome", "enjoyed", "perfect"]
    neg_count = 0
    pos_count = 0
    for w in neg:
        neg_count += t.count(w)
    for w in pos:
        pos_count += t.count(w)
    tail = t[int(len(t) * 0.65):]
    neg_tail = sum(1 for w in neg if w in tail)
    pos_tail = sum(1 for w in pos if w in tail)
    contrast = max([t.rfind(x) for x in ["but ", "however", "unfortunately", "overall", "bottom line", " in the end", "that said"]])
    if contrast != -1:
        ct = t[contrast:]
    else:
        ct = tail
    neg_ct = sum(1 for w in neg if w in ct)
    pos_ct = sum(1 for w in pos if w in ct)
    neg_score = neg_count + 0.6 * neg_tail + 0.8 * neg_ct
    pos_score = pos_count + 0.6 * pos_tail + 0.8 * pos_ct
    if neg_score >= 2.0 and neg_score - pos_score >= 1.2 and neg_count >= 2:
        return 0
    return -1

def lf_pos_short_strong_lex(text):
    import re
    t = text.lower().strip()
    if len(t) > 220:
        return -1
    pos = ["great", "delicious", "love", "friendly", "definitely", "amazing", "awesome", "fun", "favorite", "tasty", "quick", "best", "good", "nice", "clean", "fresh", "perfect", "recommend", "yummy", "fantastic", "excellent", "will be back", "come back", "worth it"]
    neg = ["bad", "horrible", "worst", "rude", "slow", "disappointed", "disappointing", "not good", "not great", "never again", "won't", "didn't like", "overpriced", "dirty", "bland", "dry", "cold", "meh", "terrible", "awful"]
    pc = sum(t.count(w) for w in pos)
    nc = sum(t.count(w) for w in neg)
    if re.search(r"(?:not|n't|never) (?:good|great|nice|clean|fresh|worth|recommend)", t):
        return -1
    if pc >= 1 and nc == 0:
        return 1
    if pc >= 2 and pc > nc * 2:
        return 1
    return -1

def lf_neg_hype_value_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"(?:don'?t|do not) (?:get|understand) the (?:hype|fuss|reviews|ratings|big deal)",
        r"(?:not|isn'?t|wasn'?t) worth (?:the )?(?:hype|wait|price|money|it|calories)",
        r"(?:overhyped|overrated|over-priced|overpriced)",
        r"(?:save|waste) (?:your|my|our) (?:money|time)",
        r"(?:would|will) (?:we|i|you) (?:come|go|be) back[^.!?]{0,20}[?][ ]*(?:no|nope|not|definitely not)",
        r"(?:first|last) and (?:last|only) (?:time|visit)",
        r"(?:never|not) (?:come|coming|go|going|be) back",
        r"(?:skip|avoid) (?:this|that) (?:place|restaurant|spot|one)",
        r"(?:little|nothing) to (?:draw|bring) me back",
        r"no reason to (?:return|come back|go back)",
        r"not worth (?:a|the) (?:visit|trip)",
        r"(?:price|prices|cost) (?:is|are|was|were) (?:too|way too|ridiculously) (?:high|expensive)",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_letdown_tail_lex(text):
    import re
    t = text.lower()
    neg = ["disappointed", "disappointing", "not impressed", "mediocre", "just okay", "just ok", "nothing special", "not worth", "overpriced", "not what it used to be", "first and last", "won't be back", "won't be returning", "never again", "not coming back", "no reason to return", "don't get the hype", "inconsistent", "meh", "not good", "wasn't good", "not great", "wasn't great", "not fresh", "lacking", "bland", "dry", "cold", "salty", "let down", "letdown", "sad to say", "hate to say", "wanted to like", "not as good", "worse", "worse than"]
    pos = ["good", "great", "delicious", "love", "favorite", "amazing", "friendly", "nice", "best", "tasty", "fresh", "recommend", "awesome", "perfect", "enjoyed", "like"]
    neg_count = sum(t.count(w) for w in neg)
    pos_count = sum(t.count(w) for w in pos)
    tail = t[int(len(t) * 0.65):]
    contrast_pos = max([t.rfind(x) for x in [" but ", "however", "unfortunately", "overall", "bottom line", " in the end", "that said", "sadly"]])
    ctail = t[contrast_pos:] if contrast_pos != -1 else tail
    neg_tail = sum(1 for w in neg if w in ctail)
    pos_tail = sum(1 for w in pos if w in ctail)
    neg_score = neg_count + 1.2 * neg_tail
    pos_score = pos_count + 1.2 * pos_tail
    if re.search(r"(?:come back|return|recommend|worth it|go back)[^.!?]{0,25}[?][ ]*(?:no|nope|definitely not|not a chance)", t):
        return 0
    if neg_score >= 2.0 and neg_score - pos_score >= 1.0 and neg_tail >= 1:
        return 0
    return -1

def lf_pos_exceed_expectation_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"(?:better|tastier|nicer|cheaper|faster|more) than (?:i )?(?:expected|anticipated|thought)",
        r"(?:exceeded|beyond) (?:my|our|all) expectations",
        r"(?:pleasantly|very) surprised",
        r"(?:not sure|don'?t know) what(?:'s| is)? (?:with|up with) (?:all )?the (?:bad|2|two|low|negative) (?:star |stars |reviews|ratings)",
        r"(?:give|try) (?:it|this place|them) an? (?:honest )?(?:open[- ]minded )?(?:try|chance)",
        r"(?:i|we) (?:will|'ll|would) (?:definitely )?(?:be back|come back|return|go back)",
        r"(?:will|going to) (?:definitely )?(?:be|come|go) back",
        r"(?:the )?best [a-z ]{0,25} (?:i'?ve|i have) (?:ever )?(?:had|been to|tried|found)",
        r"(?:never|not) (?:been )?disappointed",
        r"(?:cannot|can'?t|couldn'?t) (?:recommend|say enough good|wait to)",
        r"(?:highly|definitely|absolutely) recommend",
        r"(?:this|it) is (?:a )?(?:must|definite) (?:try|visit|go)",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_food_quality_balance(text):
    import re
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    neg_food = ['bland', 'dry', 'cold', 'overcooked', 'undercooked', 'soggy', 'tasteless', 'flavorless', 'disgusting', 'horrible', 'awful', 'terrible', 'worst', 'inedible', 'mushy', 'stale', 'greasy', 'burnt', 'raw', 'mediocre', 'disappoint', 'not good', 'wasnt good', 'not great', 'wasnt great', 'not fresh', 'not tasty', 'bad']
    pos_food = ['delicious', 'tasty', 'fresh', 'flavorful', 'flavourful', 'amazing', 'excellent', 'perfect', 'best', 'love', 'loved', 'wonderful', 'fantastic', 'superb', 'yummy', 'mouthwatering', 'heavenly', 'incredible', 'outstanding', 'great', 'high quality', 'favorite', 'awesome', 'so good', 'really good']
    strong_neg = ['destroy', 'hate', 'demise', 'unfair', 'never again', 'wont be back', 'will not be back', 'worst', 'horrible', 'terrible', 'disgusting', 'filthy', 'rude', 'unprofessional', 'not recommend', 'dont recommend', 'waste', 'regret', 'disappoint', 'avoid', 'should have gone', 'shouldve gone', 'scam']
    neg_small = ('bland', 'dry', 'cold', 'soggy', 'tasteless', 'stale', 'greasy', 'burnt', 'raw', 'mushy', 'mediocre', 'bad')
    neg_cue = re.compile(r"\b(?:not|never|no|isn'?t|wasn'?t|aren'?t|weren'?t|hardly|barely)\b(?:\s+\w+){0,2}\s*$")
    veto = re.compile(r"\b(?:can'?t|cannot|won'?t|wouldn'?t|do not|don'?t)\s+(?:recommend|come back|go back|return)\b|\bnot worth\b|\bunacceptable\b|\b(?:i|we)(?:'?m|'?re| am| are)?\s+(?:pretty |so |very |really |a bit |kind of )?(?:hurt|angry|furious|upset|sad|saddened|bored|offended)\b|\b(?:felt|feel|was|were)\s+(?:pretty |so |very |really |a bit |kind of )?(?:hurt|angry|furious|upset|sad|disappointed|disgusted|bored|offended|underwhelm\w*)\b|\bno longer\b|\bused to (?:love|be|like)\b|\bnot what it used to be\b|\bnothing (?:special|out of this world|to write home about)\b|\bworse than\b")
    ps = 0
    for w in pos_food:
        for m in re.finditer(re.escape(w), t):
            pre = t[max(0, m.start() - 22):m.start()]
            if neg_cue.search(pre) or re.search(r"\bused to\b[\w\s]{0,6}$", pre):
                continue
            ps += 1
            break
    ns = 0
    for w in neg_food:
        for m in re.finditer(re.escape(w), t):
            pre = t[max(0, m.start() - 22):m.start()]
            if w in neg_small and neg_cue.search(pre):
                continue
            ns += 1
            break
    sn = 0
    for w in strong_neg:
        if w in t:
            sn += 1
    tail = t[int(len(t) * 0.65):]
    tail_pos = 0
    for w in ['delicious', 'amazing', 'love', 'loved', 'best', 'favorite', 'perfect', 'excellent', 'wonderful', 'fantastic', 'awesome', 'so good', 'really good', 'will be back', 'be back', 'highly recommend', 'go again']:
        if w in tail:
            idx = tail.find(w)
            pre = tail[max(0, idx - 20):idx]
            if neg_cue.search(pre):
                continue
            tail_pos += 1
    if veto.search(t):
        return -1
    if sn >= 1:
        if ps >= 5 and ns <= 0 and tail_pos >= 1:
            return 1
        return -1
    if ps >= 3 and ps - ns >= 2:
        return 1
    if tail_pos >= 2 and ps >= 2 and ns <= 1:
        return 1
    return -1

def lf_neg_mediocre_balance(text):
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    neg_phr = ['mediocre', 'bland', 'pretty average', 'just average', 'was average', 'very average', 'fairly average', 'forgettable', 'unremarkable', 'lackluster', 'underwhelming', 'so-so', 'so so', 'meh', 'nothing special', 'nothing to write home', 'just ok', 'just okay', 'was just ok', 'pretty ok', 'pretty okay', 'only ok', 'was ok', 'was okay', 'wasnt impressed', 'not impressed', 'could be better', 'wasnt great', 'not great', 'nothing amazing', 'nothing impressive', 'nothing particularly', 'nothing stood out', 'wasnt anything', 'subpar', 'sub par', 'on the fence', 'not worth', 'disappointing', 'disappointed', 'not good', 'wasnt good', 'doesnt match', 'dont match', 'matches the prices', 'more friendly', 'lacked', 'lacking', 'fell short', 'left much to be desired', 'not as good', 'wasnt as good', 'not what i expected', 'not up to par', 'mediocrity', 'unimpressed']
    pos_phr = ['amazing', 'delicious', 'love', 'loved', 'excellent', 'wonderful', 'fantastic', 'perfect', 'favorite', 'best', 'awesome', 'outstanding', 'fresh', 'tasty', 'friendly', 'great']
    ns = 0
    for w in neg_phr:
        if w in t:
            ns += 1
    ps = 0
    for w in pos_phr:
        if w in t:
            ps += 1
    tail = t[int(len(t) * 0.65):]
    tail_neg = ['not worth', 'disappointed', 'disappointing', 'wont be back', 'will not be back', 'nothing special', 'wasnt good', 'not good', 'unfortunately', 'subpar', 'mediocre', 'should have', 'would have been', 'only ok', 'just ok', 'was ok', 'was okay', 'nothing stood out', 'not impressed']
    for w in tail_neg:
        if w in tail:
            ns += 1
            break
    if ns >= 2 and ns - ps >= 2:
        return 0
    return -1

def lf_neg_final_verdict_lex(text):
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    neg = ['never again', 'wont be back', 'will not be back', 'not going back', 'wont return', 'will not return', 'not recommend', 'do not recommend', 'dont recommend', 'wouldnt recommend', 'stay away', 'save your money', 'go elsewhere', 'waste of', 'unfair', 'rip off', 'ripoff', 'horrible', 'disgusting', 'filthy', 'rude', 'unprofessional', 'terrible', 'awful', 'worst', 'went downhill', 'gone downhill', 'not what it used to be', 'used to be good', 'should have gone', 'shouldve gone', 'regret', 'disappoint', 'not worth', 'destroy', 'hate', 'nasty', 'demise', 'scam']
    pos = ['great', 'delicious', 'amazing', 'love', 'loved', 'excellent', 'wonderful', 'fantastic', 'perfect', 'favorite', 'awesome', 'best', 'friendly', 'highly recommend']
    ns = 0
    for w in neg:
        if w in t:
            ns += 1
    ps = 0
    for w in pos:
        if w in t:
            ps += 1
    tail = t[int(len(t) * 0.6):]
    tail_neg = ['never again', 'wont be back', 'not recommend', 'dont recommend', 'stay away', 'save your money', 'not worth', 'disappoint', 'horrible', 'worst', 'avoid', 'unfortunately', 'should have just', 'should have gone', 'shouldve gone', 'hate', 'unfair', 'waste', 'wont return', 'not going back', 'destroy', 'demise', 'nasty', 'scam']
    tn = 0
    for w in tail_neg:
        if w in tail:
            tn += 1
    if tn >= 1 and ns >= 2 and ns > ps:
        return 0
    return -1

def lf_neg_attitude_clean_pattern(text):
    import re
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    if re.search(r'(not|never|wasnt|isnt|no|without)\s+(rude|unfriendly|condescending|dirty|filthy|disgusting|unsanitary|attitude)', t):
        return -1
    pats = [
        r'\b(rude|unfriendly|condescending|dismissive|unprofessional|disrespectful|hostile|snotty|bitchy|snarky)\b',
        r'\b(filthy|disgusting|unsanitary|grimy|smelly)\b',
        r'\b(staff|server|waitress|waiter|manager|employee|cashier|owner)\b[^.]{0,50}\b(ignored|yelled|shouted|argued|lied|hung up|walked away|bad attitude|attitude problem|had an attitude|didnt help|wouldnt help|hate their|hated their|hate it)\b',
        r'\b(unfair|wrongfully|incorrectly|falsely)\b[^.]{0,40}\b(charge|charged|billing|bill|refund|fee|fees)\b',
        r'\b(customer service)\b[^.]{0,60}\b(horrible|terrible|awful|worst|poor|bad|nonexistent|non-existent|unhelpful)\b',
        r'\b(horrible|terrible|awful|worst|poor|bad|nonexistent|non-existent)\b[^.]{0,30}\b(customer service|service|staff)\b'
    ]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 0
    if re.search(r'\b(rude|unprofessional|disrespectful|filthy|disgusting|unsanitary)\b', t) and re.search(r'\b(staff|server|waitress|waiter|manager|employee|restaurant|place|hotel|business)\b', t):
        return 0
    return -1

def lf_pos_exclaim_enthusiasm(text):
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    ex = text.count('!')
    if ex < 2:
        return -1
    pos = ['amazing', 'awesome', 'wonderful', 'delicious', 'love', 'loved', 'best', 'perfect', 'favorite', 'yum', 'wow', 'fantastic', 'excellent', 'great', 'so good', 'missing out', 'gem', 'must try', 'highly recommend', 'definitely', 'incredible', 'superb', 'tasty', 'fresh']
    neg = ['worst', 'horrible', 'terrible', 'disgusting', 'never again', 'wont', 'not good', 'disappointed', 'rude', 'filthy', 'bland', 'awful', 'avoid', 'scam', 'waste']
    hits = 0
    for w in pos:
        if w in t:
            hits += 1
    nh = 0
    for w in neg:
        if w in t:
            nh += 1
    if hits >= 3 and hits >= nh + 2:
        return 1
    return -1



def lf_pos_contrast_praise_tail_balance(text):
    import re
    t = text.lower()
    pos = ["excellent", "delicious", "amazing", "awesome", "great", "friendly", "attentive", "fresh", "flavorful", "loved", "enjoyed", "happy", "satisfied", "recommend", "favorite", "perfect", "best", "wonderful", "fantastic", "yummy"]
    neg = ["bad", "poor", "rude", "slow", "bland", "dry", "cold", "awful", "terrible", "disappointing", "disappointed", "horrible", "not good", "not great", "never again", "worst"]
    pos_count = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', t))
    neg_count = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    tail_pos = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', tail))
    tail_neg = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', tail))
    score = pos_count + 2 * tail_pos - (neg_count + 2 * tail_neg)
    if score >= 2 and pos_count >= 1 and (tail_pos >= 1 or pos_count >= 2):
        return 1
    return -1

def lf_neg_dissatisfied_verdict_balance(text):
    import re
    t = text.lower()
    neg = ["disappointed", "disappointing", "not satisfied", "unsatisfied", "not impressed", "not worth", "would not return", "wouldn't return", "won't be back", "will not be back", "will not return", "do not recommend", "don't recommend", "wouldn't recommend", "mediocre", "nothing special", "flat out awful", "only bad thing", "needs improvement", "hard to want to", "not the target audience", "better options", "better places", "save your money", "not coming back", "never again", "let down"]
    pos = ["good", "great", "delicious", "friendly", "polite", "amazing", "love", "loved", "happy", "excellent", "awesome", "enjoyable", "nice"]
    neg_count = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', t))
    pos_count = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    tail_neg = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', tail))
    tail_pos = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', tail))
    score = neg_count + 2 * tail_neg - 0.5 * (pos_count + 2 * tail_pos)
    if score >= 2 and neg_count >= 1 and (tail_neg >= 1 or neg_count >= 2):
        return 0
    return -1

def lf_neg_owner_attitude_tail_lex(text):
    import re
    t = text.lower()
    neg = ["rude", "unprofessional", "disrespectful", "condescending", "attitude", "ignored", "dismissive", "uncaring", "didn't care", "did not care", "didn't listen", "did not listen", "never apologized", "bad customer service", "poor customer service", "horrible service", "terrible service", "awful service", "treated us", "hate", "destroying", "not helpful", "unhelpful", "inconsiderate"]
    pos = ["friendly", "polite", "helpful", "attentive", "accommodating", "welcoming", "courteous", "kind", "nice"]
    neg_count = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', t))
    pos_count = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', t))
    tail = t[int(len(t) * 0.6):]
    tail_neg = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', tail))
    tail_pos = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', tail))
    score = neg_count + 2 * tail_neg - (pos_count + 2 * tail_pos)
    if score >= 2 and neg_count >= 1 and (tail_neg >= 1 or neg_count >= 2):
        return 0
    return -1

def lf_neg_deterioration_pattern(text):
    import re
    t = text.lower()
    patterns = [
        r"\bused to (love|like|enjoy|be|go|come|frequent)\b",
        r"\bgone downhill\b",
        r"\bgetting worse\b",
        r"\bworse (every|each) (time|visit|year)\b",
        r"\bnot what it used to be\b",
        r"\bno longer (good|great|worth|the same|what)\b",
        r"\bchanged for the worse\b",
        r"\bhas gone down\b"
    ]
    if any(re.search(p, t) for p in patterns):
        return 0
    return -1

def lf_pos_defend_praise_pattern(text):
    import re
    t = text.lower()
    patterns = [
        r"\bno idea what (they|you|people) (are|were|'re) talking about\b",
        r"\bdon't know what (they|you|people) (are|were|'re) talking about\b",
        r"\bignore the (bad|negative) reviews\b",
        r"\bpay no attention to (the )?(bad|negative) reviews\b",
        r"\bas good as it gets\b",
        r"\bworth every penny\b",
        r"\blives up to the hype\b",
        r"\bcan't wait to (go back|return|come back)\b",
        r"\bhighly recommend\b"
    ]
    neg_before = r"(?:not|never|no longer|hardly|barely|isn't|wasn't|aren't|weren't|doesn't|didn't|don't|won't|can't|cannot|doubt|question)\s+(?:\w+\s+){0,4}$"
    neg_after = r"^.{0,45}\b(?:not|never|no|nothing|hardly|barely|isn't|wasn't|aren't|weren't|doesn't|didn't|don't|won't|can't|avoid|elsewhere|stay away|waste|doubt|mediocre|bland|bad|terrible|awful|disappointed|ignored|lacked|sadly|shame)\b"
    bad_any = r"\b(?:stay away|go elsewhere|avoid this|waste your money|don't waste|did not even acknowledge|lied|thieves|disappointed|mediocre|bland|lacked flavor|not worth|no flavor|terrible|awful|horrible)\b"
    for p in patterns:
        for m in re.finditer(p, t):
            s = max(0, m.start() - 80)
            e = min(len(t), m.end() + 80)
            before = t[s:m.start()]
            after = t[m.end():e]
            ctx = t[s:e]
            if re.search(neg_before, before):
                continue
            if re.search(neg_after, after):
                continue
            if p == r"\bhighly recommend\b":
                if re.search(bad_any, t):
                    continue
            elif p in (r"\bas good as it gets\b", r"\bworth every penny\b", r"\blives up to the hype\b", r"\bcan't wait to (go back|return|come back)\b"):
                if re.search(bad_any, ctx):
                    continue
            return 1
    return -1

LFS = [lf_positive_service, lf_positive_product, lf_positive_return, lf_negative_service, lf_negative_quality, lf_negative_return, lf_pos_lexicon_weighted, lf_neg_dismissal_pattern, lf_neg_lexicon_weighted, lf_pos_endorsement_pattern, lf_neg_service_friction, lf_neg_service_wait_lex, lf_pos_short_strong_lex, lf_neg_hype_value_pattern, lf_neg_letdown_tail_lex, lf_pos_exceed_expectation_pattern, lf_pos_food_quality_balance, lf_neg_mediocre_balance, lf_neg_final_verdict_lex, lf_neg_attitude_clean_pattern, lf_pos_exclaim_enthusiasm, lf_pos_contrast_praise_tail_balance, lf_neg_dissatisfied_verdict_balance, lf_neg_owner_attitude_tail_lex, lf_neg_deterioration_pattern, lf_pos_defend_praise_pattern]
