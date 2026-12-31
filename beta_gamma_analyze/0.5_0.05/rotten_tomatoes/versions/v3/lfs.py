"""Rotten Tomatoes 短影评冷启动规则。关注影评人的简短评价和观影建议。"""

ABSTAIN = -1


def lf_positive_critical_praise(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|no|neither|nor|far from|anything but)(?:\s+\w+){0,2}\s+)?"
        r"(?:brilliant|excellent|superb|wonderful|masterpiece|outstanding)\b"
    )
    neg_eval = (
        r"\b(?:mess|dull|boring|tedious|fails?|failure|faltering|collapses?|disappointing|"
        r"awful|terrible|dreadful|waste|forgettable|flat|lame|pointless|predictable|"
        r"weak|uneven|lacks?|lacking|nonsense|disaster|embarrassing|alas|unfortunately)\b"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 40):m.start()]
        after = text[m.end():]
        if re.search(r"\b(?:would|could|should|might|if)\b[^.,;]{0,25}$", before):
            continue
        if re.search(r"\b(?:too|not)\b[^.,;]{0,25}$", before):
            continue
        bad = False
        for nm in re.finditer(neg_eval, after[:150]):
            pre = after[max(0, nm.start() - 15):nm.start()]
            if not re.search(r"\b(?:never|not|no|hardly|isn't|doesn't|don't|without)\b", pre):
                bad = True
                break
        if bad:
            continue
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
    pattern = (
        r"\b((?:not|never|hardly|isn't|no)(?:\s+\w+){0,2}\s+)?"
        r"(?:awful|terrible|dreadful|lousy|disappointing|a mess|waste of (?:time|talent))\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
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



def lf_pos_artful_balance(text):
    import re
    t = text.lower()
    pos = ['perfectly formed', 'beautifully', 'exquisite', 'elegant', 'delicate', 'perfectly', 'haunting', 'hypnotic', 'profound', 'intimate', 'tender', 'intelligent', 'thought-provoking', 'insightful', 'audacious', 'vibrant', 'inventive', 'original', 'fresh', 'striking', 'powerful', 'assured', 'graceful', 'subtle', 'complex', 'revealing', 'unerring', 'triumph', 'charming', 'delightful', 'compelling', 'engaging', 'hilarious', 'refreshing', 'smart', 'gorgeous', 'stunning', 'offers', 'succeeds', 'worth', 'delight', 'gem', 'funny', 'moving', 'sweet', 'warm', 'alive', 'respect', 'fun', 'riveting', 'masterpiece', 'extraordinary', 'brilliant', 'superb', 'remarkable', 'unforgettable', 'breathtaking']
    neg = ['dull', 'boring', 'tedious', 'flat', 'sloppy', 'shaky', 'uncertain', 'forgettable', 'clumsy', 'predictable', 'contrived', 'bland', 'stale', 'shallow', 'muddled', 'messy', 'incoherent', 'tiresome', 'derivative', 'formulaic', 'generic', 'weak', 'lifeless', 'meandering', 'heavy-handed', 'exasperating', 'disappointing', 'fails to', 'falls flat', 'falls short', 'waste']
    strong = ['audacious', 'exquisite', 'masterpiece', 'triumph', 'stunning', 'gorgeous', 'extraordinary', 'riveting', 'breathtaking', 'remarkable', 'brilliant', 'superb', 'unforgettable', 'perfectly formed', 'beautifully']
    pm = re.compile(r'\b(?:' + '|'.join(pos) + r')\b')
    nm = re.compile(r'\b(?:' + '|'.join(neg) + r')\b')
    conts = [m.start() for m in re.finditer(r'\b(?:but|yet|still|however|unfortunately|though|although|overall)\b', t)]
    cut = conts[-1] if conts else (len(t) * 2) // 3
    pscore = 0
    nscore = 0
    pw = set()
    pospre = re.compile(r"(?:\bnot|n't|\bnever|\bno|\bhardly|\bbarely|\bwithout|\bnothing)\s+(?:\w+\s+){0,2}$")
    negpre = re.compile(r"(?:\bnot|n't|\bnever|\bno|\bhardly|\bbarely)\s+(?:\w+\s+){0,1}$")
    segs = ((t[:cut], 1), (t[cut:], 2))
    for seg, w in segs:
        for x in pm.finditer(seg):
            pre = seg[max(0, x.start() - 20):x.start()]
            if pospre.search(pre):
                continue
            pscore += w
            pw.add(x.group(0))
        for x in nm.finditer(seg):
            pre = seg[max(0, x.start() - 18):x.start()]
            if negpre.search(pre):
                continue
            nscore += w
    strong_hit = False
    for x in pw:
        if x in strong:
            strong_hit = True
    if len(pw) >= 2 and pscore - nscore >= 3 and pscore >= 2 * nscore:
        return 1
    if strong_hit and nscore == 0:
        return 1
    if len(pw) >= 1 and pscore >= 2 and nscore == 0 and len(t) > 45:
        return 1
    return -1

def lf_neg_hedged_diminish(text):
    import re
    t = text.lower()
    pats = [
        r"\bnothing (about|in|much)\b",
        r"\bnothing .{0,25} works\b",
        r"\bnot everything\b",
        r"\b(doesn't|does not|don't|never) (quite |really |always )?(work|works|convince|convinces|deliver|delivers|amount to|amounts to|add up|adds up)\b",
        r"\b(isn't|is not|wasn't|was not|aren't|are not) (much|all that|very|particularly|especially|more than)\b",
        r"\b(little|nothing) more than\b",
        r"\b(a|the) (movie|film|picture|story|comedy|thriller) to forget\b",
        r"\bfails? to\b",
        r"\bfalls? (flat|short|apart)\b",
        r"\bnever (quite )?(gets there|gets going|takes off|comes together|gels|rises above|amounts to)\b",
        r"\bhas (its|a few) moments\b",
        r"\bamounts to (little|nothing)\b",
        r"\bcomes up short\b",
        r"\btoo (eager|little|derivative|familiar|long|slow)\b",
        r"\blow on (energy|ideas|inspiration|imagination)\b",
        r"\bwell[- ]behaved\b",
        r"\bby[- ]the[- ]numbers\b",
        r"\bticks? off\b",
        r"\bsomewhat (convenient|predictable|shaky|uneven|flat|generic|dull|sloppy)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_tepid_balance(text):
    import re
    t = text.lower()
    neg = ['meandering', 'sloppy', 'shaky', 'uncertain', 'forgettable', 'dull', 'tedious', 'lifeless', 'flat', 'clumsy', 'heavy-handed', 'predictable', 'contrived', 'copout', 'exasperating', 'plodding', 'unsatisfying', 'disappointing', 'disappointment', 'bland', 'stale', 'repetitive', 'shallow', 'muddled', 'messy', 'incoherent', 'tiresome', 'labored', 'derivative', 'formulaic', 'generic', 'boring', 'weak', 'turgid', 'listless', 'sluggish', 'smug', 'condescending', 'maudlin', 'saccharine', 'waste', 'silly', 'low on energy', 'too long', 'too slow', 'too little', 'not too much', 'not enough', 'to forget', "doesn't work", "doesn't quite work", 'never works', 'falls flat', 'falls short', 'fails to']
    pos = ['good', 'great', 'fun', 'funny', 'enjoyable', 'charming', 'delightful', 'smart', 'moving', 'touching', 'hilarious', 'beautiful', 'impressive', 'compelling', 'engaging', 'refreshing', 'heartfelt', 'witty', 'clever', 'sweet', 'lovely', 'terrific', 'excellent', 'wonderful', 'succeeds', 'triumph', 'gem', 'delight', 'best', 'love', 'loved', 'enjoyed', 'recommend', 'recommended', 'worth']
    nm = re.compile(r'\b(?:' + '|'.join(neg) + r')\b')
    pm = re.compile(r'\b(?:' + '|'.join(pos) + r')\b')
    conts = [m.start() for m in re.finditer(r'\b(?:but|however|unfortunately|though|although|overall|ultimately|yet|still)\b', t)]
    cut = conts[-1] if conts else (len(t) * 2) // 3
    nscore = 0
    pscore = 0
    nw = set()
    segs = ((t[:cut], 1), (t[cut:], 2))
    negpre = re.compile(r"(?:\bnot|n't|\bnever|\bno|\bhardly|\bbarely)\s+(?:\w+\s+){0,1}$")
    for seg, w in segs:
        for x in nm.finditer(seg):
            pre = seg[max(0, x.start() - 18):x.start()]
            if negpre.search(pre):
                continue
            nscore += w
            nw.add(x.group(0))
        for x in pm.finditer(seg):
            pre = seg[max(0, x.start() - 18):x.start()]
            if negpre.search(pre):
                continue
            pscore += w
    if len(nw) >= 2 and nscore - pscore >= 3 and nscore >= 2 * pscore:
        return 0
    if len(nw) >= 1 and nscore >= 2 and pscore == 0 and len(t) > 45:
        return 0
    return -1

def lf_pos_recommend_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|isn't|is not|wasn't|was not|never) (really |even )?worth\b", t):
        return -1
    pats = [
        r"\bdeserves? (a (look|chance|viewing|watch|visit)|to be (seen|watched)|more (attention|respect|credit)|wider (release|audience|recognition)|credit|praise|your (time|attention))\b",
        r"\bworth (a|the|every) (look|watch|view|viewing|trip|time|effort|minute|penny)\b",
        r"\bdon'?t miss\b",
        r"\bshould not be missed\b",
        r"\bisn'?t to be missed\b",
        r"\bshould be seen\b",
        r"\b(highly|strongly|heartily) recommend(ed)?\b",
        r"\ba (real|genuine|true|rare) (treat|gem|delight|find|winner|knockout|pleasure)\b",
        r"\bis just the sort\b",
        r"\bthe sort for (those|viewers|moviegoers|audiences)\b",
        r"\bwon'?t (be )?(disappointed|regret)\b",
        r"\bone of the (best|finest|most enjoyable|most entertaining|most satisfying|most moving|most impressive)\b",
        r"\bthe (more|longer) you .{0,40} the (more|better)\b",
        r"\bdoes not disappoint\b|\bdoesn'?t disappoint\b",
        r"\bmust[- ]see\b",
        r"\bmakes? (it|the film|the movie) (worth|a must)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_faint_praise(text):
    import re
    t = text.lower()
    pats = [
        r"\b(mildly|faintly|intermittently|occasionally|fitfully|moderately) (amusing|funny|entertaining|interesting|engaging|charming|pleasing|enjoyable)\b",
        r"\bnever (more|anything more|less) than (mildly |merely )?(watchable|pleasant|competent|amusing|likable|likeable|passable)\b",
        r"\bat (its )?best,? .{0,30}(mediocre|routine|ordinary|serviceable|passable|watchable)\b",
        r"\b(very|quite|rather|somewhat) (average|ordinary|forgettable|pedestrian|routine|mediocre)\b",
        r"\b(watchable|likable|likeable|amiable|pleasant|harmless|cute|well-meaning) (but|though|yet)\b",
        r"\bnot (especially|particularly|terribly|very) (funny|scary|interesting|engaging|original|exciting|convincing|smart)\b",
        r"\bonly (mildly|occasionally|intermittently) \w+\b",
        r"\b(very few|too few|precious few) (laughs|surprises|thrills|moments)\b",
        r"\bnothing (new|special|fresh|surprising|memorable|original)\b",
        r"\bnot (one|a single) (laugh|surprise|shred of)\b",
        r"\b(isn't|is not|aren't|are not) (nearly )?as (good|funny|interesting|smart|sharp|fun) as\b",
        r"\bmerely (watchable|competent|serviceable|passable|adequate)\b",
        r"\bonly (worth|good for)\b",
        r"\bnever (exceeds|rises above|amounts to more than)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_artful_balance, lf_neg_hedged_diminish, lf_neg_tepid_balance, lf_pos_recommend_pattern, lf_neg_faint_praise]
