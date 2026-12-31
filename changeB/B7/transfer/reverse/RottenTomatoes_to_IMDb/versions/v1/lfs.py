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
    text = text.lower().replace(chr(8217), "'")
    pattern = (
        r"\b((?:not|never|hardly|isn't|no|neither|nor|less than)(?:\s+\w+){0,2}\s+)?"
        r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    )
    neg_strong = (
        r"\b(?:mess|dull|boring|tedious|fails?|faltering|disappointing|awful|"
        r"terrible|waste|collapses?|forgettable|pointless|predictable|"
        r"embarrassing|nonsense|disaster|stymied|hampered|undermined|"
        r"marred|ruined|spoiled|thwarted|bogged)\b"
    )
    neg_after = (
        r"\b(?:mess|shame|dull|boring|tedious|fails?|faltering|disappointing|awful|"
        r"terrible|waste|collapses?|forgettable|flat|lame|slapdash|pointless|"
        r"predictable|weak|uneven|lacks?|lacking|silly|embarrassing|nonsense|disaster|"
        r"stymied|hampered|undermined|marred|ruined|spoiled|thwarted|dragged|bogged)\b"
    )
    hedge_re = r"\b(?:mildly|slightly|somewhat|fairly|moderately|reasonably|kind of|sort of|pretty much|comparatively)\b[^.,;!?]{0,25}$"
    if re.search(r"\bif\b[^.!?]{0,80}\bwere\b[^.!?]{0,80}\bwould\b", text):
        return -1
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 150):m.start()]
        after = text[m.end():]
        if re.search(r"\b(?:neither|nor|than|too|not)\b[^.,;]{0,40}$", before):
            continue
        if re.search(hedge_re, before):
            continue
        if re.match(r"\s+(?:itself|himself|herself|themselves|yourself|ourselves|myself)\b", after):
            continue
        if re.match(r"\s+enough\b", after):
            continue
        seg = after[:150]
        cut = re.search(r"[.!?]", seg)
        if cut:
            seg = seg[:cut.start()]
        clause_before = before
        cb = re.search(r"[.!?][^.!?]*$", clause_before)
        if cb:
            clause_before = cb.group(0)
        bt = max(clause_before.rfind(" but "), clause_before.rfind(" however "), clause_before.rfind(" though "), clause_before.rfind(" still "), clause_before.rfind(" yet "))
        scan_before = clause_before[bt:] if bt >= 0 else clause_before
        bad = False
        for nm in re.finditer(neg_strong, scan_before):
            pre = scan_before[max(0, nm.start() - 15):nm.start()]
            if not re.search(r"\b(?:never|not|no|hardly|isn't|doesn't|don't|without)\b", pre):
                bad = True
                break
        if not bad:
            for nm in re.finditer(neg_after, seg):
                pre = seg[max(0, nm.start() - 15):nm.start()]
                if not re.search(r"\b(?:never|not|no|hardly|isn't|doesn't|don't|without)\b", pre):
                    bad = True
                    break
        if bad:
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
    t = text.lower().replace(chr(8217), '').replace(chr(39), '')
    for a, b in (('é', 'e'), ('è', 'e'), ('ê', 'e'), ('á', 'a'), ('à', 'a'), ('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('ç', 'c'), ('ñ', 'n')):
        t = t.replace(a, b)
    t = t.replace('-', '')
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich', 'heartwarming']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'waste', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'junk', 'insult', 'crass', 'sloppy', 'sloppiness', 'musty', 'expired', 'expiry', 'baffling', 'lousy', 'awful', 'terrible', 'horrible', 'bad', 'cheap', 'painful', 'flat', 'mediocre', 'laughable', 'ridiculous', 'mess', 'offensive', 'bogus', 'denial', 'nor', 'collapse', 'miscalculation', 'problematic']
    pos_parts = []
    for w in pos:
        alts = [w]
        if w.endswith('s') and len(w) > 3:
            alts.append(w[:-1])
        for a in alts:
            pos_parts.append(a + '(?:s|es)?')
    neg_parts = []
    for w in neg:
        alts = [w]
        if w.endswith('s') and len(w) > 3:
            alts.append(w[:-1])
        if w.endswith('e'):
            alts.append(w[:-1] + 'ly')
        if w.endswith('y'):
            alts.append(w[:-1] + 'ily')
        for a in alts:
            neg_parts.append(a + '(?:s|es|ed|d|ing|ly)?')
    pos_re = r'\b(?:' + '|'.join(pos_parts) + r')\b'
    neg_word_re = r'\b(?:' + '|'.join(neg_parts) + r')\b'
    negators = {'not', 'never', 'no', 'hardly', 'barely', 'isnt', 'doesnt', 'dont', 'wasnt', 'werent', 'cant', 'couldnt', 'wont', 'wouldnt', 'hasnt', 'hadnt', 'arent', 'aint', 'nor', 'lack', 'lacks', 'lacking', 'missing', 'fail', 'fails', 'failed'}
    p = 0
    n = 0
    pos_hits = {}
    for mm in re.finditer(pos_re, t):
        pre = re.findall(r'[a-z]+', t[max(0, mm.start() - 40):mm.start()])[-3:]
        pos_hits.setdefault(mm.group(0), []).append(any(pv in negators for pv in pre))
    for w, fl in pos_hits.items():
        if any(not f for f in fl):
            p += 1
        else:
            n += 1
    neg_hits = {}
    for mm in re.finditer(neg_word_re, t):
        pre = re.findall(r'[a-z]+', t[max(0, mm.start() - 40):mm.start()])[-3:]
        neg_hits.setdefault(mm.group(0), []).append(any(pv in negators for pv in pre))
    for w, fl in neg_hits.items():
        if any(not f for f in fl):
            n += 1
        else:
            p += 1
    bad_phrase = r'\b(falls flat|mixed bag|expiry date|too long|goes nowhere|good intentions?)\b'
    if re.search(bad_phrase, t):
        n += 1
    score = p - n
    tp = 0
    tn = 0
    m = re.search(r'\b(but|however|though|although|yet|still|overall)\b', t)
    if m:
        tail = t[m.end():]
        tail_pos = {}
        for mm in re.finditer(pos_re, tail):
            pre = re.findall(r'[a-z]+', tail[max(0, mm.start() - 40):mm.start()])[-3:]
            tail_pos.setdefault(mm.group(0), []).append(any(pv in negators for pv in pre))
        for w, fl in tail_pos.items():
            if any(not f for f in fl):
                tp += 1
            else:
                tn += 1
        tail_neg = {}
        for mm in re.finditer(neg_word_re, tail):
            pre = re.findall(r'[a-z]+', tail[max(0, mm.start() - 40):mm.start()])[-3:]
            tail_neg.setdefault(mm.group(0), []).append(any(pv in negators for pv in pre))
        for w, fl in tail_neg.items():
            if any(not f for f in fl):
                tn += 1
            else:
                tp += 1
        if re.search(bad_phrase, tail):
            tn += 1
        score += tp - tn
    neg_re = r'\b(not|never|no|hardly|barely|nor|isnt|wasnt|werent|doesnt|dont|cant|couldnt|wont|wouldnt|hasnt|hadnt|arent|aint|lacks|lacking|missing)\b'
    if p <= 1 and n == 0 and re.search(r'\bif you\b', t) and re.search(r'\b(probably|reasonably|might|could|may|maybe)\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\b(reasonably|mildly|fairly|somewhat|kind of|sort of|pretty much)\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\b(good|great|funny|entertaining|enjoyable|pleasant|charming|watchable|amusing|interesting|nice)\s+enough\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\bmore\b[^.!?]*\bthan\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\b(better|less|rather)\b[^.!?]{0,60}\bthan\b', t):
        return -1
    if p == 1 and n == 0 and re.search(r'\b(instead of|how about|starting with)\b', t):
        return -1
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
    if re.search(r"\b(?:never|hardly|not)\s+(?:gets?|getting|becomes?|becoming|goes?|going|feels?)\s+(?:too|so|that|overly|excessively|very)\b", t):
        return -1
    if re.search(r"\b(?:never|hardly)\s+(?:gets?|grows?|becomes?|feels?)\s+(?:old|stale|dull|tired|boring|tedious|dated|preachy|cloying)\b", t):
        return -1
    strong = [r"\b(?:doesn'?t|does not|don'?t|didn'?t|did not) (?:quite )?(?:work|add up|deliver|come together|convince|succeed|rise to|amount to)\b",
              r"\b(?:never|hardly) (?:quite )?(?:gets? (?:there|off the ground|it right)|manages|works|succeeds|rises|reaches|amounts)\b",
              r"\bnot too [a-z]+ and not too\b",
              r"\bnot much of\b",
              r"\blittle to (?:offer|recommend|say|admire|like|hold)\b",
              r"\bnothing new\b",
              r"\bthere'?s not much\b",
              r"\bno (?:reason to|point in|need to)\b",
              r"\btoo much of the same\b",
              r"\bneither [a-z]+ nor\b",
              r"\b(?:can'?t|cannot) (?:sustain|deliver|recommend|be bothered)\b"]
    for p in strong:
        if re.search(p, t):
            return 0
    if re.search(r"\bnothing more than\b", t):
        excused = re.search(r"\b(?:interested|content|settles?|aims?|tries|trying|wants?)\s+(?:in\s+|for\s+|to\s+)?nothing more than\b", t)
        praise = re.search(r"\b(?:best|greatest|finest|perfect|perfectly|masterpiece|brilliant|wonderful|superb|excellent|terrific|favorite)\b", t)
        if not excused and not praise:
            return 0
    weak = list(re.finditer(r"\b(?:isn'?t|wasn'?t|not)\s+(?:very |that |all that |really |quite |so )?(good|great|funny|interesting|fun|worth|convincing|effective|compelling|exciting|original|fresh|memorable|likable|charming)\b", t))
    praise_re = r"(?<!not )(?<!never )\b(?:very|really|quite|so|pretty|rather|absolutely|genuinely)\s+(?:good|great|fine|nice|fun|funny|entertaining|enjoyable|charming|watchable|solid)\b"
    for wm in weak:
        if re.search(praise_re, t[:wm.start()]):
            continue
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



def lf_new_neg_defect_lexicon(text):
    t = text.lower()
    if 'not bad' in t or 'not too bad' in t:
        t = t.replace('not bad', '').replace('not too bad', '')
    defect = ['bad','worse','worst','awful','terrible','dreadful','boring','dull','tedious','stale','flat','lifeless','bland','forgettable','uninventive','slight','shaky','uncertain','contrived','predictable','cliche','cliched','hackneyed','wooden','stiff','weak','tiresome','pointless','waste','mess','disappointing','lacks','fails','shallow','empty','unfunny','annoying','stupid','dumb','lame','generic','routine','formulaic','derivative','incoherent','confusing','overlong','slow','plodding']
    praise = ['good','great','best','beautiful','beautifully','wonderful','superb','excellent','brilliant','fun','funny','entertaining','enjoyable','charming','delightful','moving','touching','powerful','compelling','fascinating','insightful','smart','witty','vivid','memorable','refreshing','rewarding','perfect','perfectly','lovely','sweet','warm','warmth','humor','intelligence','captures','engaging','worth']
    n = sum(t.count(w) for w in defect)
    p = sum(t.count(w) for w in praise)
    cut = 0
    for sep in ['but','however','though','unfortunately','ultimately','overall']:
        idx = t.find(sep)
        if idx != -1:
            cut = max(cut, idx)
    if cut > 0:
        tail = t[cut:]
        n += sum(tail.count(w) for w in defect)
        p += sum(tail.count(w) for w in praise)
    if n >= 2 and n > p:
        return 0
    if n >= 1 and p == 0 and len(t) < 130:
        return 0
    return -1

def lf_new_pos_warmth_lexicon(text):
    t = text.lower()
    strong = ['grateful','glued to the screen','captures a life','captures the','warmth','humor','humour','intelligence','delicate','heartfelt','moving','touching','charming','graceful','compassion','joyful','uplifting','inspiring','beautifully']
    normal = ['warm','human','humanity','sincere','honest','heart','gentle','joy','beautiful','passion','passionate','interesting','engaging','sweet','lovely','tender','light comedic','comedic']
    neg = ['cold','empty','shallow','lifeless','bland','dull','boring','uninvolving','pretentious','contrived','manipulative','sentimental','sappy','mawkish','clumsy','wooden','stiff']
    score = 0
    for w in strong:
        if w in t:
            score += 2
    for w in normal:
        if w in t:
            score += 1
    if 'no sense of humor' in t or 'lacks humor' in t or 'not funny' in t:
        score -= 3
    penalty = sum(1 for w in neg if w in t)
    for sep in ['but','however','though','overall','ultimately']:
        idx = t.rfind(sep)
        if idx != -1:
            tail = t[idx:]
            for w in strong:
                if w in tail:
                    score += 2
            for w in normal:
                if w in tail:
                    score += 1
    if score >= 2 and score > penalty:
        return 1
    return -1

def lf_new_neg_short_verdict(text):
    import re
    t = text.lower()
    if re.search(r"(a movie to forget|movie to forget|bad movie|sucks|worst movie|terrible movie|awful movie|uninventive|slight and|shaky[^.]{0,25}film|convenient ending|doesn't work|not everything [^.]{0,25} works|lacks (the|any)|fails to|falls flat)", t):
        return 0
    return -1

def lf_new_pos_recommend_pattern(text):
    import re
    t = text.lower()
    if re.search(r"(glued to the screen|hard not to (be )?(especially )?(grateful|glad|moved|charmed|entertained|impressed)|highly recommend|must[- ]see|don't miss|worth (seeing|watching|a look)|holds? up (pretty )?well|does hold up|beautifully made|perfectly (cast|played|paced|balanced)|a joy to watch|leaves you (smiling|wanting))", t):
        return 1
    if re.search(r"(offers?|provides?|delivers?) [^.]{0,30}(fun|thrill|insight|charm|warmth|humor|intelligence|something|pleasure|joy)", t):
        return 1
    if re.search(r"(fun and|funny and|charming and|warmth and|humor and|intelligence and|delicate and) [^.]{0,40}", t) and not re.search(r"(not|no|never) (fun|funny|charming|warm|humor|intelligence|delicate)", t):
        return 1
    return -1



def lf_pos_craft_story_balance(text):
    import re
    t = text.lower()
    pos_phrases = ['well-written', 'well written', 'well-acted', 'well acted', 'well-made', 'well made', 'well-crafted', 'well crafted', 'smart script', 'sharp script', 'sharply written', 'good-natured', 'good natured', 'film works', 'works beautifully', 'works perfectly', 'works well', 'a treat', 'a gem', 'rollicking adventure', 'nothing less than', 'does not disappoint', 'significantly better than', 'worth a look']
    pos_words = ['delight', 'delights', 'delightful', 'charming', 'fun', 'funny', 'hilarious', 'witty', 'smart', 'sharp', 'clever', 'engaging', 'absorbing', 'gripping', 'riveting', 'compelling', 'moving', 'touching', 'heartfelt', 'perceptive', 'refreshing', 'enjoyable', 'entertaining', 'satisfying', 'memorable', 'beautiful', 'gorgeous', 'superb', 'excellent', 'terrific', 'fascinating', 'captivating', 'rollicking', 'adventure', 'perfectly', 'gentle', 'rich', 'layered', 'nuanced', 'convincing', 'believable', 'charismatic', 'chemistry', 'original', 'inventive', 'imaginative', 'surprising', 'offers', 'style', 'complex', 'familiar', 'world', 'cinema', 'family', 'thriller']
    neg_words = ['boring', 'dull', 'slow', 'tedious', 'bad', 'poor', 'weak', 'fails', 'lazy', 'slight', 'thin', 'mess', 'waste', 'unconvincing', 'predictable', 'shallow', 'hollow', 'empty', 'disappointing', 'forgettable', 'pretentious', 'muddled', 'aimless']
    pos_score = 0.0
    pos_hits = 0
    for p in pos_phrases:
        c = t.count(p)
        pos_score += 2 * c
        pos_hits += c
    for w in pos_words:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        pos_score += c
        pos_hits += c
    neg_score = 0.0
    for w in neg_words:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        neg_score += c
    if re.search(r'not (very |particularly |especially )?(good|great|fun|funny|entertaining|enjoyable|well made|well written|compelling|moving|interesting)', t):
        pos_score -= 2
    if re.search(r'no (fun|good|great|chemistry|style)', t):
        pos_score -= 1.5
    tail_start = int(len(t) * 0.65)
    tail = t[tail_start:]
    tail_pos = 0
    for w in pos_words:
        tail_pos += len(re.findall(r'\b' + re.escape(w) + r'\b', tail))
    pos_score += 0.7 * tail_pos
    if re.search(r'\bbut\b[^.]{0,60}\b(fun|funny|entertaining|engaging|works|work|charming|moving|touching|compelling|enjoyable|delight|delightful|good|great|worth)\b', t):
        pos_score += 1.2
    if pos_hits >= 2 and pos_score >= 2.2 and pos_score > neg_score * 0.9:
        return 1
    if pos_hits >= 1 and pos_score >= 2.5 and neg_score == 0:
        return 1
    return -1

def lf_neg_faint_praise_balance(text):
    import re
    t = text.lower()
    neg_phrases = ['lazy writing', 'feels slight', 'feels thin', 'pleasant enough', 'good enough', 'fine enough', 'watchable enough', 'has its moments', 'little more than', 'nothing more than', 'no more than', 'stopped challenging', 'falls short', 'falls flat', 'never quite', 'not quite', 'fails to', 'fails at', 'wears thin', 'loses steam', 'runs out of', 'better travelogue', 'was right to cut', 'deserves better', 'deserve better', 'self-defeating', 'well-behaved', 'dutiful precision', 'blends uneasily', 'uneasily', 'unconvincing', 'exasperating', 'decorous', 'slight', 'thin', 'shallow', 'hollow', 'empty', 'underwritten', 'underdeveloped', 'aimless', 'muddled', 'pretentious', 'pedestrian', 'forgettable', 'disappointing', 'waste', 'wastes', 'wasted', 'predictable']
    pos_phrases = ['great', 'good', 'fun', 'funny', 'entertaining', 'enjoyable', 'charming', 'moving', 'touching', 'smart', 'beautiful', 'love', 'loved', 'best', 'excellent', 'wonderful', 'delightful', 'compelling']
    neg_score = 0.0
    neg_hits = 0
    for p in neg_phrases:
        if ' ' in p or '-' in p:
            c = t.count(p)
        else:
            c = len(re.findall(r'\b' + re.escape(p) + r'\b', t))
        if c:
            neg_score += c
            neg_hits += c
    pos_score = 0.0
    for p in pos_phrases:
        if ' ' in p:
            c = t.count(p)
        else:
            c = len(re.findall(r'\b' + re.escape(p) + r'\b', t))
        pos_score += c
    if re.search(r'not (very )?(lazy|slight|thin|shallow|hollow|dull|boring|bad|predictable|unconvincing)', t):
        neg_score -= 2
    if neg_hits >= 1 and neg_score >= 1.5 and neg_score > pos_score * 0.8:
        return 0
    if neg_hits >= 2 and neg_score >= 1.0 and pos_score == 0:
        return 0
    return -1

def lf_pos_concession_works_pattern(text):
    import re
    t = text.lower()
    patterns = [
        r'\bnot\b[^.]{0,45}\bbut\b[^.]{0,60}\b(fun|funny|entertaining|engaging|works|work|effective|moving|touching|charming|compelling|enjoyable|delight|delightful|good|great|worth|perceptive|satisfying)\b',
        r'\b(even )?(though|although|while)\b[^.]{0,55}\b(it|the film|the movie|this)\b[^.]{0,35}\b(works|succeeds|delivers|entertains|is (fun|enjoyable|worth|moving|effective|charming))\b',
        r'\b(film|movie) works\b',
        r'\b(i would say)\b[^.]{0,25}\b(film|movie|it)\b[^.]{0,10}\bworks\b',
        r'\bthe more\b[^.]{0,40}\bthe more\b[^.]{0,30}\b(like|love|enjoy|appreciate)\b',
        r'\bsignificantly better than\b',
        r'\bnothing less than\b',
        r'\bdoes not disappoint\b',
        r'\bworks (beautifully|well|perfectly|wonders)\b',
        r'\b(a rare treat|a gem|a delight)\b',
        r'\bworthy of\b'
    ]
    for p in patterns:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_thin_runtime_balance(text):
    import re
    t = text.lower()
    neg_words = ['slight', 'thin', 'shallow', 'hollow', 'empty', 'underwritten', 'underdeveloped', 'unconvincing', 'lazy', 'dull', 'boring', 'tedious', 'slow', 'sluggish', 'padded', 'overlong', 'drags', 'forgettable', 'predictable', 'pretentious', 'muddled', 'aimless', 'disappointing', 'disappointment', 'lacks', 'lacking', 'missing', 'uninteresting', 'tiresome', 'repetitive']
    neg_phrases = ['too long', 'runs too long', 'wears thin', 'loses steam', 'runs out of', 'falls apart', 'never quite', 'not quite', 'feels like an extended', 'feels slight', 'little more than', 'nothing more than', 'no more than', 'by the end', 'two hours', 'minutes', 'running time']
    pos_words = ['fun', 'funny', 'entertaining', 'enjoyable', 'charming', 'moving', 'touching', 'smart', 'great', 'good', 'best', 'excellent', 'delightful', 'compelling', 'beautiful', 'love', 'loved', 'works', 'memorable']
    neg_score = 0.0
    neg_hits = 0
    for w in neg_words:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        neg_score += c
        neg_hits += c
    for p in neg_phrases:
        c = t.count(p)
        neg_score += c
        neg_hits += c
    pos_score = 0.0
    for w in pos_words:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        pos_score += c
    if re.search(r'not (very )?(slight|thin|shallow|hollow|dull|boring|tedious|slow|lazy|predictable|unconvincing|disappointing)', t):
        neg_score -= 2
    if re.search(r'(no|not) (dull|boring|slow|tedious|predictable)', t):
        neg_score -= 1
    if neg_hits >= 1 and neg_score >= 1.5 and neg_score > pos_score * 0.9:
        return 0
    if neg_hits >= 2 and neg_score >= 1.0 and pos_score == 0:
        return 0
    return -1

def lf_neg_dismissive_pattern(text):
    import re
    t = text.lower()
    patterns = [
        r'\bbetter\b[^.]{0,40}\bthan\b[^.]{0,25}\b(movie|film|travelogue|soap opera|sitcom|commercial|tv)\b',
        r'\b(was|is|would be) right to (cut|leave|drop|omit)\b',
        r'\bdeserves? better\b',
        r'\b(little|nothing|no) more than\b',
        r'\bstopped challenging\b',
        r'\bnever (quite )?(works|comes together|gels|becomes|rises above|amounts to)\b',
        r'\bfails? to\b',
        r'\bfalls? short\b',
        r'\bfeels? (like )?(an? )?(extended|slight|thin|hollow|empty)\b',
        r'\bif you (saw|see|watch|watched)\b[^.]{0,60}\b(run|flee|walk out)\b',
        r'\bhardly\b[^.]{0,30}\b(film|movie|story|script|works)\b',
        r'\b(barely|scarcely)\b[^.]{0,30}\b(film|movie|story|script|works|entertains)\b',
        r'\blacks\b[^.]{0,25}\b(depth|substance|focus|energy|originality|coherence)\b',
        r'\bnever (manages|rises) to\b'
    ]
    for p in patterns:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_lexicon, lf_pos_watchable_praise, lf_neg_net_lexicon_weighted, lf_neg_quality_negation, lf_neg_dismissive_verdict, lf_new_neg_defect_lexicon, lf_new_pos_warmth_lexicon, lf_new_neg_short_verdict, lf_new_pos_recommend_pattern, lf_pos_craft_story_balance, lf_neg_faint_praise_balance, lf_pos_concession_works_pattern, lf_neg_thin_runtime_balance, lf_neg_dismissive_pattern]
