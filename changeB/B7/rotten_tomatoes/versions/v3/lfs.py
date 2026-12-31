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
        r"\b((?:not|never|hardly|isn't|no|neither|nor|less than)(?:\s+\w+){0,2}\s+)?"
        r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    )
    neg_eval = (
        r"\b(?:mess|shame|dull|boring|tedious|fails?|faltering|disappointing|awful|"
        r"terrible|waste|collapses?|forgettable|flat|lame|slapdash|pointless|"
        r"predictable|weak|uneven|lacks?|lacking|silly|embarrassing|nonsense|disaster)\b"
    )
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 50):m.start()]
        after = text[m.end():]
        if re.search(r"\b(?:neither|nor|than|too|not)\b[^.,;]{0,40}$", before):
            continue
        if re.match(r"\s+(?:itself|himself|herself|themselves|yourself|ourselves|myself)\b", after):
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
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    for a, b in (('é', 'e'), ('è', 'e'), ('ê', 'e'), ('á', 'a'), ('à', 'a'), ('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('ç', 'c'), ('ñ', 'n')):
        t = t.replace(a, b)
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'junk', 'insult', 'sloppy', 'sloppiness', 'musty', 'expired', 'expiry', 'baffling', 'lousy', 'awful', 'terrible', 'horrible', 'bad', 'cheap', 'waste', 'painful', 'flat', 'mediocre', 'laughable', 'ridiculous', 'mess', 'offensive', 'bogus', 'denial', 'nor']
    toks = re.findall(r'[a-z]+', t)
    negators = {'not', 'never', 'no', 'hardly', 'barely', 'isnt', 'doesnt', 'dont', 'wasnt', 'werent', 'cant', 'couldnt', 'wont', 'wouldnt', 'hasnt', 'hadnt', 'arent', 'aint', 'nor', 'lack', 'lacks', 'lacking', 'missing', 'fail', 'fails', 'failed'}
    p = 0
    n = 0
    for w in pos:
        if w in toks:
            idxs = [i for i, x in enumerate(toks) if x == w]
            if any(not any(pv in negators for pv in toks[max(0, i - 3):i]) for i in idxs):
                p += 1
            else:
                n += 1
    for w in neg:
        if w in toks:
            idxs = [i for i, x in enumerate(toks) if x == w]
            if any(not any(pv in negators for pv in toks[max(0, i - 3):i]) for i in idxs):
                n += 1
            else:
                p += 1
    if re.search(r'\b(falls flat|mixed bag|expiry date)\b', t):
        n += 1
    score = p - n
    m = re.search(r'\b(but|however|though|although|yet|still|overall)\b', t)
    if m:
        tail_toks = re.findall(r'[a-z]+', t[m.end():])
        tp = 0
        tn = 0
        for w in pos:
            if w in tail_toks:
                idxs = [i for i, x in enumerate(tail_toks) if x == w]
                if any(not any(pv in negators for pv in tail_toks[max(0, i - 3):i]) for i in idxs):
                    tp += 1
                else:
                    tn += 1
        for w in neg:
            if w in tail_toks:
                idxs = [i for i, x in enumerate(tail_toks) if x == w]
                if any(not any(pv in negators for pv in tail_toks[max(0, i - 3):i]) for i in idxs):
                    tn += 1
                else:
                    tp += 1
        if re.search(r'\b(falls flat|mixed bag|expiry date)\b', t[m.end():]):
            tn += 1
        score += tp - tn
    if p <= 1 and n == 0 and re.search(r'\bif you\b', t) and re.search(r'\b(probably|reasonably|might|could|may|maybe)\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\b(reasonably|mildly|fairly|somewhat|kind of|sort of|pretty much)\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\bmore\b.*\bthan\b', t):
        return -1
    neg_re = r'\b(not|never|no|hardly|barely|nor|isnt|wasnt|werent|doesnt|dont|cant|couldnt|wont|wouldnt|hasnt|hadnt|arent|aint|lacks|lacking|missing)\b'
    if m and re.search(neg_re, t[:m.start()]) and tp == 0:
        return -1
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and p >= 1 and n == 0 and not re.search(neg_re, t):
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
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    pats = [r'\badmirable\b', r'\bexceptional\b', r'\bamazing\b', r'\bbreakthrough\b', r'\bwell[- ]directed\b', r'\breal star\b', r'\bhas a brain\b', r'\bhas heart\b', r'\bfeel[- ]good\b', r'\bmust[- ]see\b', r'\bworth seeing\b', r'\bhighly recommend(?:ed)?\b', r'\ba joy\b', r'\btour de force\b', r'\btour-de-force\b', r'\bmasterpiece\b', r'\btriumph\b', r'\bluminous\b', r'\bbreathtaking\b', r'\bstunning\b', r'\bsuperbly\b', r'\bbrilliantly\b', r'\bwonderfully\b', r'\bone of the best\b', r'\bgenuinely\b', r'\bheartfelt\b', r'\buplifting\b', r'\bcaptivating\b', r'\briveting\b', r'\bgripping\b', r'\bprofound\b', r'\bsparkling\b', r'\bbest film\b', r'\bbest movie\b', r'\bexquisite\b', r'\bmagical\b', r'\bremarkable\b']
    hits = []
    for p in pats:
        for m in re.finditer(p, t):
            hits.append((m.start(), m.end(), p))
    if not hits:
        return -1
    hits.sort()
    neg_cue = r'\b(?:boring|dull|tedious|bad|terrible|awful|annoying|unconvincing|sinks?|abyss|clichés?|cliches?|predictable|pretentious|mess|waste|fails?|flat|lame|stymied|short of|too thin|disappointing|forgettable|weak|shallow|empty)\b'
    lack_pre = r'\b(?:short of|lacks?|lacking|devoid of|far from|not|never|no|without|hardly|barely)\b'
    valid_hits = 0
    for s, e, p in hits:
        before = t[max(0, s - 30):s]
        after = t[e:e + 180]
        if re.search(lack_pre + r'[^.,;]{0,20}$', before):
            continue
        if p == r'\bgenuinely\b':
            nxt = re.match(r'\s+([a-z]+)', after)
            if nxt and nxt.group(1) in {'annoying', 'awful', 'terrible', 'boring', 'dull', 'bad', 'unconvincing', 'poor', 'lame', 'horrible', 'disappointing', 'flat', 'messy', 'silly', 'predictable', 'cliche', 'clichés', 'pretentious', 'empty', 'hollow', 'painful', 'tedious', 'unfunny', 'weak', 'shallow'}:
                continue
        if re.search(neg_cue, after):
            later_hits = [h for h in hits if h[0] > s]
            if not later_hits:
                continue
        valid_hits += 1
    if valid_hits >= 2:
        return 1
    if valid_hits == 1 and not re.search(r'\b(but|though|however|unfortunately|nevertheless|yet)\b', t):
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



def lf_pos_craft_lexicon(text):
    import re
    t = text.lower()
    pos = ["craft","crafted","craftsmanship","style","stylish","beautiful","beautifully","graceful","elegant","thoughtful","assured","confident","precise","meticulous","striking","gorgeous","stunning","sublime","superb","exquisite","polished","vivid","tender","witty","smart","clever","sharp","engaging","compelling","absorbing","remarkable","impressive","accomplished","talented","gifted","performances","acting","directing","dialogue","succeeds","world","fun","funny","charming","delightful","enjoyable","pleasure","worth","recommend","love","loved"]
    neg = ["bad","dull","boring","tedious","flat","weak","mediocre","forgettable","predictable","contrived","unfunny","stale","mess","fails","disappointing","waste","awful","terrible","poor","shallow","empty","lifeless","sloppy","pointless"]
    p = 0
    n = 0
    for w in pos:
        p += len(re.findall(r"\b" + w + r"\b", t))
    for w in neg:
        n += len(re.findall(r"\b" + w + r"\b", t))
    if re.search(r"\b(?:not|never|hardly|isn'?t|doesn'?t)\b[^.]{0,25}\bworks?\b", t):
        return -1
    if p >= 2 and p >= n + 2:
        return 1
    return -1

def lf_pos_watchable_praise(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not recommended|not worth|one of the worst|don'?t bother)\b", t):
        return -1
    pats = [r"\bworth (?:a look|the (?:ticket|price|time)|your time|checking)\b",
            r"\beasy to (?:watch|like|enjoy|sit through)\b",
            r"\bhard not to (?:like|love|admire|be charmed)\b",
            r"\b(?:highly |strongly |definitely )?recommend(?:ed|ing|s)?\b",
            r"\bmust[- ]see\b",
            r"\ba pleasure to watch\b",
            r"\bdeserves? (?:a look|to be seen|praise|credit|attention)\b",
            r"\bone of the (?:best|finest|more|most (?:entertaining|enjoyable|interesting|engaging))\b",
            r"\bdoesn'?t disappoint\b",
            r"\bnothing short of\b",
            r"\bkeeps? (?:you|the audience|us) (?:watching|entertained|engaged|guessing)\b",
            r"\bfun to watch\b",
            r"\b(?:you'?ll|you will) (?:like|love|enjoy)\b",
            r"\blives? up to\b",
            r"\bdelivers? (?:the goods|on)\b"]
    for p in pats:
        if re.search(p, t):
            return 1
    mild = ["watchable","likable","likeable","pleasant","amiable","endearing","enjoyable","delightful","charming","sweet"]
    m = 0
    for w in mild:
        m += len(re.findall(r"\b" + w + r"\b", t))
    if m >= 2 and not re.search(r"\b(?:bad|dull|boring|tedious|waste|awful|terrible)\b", t):
        return 1
    return -1

def lf_neg_net_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ["bad","dull","boring","bore","tedious","lifeless","flat","weak","mediocre","disappointing","disappointment","waste","awful","terrible","poor","stale","predictable","contrived","unfunny","messy","pointless","forgettable","fails","failed","misfire","chore","snooze","cliche","cliches","sloppy","shallow","empty","hollow","misguided","drab","plodding","wooden","stiff","labored","tiresome","banal"]
    pos = ["good","great","best","fun","funny","charming","delightful","enjoyable","beautiful","worth","recommend","smart","clever","sweet","love","loved","works","talented","gifted","impressive","engaging","appealing","heartfelt","succeeds","pleasure","elegant","lively","sharp","witty","sublime"]
    neg_total = 0
    pos_total = 0
    for w in neg:
        neg_total += len(re.findall(r"\b" + w + r"\b", t))
    for w in pos:
        pos_total += len(re.findall(r"\b" + w + r"\b", t))
    if neg_total + pos_total < 2:
        return -1
    cut = int(len(t) * 0.6)
    for cw in ["but", "however", "though", "although", "yet", "unfortunately", "overall", "ultimately"]:
        idx = t.rfind(" " + cw + " ")
        if idx > cut:
            cut = idx
    tail = t[cut:]
    neg_tail = 0
    pos_tail = 0
    for w in neg:
        neg_tail += len(re.findall(r"\b" + w + r"\b", tail))
    for w in pos:
        pos_tail += len(re.findall(r"\b" + w + r"\b", tail))
    score = (neg_total - pos_total) + (neg_tail - pos_tail)
    if score >= 2 and neg_total > pos_total:
        return 0
    return -1

def lf_neg_quality_negation(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not bad|not half bad|not without|never less than|no small|nothing short of|doesn'?t disappoint|not to be missed|can'?t help but)\b", t):
        return -1
    strong = [r"\b(?:doesn'?t|does not|don'?t|didn'?t|did not) (?:quite )?(?:work|add up|deliver|come together|convince|succeed|rise to|amount to)\b",
              r"\b(?:never|hardly) (?:quite )?(?:manages|works|succeeds|rises|reaches|amounts|gets)\b",
              r"\bnot too [a-z]+ and not too\b",
              r"\bnot much of\b",
              r"\blittle to (?:offer|recommend|say|admire|like|hold)\b",
              r"\bnothing new\b",
              r"\bnothing more than\b",
              r"\bthere'?s not much\b",
              r"\bno (?:reason to|point in|need to)\b",
              r"\btoo much of the same\b",
              r"\bneither [a-z]+ nor\b",
              r"\b(?:can'?t|cannot) (?:sustain|deliver|recommend|be bothered)\b"]
    for p in strong:
        if re.search(p, t):
            return 0
    weak = re.findall(r"\b(?:isn'?t|wasn'?t|not) (?:very |that |all that |really |quite |so )?(good|great|funny|interesting|fun|worth|convincing|effective|compelling|exciting|original|fresh|memorable|likable|charming)\b", t)
    if weak:
        return 0
    return -1

def lf_neg_dismissive_verdict(text):
    import re
    t = text.lower()
    pats = [r"\ba waste of\b",
            r"\b(?:is|was|'s|becomes|feels like) an? (?:total |complete |utter |real |big |huge |minor |major |sad |sorry )?(?:mess|bore|chore|snooze|dud|disaster|misfire|letdown|failure|debacle)\b",
            r"\bdon'?t bother\b",
            r"\bskip (?:it|this|that)\b",
            r"\bavoid (?:it|this|that)\b",
            r"\bsave your (?:money|time)\b",
            r"\bstay away\b",
            r"\bfalls flat\b",
            r"\bleave (?:it|this) (?:on the shelf|alone)\b",
            r"\bnothing (?:to see|recommendable|worth)\b",
            r"\bnot worth (?:the|your|watching|it)\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_lexicon, lf_pos_watchable_praise, lf_neg_net_lexicon_weighted, lf_neg_quality_negation, lf_neg_dismissive_verdict]
