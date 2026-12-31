"""Rotten Tomatoes 短影评冷启动规则。关注影评人的简短评价和观影建议。"""

ABSTAIN = -1


def lf_positive_critical_praise(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|no)(?:\s+\w+){0,2}\s+)?"
        r"(?:brilliant|excellent|superb|wonderful|masterpiece|outstanding)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_audience_appeal(text):
    import re
    ap = chr(39)
    t = text.lower().replace('’', ap)
    pat = re.compile(r'\b(delightful|hilarious|engaging|charming|entertaining|heartwarming)\b')
    neg_cue = re.compile(r'\b(stymied|mess|shame|unfunny|lame|sophomoric|painful|tedious|boring|dull|stale|bad|worst|disappointing|waste|awful|terrible|slapdash|junk|crap|insult|fails|failure|flat|thin|slim|unoriginal|contrived|predictable)\b')
    strong = re.compile(r'\b(love|loved|masterpiece|must see|worth seeing|highly recommend|recommend|excellent|superb|brilliant|wonderful|great)\b')
    negators = {'not', 'never', 'no', 'hardly', 'barely', 'cannot', 'neither', 'nor', 'without', 'isn' + ap + 't', 'aren' + ap + 't', 'wasn' + ap + 't', 'weren' + ap + 't', 'doesn' + ap + 't', 'don' + ap + 't', 'didn' + ap + 't', 'can' + ap + 't'}
    has_neg = False
    for m in neg_cue.finditer(t):
        before = re.findall(r'[a-z' + ap + r']+', t[max(0, m.start() - 40):m.start()])[-4:]
        if not any(x in negators for x in before):
            has_neg = True
            break
    valid = False
    for m in pat.finditer(t):
        before = re.findall(r'[a-z' + ap + r']+', t[max(0, m.start() - 40):m.start()])[-4:]
        if any(x in negators for x in before):
            continue
        if before and before[-1] in ('mildly', 'somewhat', 'slightly', 'barely'):
            continue
        if re.search(r'\b(?:thinks?|thought|pretends?|claims?)\s+(?:it.s|it is|its)\s*$', t[:m.start()]):
            continue
        valid = True
        break
    if not valid:
        return -1
    if has_neg and not strong.search(t):
        return -1
    if re.search(r'\bif\b.*\bwould\b', t) and not strong.search(t):
        return -1
    return 1


def lf_positive_worth_seeing(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|hardly|isn't|never)(?:\s+\w+){0,2}\s+)?"
        r"(?:worth (?:seeing|watching|a look)|must(?:\s*-\s*|\s+)see|one of the (?:year's )?best)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_negative_dull_or_stale(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|anything but)(?:\s+\w+){0,2}\s+)?"
        r"(?:dull|boring|tedious|plodding|predictable|forgettable)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_critical_pan(text):
    import re

    text = text.lower().replace("’", "'")
    neg_pref = r"(?:not|never|hardly|isn't|no|neither|nor)(?:\s+\w+){0,2}\s+"
    direct = (
        r"(?:is|was|are|were|be|been|feels?|so|too|really|quite|simply|"
        r"absolutely|truly|utterly|just)\s+(?:an?\s+)?"
    )
    eval_nouns = (
        r"(?:movie|film|picture|comedy|thriller|sequel|remake|plot|script|story|"
        r"screenplay|writing|acting|performances?|direction|ending|dialogue|jokes|"
        r"gags|lines|characters|mess|waste|experience|way|part|piece|flick|"
        r"version|adaptation|effort|moments|minutes)\b"
    )
    strong = r"(?:awful|terrible|dreadful|lousy|disappointing)"
    patterns = [
        r"\b(" + neg_pref + r")?" + direct + strong + r"(?:\s+" + eval_nouns + r")?",
        r"\b(" + neg_pref + r")?" + strong + r"\s+" + eval_nouns,
        r"\b(" + neg_pref + r")?(?:a mess|waste of (?:time|talent))\b",
    ]
    for p in patterns:
        for m in re.finditer(p, text):
            if m.group(1) is not None:
                continue
            if re.match(r"\s+lot\b", text[m.end():]):
                continue
            return 0
    return ABSTAIN


def lf_negative_falls_short(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:(?:not|isn't|never) (?:very |particularly )?(?:funny|interesting|entertaining|worth seeing)"
        r"|fails to (?:deliver|engage|entertain|convince)|falls flat|doesn't work)\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_lexicon_balance(text):
    import re
    t = text.lower()
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst']
    toks = set(re.findall(r"[a-z]+", t))
    p = sum(1 for w in pos if w in toks)
    n = sum(1 for w in neg if w in toks)
    if p == 0:
        return -1
    score = p - n
    m = re.search(r"\b(but|however|though|although|yet|still|overall)\b", t)
    if m:
        tail = set(re.findall(r"[a-z]+", t[m.end():]))
        score += sum(1 for w in pos if w in tail) - sum(1 for w in neg if w in tail)
    if re.search(r"\b(not|never|no|hardly|barely)\b", t) and score < 2 and p < 2:
        return -1
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and p >= 1 and n == 0 and not re.search(r"\b(not|never|no|hardly|barely)\b", t):
        return 1
    return -1

def lf_neg_lexicon_balance(text):
    import re
    t = text.lower()
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'disappointment', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'ludicrous', 'exasperating', 'laughable', 'dreary', 'slog', 'painful', 'poorly', 'silly', 'stupid', 'worst']
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece']
    toks = set(re.findall(r"[a-z]+", t))
    n = sum(1 for w in neg if w in toks)
    p = sum(1 for w in pos if w in toks)
    if n == 0:
        return -1
    score = n - p
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|still)\b", t)
    if m:
        tail = set(re.findall(r"[a-z]+", t[m.end():]))
        score += sum(1 for w in neg if w in tail) - sum(1 for w in pos if w in tail)
    if re.search(r"\b(not|never|no|hardly|barely)\b", t) and score < 2 and n < 2:
        return -1
    if score >= 2 and n >= 2:
        return 0
    if score >= 1 and n >= 1 and p == 0:
        return 0
    return -1

def lf_pos_acclaim_pattern(text):
    import re
    t = text.lower()
    pats = [r"\badmirable\b", r"\bexceptional\b", r"\bamazing\b", r"\bbreakthrough\b", r"\bwell[- ]directed\b", r"\breal star\b", r"\bhas a brain\b", r"\bhas heart\b", r"\bfeel[- ]good\b", r"\bmust[- ]see\b", r"\bworth seeing\b", r"\bhighly recommend(?:ed)?\b", r"\ba joy\b", r"\btour de force\b", r"\btour-de-force\b", r"\bmasterpiece\b", r"\btriumph\b", r"\bluminous\b", r"\bbreathtaking\b", r"\bstunning\b", r"\bsuperbly\b", r"\bbrilliantly\b", r"\bwonderfully\b", r"\bone of the best\b", r"\bgenuinely\b", r"\bheartfelt\b", r"\buplifting\b", r"\bcaptivating\b", r"\briveting\b", r"\bgripping\b", r"\bprofound\b", r"\bsparkling\b", r"\bbest film\b", r"\bbest movie\b", r"\bexquisite\b", r"\bmagical\b", r"\btruly\b", r"\bremarkable\b"]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits >= 2:
        return 1
    if hits == 1 and not re.search(r"\b(but|though|however|unfortunately|nevertheless)\b", t):
        return 1
    return -1

def lf_neg_comedy_weak(text):
    import re
    t = text.lower()
    if not re.search(r"\b(comedy|comedies|sitcom|laughs|funny)\b", t):
        return -1
    neg_pats = [r"\bno laughs\b", r"\bnot funny\b", r"\bunfunny\b", r"\bpoorly executed\b", r"\boff-putting\b", r"\blow comedy\b", r"\bcomedy doesn['\u2019]t\b", r"\bdoesn['\u2019]t come\b", r"\bfalls flat\b", r"\bflat\b", r"\bstale\b", r"\blame\b", r"\bshallow\b", r"\bcontrived\b", r"\bforced\b", r"\bwitless\b", r"\btired\b", r"\bnever funny\b", r"\bhardly funny\b", r"\bno joke\b", r"\bjoke is repeated\b", r"\brepeated at least\b", r"\bwants to be\b", r"\blacks\b", r"\bmissing\b", r"\bsilly\b"]
    pos = re.search(r"\b(hilarious|genuinely funny|great comedy|best comedy|wonderful|delightful|charming|smart|clever)\b", t)
    hits = sum(1 for p in neg_pats if re.search(p, t))
    if hits >= 1 and not pos:
        return 0
    return -1



def lf_neg_discourse_net(text):
    import re
    t = text.lower()
    negs = ['dull','tedious','boring','stale','predictable','cliched','cliche','sloppy','messy','incoherent','lifeless','flat','weak','disappointing','forgettable','contrived','pretentious','shallow','bland','uneven','tired','lame','pointless','strained','banal','sluggish','clumsy','hollow','grating','unfunny','muddled','overlong','derivative','sappy','laughable']
    poss = ['good','great','funny','charming','enjoyable','engaging','moving','smart','lively','fresh','compelling','solid','impressive','delightful','memorable','touching','witty','exciting','beautiful','beautifully','lovely','pleasing','amusing','entertaining']
    turns = ['but','however','yet','though','although','unfortunately','ultimately','overall','still']
    last_turn = -1
    for tw in turns:
        for m in re.finditer(r'\b' + tw + r'\b', t):
            if m.start() > last_turn:
                last_turn = m.start()
    nscore = 0.0
    pscore = 0.0
    nhits = 0
    phits = 0
    neg_re = r'\b(' + '|'.join(negs) + r')\b'
    pos_re = r'\b(' + '|'.join(poss) + r')\b'
    for m in re.finditer(neg_re, t):
        w = 2.0 if m.start() > last_turn else 1.0
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r'\b(not|never|hardly|barely)\s*$', pre) or re.search(r"n't\s*$", pre):
            continue
        nscore += w
        nhits += 1
    for m in re.finditer(pos_re, t):
        w = 2.0 if m.start() > last_turn else 1.0
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r'\b(not|never|hardly|barely)\s*$', pre) or re.search(r"n't\s*$", pre):
            nscore += w
            nhits += 1
            continue
        pscore += w
        phits += 1
    if (nhits + phits) >= 2 and nscore >= 2.0 and nscore > pscore * 1.5:
        return 0
    if nhits >= 1 and pscore == 0.0 and nscore >= 2.0:
        return 0
    return -1

def lf_neg_hedged_dismissal(text):
    import re
    t = text.lower()
    pats = [
        r'a (movie|film) to forget',
        r'precious little',
        r'little of either',
        r'nothing new',
        r'little more than',
        r'nothing more than',
        r"doesn't quite",
        r'does not quite',
        r'never quite',
        r"isn't much",
        r'not enough',
        r'goes nowhere',
        r'stopped challenging',
        r'stopped trying',
        r'no reason to',
        r'too (too )?much',
        r'tries too hard',
        r'no point'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_craft_grace(text):
    import re
    t = text.lower()
    pos = ['beautifully','graceful','grace','craft','crafted','assured','thoughtful','elegant','exquisite','gorgeous','luminous','vivid','tender','witty','charming','absorbing','engaging','masterful','skillful','impeccable','polished','striking','accomplished','artful','arresting','breathtaking','radiant','sublime','deft','rich','resonant','moving','powerful','stunning','lovely','delightful','strong']
    neg = ['dull','tedious','boring','sloppy','messy','shallow','bland','stale','lifeless','incoherent','pretentious','clumsy','flat','weak','forgettable','contrived','strained','muddled','overlong','derivative','sappy','lame','pointless','tiresome','unfunny']
    strong = ['craft','graceful','assured','thoughtful','elegant','exquisite','masterful','impeccable','accomplished','artful','deft','sublime','luminous','stunning','breathtaking','arresting','strong']
    pscore = 0
    nscore = 0
    pos_re = r'\b(' + '|'.join(pos) + r')\b'
    neg_re = r'\b(' + '|'.join(neg) + r')\b'
    for m in re.finditer(pos_re, t):
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r'\b(not|never|hardly)\s*$', pre) or re.search(r"n't\s*$", pre):
            nscore += 1
        else:
            pscore += 1
    for m in re.finditer(neg_re, t):
        pre = t[max(0, m.start() - 12):m.start()]
        if re.search(r'\b(not|never|hardly)\s*$', pre) or re.search(r"n't\s*$", pre):
            continue
        nscore += 1
    has_strong = False
    for s in strong:
        if re.search(r'\b' + s + r'\b', t):
            has_strong = True
            break
    if pscore >= 2 and pscore > nscore:
        return 1
    if has_strong and pscore >= 1 and nscore == 0:
        return 1
    return -1

def lf_pos_worth_look(text):
    import re
    t = text.lower()
    if re.search(r"(don't|do not|never)\s+miss", t):
        return 1
    if re.search(r"(not|never|can't|cannot|wouldn't|would not|hard to)\s+(really\s+)?(recommend|worth)", t):
        return -1
    pats = [
        r'worth a (look|rental|while)',
        r'well worth',
        r'worth (checking|your time|the time|the effort|the price)',
        r'deserves? (a look|to be seen|attention|your time|to be watched)',
        r'a must[- ]see',
        r'must see',
        r'highly recommend',
        r'recommend (it|this|the film|the movie)',
        r'check it out',
        r'go see',
        r'a (real|genuine) treat',
        r'a joy to (watch|behold)'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_recommendation_avoid(text):
    import re
    t = text.lower()
    pats = [
        r"don't bother",
        r'do not bother',
        r'\bavoid (this|it|the film|the movie)\b',
        r'\bskip (it|this|the film|the movie)\b',
        r'not worth',
        r'waste of (time|money)',
        r'save your (money|time)',
        r'wait for (video|cable|dvd|tv)',
        r'stay (at )?home',
        r'no thanks',
        r"(wouldn't|would not|can't|cannot|can not|hard to) recommend",
        r'give (it|this) a miss',
        r'pass on (this|it)',
        r'rent at your own risk',
        r"don't waste",
        r'avoid at all costs'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_pos_genre_fun_thrill(text):
    import re
    lo = text.lower()
    neg = ["boring","dull","tedious","waste","disappointing","messy","fails","unfunny","not fun","not funny","not scary","not thrilling","unpleasant"]
    if any(re.search(r'\b' + re.escape(n) + r'\b', lo) for n in neg):
        return -1
    strong = ["fun ride","good time","popcorn movie","summer movie","edge of your seat","edge-of-your-seat","roller coaster","roller-coaster","pure fun","lots of fun","so much fun","a blast","thrilling ride","crowd pleaser","crowd-pleaser","laugh out loud","laugh-out-loud","date movie","guilty pleasure"]
    if any(re.search(r'\b' + re.escape(s) + r'\b', lo) for s in strong):
        return 1
    genre = ["fun","funny","hilarious","entertaining","thrilling","thriller","suspenseful","suspense","scary","creepy","tense","exciting","action-packed","adventure","gripping","captivating","delightful","charming","laughs","laugh"]
    hits = sum(1 for t in genre if re.search(r'\b' + re.escape(t) + r'\b', lo))
    if hits >= 2:
        return 1
    return -1

def lf_neg_disappointed_expectation(text):
    import re
    lo = text.lower()
    if re.search(r"(?:not|never) too long", lo) or "could have been worse" in lo:
        return -1
    strong = [r"could have been", r"should have been", r"would have been", r"expected (?:a lot |much )?more", r"too long", r"goes nowhere", r"never quite", r"not enough", r"falls short", r"doesn't quite", r"didn't quite", r"not as (?:good|funny|interesting|compelling)", r"less than (?:the sum|expected)", r"never becomes", r"never reaches", r"wastes? (?:its|the) (?:potential|talents?)", r"missed opportunity"]
    if any(re.search(p, lo) for p in strong):
        return 0
    return -1

def lf_neg_derivative_flat(text):
    import re
    lo = text.lower()
    for p in ["not flat", "not dull", "not boring", "not predictable", "never dull", "never boring", "not mediocre"]:
        lo = lo.replace(p, " ")
    terms = ["formulaic","derivative","cliched","cliche","predictable","contrived","uninspired","generic","by the numbers","seen it before","nothing new","been there","done that","rehashed","half-baked","lazy","sloppy","thin","hollow","shallow","pointless","forgettable","bland","lifeless","tedious","flat","stale","dull","mediocre","repetitive","tiresome","uninventive"]
    strong = ["by the numbers","seen it before","nothing new","been there, done that","half-baked","waste of time","doesn't work","didn't work"]
    if any(re.search(r'\b' + re.escape(s) + r'\b', lo) for s in strong):
        return 0
    hits = sum(1 for t in terms if re.search(r'\b' + re.escape(t) + r'\b', lo))
    if hits >= 2:
        return 0
    return -1

def lf_pos_weighted_discourse_net(text):
    import re
    lo = text.lower()
    for p in ["not funny","not good","not worth","not fun","not interesting","never funny","not recommend","don't recommend","doesn't work","didn't work","no fun","not compelling","not engaging"]:
        lo = lo.replace(p, " ")
    pos = ["compelling","engaging","charming","delightful","beautiful","beautifully","moving","powerful","funny","hilarious","entertaining","refreshing","smart","witty","satisfying","memorable","gorgeous","excellent","superb","wonderful","enjoyable","fun","recommend","worth","lovely","touching","heartfelt","inventive","original","captivating","gripping","thrilling","joy","laughs","best","works"]
    neg = ["boring","dull","tedious","shallow","predictable","messy","weak","flat","pointless","forgettable","mediocre","disappointing","waste","bad","lame","silly","contrived","uninspired","overlong","too long","fails","fails to","doesn't work","didn't work","no chemistry"]
    pos_total = sum(len(re.findall(r'\b' + re.escape(t) + r'\b', lo)) for t in pos)
    neg_total = sum(len(re.findall(r'\b' + re.escape(t) + r'\b', lo)) for t in neg)
    parts = re.split(r'\b(?:but|however|yet|unfortunately|overall|in the end)\b', lo)
    tail = parts[-1] if len(parts) > 1 else lo[int(len(lo)*0.65):]
    pos_tail = sum(len(re.findall(r'\b' + re.escape(t) + r'\b', tail)) for t in pos)
    neg_tail = sum(len(re.findall(r'\b' + re.escape(t) + r'\b', tail)) for t in neg)
    score = (pos_total + pos_tail) - (neg_total + neg_tail)
    if pos_total >= 2 and pos_total > neg_total and score >= 2:
        return 1
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_discourse_net, lf_neg_hedged_dismissal, lf_pos_craft_grace, lf_pos_worth_look, lf_neg_recommendation_avoid, lf_pos_genre_fun_thrill, lf_neg_disappointed_expectation, lf_neg_derivative_flat, lf_pos_weighted_discourse_net]
