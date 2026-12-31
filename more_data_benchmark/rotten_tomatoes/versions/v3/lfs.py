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



def lf_neg_dismiss_sentiment(text):
    import re
    t = text.lower()
    neg = ["isn't", "doesn't", "don't", "didn't", "can't", "won't", "hardly", "barely", "fails", "failed", "flat", "stale", "dull", "tedious", "sloppy", "shaky", "uncertain", "pointless", "forgettable", "forget", "predictable", "cliched", "cliches", "generic", "waste", "lacks", "lacking", "weak", "weakest", "miscast", "underwritten", "exhausting", "boring", "unfunny", "lifeless", "pretentious", "mess", "messy", "bloated", "smug", "tiresome", "embarrassing", "derivative", "uninspired", "plodding", "bland", "shallow", "self-indulgent", "heavy-handed", "overlong", "confusing", "disappointing", "disappointment", "tedium", "lazy", "hollow", "clumsy"]
    pos = ["great", "lovely", "charming", "delightful", "funny", "moving", "touching", "beautiful", "brilliant", "superb", "enjoyable", "entertaining", "recommend", "worth", "best", "terrific", "wonderful", "fascinating", "engaging", "compelling", "impressive", "fresh", "smart", "witty", "heartwarming", "fun", "enjoy", "pleasure", "gem", "gems", "skillful", "polished", "satisfying"]
    nneg = 0
    npos = 0
    for w in neg:
        nneg += len(re.findall(r"\b" + w + r"\b", t))
    for w in pos:
        npos += len(re.findall(r"\b" + w + r"\b", t))
    if nneg == 0:
        return -1
    tail = t[int(len(t) * 0.6):]
    tneg = 0
    tpos = 0
    for w in neg:
        tneg += len(re.findall(r"\b" + w + r"\b", tail))
    for w in pos:
        tpos += len(re.findall(r"\b" + w + r"\b", tail))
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

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_dismiss_sentiment, lf_pos_craft_lexicon, lf_neg_dismissal_pattern, lf_neg_craft_critique, lf_pos_recommend_pattern]
