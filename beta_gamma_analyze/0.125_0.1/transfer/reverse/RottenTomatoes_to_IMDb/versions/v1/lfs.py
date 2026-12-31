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

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|less than)(?:\s+\w+){0,2}\s+)?"
        r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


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
    t = text.lower().replace('’', '\x27')
    t = re.sub(r'n\x27t\b', ' not', t)
    strong = [
        r'a (movie|film) to forget',
        r'precious little',
        r'little of either',
        r'nothing new',
        r'little more than',
        r'goes nowhere',
        r'stopped challenging',
        r'stopped trying',
        r'no reason to',
        r'no point',
        r'tries too hard',
        r'not enough'
    ]
    for p in strong:
        if re.search(p, t):
            return 0
    weak = [
        r'nothing more than',
        r'does not quite',
        r'never quite',
        r'is not much',
        r'too (too )?much'
    ]
    pos_re = r'\b(best|impressive|fascinating|captures?|captured|warmth|intelligence|humor|humour|interested|enjoy\w*|love\w*|recommend\w*|worth|great|beautiful|moving|powerful|winning|charming|delight\w*|excellent|superb|hilarious|amusing|smart|witty|original|vivid|rich|uplifting)\b'
    contrast_re = r'\b(but|however|though|although|yet)\b'
    neg_re = r'\b(not|never|no|nor|hardly|barely|instead of|rather than)\b'
    for p in weak:
        m = re.search(p, t)
        if not m:
            continue
        after = t[m.end():]
        cm_after = re.search(contrast_re, after)
        if cm_after:
            right_ctx = after[cm_after.end():]
        else:
            right_ctx = after
        before = t[:m.start()]
        cm_before = list(re.finditer(contrast_re, before))
        if cm_before:
            left_ctx = before[cm_before[-1].end():]
        else:
            left_ctx = before
        ctx = left_ctx + ' ' + right_ctx
        positive = False
        for pm in re.finditer(pos_re, ctx):
            pre = ctx[max(0, pm.start() - 18):pm.start()]
            if not re.search(neg_re, pre):
                positive = True
                break
        if positive:
            continue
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



def lf_neg_craft_deficit_frame(text):
    import re
    t = text.lower()
    if re.search(r"\ball surface\b|\bsurface[- ]level\b|\bno substance\b|\bnothing substantial\b|\bnothing behind\b|\bno depth\b|\bwithout (any )?depth\b|\blacks? depth\b|\bnothing beneath\b|\bstyle over substance\b|\bpaper[- ]thin\b|\bdoes little to\b|\boffers little\b|\blittle more than\b|\bamounts to little\b|\bfails? to (engage|deliver|convince|lift|come together|find its)\b", t):
        return 0
    aspects = ["film", "movie", "script", "screenplay", "plot", "story", "storyline", "characters", "character", "dialogue", "acting", "direction", "ending", "finale", "premise", "idea", "pacing", "writing", "comedy", "drama", "thriller", "performance", "performances", "tone", "execution", "narrative", "effort", "material", "outing", "production", "romance", "sequel", "remake", "adaptation", "concept", "scenes", "scene", "moments", "characterization", "arc", "third act", "second half"]
    bads = ["weak", "thin", "flat(?![- ]out)", "stale", "lazy", "generic", "wooden", "bland", "predictable", "clumsy", "lifeless", "forgettable", "uninspired", "uninventive", "shallow", "hollow", "empty", "flimsy", "contrived", "muddled", "messy", "disjointed", "uneven", "half-baked", "underdeveloped", "shaky", "uncertain", "well-behaved", "dutiful", "tedious", "dull", "boring", "soporific", "plodding", "sluggish", "choppy", "clunky", "awkward", "sappy", "mawkish", "saccharine", "schmaltzy", "preachy", "heavy-handed", "leaden", "turgid", "pointless", "aimless", "derivative", "formulaic", "banal", "trite", "clichéd", "pedestrian", "perfunctory", "cursory", "slipshod", "sloppy", "amateurish", "juvenile", "puerile", "vapid", "insipid", "inane", "overwrought", "underwhelming", "disappointing"]
    aspect_re = r"\b(?:" + "|".join(aspects) + r")\b"
    bad_re = r"\b(?:" + "|".join(bads) + r")\b"
    neg_pre = r"\b(not|never|no|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t|anything but|far from)\b\s*(\w+\s+){0,1}$"
    hits = 0
    for m in re.finditer(bad_re, t):
        pre = t[max(0, m.start() - 18):m.start()]
        if re.search(neg_pre, pre):
            continue
        if re.search(aspect_re, t[m.end():m.end() + 42]) or re.search(aspect_re, t[max(0, m.start() - 34):m.start()]):
            hits += 1
            if hits >= 2:
                break
    if hits >= 1:
        if re.search(r"\b(masterpiece|must[- ]see|highly recommend|brilliant|wonderful|excellent|a triumph)\b", t) and not re.search(r"\b(but|however|though|yet|nevertheless|not|never|no)\b", t):
            return -1
        return 0
    return -1

def lf_pos_genre_fun_immersive(text):
    import re
    t = text.lower()
    if len(t) < 12:
        return -1
    pos_terms = ["fun", "funny", "funniest", "hilarious", "laugh-out-loud", "amusing", "entertaining", "enjoyable", "enjoyed", "delightful", "charming", "exhilarating", "thrilling", "exciting", "gripping", "suspenseful", "suspense", "page-turning", "page turner", "page-turner", "popcorn", "summer", "romp", "crowd-pleaser", "crowd pleaser", "feel-good", "feel good", "laughs", "jokes", "refreshing", "lively", "snappy", "energetic", "brisk", "diverting", "whimsical", "endearing", "captivating", "engrossing", "absorbing", "engaging", "immersive", "atmospheric", "atmosphere", "compelling", "fable", "comedic", "delicate", "witty", "clever", "spirited", "rollicking", "rousing", "buoyant", "blast", "good time", "adventure", "ride", "thrills", "heartwarming", "uplifting", "sweet", "tender", "warm", "moving", "touching", "poignant", "heartfelt", "affecting", "satisfying", "rewarding", "vivid", "vibrant", "rich", "gorgeous", "beautiful", "beautifully", "stunning", "elegant", "world", "universe", "vision", "imaginative", "inventive", "original", "surprising", "crackles", "sparkles", "delivers", "works", "matches", "captures"]
    neg_terms = ["dull", "boring", "tedious", "lifeless", "sluggish", "draggy", "slow", "stale", "banal", "trite", "cliched", "clichéd", "predictable", "formulaic", "forgettable", "uninspired", "uninventive", "joyless", "tiresome", "annoying", "irritating", "offensive", "waste", "mess", "disaster", "fails", "failure", "bland", "mediocre", "weak", "wooden", "contrived", "overwrought", "soporific", "snooze", "bore", "yawn", "shallow", "hollow", "pointless", "plodding", "limp", "stilted", "muddy", "clumsy", "disappointing", "disappointment", "unfunny", "tedium", "copout", "cop-out", "slog", "falls flat", "fall flat"]
    n = len(t)
    pos_score = 0.0
    neg_score = 0.0
    pos_cnt = 0
    for term in pos_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            w = 1.5 if m.start() > int(n * 0.65) else 1.0
            pre = t[max(0, m.start() - 22):m.start()]
            if re.search(r"\b(not|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t)\s+(only|just|merely|simply)\b|\bno doubt\b", pre):
                pre = ""
            if re.search(r"\b(not|no|never|hardly|barely|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t|cannot|can'?t|nothing)\b[\w\s'-]{0,12}$", pre):
                neg_score += w
            else:
                pos_score += w
                pos_cnt += 1
    for term in neg_terms:
        for m in re.finditer(r"\b" + re.escape(term) + r"\b", t):
            w = 1.5 if m.start() > int(n * 0.65) else 1.0
            pre = t[max(0, m.start() - 22):m.start()]
            if re.search(r"\b(not|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t)\s+(only|just|merely|simply)\b", pre):
                pre = ""
            if re.search(r"\b(not|no|never|hardly|barely|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t|cannot|can'?t)\b[\w\s'-]{0,12}$", pre):
                pos_score += 0.8 * w
                pos_cnt += 1
            else:
                neg_score += w
    net = pos_score - neg_score
    if pos_cnt >= 2 and net >= 1.6 and neg_score <= pos_score * 0.5:
        return 1
    return -1

def lf_neg_tepid_sarcastic_praise(text):
    import re
    t = text.lower()
    if re.search(r"\bhowever\b[^.]{0,30}\bit is not\b|\bit is not\b\s*[.!]?\s*$|\bnot (a|much of a) (triumph|success|masterpiece|winner)\b|\bnothing special\b|\bnothing more than\b|\bleaves much to be desired\b|\bdoesn'?t amount to much\b|\bfeels? like a (cop[- ]?out|cheat|compromise)\b|\bcop[- ]?out\b", t):
        return 0
    strong = [
        r"\bwell[- ]behaved\b",
        r"\bdutiful(ly)?\b",
        r"\buninventive\b",
        r"\bforgettable\b",
        r"\buninspired\b",
        r"\bgeneric\b",
        r"\bby[- ]the[- ]numbers\b",
        r"\bformulaic\b",
        r"\bunremarkable\b",
        r"\bperfunctory\b",
        r"\blifeless\b",
        r"\bwooden\b",
        r"\bplodding\b",
        r"\bshallow\b",
        r"\bmediocre\b",
        r"\blackluster\b",
        r"\blacklustre\b",
        r"\bderivative\b",
        r"\bflat\b(?![- ]out)",
        r"\bunexceptional\b",
        r"\bpedestrian\b",
        r"\bsaccharine\b",
        r"\bschmaltzy\b",
        r"\bmawkish\b",
        r"\bclunky\b",
        r"\byawn[- ]provoking\b",
        r"\bsoporific\b",
        r"\bsnooze[- ]?fest\b",
        r"\bchore\b",
        r"\bheavy[- ]handed\b",
        r"\bpreachy\b"
    ]
    weak = [
        r"\bsuffices\b",
        r"\btolerable\b",
        r"\bwatchable\b",
        r"\bpassable\b",
        r"\bmildly (amusing|entertaining|funny|diverting|interesting)\b",
        r"\bharmless\b",
        r"\binnocuous\b",
        r"\bpredictable\b",
        r"\bserviceable\b",
        r"\badequate\b",
        r"\bdecent enough\b",
        r"\broutine\b",
        r"\bunsurprising\b",
        r"\bcompetent\b",
        r"\breasonable\b",
        r"\bacceptable\b",
        r"\bbland\b",
        r"\binoffensive\b",
        r"\bslight\b"
    ]
    s_hits = sum(1 for p in strong if re.search(p, t))
    w_hits = sum(1 for p in weak if re.search(p, t))
    if re.search(r"\b(masterpiece|must[- ]see|highly recommend|a triumph|brilliant|wonderful|great film|excellent)\b", t) and not re.search(r"\b(but|however|nevertheless|though|yet|unfortunately|not|never|no)\b", t):
        return -1
    if re.search(r"\b(charming|delightful|amiable|lovable|hilarious|enjoyable|pleasing|fun)\b", t) and (s_hits + w_hits) <= 2 and not re.search(r"\b(but|however|though|yet|nevertheless)\b", t):
        return -1
    if s_hits >= 1:
        return 0
    if w_hits >= 2:
        return 0
    if w_hits == 1 and re.search(r"\b(but|however|nevertheless|though|unfortunately|yet)\b", t) and re.search(r"\b(not|never|nothing|hardly|barely|lacks?|fails?)\b", t):
        return 0
    return -1

def lf_neg_aimless_trajectory(text):
    import re
    t = text.lower()
    t2 = re.sub(r"\b(not|never|isn'?t|wasn'?t|doesn'?t|don'?t)\s+(\w+\s+){0,2}(too\s+long|overlong|overstay\w*|drag\w*(\s+on)?|sag\w*|flag\w*|slow|feel\s+long|feels\s+long|long)\b", " ", t)
    pats = [
        r"\bgo(es)? nowhere\b",
        r"\bdoesn'?t go anywhere\b",
        r"\bnever goes anywhere\b",
        r"\bnever gets (anywhere|going)\b",
        r"\bbounces? all over\b",
        r"\ball over the map\b",
        r"\bloses? its way\b",
        r"\bfalls? apart\b",
        r"\bcomes? undone\b",
        r"\bunravels?\b",
        r"\bruns out of (steam|ideas|gas|momentum)\b",
        r"\bnever comes together\b",
        r"\bdoesn'?t come together\b",
        r"\bfails? to come together\b",
        r"\bnever quite gets (there|off the ground|going|it)\b",
        r"\bnever quite comes (together|alive)\b",
        r"\bpointless\b",
        r"\bno point\b",
        r"\bdirectionless\b",
        r"\bhas no direction\b",
        r"\bmeanders?\b",
        r"\bplods?\b",
        r"\boverlong\b",
        r"\btoo long\b",
        r"\boverstays\b",
        r"\bdrags? on\b",
        r"\bruns? on (a bit )?too long\b",
        r"\bfalls flat\b",
        r"\bfizzles?\b",
        r"\bloses? momentum\b",
        r"\bgoes off the rails\b",
        r"\bspins? its wheels\b",
        r"\bnever recovers\b"
    ]
    hits = sum(1 for p in pats if re.search(p, t2))
    if hits >= 2:
        return 0
    if hits == 1:
        if re.search(r"\b(worth seeing|must see|highly recommend|masterpiece|a gem|brilliant|wonderful)\b", t):
            return -1
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_discourse_net, lf_neg_hedged_dismissal, lf_pos_craft_grace, lf_pos_worth_look, lf_neg_recommendation_avoid, lf_neg_craft_deficit_frame, lf_pos_genre_fun_immersive, lf_neg_tepid_sarcastic_praise, lf_neg_aimless_trajectory]
