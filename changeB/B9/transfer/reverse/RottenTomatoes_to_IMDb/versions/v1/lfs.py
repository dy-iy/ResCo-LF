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
    pattern = r"\b((?:not|never|hardly|isn't|no|neither|nor|less than)(?:\s+\w+){0,2}\s+)?(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b"
    neg_eval = r"\b(?:mess|shame|dull|boring|tedious|fails?|faltering|disappointing|awful|terrible|waste|collapses?|forgettable|flat|lame|slapdash|pointless|predictable|weak|uneven|lacks?|lacking|silly|embarrassing|nonsense|disaster|stymied|flawed|hampered|ruined|undermined|plagued|sluggish|bland|clich[eé]s?)\b"
    hedge = r"\b(?:mildly|somewhat|moderately|fairly|reasonably|sort of|kind of|rather|averagely|fleetingly|briefly)\b"
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        before = text[max(0, m.start() - 50):m.start()]
        after = text[m.end():]
        if re.search(r"\b(?:neither|nor|than|too|not)\b[^.,;]{0,40}$", before):
            continue
        if re.search(hedge + r"(?:\s+\w+){0,1}\s+$", before):
            continue
        if re.match(r"\s+(?:itself|himself|herself|themselves|yourself|ourselves|myself)\b", after):
            continue
        if re.search(r"\b(?:but|though|however|yet|despite|unfortunately)\b", after[:80]) and not re.search(r"\b(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)\b", after[:80]):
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



def lf_neg_balance_twist(text):
    import re
    t = text.lower()
    words = re.findall(r"[a-z']+", t)
    if len(words) < 4:
        return -1
    if re.search(r"\bpoor\s+man's\b", t):
        return -1
    if re.search(r"\bnot to mention\b", t):
        return -1
    neg = {'bad','dull','boring','waste','flat','stale','weak','mess','poor','cheap','tired','confused','pointless','annoying','predictable','unfunny','lifeless','clumsy','tedious','disappointing','fails','sucks','worst','lame','hollow','uninspired','thin','shallow','forgettable'}
    pos = {'fun','enjoyable','good','great','funny','charming','smart','clever','moving','beautiful','effective','works','worth','recommend','delightful','sweet','warm','talented','engaging','compelling','memorable','fresh','sharp','solid','entertaining','diverting','revealing','affecting'}
    score = 0.0
    neg_hits = 0
    pos_hits = 0
    weight = 1.0
    n = len(words)
    for i, w in enumerate(words):
        if w in ('but','however','though','although','unfortunately','yet'):
            weight = 1.8
        elif i >= int(n * 0.7):
            weight = max(weight, 1.3)
        prev = words[max(0, i - 4):i]
        negated = any(x in ('not','never','no','cannot') or x.endswith("n't") for x in prev)
        if negated:
            continue
        if w in neg:
            if 'if' in words[max(0, i - 2):i]:
                continue
            if 'less' in words[max(0, i - 4):i] and 'than' in words[i + 1:i + 8]:
                continue
            score -= weight
            neg_hits += 1
        elif w in pos:
            score += weight
            pos_hits += 1
    if neg_hits >= 1 and score <= -1.0 and neg_hits > pos_hits:
        return 0
    return -1

def lf_pos_balance_twist(text):
    import re
    t = text.lower()
    words = re.findall(r"[a-z']+", t)
    if len(words) < 4:
        return -1
    pos = {'fun','enjoyable','enjoy','good','great','funny','charming','smart','clever','moving','beautiful','beautifully','effective','works','work','worth','recommend','delightful','sweet','warm','talented','engaging','compelling','memorable','fresh','sharp','solid','entertaining','craft','graceful','assured','thoughtful','strong','style','world','family','watch','offers','complex'}
    neg = {'bad','dull','boring','waste','flat','stale','weak','mess','poor','cheap','tired','confused','pointless','annoying','predictable','unfunny','lifeless','clumsy','tedious','disappointing','fails','sucks','worst','lame','hollow','uninspired','thin','shallow','forgettable'}
    score = 0.0
    pos_hits = 0
    neg_hits = 0
    weight = 1.0
    n = len(words)
    for i, w in enumerate(words):
        if w in ('but','however','though','although','unfortunately','yet'):
            weight = 1.8
        elif i >= int(n * 0.7):
            weight = max(weight, 1.3)
        prev = words[max(0, i - 3):i]
        negated = any(x in ('not','never','no','cannot') or x.endswith("n't") for x in prev)
        if negated:
            continue
        if w in pos:
            score += weight
            pos_hits += 1
        elif w in neg:
            score -= weight
            neg_hits += 1
    if pos_hits >= 2 and score >= 2.0 and pos_hits > neg_hits:
        return 1
    return -1

def lf_neg_short_opinion_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\ba movie to forget\b",
        r"\b(?:movie|film) to (?:avoid|miss|forget)\b",
        r"\b(?:skip|avoid|miss) (?:it|this|the movie)\b",
        r"\bdon'?t bother\b",
        r"\bnot worth (?:your )?(?:time|money|watching|seeing|it)\b",
        r"\bwaste of (?:time|money|talent|film|a movie)\b",
        r"\b(?:just|simply|really|utterly) (?:bad|awful|terrible|boring|dull)\b",
        r"\bb+a+d+ (?:movie|film)\b",
        r"\b(?:one of )?the worst\b",
        r"\bnot recommended\b",
        r"\bno reason to (?:watch|see)\b",
        r"\b(?:nothing|not) (?:much|special) (?:here|about)\b",
        r"\bcan'?t (?:act|write|direct|make|save|help)\b",
        r"\bdoesn'?t work\b",
        r"\bdoes not work\b",
        r"\bnot (?:very |too |that )?(?:good|funny|interesting|worth|much|enjoyable)\b",
        r"\b(?:isn'?t|wasn'?t|aren'?t|don'?t) (?:very |too |that )?(?:good|funny|interesting|worth|much|enjoyable)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_insufficient_structure(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot too .{0,30} and not too .{0,30}\b",
        r"\bnot too much of anything\b",
        r"\bnot everything (?:in|about) .{0,50}? works\b",
        r"\bnot quite (?:work|works|working|succeed|succeeds|convincing|successful|effective|there)\b",
        r"\b(?:isn'?t|wasn'?t|aren'?t|doesn'?t|don'?t) (?:quite )?(?:work|works|working|succeed|succeeds|convince|convinces|engage|engages|deliver|delivers)\b",
        r"\ba bit too (?:long|slow|dull|boring|predictable|formulaic|familiar)\b",
        r"(?<!not )\btoo (?:long|slow|dull|boring|predictable|formulaic|familiar)\b",
        r"\bsomewhat (?:too )?(?:long|slow|dull|boring|predictable|formulaic|familiar)\b",
        r"\bfalls? (?:a bit |slightly )?short\b",
        r"\bdoesn'?t (?:quite )?(?:add up|come together|hold up|go anywhere|amount to much)\b",
        r"\bstopped (?:challenging|trying|being|taking chances|surprising)\b",
        r"\bnot enough (?:to|for|of)\b",
        r"\bnever quite (?:gets|works|comes together|succeeds|takes off)\b",
        r"\bit'?s hard to (?:care|imagine|watch|recommend|enjoy|get excited)\b",
        r"\bnothing (?:new|special|much|interesting)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_praise_pattern_v2(text):
    import re
    t = text.lower()
    cm = re.search(r"\b(but|however|though|although|yet|alas)\b", t)
    if cm:
        tail = t[cm.end():]
        if re.search(r"\b(failure|fails?|failed|collapses?|collapsed|falls short|comes up short|lacks?|lacking|weak|poor|mess|disappoint\w*|overcooked|souffl\w*|fizzles?|duds?)\b", tail):
            return -1
    if re.search(r"\bhow about\b", t) or re.search(r"\binstead of\b", t):
        return -1
    pats = [
        r"\b(?:strong|thoughtful|assured|graceful|beautiful|fine|impressive|remarkable|solid|elegant|masterful) (?:piece of )?work\b",
        r"\boozes? (?:craft|style|charm|confidence|intelligence|talent)\b",
        r"\bdeserves? (?:a look|to be seen|attention|praise|a viewing)\b",
        r"\b(?:most|more) (?:audacious|original|ambitious|inventive|surprising|daring|engaging)\b(?! thing)",
        r"\bperfectly (?:cast|acted|paced|calibrated|rendered|observed)\b",
        r"\b(?:a )?(?:minor|small|quiet|lovely|charming|delightful) (?:gem|treasure|pleasure|triumph)\b",
        r"\b(?:is|was) (?:a )?(?:triumph|gem|masterpiece|delight)\b",
        r"\b(?:film|movie|story) (?:works|succeeds) (?:beautifully|perfectly|well|admirably)\b",
        r"\b(?:film|movie|story) (?:has|offers|delivers) (?:style|heart|craft|charm|confidence|intelligence)\b",
        r"\bany (?:movie|film) that .{0,50} deserves? a look\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_tempered_praise(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot too bad\b",
        r"\bnot half bad\b",
        r"\bnot bad at all\b",
        r"\bbetter than (its|the|most|any|other)\b[^.]{0,40}\b(competition|competitors|counterparts|predecessors|original)\b",
        r"\bsignificantly better\b",
        r"\bbest\b[^.]{0,25}\bin (a|years|long time|a long time)\b",
        r"\btake heart\b",
        r"\bhard not to (be )?(grateful|enjoy|love|like|admire|appreciate|recommend)\b",
        r"\b(at least|still) (it'?s|it is|there'?s|there is)\b[^.]{0,40}\b(funny|fun|enjoyable|decent|pleasant|charming|worth|good|entertaining)\b",
        r"\bworth (taking|a look|checking|the time|your time)\b",
        r"\b(something|that) [^.]{0,25}can enjoy\b",
        r"\b(doesn'?t|does not|never) disappoint\b",
        r"\bpleasant surprise\b",
        r"\bbreath of fresh air\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_pos_phrase_lexicon(text):
    import re
    t = text.lower()
    negators = ('not', 'never', 'no', 'nothing', 'hardly', 'barely', 'without', 'cannot', "isn't", "wasn't", "doesn't", "didn't", "won't", "can't", "wouldn't", "ain't", 'nor')
    pos_phr = ["worth seeing", "worth watching", "well worth", "highly recommend", "must see", "must-see", "a joy", "a delight", "great fun", "loved it", "love it", "a winner", "pleasant surprise", "breath of fresh air", "crowd pleaser", "feel-good", "feel good", "top-notch", "first-rate", "tour de force", "works beautifully", "beautifully shot", "beautifully acted", "beautifully crafted", "doesn't disappoint", "does not disappoint", "not bad", "best movie", "best film", "really good", "very good"]
    pos_w = ["terrific", "excellent", "superb", "enjoyable", "charming", "delightful", "gripping", "engaging", "refreshing", "satisfying", "impressive", "compelling", "witty", "heartwarming", "riveting", "fascinating", "entertaining", "fun", "smart", "clever", "beautifully"]
    neg_phr = ["waste of time", "save your money", "don't bother", "not worth", "isn't worth", "wasn't worth", "not fun", "not much fun", "isn't fun", "no fun", "not enjoyable", "not entertaining", "not good", "not very good", "not that good", "not great", "isn't great", "not smart", "not clever", "not engaging", "not impressive", "falls flat", "falls apart", "missed opportunity", "hard to sit through", "painfully slow", "goes nowhere", "been there", "nothing new", "doesn't work", "does not work", "too long", "not much else", "jumbled mess", "so-bad", "watered-down"]
    neg_w = ["dull", "boring", "tedious", "pointless", "forgettable", "lame", "contrived", "pretentious", "mess", "mistake", "fails", "failure"]
    m = list(re.finditer(r"\b(but|however|although|though|yet|overall|ultimately|in the end)\b", t))
    if m:
        tail = t[m[-1].end():]
    else:
        tail = t[-max(1, int(len(t) * 0.35)):]
    score = 0
    pc = 0
    nc = 0
    phr_hit = 0
    for region, wt in ((t, 1), (tail, 2)):
        for p in pos_phr:
            for mm in re.finditer(re.escape(p), region):
                prev = re.findall(r"[a-z']+", region[:mm.start()])[-3:]
                if any(x in negators for x in prev):
                    score -= wt
                    nc += wt
                    continue
                if 'you' in prev[-2:]:
                    continue
                score += wt
                pc += wt
                phr_hit += 1
        for p in neg_phr:
            for mm in re.finditer(re.escape(p), region):
                prev = re.findall(r"[a-z']+", region[:mm.start()])[-3:]
                if any(x in negators for x in prev):
                    score += wt
                    pc += wt
                    continue
                score -= wt
                nc += wt
        toks = re.findall(r"[a-z']+", region)
        for i in range(len(toks)):
            w = toks[i]
            prev = toks[max(0, i - 3):i]
            negated = any(x in negators for x in prev)
            if w in pos_w:
                if negated:
                    score -= wt
                    nc += wt
                else:
                    score += wt
                    pc += wt
            elif w in neg_w:
                if negated:
                    score += wt
                    pc += wt
                else:
                    score -= wt
                    nc += wt
    if pc == 0:
        return -1
    if phr_hit >= 1:
        if score >= 2:
            return 1
        return -1
    if score >= 2 and nc == 0:
        return 1
    return -1

def lf_neg_overlong_static(text):
    import re
    t = text.lower()
    strict = [
        r"\btoo long\b",
        r"\boverlong\b",
        r"\bway too long\b",
        r"\bgoes nowhere\b",
        r"\bnever goes anywhere\b",
        r"\bnever gets anywhere\b",
        r"\bnothing (ever )?happens\b",
        r"\bdrags? (on|along)\b",
        r"\bstretche?s? on and on\b",
        r"\bruns out of steam\b",
        r"\bno place\b[^.]{0,30}\bto go but down",
    ]
    for p in strict:
        if re.search(p, t):
            return 0
    if re.search(r"\b(\d{2,3} minutes|an hour and|hour and a half|two hours)\b", t) and re.search(r"\b(too long|long|slow|drags|padding|padded|nothing|bored|boring|bore|tedium|tedious|waiting)\b", t):
        return 0
    return -1

def lf_neg_diminish_phrase_lex(text):
    import re
    t = text.lower()
    strong = ["little more than", "nothing more than", "never quite", "not nearly", "falls flat", "falls apart", "missed opportunity", "doesn't work", "does not work", "never comes together", "hard to sit through", "painfully slow", "overstays", "goes nowhere", "wears thin", "runs out of steam", "hit a wall", "lacks the", "fails to", "fail to", "isn't enough", "not enough"]
    mild = ["falls short", "at best", "not quite", "never really", "doesn't quite", "does not quite", "too long"]
    negators = ('never', 'not', 'no', "isn't", "doesn't", "didn't", "wasn't", "won't", "can't", 'cannot', "don't")
    good_film = re.search(r"\b(good|great|solid|fine|enjoyable|fun) (film|movie|flick|picture|comedy|thriller|drama)\b", t) is not None
    m = list(re.finditer(r"\b(but|however|unfortunately|ultimately|nevertheless|sadly|overall|in the end)\b", t))
    if m:
        tail = t[m[-1].end():]
    else:
        tail = t[-max(1, int(len(t) * 0.35)):]
    score = 0
    for region, wt in ((t, 1), (tail, 2)):
        for p in strong:
            for mm in re.finditer(re.escape(p), region):
                prev = re.findall(r"[a-z']+", region[:mm.start()])[-2:]
                if any(x in negators for x in prev):
                    continue
                if p in ("nothing more than", "little more than") and 'with' in prev:
                    continue
                score += 2 * wt
        for p in mild:
            for mm in re.finditer(re.escape(p), region):
                prev = re.findall(r"[a-z']+", region[:mm.start()])[-2:]
                if any(x in negators for x in prev):
                    continue
                if p == "falls short" and good_film:
                    continue
                score += wt
    if score >= 3:
        return 0
    return -1



def lf_pos_appreciation_tail_lexicon(text):
    import re
    t = text.lower()
    cut = int(len(t) * 0.65)
    pos = ["charming", "engaging", "compelling", "moving", "heartfelt", "touching", "funny", "smart", "sweet", "enjoyable", "delightful", "satisfying", "refreshing", "powerful", "beautiful", "effective", "entertaining", "involving", "absorbing", "well-acted", "well-written", "well-crafted", "works", "offers", "gentle", "different", "style", "world", "family", "pleasure", "gem", "treat", "joy"]
    neg = ["bland", "tedious", "predictable", "shallow", "dull", "boring", "stale", "contrived", "formulaic", "pointless", "unfunny", "lifeless", "messy", "disappointing", "weak", "poor", "fails", "lacks", "waste", "silly", "stupid", "overlong"]
    pos_score = 0
    neg_score = 0
    for w in pos:
        for m in re.finditer(re.escape(w), t):
            pre = t[max(0, m.start() - 7):m.start()]
            if pre.endswith("not ") or pre.endswith("never ") or pre.endswith("n't "):
                continue
            if m.start() >= cut:
                pos_score += 2
            else:
                pos_score += 1
    for w in neg:
        for m in re.finditer(re.escape(w), t):
            pre = t[max(0, m.start() - 7):m.start()]
            if pre.endswith("not ") or pre.endswith("never "):
                continue
            if m.start() >= cut:
                neg_score += 2
            else:
                neg_score += 1
    if pos_score - neg_score >= 2 and pos_score >= 2:
        return 1
    return -1

def lf_neg_tail_net_lexicon(text):
    t = text.lower()
    cut = int(len(t) * 0.65)
    head = t[:cut]
    tail = t[cut:]
    neg = ["bland", "tedious", "predictable", "shallow", "contrived", "formulaic", "forgettable", "mediocre", "pointless", "unfunny", "lacks", "lacking", "fails", "falls flat", "messy", "lifeless", "dull", "boring", "stale", "thin", "silly", "corny", "juvenile", "plodding", "overlong", "self-indulgent", "unnecessary", "disappointing", "disappointment", "waste", "wasted", "not funny"]
    pos = ["great", "excellent", "brilliant", "compelling", "engaging", "charming", "moving", "funny", "smart", "sweet", "touching", "enjoyable", "delightful", "satisfying", "refreshing", "powerful", "beautiful", "effective", "memorable", "love", "loved", "best", "enjoyed", "recommend"]
    neg_score = 0
    pos_score = 0
    for w in neg:
        neg_score += head.count(w) + 2 * tail.count(w)
    for w in pos:
        pos_score += head.count(w) + 2 * tail.count(w)
    if neg_score - pos_score >= 3 and neg_score >= 2:
        return 0
    return -1

def lf_neg_craft_complaint_pattern(text):
    import re
    t = text.lower()
    qual = r"(?:weak|thin|poor|wooden|stilted|lazy|clumsy|contrived|predictable|underdeveloped|unconvincing|stale|formulaic|muddled|messy|shallow|bland|dull|boring|tedious|slow|sloppy)"
    craft = r"(?:script|screenplay|dialogue|plot|story|pacing|acting|direction|characters|premise|writing)"
    p1 = r"\b" + qual + r"\s+" + craft + r"\b"
    p2 = r"\b" + craft + r"\s+(?:is|was|feels|seems)\s+(?:so\s+|very\s+|quite\s+|just\s+|too\s+)?(?:weak|thin|poor|wooden|stilted|lazy|clumsy|contrived|predictable|underdeveloped|unconvincing|stale|formulaic|muddled|messy|shallow|bland|dull|boring|tedious|slow|sloppy)\b"
    if re.search(p1, t) or re.search(p2, t):
        return 0
    return -1

def lf_pos_strong_recommend_pattern(text):
    t = text.lower()
    strong = ["must see", "must-see", "don't miss", "do not miss", "highly recommend", "worth your time", "well worth", "a gem", "a delight", "a joy", "a treat", "pleasantly surprised", "surprisingly good", "better than expected", "doesn't disappoint", "does not disappoint", "a triumph", "a winner", "a pleasure", "rare treat", "rare gem", "works beautifully", "works wonders", "beautifully made", "beautifully shot", "well acted", "well written", "well crafted"]
    weak = ["hard not to", "manages to", "never feels", "succeeds", "offers", "gentle", "different", "style", "world", "family", "entertainment", "thriller", "actors", "beautiful", "effective"]
    neg_block = ["boring", "dull", "tedious", "stale", "pointless", "waste", "fails", "lacks", "disappointing", "predictable", "contrived", "bland", "messy", "lifeless", "unfunny"]
    for p in strong:
        idx = t.find(p)
        while idx != -1:
            pre = t[max(0, idx - 7):idx]
            if not (pre.endswith("not ") or pre.endswith("never ") or pre.endswith("n't ")):
                return 1
            idx = t.find(p, idx + 1)
    if any(n in t for n in neg_block):
        return -1
    hits = 0
    for w in weak:
        if w in t:
            hits += 1
    if hits >= 2:
        return 1
    return -1

def lf_neg_strong_critique_phrases(text):
    t = text.lower()
    strong = ["nothing redeeming", "nothing redemptive", "no redeeming", "nothing new", "nothing special", "nothing original", "no reason to", "waste of time", "waste of talent", "thoughtlessly", "poorly assembled", "poorly made", "hard to care", "couldn't care less", "could care less", "fails to engage", "fails to deliver", "never manages to", "never quite", "doesn't quite", "not worth seeing", "not worth your time", "not funny", "not scary", "not interesting", "not convincing", "isn't much", "isn't very", "hardly worth", "not a movie", "fails as a film", "falls apart"]
    weak = ["fails", "isn't", "doesn't", "barely", "hardly", "lacks", "pointless", "waste", "mess", "tedious", "boring", "dull", "stale", "contrived", "thin plot", "weak script", "poorly written"]
    for p in strong:
        if p in t:
            return 0
    hits = 0
    for p in weak:
        if p in t:
            hits += 1
    if hits >= 2:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_neg_balance_twist, lf_pos_balance_twist, lf_neg_short_opinion_pattern, lf_neg_insufficient_structure, lf_pos_praise_pattern_v2, lf_pos_tempered_praise, lf_pos_phrase_lexicon, lf_neg_overlong_static, lf_neg_diminish_phrase_lex, lf_pos_appreciation_tail_lexicon, lf_neg_tail_net_lexicon, lf_neg_craft_complaint_pattern, lf_pos_strong_recommend_pattern, lf_neg_strong_critique_phrases]
