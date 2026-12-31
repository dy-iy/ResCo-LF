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



def lf_pos_craft_praise(text):
    import re
    t = text.lower()
    strong_pat = r"\b(craft|crafted|craftsmanship|assured|accomplished|masterful|graceful|gracefully|elegant|thoughtful|audacious|stunning|gorgeous|beautifully|succeeds|triumph|triumphant|superb|terrific|brilliant|excellent|exhilarating|refreshing|subtle|insightful|original|daring|impeccable|exquisite|finely)\b"
    mild_pat = r"\b(engaging|compelling|captivating|memorable|vivid|tender|poignant|charming|hilarious|moving|powerful|satisfying|rewarding|impressive|remarkable|smart|fun|funny|enjoyable|delightful|unique)\b"
    neg_pat = r"\b(dull|boring|tedious|bland|predictable|shallow|weak|wooden|lifeless|flat|stale|forgettable|mediocre|disappointing|contrived|pointless|waste|mess|fails?|falls? short|lacks?|missing|sloppy|clumsy|hollow|generic|formulaic|tiresome|overlong|strained|bad|worse|worst|stupid|dumb|silly)\b"
    if re.search(neg_pat, t):
        return -1
    if re.search(r"\b(not|never|hardly|barely|scarcely|isn't|wasn't|doesn't|don't|can't|didn't)\b[^.]{0,18}\b(craft|assured|accomplished|graceful|elegant|thoughtful|audacious|stunning|beautifully|succeeds|triumph|superb|terrific|brilliant|excellent|original|subtle|insightful|daring|engaging|compelling|memorable|vivid|tender|charming|hilarious|moving|powerful|smart|funny|fun|enjoyable|delightful|unique)\b", t):
        return -1
    s = re.findall(strong_pat, t)
    m = re.findall(mild_pat, t)
    if s:
        return 1
    if len(m) >= 2:
        return 1
    return -1

def lf_neg_dismissive_phrase(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:a |one )?(?:movie|film|picture|comedy|thriller|ride) to (?:forget|miss|avoid|skip)\b",
        r"\b(?:don't|do not|skip|avoid) (?:bother|it|this|waste your)\b",
        r"\bhardly worth\b",
        r"\bnot (?:really |even |at all )?worth\b",
        r"\bnot much (?:of a|to|here)\b",
        r"\bprecious little\b",
        r"\blittle (?:more than|to recommend|to offer|or no)\b",
        r"\bnothing (?:more than|new|fresh|special|redeeming|to recommend)\b",
        r"\bnever (?:quite|really|manages to|gets|comes)\b",
        r"\bwaste of (?:time|money|talent|potential)\b",
        r"\bno (?:fun|point|reason|substance|surprises|chemistry|laughs|energy|life|ideas?|originality)\b",
        r"\bcan't (?:recommend|be bothered|sustain|maintain|stand)\b",
        r"\bisn't (?:much|worth|fun|funny|interesting|engaging|good|great|convincing|there)\b",
        r"\btoo (?:long|slow|much|many|few|little|late)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_craft_balance(text):
    import re
    t = text.lower()
    neg_pat = r"\b(dull|boring|tedious|bland|predictable|clich[eé]d?|shallow|thin|weak|wooden|lifeless|flat|stale|tiresome|sluggish|plodding|incoherent|muddled|trite|banal|bloated|forgettable|mediocre|disappointing|contrived|heavy-handed|preachy|pointless|waste|mess|fails?|falls? short|lacks?|lacking|sloppy|clumsy|hollow|generic|formulaic|unfunny|overlong|tired|forced|strained|smug|self-indulgent|drab|listless|shoddy|vapid|derivative|stupid|dumb)\b"
    pos_pat = r"\b(funny|hilarious|charming|moving|touching|beautiful|stunning|vibrant|witty|smart|engaging|compelling|refreshing|delightful|enjoyable|terrific|superb|brilliant|excellent|gripping|tender|insightful|clever|graceful|elegant|vivid|captivating|affecting|satisfying|rewarding|memorable|powerful|triumph)\b"
    negs = re.findall(neg_pat, t)
    poss = re.findall(pos_pat, t)
    score = len(negs) - len(poss)
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|still|overall|in the end|ultimately|sadly)\b", t)
    if m:
        tail = t[m.end():]
        score += len(re.findall(neg_pat, tail))
        score -= len(re.findall(pos_pat, tail))
    if score >= 2 and len(negs) >= 1 and len(negs) > len(poss):
        return 0
    return -1

def lf_pos_works_delivers(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|never|hardly|barely|doesn't|don't|didn't|isn't|wasn't|won't|can't)\b[^.]{0,15}\b(work|works|working|deliver|delivers|delivered|succeed|succeeds|succeeded|accomplish|accomplishes|pull it off|pulls it off)\b", t):
        return -1
    if re.search(r"\bworks? (?:hard|so hard|too hard|overtime|against)\b", t):
        return -1
    if re.search(r"\b(this|it|that|the film|the movie|film|movie|director|cast|script)\b[^.]{0,25}\b(works?|working)\b", t):
        return 1
    if re.search(r"\b(works? (?:beautifully|well|perfectly|brilliantly|admirably|superbly|magically)|delivers? (?:the goods|on its promise|what we|what it)|pulls? (?:it|this) off|manages? to (?:be|deliver|create|make|keep|stay)|succeeds? (?:at|in|as)|accomplishes? (?:what|its)|does the job|gets the job done)\b", t):
        return 1
    return -1

def lf_neg_concessive_but(text):
    import re
    t = text.lower()
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|nevertheless|sadly)\b", t)
    if not m:
        return -1
    pre = t[:m.start()]
    post = t[m.end():]
    pos_pre = re.search(r"\b(interesting|fun|funny|amusing|promising|decent|charming|appealing|nice|good|cute|clever|talented|strong|gifted|likable|charismatic|striking|beautiful|great|witty|smart|competent|capable|earnest|sincere|skilled|ambitious|well-acted)\b", pre)
    neg_post = re.search(r"\b(fails?|falls? short|weak|thin|shallow|dull|boring|forgettable|little|mess|waste|lacks?|missing|tedious|clumsy|hollow|empty|sloppy|muddled|lifeless|flat|generic|formulaic|predictable|contrived|tiresome|strained|incoherent|drags?|dragging|bloated|overlong|shrill|smug|preachy|lazy|pointless|repetitive|clich[eé]d?|too long|too much|too many|too few|nothing|never quite|not enough|not very|not particularly|not especially)\b", post)
    if pos_pre and neg_post:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_praise, lf_neg_dismissive_phrase, lf_neg_craft_balance, lf_pos_works_delivers, lf_neg_concessive_but]
