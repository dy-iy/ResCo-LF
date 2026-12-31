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
    t = text.lower().replace("\u2019", "'")
    pat = r"\b((?:not|never|hardly|isn'?t|less than|neither|nor|no|without)(?:\s+\w+){0,2}\s+)?(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    hedge = r"\b(mildly|somewhat|fairly|occasionally|sporadically|slightly|moderately|rather|sort of|kind of|a bit)\b\s*(?:\w+\s+){0,2}$"
    weak_neg = r"\b(stymied|shame|mess|slapdash|thin|weak|flat|fails?|bland|waste|junk|crap|sloppy|tedious|boring|dull|forgettable|lifeless|contrived|stale|derivative|unfunny|flaw\w*|bloated|overlong|lacks?|lacking|disappoint\w*|problem\w*)\b"
    found = False
    for m in re.finditer(pat, t):
        if m.group(1) is not None:
            continue
        before = t[max(0, m.start() - 25):m.start()]
        if re.search(hedge, before):
            continue
        if re.search(weak_neg, t[m.end():]):
            continue
        found = True
    if found:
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
    t = text.lower().replace("\u2019", "'").replace("'", "")
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich', 'amusing', 'endearing', 'fabulous', 'noteworthy', 'infectious', 'effective', 'fresh']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'cliched', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'junk', 'crap', 'slapdash', 'mediocre', 'flawed', 'disaster', 'insult', 'shame', 'lacks', 'lacking']
    cues = {'not', 'never', 'no', 'none', 'hardly', 'barely', 'without', 'neither', 'nor', 'isnt', 'arent', 'wasnt', 'werent', 'doesnt', 'dont', 'didnt', 'cant', 'cannot', 'couldnt', 'wont', 'wouldnt', 'aint'}
    segs = re.split(r"[.;:!?]|\bbut\b|\byet\b|\balthough\b|\bthough\b", t)
    score = 0
    p = 0
    n = 0
    for seg in segs:
        toks = re.findall(r"[a-z]+", seg)
        for i in range(len(toks)):
            w = toks[i]
            prev = toks[max(0, i - 4):i]
            negated = any(x in cues for x in prev)
            if w in pos:
                if negated:
                    n += 1
                    score -= 1
                else:
                    p += 1
                    score += 1
            elif w in neg:
                if negated:
                    p += 1
                    score += 1
                else:
                    n += 1
                    score -= 1
    if p == 0:
        return -1
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and n == 0:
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



def lf_neg_too_much_fail(text):
    import re
    t = text.lower()
    pats = [r"\btoo (much|long|many|slow|familiar|predictable|sentimental|mawkish|preachy|repetitive|late|safe)\b", r"\bjust too\b", r"\bdoes(n't| not) work\b", r"\bdoes(n't| not) (quite |really )?(deliver|convince|succeed|add up|hold together|hold up)\b", r"\bnever (quite|really) (works|works out|comes together|delivers|gets there|reaches)\b", r"\bcan'?t (save|fix|rescue|recommend)\b", r"\bfails? to\b", r"\bfalls? (short|flat|apart)\b", r"\bnothing (new|more|to|but)\b", r"\blittle more than\b", r"\bprecious little\b", r"\bnot enough\b", r"\bno (point|reason|sense)\b", r"\bwaste of (time|money|a)\b", r"\ba (movie|film) to forget\b", r"\bforgettable\b", r"\bseen (it|this) before\b", r"\btoo (many|much) times\b"]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits < 1:
        return -1
    if hits == 1 and re.search(r"\b(but|however|although|yet)\b", t) and re.search(r"\b(good|great|fun|enjoyable|charming|worth|works|delightful|beautiful|smart|clever)\b", t):
        return -1
    return 0

def lf_neg_post_contrast_lexicon(text):
    import re
    t = text.lower()
    neg = ["too much", "too long", "too little", "falls flat", "falls short", "doesn't work", "does not work", "never quite", "doesn't quite", "can't quite", "fails to", "nothing new", "nothing more", "little more than", "not enough", "just too", "precious little", "no point", "waste", "pointless", "tedious", "boring", "dull", "predictable", "cliched", "cliche", "forgettable", "mess", "sloppy", "shaky", "flat", "unfunny", "lacks", "misses", "disappointing", "disappointment", "weak", "thin", "stale", "tired", "lifeless", "muddled", "incoherent", "self-indulgent", "overlong", "dragged", "bland", "empty", "hollow", "doesn't", "isn't", "wasn't", "didn't", "can't"]
    pos = ["good", "great", "fun", "funny", "enjoyable", "charming", "moving", "touching", "beautiful", "beautifully", "smart", "clever", "witty", "fresh", "original", "engaging", "compelling", "gripping", "refreshing", "lovely", "delightful", "entertaining", "satisfying", "works", "worth", "powerful", "rich", "honest", "tender", "hilarious", "exciting", "stunning", "memorable"]
    marks = [m.start() for m in re.finditer(r"\b(but|however|although|though|yet|unfortunately|still|nevertheless)\b", t)]
    if marks:
        cut = max(marks)
        seg = t[cut:]
        head = t[:cut]
        w = 2
    else:
        seg = t
        head = ""
        w = 1
    score = 0
    hits = 0
    for term in neg:
        c = len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
        if c:
            score -= w * c
            hits += w * c
    for term in pos:
        c = len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
        if c:
            score += w * c
            hits += w * c
    if head:
        for term in neg:
            c = len(re.findall(r"\b" + re.escape(term) + r"\b", head))
            if c:
                score -= c
                hits += c
        for term in pos:
            c = len(re.findall(r"\b" + re.escape(term) + r"\b", head))
            if c:
                score += c
                hits += c
    if hits >= 2 and score <= -2:
        return 0
    return -1

def lf_pos_craft_style_lexicon(text):
    import re
    t = text.lower()
    pos = ["beautifully", "beautiful", "gorgeous", "stunning", "exquisite", "craft", "crafted", "well-made", "well made", "elegant", "graceful", "stylish", "style", "assured", "confident", "polished", "rich", "richly", "lush", "vivid", "vibrant", "tender", "thoughtful", "controlled", "precise", "remarkable", "impressive", "masterful", "superb", "excellent", "sublime", "exuberant", "inventive", "original", "fresh", "refreshing", "charming", "delightful", "enjoyable", "entertaining", "hilarious", "engaging", "captivating", "gripping", "moving", "touching", "heartfelt", "satisfying", "thrilling", "fascinating", "compelling", "memorable", "worth", "world", "family", "works", "work"]
    neg = ["not", "never", "lacks", "lack", "boring", "dull", "flat", "messy", "sloppy", "tedious", "predictable", "cliched", "cliche", "stale", "weak", "shaky", "uncertain", "disappointing", "forgettable", "empty", "hollow", "muddled", "incoherent", "waste", "pointless", "overlong", "unfunny", "bland", "lifeless", "awkward", "exhausting", "doesn't work", "does not work"]
    ph = 0
    for w in pos:
        ph += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    ph -= len(re.findall(r"\b(doesn't|does not|didn't)\s+work\b", t))
    nh = 0
    for w in neg:
        nh += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    if ph >= 2 and ph >= nh + 2:
        return 1
    if ph >= 1 and ph > nh and len(t) < 55:
        return 1
    return -1

def lf_neg_script_craft_critique(text):
    import re
    t = text.lower()
    aspect = r"(script|screenplay|acting|direction|dialogue|humor|jokes|plot|story|pacing|energy|character|characters|cast|performance|performances)"
    negq = r"(flat|lacks?|lacking|weak|stale|tired|unfunny|tedious|predictable|cliched|cliche|sloppy|messy|disappointing|thin|shallow|bland|wooden|stiff|lifeless|fails?|falls? flat|overlong|confused|muddled|incoherent|forgettable|dull|boring|routine|formulaic|half-baked|underwritten|too many|too much|been there)"
    p1 = r"\b" + aspect + r"\b.{0,70}\b" + negq + r"\b"
    p2 = r"\b" + negq + r"\b.{0,70}\b" + aspect + r"\b"
    if re.search(p1, t) or re.search(p2, t):
        if re.search(r"\b(works beautifully|works well|well-made|excellent|superb|masterful|one of the best)\b", t):
            return -1
        return 0
    return -1

def lf_pos_recommend_endorse(text):
    import re
    t = text.lower()
    if re.search(r"(isn't|wasn't|not|never|hardly|barely)\s+(really\s+)?(worth|recommended|a must)\b", t):
        return -1
    if re.search(r"\b(not|never|avoid|skip)\s+(see|watch|it|this)\b", t):
        return -1
    pats = [r"\bmust[- ]see\b", r"\bworth (seeing|watching|a look|checking|your time)\b", r"\b(highly|strongly) recommend", r"\brecommend(ed|s|ation)?\b", r"\bdo(n't| not) miss\b", r"\bcheck (it|this) out\b", r"\bgo see\b", r"\bone of the (best|finest|greatest|most \w+)", r"\bbest (film|movie|picture) of (the )?(year|\d{4})", r"\bdeserves? (a look|to be seen|an audience|more)\b", r"\ba (real|true|rare) (joy|treat|gem|winner|find)\b", r"\bworth it\b", r"\bsee (it|this)\b", r"\ba must\b"]
    hits = sum(1 for p in pats if re.search(p, t))
    if hits >= 1:
        if hits < 2 and re.search(r"\b(waste|avoid|skip|boring|dull|bad|worst)\b", t):
            return -1
        return 1
    return -1



def lf_neg_no_fresh_idea(text):
    import re
    t = text.lower().replace("\u2019", "'")
    if re.search(r"\b(no|not a|not an|never a|without a|nothing)\s+(single\s+)?(fresh|new|original|interesting|real)\s+(idea|ideas|angle|thought|take|premise|character|characters|plot|insight)\b", t):
        return 0
    if re.search(r"\b(not (original|fresh|new|interesting) enough|none of it is (new|original)|same old|nothing new|nothing we haven'?t seen|we'?ve (seen|heard) (it|this) (all )?before|by the numbers|formulaic)\b", t):
        return 0
    if re.search(r"\b(the (real )?(problem|trouble) is|the trouble is|problem is\s*,|trouble is\s*,)\b", t):
        return 0
    if re.search(r"\b(no idea what|no clue what|hard to (tell|care|know) (what|why)|never clear what|isn't clear what)\b", t):
        return 0
    if re.search(r"\b(stopped challenging|running on (empty|fumes)|gone (through the motions|stale)|(going|goes) through the motions|on autopilot)\b", t):
        return 0
    return -1

def lf_pos_universal_endorsement(text):
    import re
    t = text.lower().replace("\u2019", "'")
    if re.search(r"\b(must[- ]see|a must|don't miss (it|this)|do not miss (it|this)|worth (seeing|watching|a look|checking out|your time|the trip|the effort))\b", t):
        return 1
    if re.search(r"\b(worth (taking|bringing) (the )?(kids|children|family)|for (the )?(whole )?family|for all ages|all[- ]ages|regardless of (their |your )?ages?|kids will (love|enjoy|adore))\b", t):
        return 1
    if re.search(r"\b(you'?ll (really )?(love|enjoy|adore|have fun with)|you will (really )?(love|enjoy|adore) (it|this|the film|the movie)|anyone (can|will) enjoy|everyone (can|will) enjoy|something even \w+ can enjoy)\b", t):
        return 1
    if re.search(r"\b(recommend(ed)? (it|this|the film|the movie)|highly recommend|sure to (please|delight|win)|won't (disappoint|let you down)|does not disappoint|give it a (look|try|chance)|check (it|this) out)\b", t):
        return 1
    return -1



def lf_neg_lexicon_v2(text):
    import re
    t = text.lower()
    neg_pat = re.compile(r"\b(slight|uninventive|derivative|tedious|bland|predictable|contrived|shaky|uneven|lifeless|clumsy|incoherent|muddled|forgettable|pointless|disappointing|weak|goes nowhere|falls flat|too long|copout|lacks?|misstep|dreary|stiff|wooden|leaden|tiresome|hollow|shallow|sloppy|fails?|failure|wasted|lackluster|unfunny|overlong|underdeveloped|meandering|inert)\b")
    pos_pat = re.compile(r"\b(great|compelling|charming|engaging|moving|beautiful|smart|hilarious|delightful|refreshing|satisfying|rewarding|memorable|powerful|rich|warm|clever|affecting|absorbing|terrific|excellent|superb|enjoyable|lovely|impressive|insightful|worth|enchanting|exhilarating|touching|graceful|tender)\b")
    neg = neg_pat.findall(t)
    pos = pos_pat.findall(t)
    if not neg and not pos:
        return -1
    score = float(len(pos) - len(neg))
    m = re.search(r"\b(but|however|though|yet|although|unfortunately|overall|alas|still)\b", t)
    if m:
        after = t[m.end():]
        score += 1.5 * (len(pos_pat.findall(after)) - len(neg_pat.findall(after)))
    tail = t[int(len(t) * 0.6):]
    score += 0.8 * (len(pos_pat.findall(tail)) - len(neg_pat.findall(tail)))
    if score <= -1.4:
        return 0
    return -1

def lf_pos_lexicon_v2(text):
    import re
    t = text.lower()
    pos_pat = re.compile(r"\b(masterful|assured|stunning|extraordinary|brilliant|riveting|gripping|infectious|exquisite|subtle|nuanced|graceful|vivacious|irresistible|sublime|magnificent|elegant|lyrical|poignant|deft|skillful|stimulating|sincere|heartfelt|captivating|fascinating|glorious|mesmerizing|delicious|buoyant|spirited|witty|sparkling|vibrant|rousing|rewarding)\b")
    neg_pat = re.compile(r"\b(boring|dull|bad|awful|terrible|flat|stale|tedious|predictable|clumsy|mess|disaster|waste|fails?|pointless|incoherent|forgettable|weak|bland|contrived|shallow|unfunny|overlong|tiresome|dreary|sloppy|muddled|meandering)\b")
    p = pos_pat.findall(t)
    if not p:
        return -1
    score = float(len(p) - len(neg_pat.findall(t)))
    m = re.search(r"\b(but|however|though|yet|although|unfortunately|still)\b", t)
    if m:
        after = t[m.end():]
        score += 1.2 * (len(pos_pat.findall(after)) - len(neg_pat.findall(after)))
    if score >= 1.6:
        return 1
    return -1

def lf_pos_subtle_praise_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\bnot\s+without\s+(?:charm|merit|interest|moments|pleasure)", t):
        return 1
    pat = re.compile(r"(hard not to (?:be )?(?:\w+ly )?(?:grateful|glad|admire|love|like|root|care|feel|enjoy)|difficult not to (?:be |admire|love|like|root|enjoy)|impossible not to (?:be |admire|love|like)|can'?t help but (?:admire|love|like|smile|root|enjoy|feel)|can'?t help (?:smiling|loving|liking|admiring|rooting)|wait until you(?:'ve| have)? seen|just the (?:sort|kind|thing) for|brought to life|brings? [^.]{0,25}to life|a rare (?:treat|pleasure|gem|find|delight)|what (?:movies|films|cinema) (?:are|is) (?:all )?about|you(?:'ll| will) (?:love|enjoy|cherish|be glad)|glad i (?:saw|watched|went)|do(?:es)? not disappoint|did not disappoint)")
    if pat.search(t):
        return 1
    return -1

def lf_neg_slight_film_adj(text):
    import re
    t = text.lower()
    adj = r"(slight|uninventive|shaky|uncertain|dreary|tedious|bland|forgettable|contrived|hollow|lifeless|shallow|muddled|clumsy|overlong|pointless|lackluster|tiresome|limp|soggy|airless|unfunny|underdeveloped|generic|formulaic|mechanical|inert|flimsy|watered[- ]down|half[- ]baked|threadbare)"
    noun = r"(movie|film|comedy|thriller|drama|story|effort|picture|romp|affair|sitcom|feature|adaptation|tale|exercise|enterprise|production|vehicle|piece|outing|retread)"
    if re.search(r"\b" + adj + r"\b[^.]{0,45}\b" + noun + r"\b", t):
        return 0
    if re.search(r"\b(?:is|was|seems|feels|remains?)\s+(?:a\s+|an\s+|so\s+|very\s+|pretty\s+|rather\s+|quite\s+|just\s+|too\s+)*" + adj + r"\b", t):
        return 0
    return -1

def lf_neg_plot_ending_critique(text):
    import re
    t = text.lower()
    t = re.sub(r"\bnot\s+(?:too\s+long|overlong|dull|boring)\b", " ", t)
    pat = re.compile(r"(goes nowhere|going nowhere|cop[- ]?out|convenient ending|unearned ending|tacked[- ]on|too long|overstays|falls flat|falls apart|fizzles|peters out|drags? on|dragged out|doesn'?t work|does not work|never works|not everything[^.]{0,35}works|ending (?:feels|seems|is)[^.]{0,40}(?:odd|weak|rush|tacked|at odds)|wraps? up (?:too )?neat|takes too long|runs out of (?:steam|ideas|gas|material)|loses its way|lost its way|no payoff|doesn'?t go anywhere)")
    if pat.search(t):
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_too_much_fail, lf_neg_post_contrast_lexicon, lf_pos_craft_style_lexicon, lf_neg_script_craft_critique, lf_pos_recommend_endorse, lf_neg_no_fresh_idea, lf_pos_universal_endorsement, lf_neg_lexicon_v2, lf_pos_lexicon_v2, lf_pos_subtle_praise_pattern, lf_neg_slight_film_adj, lf_neg_plot_ending_critique]
