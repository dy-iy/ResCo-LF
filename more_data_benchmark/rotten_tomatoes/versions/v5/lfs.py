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
    targets = ['delightful', 'hilarious', 'engaging', 'charming', 'entertaining', 'heartwarming']
    markers = list(re.finditer(r"\b(but|though|although|however|yet|despite|still)\b", text))
    if markers:
        zone = text[markers[-1].end():]
    else:
        zone = text
    hedge = r"\b(mildly|somewhat|fairly|moderately|almost|nearly|kind of|sort of|just)\s+$"
    neg_words = r"\b(shame|mess|messy|waste|wasted|stymied|weak|bad|awful|terrible|boring|dull|disappointing|fails|stinks|sucks|slapdash|junk)\b"
    for w in targets:
        pat = r"\b((?:not|never|hardly|isn't|aren't|wasn't|weren't|doesn't|don't|didn't|can't|won't)(?:\s+\w+){0,2}\s+)?" + re.escape(w) + r"\b"
        for m in re.finditer(pat, zone):
            if m.group(1):
                continue
            before = zone[max(0, m.start() - 25):m.start()]
            if re.search(hedge, before):
                continue
            if re.search(r"\bif\b", text[:m.start()]) and re.search(r"\bwould\b", text):
                continue
            after = zone[m.end():]
            if re.search(neg_words, after):
                continue
            return 1
    return -1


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
    pats = [r"\badmirable\b", r"\bexceptional\b", r"\bamazing\b", r"\bbreakthrough\b", r"\bwell[- ]directed\b", r"\breal star\b", r"\bhas a brain\b", r"\bhas heart\b", r"\bfeel[- ]good\b", r"\bmust[- ]see\b", r"\bworth seeing\b", r"\bhighly recommend(?:ed)?\b", r"\ba joy\b", r"\btour de force\b", r"\btour-de-force\b", r"\bmasterpiece\b", r"\btriumph\b", r"\bluminous\b", r"\bbreathtaking\b", r"\bstunning\b", r"\bsuperbly\b", r"\bbrilliantly\b", r"\bwonderfully\b", r"\bone of the best\b", r"\bheartfelt\b", r"\buplifting\b", r"\bcaptivating\b", r"\briveting\b", r"\bgripping\b", r"\bprofound\b", r"\bsparkling\b", r"\bbest film\b", r"\bbest movie\b", r"\bexquisite\b", r"\bmagical\b", r"\bremarkable\b"]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits == 0:
        return -1
    negpat = r"\b(?:not|never|no|nothing|without|hardly|barely|isn't|aren't|wasn't|weren't|doesn't|don't|didn't)\b"
    negmark = r"\b(?:annoying|unconvincing|bogus|dubious|convoluted|clumsy|messy|contrived|shallow|hollow|weak|bland|predictable|cliche|fails|failure|awful|terrible|bad|worse|worst|waste|threadbare|thin|lacks|lacking)\b|\bshort of\b"
    if re.search(r"\b(but|though|however|unfortunately|nevertheless)\b", t) and hits < 2:
        return -1
    if re.search(negpat, t) and hits < 2:
        return -1
    if re.search(negmark, t) and hits < 3:
        return -1
    if hits >= 2:
        return 1
    if hits == 1:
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



def lf_neg_dismiss_sentiment(text):
    import re
    t = text.lower().replace("’", "'")
    neg = ["fails", "failed", "flat", "stale", "dull", "tedious", "sloppy", "shaky", "uncertain", "pointless", "forgettable", "forget", "predictable", "cliched", "cliches", "generic", "waste", "lacks", "lacking", "weak", "weakest", "miscast", "underwritten", "exhausting", "boring", "unfunny", "lifeless", "pretentious", "mess", "messy", "bloated", "smug", "tiresome", "embarrassing", "derivative", "uninspired", "plodding", "bland", "shallow", "self-indulgent", "heavy-handed", "overlong", "confusing", "disappointing", "disappointment", "tedium", "lazy", "hollow", "clumsy", "crap", "junk", "insult", "bad", "awful", "terrible", "horrible", "worst", "poor", "mediocre", "lame", "dumb", "stupid"]
    pos = ["great", "lovely", "charming", "delightful", "funny", "moving", "touching", "beautiful", "brilliant", "superb", "enjoyable", "entertaining", "recommend", "worth", "best", "terrific", "wonderful", "fascinating", "engaging", "compelling", "impressive", "fresh", "smart", "witty", "heartwarming", "fun", "enjoy", "pleasure", "gem", "gems", "skillful", "polished", "satisfying"]
    neg_cues = {'not', 'never', 'no', 'hardly', 'barely', "isn't", "aren't", "wasn't", "weren't", "doesn't", "don't", "didn't", "can't", "couldn't", "won't", "wouldn't", "shouldn't", 'neither', 'nor'}
    toks = re.findall(r"[a-z']+", t)
    nneg = 0
    npos = 0
    for i, w in enumerate(toks):
        window = toks[max(0, i - 3):i]
        negated = any(c in neg_cues for c in window)
        if w in neg and not negated:
            nneg += 1
        if w in pos:
            if negated:
                nneg += 1
            else:
                npos += 1
    if nneg == 0:
        return -1
    tail = t[int(len(t) * 0.6):]
    tail_toks = re.findall(r"[a-z']+", tail)
    tneg = 0
    tpos = 0
    for i, w in enumerate(tail_toks):
        window = tail_toks[max(0, i - 3):i]
        negated = any(c in neg_cues for c in window)
        if w in neg and not negated:
            tneg += 1
        if w in pos:
            if negated:
                tneg += 1
            else:
                tpos += 1
    score = (npos - nneg) + 1.2 * (tpos - tneg)
    if score <= -1.5:
        return 0
    return -1

def lf_pos_craft_lexicon(text):
    import re
    t = text.lower()
    pos = ["craft", "crafted", "craftsmanship", "graceful", "grace", "assured", "audacious", "daring", "probing", "surprising", "inventive", "original", "imaginative", "elegant", "exquisite", "stunning", "vivid", "tender", "poignant", "resonant", "intelligent", "thoughtful", "sophisticated", "ambitious", "confident", "masterful", "skillful", "polished", "arresting", "compelling", "haunting", "delightful", "charming", "gorgeous", "sumptuous", "hypnotic", "engaging", "satisfying", "beautiful", "beautifully", "works", "work"]
    neg = ["dull", "stale", "flat", "bland", "predictable", "sloppy", "shallow", "clumsy", "muddled", "tedious", "generic", "derivative", "forgettable", "uninspired", "pretentious", "bloated", "overlong", "incoherent", "lifeless", "tiresome", "lazy", "hollow", "waste", "mess", "lacks", "fails", "doesn't", "isn't", "didn't", "don't", "can't", "never"]
    npos = 0
    nneg = 0
    for w in pos:
        npos += len(re.findall(r"\b" + w + r"\b", t))
    for w in neg:
        nneg += len(re.findall(r"\b" + w + r"\b", t))
    if npos == 0:
        return -1
    tail = t[int(len(t) * 0.62):]
    tpos = 0
    tneg = 0
    for w in pos:
        tpos += len(re.findall(r"\b" + w + r"\b", tail))
    for w in neg:
        tneg += len(re.findall(r"\b" + w + r"\b", tail))
    score = (npos - nneg) + 1.2 * (tpos - tneg)
    last = None
    for mm in re.finditer(r"\b(but|however|though|although|still|yet|nevertheless)\b", t):
        last = mm
    if last is not None:
        seg = t[last.end():]
        spos = 0
        sneg = 0
        for w in pos:
            spos += len(re.findall(r"\b" + w + r"\b", seg))
        for w in neg:
            sneg += len(re.findall(r"\b" + w + r"\b", seg))
        score += (spos - sneg)
    if score >= 2.0:
        return 1
    return -1

def lf_neg_dismissal_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:never|rarely|hardly|not|without|avoids?|avoided|no longer)\b[^.]{0,28}\b(?:self-indulgent|cloying|boring|dull|tedious|slow|bland|predictable|overlong|shallow|dated|tired|hollow|empty|annoying|saccharine|contrived|heavy-handed)\b", t):
        return -1
    if re.search(r"\bnever (?:quite )?(?:gets?|becomes?) (?:too|so|overly)\b", t):
        return -1
    pats = [r"\b(movie|film|picture|show|one) to forget\b", r"\bbest forgotten\b", r"\bprecious little\b", r"\btoo (much|many|long|slow|late|familiar|generic|calculated)\b", r"\bfalls? flat\b", r"\bmiss(es|ed)? the (mark|boat|point|target)\b", r"\bnever (quite )?(gets|manages|reaches|finds|arrives|delivers)\b", r"\bdoes(n't| not) (quite )?(work|deliver|convey|hold|add up|connect|succeed)\b", r"\bnothing (new|to (say|recommend)|we haven't|much)\b", r"\bless than the sum\b", r"\badds up to (little|nothing)\b", r"\bamounts? to (little|nothing)\b", r"\bshould have been (better|stronger|funnier|shorter|smarter|deeper|sharper)\b", r"\bwaste of (time|space|talent|money|film|good)\b", r"\bwastes? (the|its|his|her|their|a|an|two)\b", r"\bhardly (worth|a|an)\b", r"\bnot (nearly )?(as|even) (good|funny|interesting|compelling|entertaining)\b", r"\bshaky\b[^.]{0,15}\buncertain\b", r"\bstopped challenging\b", r"\bself-indulgent\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_craft_critique(text):
    import re
    t = text.lower()
    bad = r"(weak|thin|flat|stale|dull|lacking|underwritten|muddled|confusing|predictable|shallow|clumsy|generic|miscast|uneven|tedious|sloppy|contrived|bland|forgettable|uninspired|meandering|disjointed|incoherent|wasted|overlong|lazy|hollow|limp|disappointing|silly|stupid|boring|pointless|formulaic)"
    nouns = r"(script|screenplay|dialogue|plot|story|stories|acting|performances?|direction|pacing|characters?|ending|writing|humor|jokes?|lines|premise|concept|execution)"
    m = re.search(r"\b" + nouns + r"\b[^.]{0,30}?\b(is|are|was|were|seems?|feels?|becomes?|remains?|gets?|turns?)\b[^.,;]{0,20}?\b" + bad + r"\b", t)
    if m and not re.search(r"\bnot\b|n't\b|anything but", m.group(0)):
        return 0
    if re.search(r"\b" + bad + r"\b\s+" + nouns + r"\b", t):
        return 0
    if re.search(r"\b(feels?|seemed?|seems)\s+like\s+(\d+|two|three|four|five)\s+hours\b", t):
        return 0
    m2 = re.search(r"\b(too long|overlong|drags?|dragged|drawn[- ]out|feels? (endless|slow|long)|never seems to end)\b", t)
    if m2:
        pre = t[max(0, m2.start() - 12):m2.start()]
        if not re.search(r"\bnot\b|n't\b|\bnever\b", pre):
            return 0
    return -1

def lf_pos_recommend_pattern(text):
    import re
    t = text.lower()
    pats = [r"\bsee it\b", r"\bgo see\b", r"\bdon'?t miss\b", r"\bworth (your|the) time\b", r"\bcheck it out\b", r"\bmust[- ]see\b", r"\bhighly recommend", r"\bworth a (look|watch|see|rental|view)\b", r"\bdeserves? a (look|chance|watch|see|viewing)\b", r"\bwell worth\b", r"\bworth watching\b", r"\ba treat\b", r"\brewards? (the|its|your)\b", r"\bsee (this|the) (movie|film)\b", r"\bone of the (best|more|most \w+) (movies|films|pictures)\b", r"\b(strong|thoughtful|assured|graceful|solid|fine|impressive|lovely) (piece of work|work|piece|debut|effort|achievement)\b", r"\bvisually (graceful|stunning|beautiful|arresting)\b"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_neg_triteness_lexicon(text):
    import re
    t = text.lower()
    neg_phrase_re = r"\b(?:not(?!\s+(?:only|just|merely)\b)|isn['\u2019]?t|is not|wasn['\u2019]?t|was not|never|no)\s+(?:(?:very|that|particularly|too|so|a|an|always|necessarily|terribly|especially|exactly)\s+){0,3}(?:funny|amusing|entertaining|enjoyable|interesting|original|fresh|inventive|compelling|engaging|convincing|effective|scary|satisfying|good)\b"
    neg_cues = re.findall(neg_phrase_re, t)
    t2 = re.sub(neg_phrase_re, " ", t)
    neg_re = r"\b(?:uninventive|uninspired|derivative|formulaic|predictable|generic|routine|perfunctory|by-the-numbers|by the numbers|paint-by-numbers|wooden|stiff|lifeless|listless|mechanical|pedestrian|plodding|sluggish|draggy|tedious|boring|dull|stale|tired|thin|slight|bogus|contrived|pointless|gratuitous|excessive|overlong|padded|bloated|rehash\w*|retread\w*|forgettable|disposable|lukewarm|tepid|clumsy|clunky|underwritten|underdeveloped|one-dimensional|cardboard|bland|unfunny|lacks?|lacking|falls apart|falls? flat|fall flat|fell flat|muddle|mess|well-behaved|tame|exasperating\w*)\b"
    pos_re = r"\b(?:good|great|fun|funny|enjoyable|entertaining|charming|compelling|smart|clever|engaging|moving|touching|beautiful|superb|excellent|hilarious|delightful|lovely|sweet|spirited|sprightly|winning|refreshing|original|inventive|amusing|gripping|satisfying|insightful|sharp|taut|effective|convincing|fresh|witty|worthy)\b"
    tail_start = int(len(t2) * 0.62)
    neg_score = 0.0
    for m in re.finditer(neg_re, t2):
        neg_score += 1.5 if m.start() >= tail_start else 1.0
    pos_score = 0.0
    for m in re.finditer(pos_re, t2):
        pos_score += 1.5 if m.start() >= tail_start else 1.0
    neg_score += 2.0 * len(neg_cues)
    if neg_score >= 1.5 and neg_score - pos_score >= 1.5:
        return 0
    return -1

def lf_neg_not_enough_quite(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not(?!\s+(?:only|just|merely)\b)|never|isn['\u2019]?t|is not|wasn['\u2019]?t|was not|aren['\u2019]?t|are not|doesn['\u2019]?t|does not|didn['\u2019]?t|did not)\s+(?:\w+\s+){0,2}(?:enough|original|funny|amusing|interesting|convincing|compelling|engaging|effective|successful|satisfying|worth|scary|insightful|fresh|inventive|entertaining)\b", t):
        return 0
    if re.search(r"\b(?:never|doesn['\u2019]?t|does not|isn['\u2019]?t|is not|didn['\u2019]?t|did not)\s+quite\s+(?:ignit\w*|work\w*|deliver\w*|lift\w*|tak\w* off|come\w* together|gel\w*|jell\w*|succeed\w*|get\w* there|make\w* (?:it|the cut)|cut\w* it|click\w*|connect\w*)\b", t):
        return 0
    if re.search(r"\bfails? to\s+(?:deliver|impress|convince|ignite|engage|lift|surprise|satisfy)\b", t):
        return 0
    return -1

def lf_pos_negation_flip(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:never|not(?!\s+(?:only|just|merely)\b)|doesn['\u2019]?t|does not|didn['\u2019]?t|did not|won['\u2019]?t|will not|isn['\u2019]?t|is not|aren['\u2019]?t|are not)\s+(?:(?:be|feel|feels|get|gets|seem|seems|become|becomes|is|are)\s+)?(?:\w+\s+){0,2}(?:boring|dull|slow(?!-)|long(?!-)(?!\s+(?:ago|after|before|into|since|until|when))|tedious|draggy|dragged|dragging|preachy|heavy-handed|stale|tired|dated|contrived|bogged down|predictable|formulaic|generic|bland|flat)\b", t):
        return 1
    if re.search(r"\b(?:never|not|doesn['\u2019]?t|does not|didn['\u2019]?t|did not|won['\u2019]?t|will not|isn['\u2019]?t|is not)\s+(?:disappoint\w*|bore|bored|drag\w*|let\w* down|fail\w* to\s+(?:entertain|amuse|deliver|engage|charm|move|impress|thrill|satisfy))\b", t):
        return 1
    if re.search(r"\b(?:hard|difficult|impossible)\s+not\s+to\s+(?:(?:be|feel)\s+)?(?:\w+\s+){0,2}(?:moved|charmed|amused|engaged|grateful|touched|entertained|impressed|delighted|smile|laugh|enjoy|care|root)\b", t):
        return 1
    if re.search(r"\b(?:not|never)\s+(?:a|one)\s+(?:dull|boring|slow(?!-)|wasted|waste)\s+(?:moment|minute|second)\b", t):
        return 1
    return -1



def lf_neg_miss_copout_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\bcop[- ]?out\b",
        r"\bbetter (?:as )?(?:a |an )?\w+ than (?:a |an )?(?:movie|film)\b",
        r"\b(?:falls?|fell) flat\b",
        r"\bmiss(?:es|ed)? the (?:mark|boat|point)\b",
        r"\bdoesn't (?:quite )?(?:work|deliver|amount to|add up|hold together|come together)\b",
        r"\b(?:never|doesn't) (?:quite )?(?:comes? together|works?|matures?|rises?)\b",
        r"\bnot really (?:a|an|much of a) (?:movie|film|comedy|thriller|story)\b",
        r"\brather than (?:a|an) (?:movie|film)\b",
        r"\bfails? to (?:deliver|engage|convince|amuse|impress|live up)\b",
        r"\b(?:isn't|is not) (?:really|quite) (?:a|an) (?:movie|film)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_warmth_craft_lexicon(text):
    import re
    t = text.lower()
    n = len(t)
    tail = int(n * 0.65)
    pos_words = ("welcome", "hopeful", "illuminated", "illuminating", "heartfelt", "heartwarming", "charming", "tender", "warm", "moving", "touching", "inspiring", "uplifting", "delightful", "satisfying", "rewarding", "affecting", "resonant", "engaging", "refreshing", "sweet", "graceful", "subtle", "assured", "skillful", "inventive", "clever", "enjoyable", "appealing", "compelling", "memorable", "caring", "respectful", "smart")
    neg_words = ("dull", "boring", "tedious", "flat", "lifeless", "clumsy", "sloppy", "shallow", "thin", "contrived", "predictable", "stale", "bland", "weak", "wooden", "forgettable", "mess", "fails", "lacks", "disappointing", "empty", "hollow", "unfunny", "pointless", "incoherent")
    pos_score = 0
    neg_score = 0
    pos_cnt = 0
    for w in pos_words:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            st = m.start()
            before = t[max(0, st - 14):st]
            if re.search(r"\b(?:not|never|isn't|wasn't|doesn't|don't|hardly|barely)\b", before):
                continue
            weight = 1
            if st >= tail:
                weight = 2
            pos_score += weight
            pos_cnt += 1
    for w in neg_words:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            st = m.start()
            before = t[max(0, st - 14):st]
            if re.search(r"\b(?:not|never|isn't|wasn't|doesn't|don't|hardly|barely)\b", before):
                continue
            weight = 1
            if st >= tail:
                weight = 2
            neg_score += weight
    if pos_cnt >= 2 and pos_score >= 2 and pos_score > neg_score * 1.5:
        return 1
    return -1

def lf_neg_no_redeeming_waste(text):
    import re
    t = text.lower()
    pats = [
        r"\bnothing (?:redeeming|new|interesting|funny|special|original|compelling|worthwhile|worth)\b",
        r"\bno (?:redeeming|real) (?:value|qualities|point|reason)\b",
        r"\bwaste of (?:time|a movie|a film|talent|potential|money)\b",
        r"\b(?:isn't|is not|wasn't|was not|never) (?:funny|interesting|entertaining|worth|good|any good|very good|compelling)\b",
        r"\bcan't recommend\b|\bwouldn't recommend\b|\bnot worth (?:watching|seeing|your time)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_dismiss_sentiment, lf_pos_craft_lexicon, lf_neg_dismissal_pattern, lf_neg_craft_critique, lf_pos_recommend_pattern, lf_neg_triteness_lexicon, lf_neg_not_enough_quite, lf_pos_negation_flip, lf_neg_miss_copout_pattern, lf_pos_warmth_craft_lexicon, lf_neg_no_redeeming_waste]
