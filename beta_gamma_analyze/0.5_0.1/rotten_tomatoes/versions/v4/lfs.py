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
    t = text.lower().replace("’", "'")
    targets = {'delightful', 'hilarious', 'engaging', 'charming', 'entertaining', 'heartwarming'}
    negators = {'not', 'never', 'hardly', 'barely', "isn't", "aren't", "wasn't", "weren't", 'neither', 'nor', 'without'}
    hedges = {'mildly', 'somewhat', 'fitfully', 'occasionally', 'slightly', 'barely', 'hardly'}
    strong_neg = {'shame', 'mess', 'dull', 'pretentious', 'waste', 'terrible', 'awful', 'boring', 'unfunny', 'lifeless'}
    toks = re.findall(r"[a-z]+", t)
    if re.search(r"\btoo\b(?:\s+\w+){0,5}\s+to be\s+(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b", t):
        return -1
    if re.search(r"\bif\b[^.]{0,100}\bwould be\b", t):
        return -1
    for i, w in enumerate(toks):
        if w not in targets:
            continue
        before = toks[max(0, i - 5):i]
        if any(x in negators for x in before):
            continue
        if any(x in hedges for x in before):
            continue
        if any(x in toks for x in strong_neg):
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

    text = text.lower().replace("\u2019", "'")
    negated = r"\b(?:not|never|hardly|isn't|no)(?:\s+\w+){0,2}\s+"
    neg = r"(?:dreadful|lousy|disappointing|a mess|waste of (?:time|talent))"
    adj = r"(?:awful|terrible)"
    non_eval = r"(?:lot|acts?|events?|things?|day|days|sadness|complications|loss|news|times?)\b"
    for m in re.finditer(r"\b(" + negated + r")?" + neg + r"\b", text):
        if m.group(1) is None:
            return 0
    for m in re.finditer(r"\b(" + negated + r")?" + adj + r"\b", text):
        if m.group(1) is not None:
            continue
        after = text[m.end():].lstrip()
        if re.match(non_eval, after):
            continue
        before = text[max(0, m.start() - 20):m.start()]
        if re.search(r"\b(?:is|was|were|are|be|been|feels?|seems?|becomes?|really|just|quite|so|simply|positively|utterly)\s+$", before):
            tail = text[m.end():m.end() + 25]
            if re.search(r"\bbut\s+(?:wasn't|was not|isn't|is not|weren't|not)\b", tail):
                continue
            return 0
    return ABSTAIN


def lf_negative_falls_short(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:never|not|doesn't|don't|didn't|can't|cannot)\s+fails?\s+to\b", t):
        return -1
    if re.search(r"\b(?:(?:not|isn't|never) (?:very |particularly )?(?:funny|interesting|entertaining|worth seeing)|fails to (?:deliver|engage|entertain|convince)|falls flat|doesn't work)\b", t):
        return 0
    return -1




def lf_pos_lexicon_balance(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'dreadful', 'junk', 'insult', 'crap', 'mess', 'slapdash', 'cheap']
    t = t.replace('never less than', 'very')
    toks = re.findall(r"[a-z]+(?:-[a-z]+)?", t)
    negators = {'not', 'never', 'no', 'hardly', 'barely', "isn't", "aren't", "wasn't", "weren't", 'neither', 'nor', 'without'}
    hedges = {'mildly', 'somewhat', 'fitfully', 'occasionally', 'slightly'}
    p = 0
    n = 0
    for i, w in enumerate(toks):
        before = toks[max(0, i - 4):i]
        if w in pos:
            if any(x in negators for x in before):
                continue
            if any(x in hedges for x in before):
                continue
            p += 1
        elif w in neg:
            if any(x in negators for x in before[:3]):
                continue
            n += 1
    if p == 0:
        return -1
    score = p - n
    has_neg = any(x in negators for x in toks)
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and p >= 1 and n == 0 and not has_neg:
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



def lf_neg_meandering_lexicon(text):
    import re
    t = text.lower()
    neg = ["meandering", "muddled", "unfocused", "incoherent", "disjointed", "tedious", "tiresome", "sloppy", "clumsy", "half-baked", "low on energy", "lacks energy", "lacks focus", "goes nowhere", "doesn't go anywhere", "never quite comes together", "never comes together", "self-indulgent", "pretentious", "heavy-handed", "derivative", "formulaic", "predictable", "contrived", "inconsequential", "forgettable", "pointless", "hollow", "empty", "uninspired", "lackluster", "bland", "shallow", "thin", "weak", "stale", "dull", "boring", "waste of time", "wastes", "falls flat", "falls apart", "fizzles", "too long", "overlong", "copout", "stopped challenging", "stopped trying", "going through the motions", "phoned in", "sleepwalking", "exasperating", "exasperatingly"]
    strong = ["meandering", "muddled", "unfocused", "incoherent", "disjointed", "tedious", "tiresome", "sloppy", "clumsy", "goes nowhere", "never comes together", "never quite comes together", "pointless", "hollow", "inconsequential", "forgettable", "copout", "falls apart", "fizzles", "waste of time", "lacks focus", "low on energy", "stopped challenging", "stopped trying", "going through the motions", "phoned in", "sleepwalking", "exasperating", "exasperatingly"]
    pos = ["likable", "likeable", "charming", "amusing", "fun", "funny", "interesting", "promising", "decent", "pleasant", "sweet", "clever", "touching", "heartfelt", "succeeds", "works", "good", "nice", "enjoyable", "entertaining"]
    nh = sum(1 for w in neg if re.search(r"\b" + re.escape(w) + r"\b", t))
    sh = sum(1 for w in strong if re.search(r"\b" + re.escape(w) + r"\b", t))
    ph = sum(1 for w in pos if re.search(r"\b" + re.escape(w) + r"\b", t))
    contrast_idx = -1
    for cw in [" but ", " however ", " though ", " although ", " still "]:
        i = t.rfind(cw)
        if i > contrast_idx:
            contrast_idx = i
    nh_after = 0
    if contrast_idx >= 0:
        after = t[contrast_idx:]
        nh_after = sum(1 for w in neg if re.search(r"\b" + re.escape(w) + r"\b", after))
    if nh == 0:
        return -1
    if sh >= 1 and ph <= 1:
        return 0
    if nh >= 2 and ph <= 1:
        return 0
    if contrast_idx >= 0 and nh_after >= 1 and sh >= 1:
        return 0
    if contrast_idx >= 0 and nh_after >= 1 and ph == 0:
        return 0
    if nh >= 1 and ph == 0:
        return 0
    return -1

def lf_pos_style_craft_lexicon(text):
    import re
    t = text.lower()
    pos = ["perfectly", "exquisite", "masterful", "assured", "confident", "elegant", "stylish", "beautifully", "beautiful", "stunning", "impressive", "remarkable", "memorable", "captivating", "absorbing", "riveting", "gripping", "compelling", "engaging", "thought-provoking", "insightful", "smart", "clever", "witty", "sharp", "original", "inventive", "bold", "audacious", "ambitious", "subtle", "nuanced", "delicate", "intimate", "tender", "moving", "poignant", "haunting", "resonant", "refreshing", "satisfying", "accomplished", "skillful", "well-made", "well-acted", "well-written", "delightful", "charming", "entertaining", "enjoyable", "funny", "hilarious", "thrilling", "exciting", "sweet", "heartfelt", "warm", "uplifting", "inspiring", "powerful", "profound", "rich", "layered", "complex", "fun", "works", "succeeds", "offers", "gives", "delivers", "revealing", "purity"]
    neg = ["fails", "falls short", "falls flat", "doesn't work", "never quite", "not enough", "too long", "too slow", "dull", "boring", "tedious", "flat", "weak", "shallow", "thin", "predictable", "contrived", "cliched", "clichéd", "messy", "muddled", "confusing", "disappointing", "waste", "lacks", "lacking", "struggles", "strains", "overly", "unfortunately"]
    ph = 0
    for w in pos:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            if re.search(r"\b(not|never|no|isn't|wasn't|aren't|weren't|doesn't|don't|didn't|can't|couldn't|won't|wouldn't)\b(?:\s+\w+){0,4}\s+" + re.escape(w) + r"\b", t):
                continue
            ph += 1
    nh = sum(1 for w in neg if re.search(r"\b" + re.escape(w) + r"\b", t))
    if re.search(r"\bnot (half )?bad\b", t):
        ph += 1
    strong_pats = [r"\bperfectly (formed|pitched|cast|made)\b", r"\bsmall in scope\b", r"\bdeserves? a look\b", r"\bworth (watching|seeing|your time)\b", r"\bmust[- ]see\b", r"\bmore you think about\b", r"\bhighly recommend(ed)?\b", r"\bone of the (best|finest|greatest)\b", r"\b(pure|sheer) .{0,20} film\b"]
    for p in strong_pats:
        if re.search(p, t):
            return 1
    if ph >= 2 and ph - nh >= 2:
        return 1
    if ph >= 3 and ph - nh >= 1:
        return 1
    return -1

def lf_neg_understated_dismissal(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot too \w+ and not too \w+\b",
        r"\bnot too much of anything\b",
        r"\bnothing (much|more than|really|new|special)\b",
        r"\blittle more than\b|\bmerely\b|\bonly just\b",
        r"\bhas its moments\b",
        r"\bmore of a .{0,25} than a (film|movie)\b",
        r"\b(almost|as if|like)\b.{0,30}\b(dare|exercise|sketch|episode|commercial|pitch)\b",
        r"\bstopped (challenging|trying|caring)\b|\bgoing through the motions\b|\bphoned in\b|\bsleepwalking\b",
        r"\btoo eager to be\b|\btries too hard\b|\btoo quirky\b|\btoo cute\b|\btoo clever\b",
        r"\bnot enough\b|\btoo little\b|\btoo late\b",
        r"\bforgettable\b|\bunmemorable\b|\binstantly forgettable\b",
        r"\bto forget\b",
        r"\bdoesn't amount to\b|\bamounts to little\b",
        r"\bnever really\b.{0,25}\b(gets|goes|becomes|comes|takes off|works)\b",
        r"\b(ultimately|in the end)\b.{0,25}\b(disappointing|forgettable|fails|falls flat|hollow|lacking|empty|pointless|a letdown|meandering)\b",
        r"\bexasperating(ly)?\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_craft_shortfall_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\b(script|screenplay|dialogue|plot|story|pacing|direction|acting|performances?|characters?|ending|final act|third act)\b(?:\s+\w+){0,3}\s+(is|are|feels?|seems?|becomes?)\s+(?!not\b)(?:\w+\s+){0,3}(bad|weak|flat|thin|wooden|stiff|lazy|shallow|predictable|contrived|cliched|clichéd|underdeveloped|muddled|confusing|disjointed|sloppy|clumsy|dull|boring|tedious|messy|a mess|a letdown|disappointing)\b",
        r"\b(isn't|is not|aren't|are not|never|doesn't|does not|can't|cannot)\b(?:\s+\w+){0,3}\s+(funny|interesting|engaging|convincing|believable|compelling|work|works|gel|gels|come together|comes together|add up|adds up|make sense|makes sense)\b",
        r"\bfails? to\b(?:\s+\w+){0,2}\s+(engage|convince|deliver|inspire|lift|surprise|connect|work|gel|come together|make sense)\b",
        r"\bfalls? flat\b|\bgoes nowhere\b|\bnever (quite )?(comes together|gels|works|takes off)\b",
        r"\bwastes? (the )?(talents?|actors?|cast|potential|time)\b|\bwaste of time\b",
        r"\btoo many minutes\b|\bfeels like \d+ minutes\b|\boverlong\b|\btoo long\b",
        r"\b(should|could) have been\b(?:\s+\w+){0,3}\s+(better|funnier|sharper|smarter|tighter|more)\b",
        r"\bnot everything\b(?:\s+\w+){0,4}\s+works\b",
        r"\b(ending|resolution|final act|conclusion)\b(?:\s+\w+){0,4}\s+(is|feels?|seems?)\s+(?!not\b)(?:\w+\s+){0,2}(copout|cheap|convenient|rushed|abrupt|predictable|sentimental|manipulative|unsatisfying|disappointing|flat|weak)\b",
        r"\b(copout|cheap ending|convenient ending|rushed ending|unsatisfying ending)\b",
        r"\bcan't (save|decide|lift|get)\b",
        r"\b(acting|script|dialogue|plot)\s+(is|was)\s+(?!not\b)(bad|awful|terrible|weak|flat|wooden|stiff|thin)\b",
        r"\b(bad|weak|flat|wooden|stiff|thin|shallow|predictable|contrived|cliched|clichéd|underdeveloped)\s+(script|dialogue|acting|performances?|plot|story|characters?)\b",
        r"\b(doesn't|does not|never)\s+(work|works|gel|gels|come together|add up)\b",
        r"\b(underdeveloped|wooden|stiff|thin|shallow|predictable|contrived|cliched|clichéd)\s+(characters?|performances?|acting|script|plot)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_pos_endorsement_pattern(text):
    import re
    t = text.lower()
    if "not the best" in t or "not worth" in t:
        return -1
    pats = ["must-see", "must see", "must be seen", "don't miss", "do not miss", "one of the best",
            "best film", "best movie", "best picture", "a joy", "highly recommend",
            "strongly recommend", "worth seeing", "worth watching", "worth your time",
            "well worth", "check it out", "two thumbs up", "thumbs up", "a winner", "a treat",
            "a gem", "a triumph", "a delight", "a blast", "not to be missed", "a keeper",
            "kudos", "go see"]
    matched = None
    for p in pats:
        if p in t:
            matched = p
            break
    if matched is None:
        if re.search(r'\bbravo\b\s*(?:[!.,]|$)', t):
            matched = "bravo"
        else:
            return -1
    idx = t.find(matched)
    tail = t[idx + len(matched):]
    if re.search(r'\b(failure|fails?|sinks?|abyss|clich[eé]s?|cliches?|boring|dull|waste[ds]?|worst|disappoint\w*|mess|awful|terrible|predictable|lacks?|mediocre)\b', tail):
        return -1
    return 1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_meandering_lexicon, lf_pos_style_craft_lexicon, lf_neg_understated_dismissal, lf_neg_craft_shortfall_pattern, lf_pos_endorsement_pattern]
