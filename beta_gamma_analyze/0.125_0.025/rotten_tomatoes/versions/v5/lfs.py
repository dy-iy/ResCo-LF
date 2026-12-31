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
    neg_pat = r"\b(?:not|never|no|nothing|hardly|barely|without|short of|far from|isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t|didn'?t|can'?t|won'?t)\b(?:\s+[a-z']+){0,4}\s*$"
    hits = 0
    for p in pats:
        for m in re.finditer(p, t):
            ctx = t[max(0, m.start() - 40):m.start()]
            if re.search(neg_pat, ctx):
                continue
            hits += 1
    neg_ctx = r"\b(?:alas|collapses?|sinks?|abyss|clich\w*|depression|hackneyed|short of|not worth|unfortunately|fails?|dull|boring|mess|poor|bad|awful|terrible|disappointing|waste)\b"
    if re.search(neg_ctx, t) and hits < 2:
        return -1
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



def lf_pos_craft_balance(text):
    t = text.lower()
    import re
    poss = ["craft", "craftsmanship", "assured", "graceful", "grace", "elegant", "elegance", "thoughtful", "audacious", "outrageous", "bold", "confident", "skillful", "skill", "precise", "mature", "vivid", "stunning", "gorgeous", "remarkable", "impressive", "inventive", "original", "complex", "nuanced", "layered", "subtle", "polished", "finely", "masterful", "exquisite", "delightful", "charming", "engaging", "compelling", "satisfying", "tender", "hilarious", "fun", "enjoyable", "refreshing", "sincere", "brave", "daring", "vibrant", "alive", "resonant", "resonates", "beautifully", "intelligent", "clever", "witty", "smart", "gripping", "captivating", "absorbing", "honest", "loving", "warm", "sweet", "lovely", "memorable", "funny", "works", "style", "oozes", "strong", "probing"]
    negs = ["dull", "bland", "tedious", "sloppy", "shallow", "predictable", "contrived", "lifeless", "clunky", "stale", "derivative", "forgettable", "pointless", "tiresome", "weak", "disappointing", "insipid", "muddled", "clumsy", "hollow", "unfunny", "overlong", "pretentious", "boring", "cheap", "dismal", "simplistic", "soggy", "mushy", "tame", "limp", "shaky", "exasperating", "flat", "messy", "uneven", "lacks", "fails", "waste"]
    cut = len(t) * 0.60
    ps = 0.0
    ns = 0.0
    for w in poss:
        for m in re.finditer(r"\b" + w + r"\b", t):
            ctx = t[max(0, m.start() - 7):m.start()]
            if re.search(r"(not|never|isn'?t|wasn'?t|no|hardly|without)\s*$", ctx):
                ns += 1.0
            else:
                ps += 2.0 if m.start() >= cut else 1.0
    for w in negs:
        for m in re.finditer(r"\b" + w + r"\b", t):
            ctx = t[max(0, m.start() - 7):m.start()]
            if re.search(r"(not|never|isn'?t|wasn'?t|without)\s*$", ctx):
                ps += 1.0
            else:
                ns += 2.0 if m.start() >= cut else 1.0
    if ps >= 2.0 and ps >= 2.0 * ns:
        return 1
    return -1

def lf_neg_fail_constructions(text):
    t = text.lower()
    import re
    if re.search(r"\b(doesn'?t|don'?t|didn'?t)\s+(?:quite\s+|really\s+|always\s+|seem to\s+|seems to\s+)?(?:work|deliver|succeed|connect|convince|engage|hold together|hold up|add up|ring true|offer much|offer anything|have much|have enough|have anything|go anywhere)\b", t):
        return 0
    if re.search(r"\b(fails? to|failed to|falls? flat|comes? up short|misses? the mark|lacks? (?:the )?(?:energy|focus|depth|humor|plot|story|substance|originality|punch|spark)|not worth|waste of|precious little|nothing new|seen (?:it|this|that) (?:all|before)|by the numbers|10, ?000 times|a dozen times|stopped challenging)\b", t):
        return 0
    if re.search(r"(?<!hard )(?<!impossible )\bto forget\b", t):
        return 0
    if re.search(r"\bjust too (?:too )?much\b|\btoo (?:long|slow|familiar|derivative|dumb|silly|preachy|sentimental|mushy)\b", t):
        return 0
    return -1

def lf_pos_qualified_works(text):
    t = text.lower()
    import re
    if re.search(r"\bnot worth\b|\bnot easy to watch\b|\bno fun\b|\bnot funny\b|\bhardly worth\b|\bwouldn'?t recommend\b|\bdon'?t recommend\b|\bnot recommended\b", t):
        return -1
    if re.search(r"\beasy to watch\b|\bworth (?:a|the) (?:look|see|watch|while|time|rental|price|admission)\b|\bworth seeing\b|\bdeserves? (?:a )?(?:look|to be seen|attention)\b|\bdoes(?:n'?t| not) disappoint\b|\b(?:film|movie) works\b|\bworks (?:beautifully|well|admirably|perfectly)\b|\bthe more you (?:think|know|watch|see)\b|\boozes\b|\blabou?r of love\b|\bone of the (?:best|finest|most (?:original|inventive|assured|beautiful|engaging|compelling|entertaining|enjoyable|remarkable|memorable))\b|\bamong the (?:best|finest)\b|\bmust[- ]see\b|\bdon'?t miss\b|\bhighly recommend\b|\brecommended\b|\bthumbs up\b|\ba treat\b|\bstrong piece of work\b|\bgraceful work\b|\ba joy to watch\b|\bjoy to watch\b|\bpleasure to watch\b", t):
        return 1
    return -1

def lf_neg_lex_balance_tail(text):
    t = text.lower()
    import re
    negs = ["dull", "bland", "tedious", "sloppy", "shallow", "predictable", "contrived", "lifeless", "clunky", "plodding", "stale", "derivative", "messy", "forgettable", "pointless", "tiresome", "weak", "disappointing", "strained", "insipid", "muddled", "uneven", "clumsy", "hollow", "unfunny", "overlong", "pretentious", "disjointed", "uninvolving", "boring", "cheap", "forced", "dismal", "labored", "soggy", "simplistic", "formulaic", "listless", "shaky", "exasperating", "tame", "limp", "mushy", "wretched", "uncertain"]
    poss = ["enjoyable", "charming", "delightful", "engaging", "compelling", "hilarious", "funny", "moving", "touching", "impressive", "elegant", "smart", "witty", "refreshing", "inventive", "vivid", "entertaining", "beautiful", "excellent", "brilliant", "terrific", "superb", "lively", "warm", "sweet", "pleasant", "satisfying", "clever", "captivating", "gripping", "tender", "lovely", "great", "fun", "memorable", "best", "sharp", "probing", "craft", "works"]
    cut = len(t) * 0.65
    ns = 0.0
    ps = 0.0
    for w in negs:
        for m in re.finditer(r"\b" + w + r"\b", t):
            ctx = t[max(0, m.start() - 6):m.start()]
            if re.search(r"(not|never|isn'?t|wasn'?t|aren'?t|no)\s*$", ctx):
                ps += 1.0
            else:
                ns += 2.0 if m.start() >= cut else 1.0
    for w in poss:
        for m in re.finditer(r"\b" + w + r"\b", t):
            ctx = t[max(0, m.start() - 6):m.start()]
            if re.search(r"(not|never|isn'?t|wasn'?t|aren'?t|hardly)\s*$", ctx):
                ns += 1.0
            else:
                ps += 2.0 if m.start() >= cut else 1.0
    if ns >= 2.0 and ns >= 2.0 * ps:
        return 0
    return -1

def lf_neg_negation_quality(text):
    t = text.lower()
    import re
    if re.search(r"\b(?:not|never)\s+(?:entirely|completely|wholly|always|totally)\b", t):
        return -1
    if re.search(r"\b(not bad|no doubt|nothing wrong|can'?t wait|can'?t help|can'?t complain|never fails|isn'?t it)\b", t):
        return -1
    if re.search(r"\b(?:isn'?t|wasn'?t|aren'?t|weren'?t|can'?t|cannot|never|no longer)\s+(?:really\s+|very\s+|that\s+|too\s+|so\s+|particularly\s+|terribly\s+|especially\s+|even\s+)?(?:funny|interesting|entertaining|engaging|convincing|compelling|original|fresh|scary|moving|worth|effective|believable|memorable|suspenseful|hilarious|amusing|exciting|romantic|dramatic|enjoyable|charming|clever|special|great|watchable|appealing|likable|likeable|good|fun|needed|necessary)\b", t):
        return 0
    if re.search(r"\b(no|not much|hardly any|zero)\s+(?:laughs|point|story|plot|reason|chemistry|spark|energy|substance|depth|surprises|bite|punch)\b", t):
        return 0
    if re.search(r"\b(lacks?|lacking)\s+(?:the )?(?:energy|focus|depth|humor|plot|story|substance|originality|punch|spark|charm|wit|style)\b", t):
        return 0
    if re.search(r"\b(can'?t|couldn'?t|cannot)\s+(?:recommend|remember|care|bear|stand|stomach)\b", t):
        return 0
    return -1



def lf_neg_mild_derivative(text):
    t = text.lower()
    import re
    strong = ["uninventive", "uninspired", "derivative", "formulaic", "lifeless", "listless", "bland", "tepid", "dreary", "pedestrian", "wooden", "heavy-handed", "ham-fisted", "contrived", "predictable", "mawkish", "sappy", "overwrought", "self-indulgent", "pretentious", "labored", "plodding", "tiresome", "unremarkable", "disposable", "forgettable", "generic", "clichéd", "cliched"]
    mild = ["thin", "shallow", "superficial", "slight", "clumsy", "indifferent", "weak", "lazy", "hollow", "empty", "stiff", "stilted", "uneven", "muddled", "sluggish", "soggy", "tame", "lukewarm"]
    score = 0
    for w in strong:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            score += 2
    for w in mild:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            score += 1
    if score >= 2:
        return 0
    return -1

def lf_neg_deficit_lacks(text):
    t = text.lower()
    import re
    if "not enough can be said" in t:
        return -1
    pats = [r"\blacks?\b", r"\blacking\b", r"\bmisses the (?:mark|boat|point)\b", r"\btoo (?:long|slow|familiar|thin|predictable|generic|simple|slight)\b", r"\bnot enough\b", r"\bnot (?:very|particularly|especially) (?:good|funny|interesting|engaging|compelling|original|memorable|effective|convincing|successful|entertaining|enjoyable|charming|moving|touching|smart|clever)\b", r"\bno (?:real|new|depth|substance|point|reason|originality|sense of)\b", r"\bnothing (?:much|new|special)\b", r"\bwithout (?:any )?(?:real )?(?:substance|depth|point|purpose|charm|wit|originality|surprise)\b", r"\bnever quite (?:works|manages|comes together|delivers|lives up|gets there)\b", r"\bhardly worth\b", r"\bbarely worth\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_turn_tail_balance(text):
    t = text.lower()
    import re
    connectors = list(re.finditer(r"\b(?:but|however|yet|still|though|although|nevertheless|nonetheless|ultimately|overall|in the end|despite)\b", t))
    if not connectors:
        return -1
    tail = t[connectors[-1].end():]
    pos = ["captures", "humor", "warmth", "intelligence", "moving", "touching", "charming", "engaging", "compelling", "absorbing", "gripping", "riveting", "hilarious", "funny", "smart", "sharp", "clever", "tender", "poignant", "uplifting", "inspiring", "delightful", "enjoyable", "entertaining", "memorable", "vivid", "refreshing", "gentle", "assured", "effective", "skillful", "succeeds", "beautiful", "powerful", "rousing", "exhilarating", "fascinating", "intriguing", "surprising", "honest", "sincere", "charm", "wit", "grace", "energy", "heart", "soul", "fun", "joy", "pleasure", "thrill"]
    neg = ["dull", "boring", "flat", "thin", "fails", "never", "nothing", "waste", "mess", "disappointment", "lacks", "too long", "drags", "uninspired", "predictable", "contrived", "tedious", "stale", "bland", "lifeless", "weak", "clumsy", "confusing", "muddled", "sloppy", "hollow", "empty", "forgettable", "generic", "formulaic", "derivative"]
    pscore = sum(1 for w in pos if re.search(r"\b" + re.escape(w) + r"\b", tail))
    nscore = sum(1 for w in neg if re.search(r"\b" + re.escape(w) + r"\b", tail))
    negators = r"\b(?:not|isn't|doesn't|don't|didn't|never|no|hardly|barely|without)\b"
    if pscore >= 1 and nscore == 0:
        if re.search(negators, tail) and pscore < 3:
            return -1
        return 1
    if pscore >= 2 and nscore <= 1:
        return 1
    return -1

def lf_neg_promise_unfulfilled(text):
    t = text.lower()
    strong = ["goes nowhere", "go nowhere", "never goes", "doesn't go anywhere", "does not go anywhere", "falls apart", "falls flat", "fizzles", "runs out of steam", "loses its way", "wasted", "wastes", "missed opportunity", "missed opportunities", "unfulfilled", "half-baked", "squanders", "squandered", "sputters", "unravels", "never materializes", "nothing much happens", "amounts to nothing", "leaves you wanting", "doesn't add up", "never quite works", "never quite manages", "never quite comes together", "never quite delivers", "never quite lives up", "never quite gets there"]
    weak = ["promising", "potential", "premise", "begins well", "starts well", "interesting idea", "good idea"]
    score = 0
    for w in strong:
        if w in t:
            score += 2
    for w in weak:
        if w in t:
            score += 1
    tail = t[int(len(t) * 0.65):]
    for w in strong:
        if w in tail:
            score += 1
    if any(p in t for p in ["worth seeing", "must see", "highly recommend", "loved it", "a delight", "works beautifully", "don't miss"]):
        return -1
    if score >= 2:
        return 0
    return -1



def lf_pos_warm_endorsement_lexicon(text):
    import re
    t = text.lower()
    pos = ["a hoot", "a treat", "a joy", "joy to watch", "must see", "must-see", "delightful", "charming", "wonderful", "beautifully", "beautiful", "refreshing", "heartwarming", "tender", "warm", "vivid", "invigorating", "energizes", "embraces", "compelling", "riveting", "captivating", "triumph", "gem", "winner", "grateful", "inspiring", "uplifting", "hilarious", "witty", "smart", "clever", "elegant", "rich", "poignant", "moving", "touching", "satisfying", "exhilarating", "impressive", "superb", "terrific", "excellent", "loved", "i love", "enjoy", "enjoyed", "great", "best"]
    strong = ["delightful", "charming", "wonderful", "beautifully", "beautiful", "refreshing", "heartwarming", "invigorating", "energizes", "compelling", "riveting", "captivating", "triumph", "gem", "winner", "grateful", "inspiring", "uplifting", "hilarious", "witty", "elegant", "poignant", "exhilarating", "superb", "terrific", "excellent", "loved", "i love", "a hoot", "a treat", "a joy", "joy to watch", "must see", "must-see", "satisfying", "impressive"]
    neg = ["dull", "boring", "tedious", "draggy", "slow", "bland", "stale", "pointless", "waste", "sucks", "stupid", "terrible", "awful", "horrible", "lame", "mediocre", "forgettable", "predictable", "contrived", "disappointing", "weak", "mess", "sloppy", "unfunny", "cliche", "cliched", "flat", "shallow", "wooden", "dumb", "trite", "preachy", "bloated", "tiresome", "lifeless", "laughable", "laughably", "muddled", "empty", "hollow", "generic", "formulaic", "unintentionally"]
    neg_re = r"(not|n't|never|no|hardly|barely|less)(\s+\w+){0,2}\s*$"
    p = 0
    s = 0
    n = 0
    for w in pos:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            ctx = t[max(0, m.start() - 12):m.start()]
            if re.search(neg_re, ctx):
                continue
            p += 1
    for w in strong:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            ctx = t[max(0, m.start() - 12):m.start()]
            if re.search(neg_re, ctx):
                continue
            s += 1
    for w in neg:
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", t):
            ctx = t[max(0, m.start() - 12):m.start()]
            if re.search(neg_re, ctx):
                continue
            n += 1
    extra = len(re.findall(r"perfectly (captures?|balanced|paced|rendered|realized)|captures? .{0,30}perfectly", t))
    p += extra
    s += extra
    if p - n >= 2:
        return 1
    if p - n >= 1 and s >= 1:
        return 1
    return -1

def lf_neg_lexicon_tail_v2(text):
    import re
    t = text.lower()
    neg = ["sucks", "suck", "stupid", "stupidest", "dumbest", "dumb", "insulting", "waste of", "worst", "awful", "terrible", "horrible", "pathetic", "lame", "dull", "boring", "tedious", "pointless", "a mess", "copout", "one-note", "bogs down", "laughable", "forgettable", "contrived", "predictable", "cliche", "cliched", "cliches", "mediocre", "unfunny", "uninspired", "draggy", "sluggish", "stale", "sloppy", "bland", "weak", "fails", "failure", "falls short", "flawed", "disappointing", "disappointment", "poor", "poorly", "shallow", "flat", "wooden", "trite", "messy", "unpleasant", "painful", "unwatchable", "tiresome", "lifeless", "preachy", "bloated"]
    pos = ["great", "best", "love", "loved", "enjoy", "enjoyed", "charming", "delightful", "funny", "hilarious", "recommend", "worth", "beautiful", "wonderful", "compelling", "engaging", "fun", "effective", "terrific", "superb", "excellent", "masterpiece", "refreshing", "moving", "heartwarming", "smart", "clever", "vivid", "impressive", "satisfying", "exhilarating", "delight", "treat", "gem", "winner", "triumph", "captivating", "riveting", "touching", "poignant", "rich", "warm"]
    n_tot = 0
    for w in neg:
        n_tot += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if n_tot == 0:
        return -1
    p_tot = 0
    for w in pos:
        p_tot += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    cut = int(len(t) * 0.6)
    tail = t[cut:]
    n_tail = 0
    for w in neg:
        n_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    p_tail = 0
    for w in pos:
        p_tail += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    nar = n_tot + n_tail
    par = p_tot + p_tail
    if nar - par >= 3:
        return 0
    if nar - par >= 2 and par <= 1:
        return 0
    return -1

def lf_neg_sarcastic_backhanded(text):
    import re
    t = text.lower()
    cues = [
        r"dubious distinction",
        r"most surprising thing (about|is)",
        r"cop[- ]?out",
        r"one[- ]?note",
        r"hitting (all of )?(its|the|their) (assigned |required )?marks",
        r"no life of its own",
        r"if (there was|there's) ever a movie where",
        r"if routine.{0,80}(cup of tea|pay your)",
        r"not a (very |particularly |terribly )?good (movie|film)",
        r"exasperatingly",
        r"dutiful (precision|manner|fashion|respect)",
        r"tax accountant",
        r"bogs down",
        r"in any objective sense",
        r"releasing it (into|in) theaters",
        r"too busy .{0,40}to (take on|have) any",
        r"designed to appeal to the (younger|teen|juvenile) set",
        r"dubious (honor|honour|pleasure)",
    ]
    for p in cues:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_explicit_pan_phrase(text):
    import re
    t = text.lower()
    pats = [
        r"\bsucks\b",
        r"one of the worst\b",
        r"(?<!not )the (worst|stupidest|dumbest|most insulting|most boring|most tedious|most pointless)\b",
        r"\bnot worth (your|the|a|seeing|watching|renting|time|money)\b",
        r"\bdon'?t bother\b",
        r"\bwaste of (time|money|a ticket|film|the)\b",
        r"\b(i|we) (hated|detested|loathed)\b",
        r"\b(hated|detested|loathed) (it|this|every minute|the movie|the film)\b",
        r"\bnot a (very |particularly )?good (movie|film|one)\b",
        r"\bcan'?t (recommend|imagine recommending)\b",
        r"\bwant (my|our|their) (money|time) back\b",
        r"\b(terrible|awful|horrible|dreadful|abysmal) (movie|film)\b",
        r"\butterly (dull|boring|tedious|pointless|forgettable)\b",
        r"\bno reason to (see|watch|recommend|rent)\b",
        r"\bthis (is|was) a? ?(bad|terrible|awful|horrible|lousy) (movie|film)\b",
        r"everything you don'?t (go to|watch|see|want)",
        r"\bisn'?t worth\b",
        r"\bnever (want|need) to (see|watch) (it|this) again\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_balance, lf_neg_fail_constructions, lf_pos_qualified_works, lf_neg_lex_balance_tail, lf_neg_negation_quality, lf_neg_mild_derivative, lf_neg_deficit_lacks, lf_pos_turn_tail_balance, lf_neg_promise_unfulfilled, lf_pos_warm_endorsement_lexicon, lf_neg_lexicon_tail_v2, lf_neg_sarcastic_backhanded, lf_neg_explicit_pan_phrase]
