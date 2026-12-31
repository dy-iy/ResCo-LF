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



def lf_neg_dismissal_phrase(text):
    import re
    t = text.lower()
    pats = [
        r"\ba (movie|film|picture|comedy|thriller|drama) to forget\b",
        r"\bprecious little\b",
        r"\bwaste of (my |your |our )?(time|talent|money|a film|an hour|the effort)\b",
        r"\bnot worth (the |your |our )?(time|effort|ticket|money|seeing|watching|a look)\b",
        r"\bnothing (new|you haven't|much)\b",
        r"\b(goes|went) nowhere\b",
        r"\b(falls|fell) (flat|short)\b",
        r"\bmissed opportunity\b",
        r"\bnever (quite )?(gets|manages|rises) (off the ground|above|beyond|to)\b",
        r"\b(doesn't|does not|don't|didn't|did not) (work|deliver|connect|pan out|add up)\b",
        r"\bstay (home|away)\b",
        r"\bhardly (worth|works|a)\b",
        r"\btoo (little|late|long|familiar|thin|simple|safe|preachy)\b",
        r"\b(a|an) ?(total|complete|utter) (mess|disaster|waste)\b",
        r"\b(trite|banal|hackneyed|cliched)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_lexicon_balance_v2(text):
    import re
    t = text.lower()
    neg = ["dull", "boring", "tedious", "bland", "mediocre", "contrived", "predictable", "clumsy", "lifeless", "pointless", "limp", "muddled", "shallow", "forgettable", "disappointing", "weak", "stale", "tiresome", "unfunny", "sloppy", "derivative", "incoherent", "unconvincing", "overlong", "preachy"]
    pos = ["great", "wonderful", "beautiful", "charming", "hilarious", "compelling", "touching", "smart", "clever", "delightful", "brilliant", "enjoyable", "engaging", "impressive", "memorable", "fresh", "funny", "sweet", "tender", "excellent", "superb", "gorgeous", "stunning", "affecting"]
    negc = 0
    posc = 0
    for w in neg:
        if re.search(r"\b" + w + r"\b", t):
            negc += 1
        if re.search(r"\b(not|never|anything but|far from|hardly)\s+" + w + r"\b", t):
            negc -= 1
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            posc += 1
        if re.search(r"\b(not|never|hardly|nothing)\s+" + w + r"\b", t):
            posc -= 1
    last = None
    for m in re.finditer(r"\b(but|however|unfortunately|though|yet|ultimately|overall|in the end|still)\b", t):
        last = m.end()
    tail = t[last:] if last is not None else ""
    tn = 0
    tp = 0
    for w in neg:
        if tail and re.search(r"\b" + w + r"\b", tail):
            tn += 1
    for w in pos:
        if tail and re.search(r"\b" + w + r"\b", tail):
            tp += 1
    score = (negc - posc) + (tn - tp)
    if score >= 1 and negc >= 1:
        return 0
    return -1

def lf_pos_craft_praise(text):
    import re
    t = text.lower()
    guard = r"\b(lacks?|without|no|not enough|devoid of)\s+(real\s+|any\s+)?(craft|style|charm|grace|wit)\b"
    if re.search(guard, t):
        return -1
    pats = [
        r"\b(strong|fine|solid|beautiful|graceful|thoughtful|assured|confident|impressive|elegant|accomplished|remarkable)\s+(piece of )?work\b",
        r"\b(oozes|full of|with real|shows? real|has real)\s+(craft|confidence|style|charm|wit|grace)\b",
        r"\bvisually (graceful|stunning|beautiful|striking|dazzling|captivating)\b",
        r"\bdeserves? (a look|to be seen|an audience|praise|attention)\b",
        r"\bwell (made|crafted|acted|written|directed|observed|told)\b",
        r"\b(often|consistently|genuinely|quietly|remarkably)\s+(funny|moving|touching|engaging|compelling|smart|charming|effective|assured)\b",
        r"\b(superb|excellent|wonderful|bravura|sterling|fine)\s+(performance|work|cast|acting|ensemble)\b",
        r"\ba (small |real |quiet )?gem\b",
        r"\bthe (film|movie) (oozes|radiates|glows)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_not_quite(text):
    import re
    t = text.lower()
    strong_pos = ["masterpiece", "must-see", "must see", "brilliant", "superb", "excellent", "perfect", "gorgeous", "stunning", "extraordinary", "remarkable", "flawless", "beautifully"]
    for w in strong_pos:
        if re.search(r"\b" + w + r"\b", t):
            return -1
    pats = [
        r"\b(isn't|is not|wasn't|was not|doesn't|does not|don't|do not|never|can't|cannot)\b[^.!?]{0,35}\b(work|works|working|funny|interesting|engaging|convincing|believable|enjoyable|entertaining|compelling|fresh|original|sharp|exciting|moving|touching|laugh|deliver|connect)\b",
        r"\bstops? (challenging|trying|at|before)\b",
        r"\bnot (quite|entirely|very|particularly|especially|that) (there|successful|funny|works|work|succeeds|delivers|convincing|engaging|memorable|original|sharp|exciting)\b",
        r"\b(exasperatingly|dutifully|well-behaved|shaky|uncertain|overlong|self-satisfied|self-indulgent|lackluster)\b",
        r"\blacks? (the |a |any )?(energy|humor|spark|wit|depth|focus|originality|ideas|point)\b",
        r"\b(tedious|plodding|sluggish|drawn-out)\b",
        r"\b(by-the-numbers|paint-by-numbers|been there, done that)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_modest_watchable(text):
    import re
    t = text.lower()
    pats = [
        r"\beasy to watch\b",
        r"\bthe more (you|i|we) think about (it|this|the film|the movie)\b",
        r"\bdeserves? (a|the) (look|chance|audience|viewing)\b",
        r"\b(is|are|seems?|remains?) (certainly|definitely|surely|always) (easy|watchable|likable|likeable|enjoyable|pleasant)\b",
        r"\b(a|an) (small|modest|little|quiet) (gem|pleasure|delight|treat|charm|winner)\b",
        r"\bpleasant (surprise|enough|diversion|way to spend)\b",
        r"\b(surprisingly|unexpectedly|quietly) (good|charming|moving|funny|effective|sweet|engaging|compelling|affecting|touching)\b",
        r"\bwell worth\b",
        r"\bnot (entirely|perfect|great|a masterpiece|flawless)[^.!?]{0,30}\b(but|yet|though|still)\b[^.!?]{0,35}\b(certainly|still|nevertheless|none ?the ?less|watchable|enjoyable|fun|charming|works?|pleasing)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_residual_lexicon_v2(text):
    import re
    t = text.lower()
    pos = r'\b(?:compelling|warmth|warm|captures|captivating|engaging|absorbing|gripping|thrilling|exciting|delightful|charming|graceful|assured|subtle|poignant|heartfelt|moving|touching|memorable|vivid|vibrant|spirited|insightful|thoughtful|enjoyable|exhilarating|resonant|seamless|masterful|triumphant|refreshing|brisk|humor|intelligence|fun|intelligent|lively|impressive|satisfying|riveting|engrossing|uplifting)\b'
    neg = r'\b(?:dull|boring|tedious|bland|forgettable|predictable|formulaic|contrived|stale|lifeless|flat|thin|uninventive|uncreative|cliched|cliches?|meandering|plodding|overlong|draggy|slight|hollow|pointless|wasted|miscast|wooden|leaden|dreary|incoherent|muddled|pretentious|preachy|self-indulgent|uninspired|derivative)\b'
    p = len(re.findall(pos, t))
    n = len(re.findall(neg, t))
    marks = list(re.finditer(r'\b(?:but|however|though|although|yet|still|ultimately|overall|despite|even so)\b', t))
    if marks:
        suf = t[marks[-1].end():]
        p = p + 1.5 * len(re.findall(pos, suf))
        n = n + 1.5 * len(re.findall(neg, suf))
    tail = t[int(len(t) * 0.65):]
    p = p + 0.5 * len(re.findall(pos, tail))
    n = n + 0.5 * len(re.findall(neg, tail))
    if re.search(r'\b(?:not|no|never)\s+(?:much\s+)?fun\b|isn.t\s+(?:much\s+)?fun', t):
        p = p - 1.5
    if p >= 1 and p > n + 0.5:
        return 1
    return -1

def lf_neg_residual_lexicon_v3(text):
    import re
    t = text.lower()
    neg = r'\b(?:goes nowhere|go nowhere|draggy|tedious|uninventive|cobbled|uncreative|slight|lifeless|plodding|meandering|contrived|formulaic|predictable|forgettable|bland|overlong|sluggish|pretentious|self-indulgent|incoherent|leaden|stale|flat|falls flat|hollow|wooden|cliched|muddled|listless)\b'
    pos = r'\b(?:fresh|original|inventive|engaging|compelling|delightful|charming|clever|witty|vivid|lively|moving|touching|humorous|exciting|thrilling|gripping|absorbing|memorable|beautiful|masterful|assured|seamless|heartfelt|poignant|insightful|thoughtful|effective|sharp|refreshing)\b'
    n = len(re.findall(neg, t))
    p = len(re.findall(pos, t))
    marks = list(re.finditer(r'\b(?:but|however|though|although|yet|unfortunately|overall|ultimately)\b', t))
    if marks:
        suf = t[marks[-1].end():]
        n = n + 1.5 * len(re.findall(neg, suf))
        p = p + 1.5 * len(re.findall(pos, suf))
    tail = t[int(len(t) * 0.65):]
    n = n + 0.5 * len(re.findall(neg, tail))
    p = p + 0.5 * len(re.findall(pos, tail))
    if n >= 1 and n > p + 0.5:
        return 0
    return -1

def lf_pos_endorsement_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:not|isn.t|wasn.t|never) worth\b', t):
        return -1
    pats = [r'hard not to (?:be )?(?:especially |so |quite )?(?:grateful|glad|like|love|enjoy|admire|smile|root)', r'never (?:feels|becomes|gets) (?:draggy|long|slow|dull|boring|tedious)', r'does(?:n.t| not) disappoint', r'\b(?:a|an) (?:real |genuine |true )?(?:delight|joy|treat|gem|must-see|triumph)\b', r'\bworth (?:the|every|a|watching|seeing|checking)\b', r'keeps? (?:you|the audience|us) (?:engaged|entertained|guessing|invested|watching|involved)', r'leaves? (?:you|the audience|us) (?:wanting|smiling|feeling|thinking)', r'one of the (?:best|finest|year.s best|most enjoyable|most satisfying|most moving|most entertaining)', r'does(?:n.t| not) (?:waste|disappoint|fail|let)', r'can(?:.t| not) (?:help but|stop) (?:smiling|laughing|enjoying|loving)', r'ensures? (?:a|an) (?:satisfying|engaging|fun|memorable|enjoyable|compelling|rewarding)']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_predictable_cliche(text):
    import re
    t = text.lower()
    pats = [r'\bcliches?\b', r'cliched', r'predictable', r'formulaic', r'by[- ]the[- ]numbers', r'paint[- ]by[- ]numbers', r'seen (?:it|this|all) before', r'been there,? done that', r'same old', r'rehash', r'retread', r'nothing original', r'derivative', r'uninspired', r'by now familiar', r'all too familiar', r'hackneyed', r'well-worn', r'tired (?:formula|cliche|idea|plot|story)', r'contrived']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_goes_nowhere_pattern(text):
    import re
    t = text.lower()
    pats = [r'goe?s nowhere', r'go nowhere', r'goes on forever', r'runs? out of steam', r'wears? thin', r'falls? flat', r'fizzles? out', r'never (?:quite |really )?(?:works|delivers|comes together|gets off the ground|takes off|amounts to)', r'does(?:n.t| not) (?:work|deliver|amount to|add up)', r'fails? to (?:deliver|engage|inspire|connect|convince|hold)', r'amounts? to (?:nothing|little)', r'adds? up to (?:nothing|little)', r'nothing (?:new|much|special) (?:here|to)', r'too long', r'feels? (?:too )?long', r'overstays', r'could have been (?:shorter|trimmed|cut)', r'minutes shorter']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_dismissal_phrase, lf_neg_lexicon_balance_v2, lf_pos_craft_praise, lf_neg_not_quite, lf_pos_modest_watchable, lf_pos_residual_lexicon_v2, lf_neg_residual_lexicon_v3, lf_pos_endorsement_pattern, lf_neg_predictable_cliche, lf_neg_goes_nowhere_pattern]
