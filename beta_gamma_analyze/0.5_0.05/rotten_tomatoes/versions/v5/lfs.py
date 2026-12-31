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
    t = text.lower().replace('’', "'")
    negators = set(['not', 'never', 'no', 'hardly', 'barely', "isn't", "wasn't", "aren't", "weren't", "doesn't", "don't", "didn't", 'nothing', 'nor'])
    patterns = [
        r'\b(?:a|an|total|complete|utter|real|big|hot|messy|slapdash|sloppy|chaotic|unholy)\s+(?:\w+\s+)?mess\b',
        r'\bwaste of (?:time|talent|film|money|potential|effort)\b',
        r'\bdisappointing\b',
        r'\blousy\b'
    ]
    hit = False
    for pat in patterns:
        for m in re.finditer(pat, t):
            pre = re.findall(r"[a-z']+", t[max(0, m.start() - 25):m.start()])[-3:]
            skip = False
            for w in pre:
                if w in negators:
                    skip = True
            if skip:
                continue
            hit = True
    if not hit:
        verdict = set(['is', 'was', 'are', 'were', 'be', 'been', 'become', 'becomes', 'feels', 'feel', 'remains', 'remain', 'utterly', 'absolutely', 'positively', 'completely', 'really', 'pretty', 'fairly', 'mostly', 'simply', 'just', 'so', 'too', 'very', 'quite', 'downright', 'truly', 'genuinely', "isn't", "wasn't"])
        film = set(['movie', 'film', 'picture', 'comedy', 'thriller', 'sequel', 'script', 'writing', 'direction', 'plot', 'story', 'drama', 'ride', 'effort', 'piece', 'thing', 'show', 'series', 'documentary'])
        for m in re.finditer(r'\b(awful|terrible|dreadful|horrible)\b', t):
            pre = re.findall(r"[a-z']+", t[max(0, m.start() - 30):m.start()])[-3:]
            post = re.findall(r"[a-z']+", t[m.end():m.end() + 25])[:3]
            if post and post[0] in ('lot', 'lots'):
                continue
            skip = False
            for w in pre:
                if w in negators:
                    skip = True
            if skip:
                continue
            v = False
            for w in pre:
                if w in verdict:
                    v = True
            f = False
            for w in post:
                if w in film:
                    f = True
            if v or f:
                hit = True
    if hit:
        return 0
    return -1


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
    t = text.lower().replace('’', "'")
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'mess', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'waste', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'junk', 'crap', 'insult', 'awful', 'terrible', 'dreadful', 'horrible', 'lousy', 'bad', 'shame', 'alas', 'unfortunately', 'sadly', 'regrettably', 'problematic', 'foul', 'fouls', 'chaotic', 'frantic', 'busy', 'snobbery', 'down', 'overcooked', 'convenient', 'flawed', 'flaws', 'disappointment', 'collapses', 'collapse', 'collapsed', 'nowhere', 'downhill', 'unconvincing', 'pointless', 'hollow', 'clumsy', 'sloppy', 'muddled', 'overdone', 'lacks', 'lacking', 'lack']
    posset = set(pos)
    negset = set(neg)
    negators = set(['not', 'never', 'no', 'hardly', 'barely', 'nor', 'neither', "isn't", "wasn't", "aren't", "weren't", "doesn't", "don't", "didn't", 'cannot', "can't", "won't", 'nothing'])
    toks = re.findall(r"[a-z']+", t)
    segs = [toks]
    m = re.search(r'\b(but|however|though|although|yet|still|overall)\b', t)
    if m is not None:
        tail = re.findall(r"[a-z']+", t[m.end():])
        if tail:
            segs.append(tail)
    p_total = 0
    n_total = 0
    for seg in segs:
        seen = set()
        p = 0
        n = 0
        for i in range(len(seg)):
            w = seg[i]
            if w not in posset:
                continue
            if w in seen:
                continue
            seen.add(w)
            win = seg[max(0, i - 3):i]
            negated = False
            for j in range(len(win)):
                if win[j] in negators:
                    if j + 1 < len(win) and win[j + 1] == 'only':
                        continue
                    negated = True
            if not negated and i > 0 and seg[i - 1] == 'than':
                if 'more' in seg[:i - 1]:
                    negated = True
            if negated:
                n += 1
            else:
                p += 1
        sn = set()
        for w in seg:
            if w in negset and w not in sn:
                sn.add(w)
                n += 1
        p_total += p
        n_total += n
    if p_total == 0:
        return -1
    score = p_total - n_total
    if score >= 2 and p_total >= 2:
        return 1
    if score >= 1 and n_total == 0 and p_total >= 1:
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



def lf_neg_uninspired_lexicon(text):
    import re
    t = text.lower()
    tail = int(len(t) * 0.65)
    cut = 0
    for m in re.finditer(r'\b(but|however|though|although|yet|unfortunately|overall|ultimately)\b', t):
        if m.start() > cut:
            cut = m.start()
    thresh = max(tail, cut) if cut > 0 else tail
    neg = ['uninventive', 'uninspired', 'derivative', 'slight', 'stale', 'predictable', 'formulaic', 'cliched', 'clichéd', 'generic', 'bland', 'forgettable', 'lifeless', 'flat', 'tedious', 'dull', 'cheap', 'contrived', 'shallow', 'lame', 'wooden', 'stiff', 'tiresome', 'boring', 'pointless', 'messy', 'muddled', 'disjointed', 'unfunny', 'lacks', 'fails', 'waste', 'sloppy', 'mediocre', 'second-rate', 'little more than', 'nothing new', 'dumbed down', 'by the numbers', 'hard to sit through', 'misses the mark']
    pos = ['fun', 'funny', 'charming', 'delightful', 'enjoyable', 'engaging', 'compelling', 'smart', 'clever', 'sweet', 'touching', 'works', 'worth', 'recommend', 'superb', 'brilliant', 'excellent', 'great', 'love', 'loved', 'gem', 'moving', 'heartfelt', 'entertaining', 'winning', 'satisfying', 'grace', 'hope', 'best', 'pleasure', 'joy', 'treat']
    ns = 0
    ps = 0
    for w in neg:
        pat = r'\b' + r'\s+'.join(re.escape(p) for p in w.split()) + r'\b'
        hit = False
        later = False
        for m in re.finditer(pat, t):
            hit = True
            if m.start() >= thresh:
                later = True
        if hit:
            ns += 2 if later else 1
    for w in pos:
        pat = r'\b' + r'\s+'.join(re.escape(p) for p in w.split()) + r'\b'
        hit = False
        later = False
        for m in re.finditer(pat, t):
            hit = True
            if m.start() >= thresh:
                later = True
        if hit:
            ps += 2 if later else 1
    if ns >= 2 and ns >= ps + 1:
        return 0
    return -1

def lf_pos_comparative_praise(text):
    import re
    t = text.lower()
    strong = ["one of the best", "among the best", "best of the year", "no small feat", "better than expected", "better than i expected", "far better", "much better", "significantly better", "rises above", "transcends", "a cut above", "leagues ahead", "doesn't disappoint", "does not disappoint", "must-see", "must see", "don't miss", "do not miss", "a joy", "pure joy", "worth a look", "worth the time", "worth the price", "well worth", "a treat", "hidden gem", "go see", "check it out", "two thumbs up", "best film", "best movie", "great film", "great movie"]
    amb = ["hard not to", "can't help but", "cannot help but"]
    pos_window = ['love', 'loved', 'like', 'liked', 'enjoy', 'enjoyed', 'grateful', 'smile', 'laugh', 'cry', 'moved', 'admire', 'appreciate', 'recommend', 'care', 'root', 'cheer', 'hope', 'joy', 'pleasure', 'fun', 'best', 'great', 'good', 'excellent']
    for p in strong:
        pat = r'\b' + r'\s+'.join(re.escape(x) for x in p.split()) + r'\b'
        for m in re.finditer(pat, t):
            pre = t[max(0, m.start() - 22):m.start()]
            if re.search(r"(not|n't|never|no|hardly|barely|without)(\s+\w+){0,2}\s*$", pre):
                continue
            return 1
    for p in amb:
        pat = r'\b' + r'\s+'.join(re.escape(x) for x in p.split()) + r'\b'
        for m in re.finditer(pat, t):
            window = t[m.end():m.end() + 50]
            for w in pos_window:
                if re.search(r'\b' + w + r'\b', window):
                    return 1
    return -1

def lf_neg_craft_critique(text):
    import re
    t = text.lower()
    if re.search(r'(never|not)\s+fails\s+to', t):
        t = re.sub(r'(never|not)\s+fails\s+to', ' ', t)
    cut = t.rfind('but')
    if cut > 0:
        tail = t[cut:]
        for w in ('great', 'excellent', 'superb', 'brilliant', 'works', 'worth', 'charming', 'delightful', 'funny', 'enjoyable', 'recommend', 'gem', 'treat', 'best'):
            if re.search(r'\b' + w + r'\b', tail):
                return -1
    m = re.search(r'\b(script|writing|dialogue|plot|story|premise|acting|direction|characters|ending|pacing|humor|comedy|scares|screenplay|film|movie)\b\s*[^.]{0,30}?\b(is|are|was|were|feels|seems|gets|remains)\b\s*(so\s+|just\s+|rather\s+|a\s+bit\s+|a\s+little\s+)?(weak|flat|wooden|lousy|poor|thin|leaden|stiff|bland|predictable|uninspired|formulaic|clumsy|lame|muddled|disjointed|lacking|shallow|contrived|stale|generic|a\s+mess|a\s+dud|a\s+bore|messy|dull)', t)
    if m:
        return 0
    for p in ('hard to care', 'little reason to care', 'falls apart', 'falls flat', 'wears thin', 'wears out its welcome', 'runs out of steam', 'missed opportunity', 'wasted opportunity', 'squanders', 'fails to', 'failure to', 'doesn\'t work', 'does not work', 'didn\'t work', 'no chemistry', 'no laughs', 'not worth', 'waste of time', 'a waste of', 'save your money', 'don\'t bother', 'skip it', 'avoid this', 'doesn\'t bother', 'does not bother', 'misses the mark', 'never comes together', 'doesn\'t come together'):
        if p in t:
            return 0
    return -1



def lf_pos_warmth_style_balance(text):
    import re
    t = text.lower()
    pos = {'delight','delightful','charming','charm','captivating','captures','engaging','satisfying','rewarding','refreshing','inventive','imaginative','warmth','warm','humor','humour','intelligence','intelligent','honest','moving','touching','heartfelt','compelling','gripping','style','stylish','world','cinema','entertainment','fun','enjoyable','enjoy','enjoyed','works','work','actors','family','different','optimism','grace','tender','lovely','smart','sharp','powerful','memorable','remarkable','masterful'}
    neg = {'boring','dull','tedious','pointless','contrived','predictable','lifeless','flat','stale','weak','clumsy','mess','messy','disappointing','waste','shallow','empty','pretentious','forgettable','uninspired'}
    words = re.findall(r"[a-z']+", t)
    if len(words) < 4:
        return -1
    contrast = -1
    for i, w in enumerate(words):
        if w in {'but','however','though','although','yet','still','overall','ultimately','nevertheless'}:
            contrast = i
    n = len(words)
    tail = int(0.65 * n)
    negators = {'not','no','never',"isn't","isnt","doesn't","don't","didn't","can't","won't",'hardly','barely','without',"wasn't","aren't"}
    score = 0.0
    hits = 0
    for i, w in enumerate(words):
        wt = 1.0
        if contrast >= 0 and i > contrast:
            wt = 2.0
        elif i >= tail:
            wt = 1.5
        negated = i > 0 and words[i - 1] in negators
        if w in pos:
            score += -wt if negated else wt
            hits += 1
        elif w in neg:
            score += wt if negated else -wt
            hits += 1
    if hits < 2:
        return -1
    if score >= 2.0:
        return 1
    return -1

def lf_neg_harsh_dismissal_pattern(text):
    import re
    t = text.lower()
    harsh = r"(stupidest|dumbest|worst|most insulting|insulting|atrocious|abysmal|unwatchable|intolerable|excruciating|laughable|ridiculous|preposterous|ludicrous|pathetic|disastrous|train wreck|disaster|debacle|fiasco|horrible|terrible|awful|dreadful|mindless|idiotic|asinine|vapid|inane)"
    film = r"(movie|film|picture|flick|comedy|thriller|drama|sequel|remake|vehicle|effort|exercise)"
    if re.search(r"\b" + harsh + r"\b", t):
        if re.search(r"\b" + film + r"\b", t):
            return 0
        if re.search(r"\b(one|this|it|that)\b", t) and re.search(r"\b(not|never|no|waste|boring|dull|mess|pointless)\b", t):
            return 0
    return -1

def lf_neg_explicit_bad_quality(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot a (very )?good (movie|film)\b",
        r"\bnot (very|that|all that) good\b",
        r"\bisn't (very |that |all that )?good\b",
        r"\bnot worth (seeing|watching|your|the|a)\b",
        r"\bwaste of (time|money|a movie|a film)\b",
        r"\b(is|was|it's) (a )?waste\b",
        r"\bno (reason|point) (to|in) (see|watch|seeing|watching)\b",
        r"\bhard to recommend\b",
        r"\bnot recommend(ed)?\b",
        r"\bavoid (this|it|the film|the movie)\b",
        r"\bskip (this|it|the film|the movie)\b",
        r"\btoo busy .{0,40} to\b",
        r"\bno life of its own\b",
        r"\bstopped challenging\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_craft_lex_balance(text):
    import re
    t = text.lower()
    neg = {'boring','dull','tedious','dreary','lifeless','flat','thin','slight','pointless','contrived','predictable','formulaic','derivative','rehash','rehashes','clumsy','sloppy','messy','muddled','muddle','weak','stale','tired','uninspired','generic','forgettable','disappointing','disappointment','waste','irritating','excruciating','overlong','self-indulgent','pretentious','shallow','empty'}
    pos = {'good','great','excellent','brilliant','remarkable','compelling','engaging','moving','touching','smart','sharp','funny','hilarious','delightful','charming','captivating','satisfying','powerful','impressive','lovely','fun','enjoyable'}
    words = re.findall(r"[a-z']+", t)
    if len(words) < 5:
        return -1
    contrast = -1
    for i, w in enumerate(words):
        if w in {'but','however','though','although','yet','unfortunately','overall','ultimately','still','nevertheless'}:
            contrast = i
    n = len(words)
    tail = int(0.65 * n)
    negators = {'not','no','never',"isn't","isnt","doesn't","don't","didn't","can't","won't",'hardly','barely','without',"wasn't","aren't"}
    score = 0.0
    hits = 0
    for i, w in enumerate(words):
        wt = 1.0
        if contrast >= 0 and i > contrast:
            wt = 2.0
        elif i >= tail:
            wt = 1.5
        negated = i > 0 and words[i - 1] in negators
        if w in neg:
            score += wt if negated else -wt
            hits += 1
        elif w in pos:
            score += -wt if negated else wt
            hits += 1
    if hits < 2:
        return -1
    if score <= -2.0:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_artful_balance, lf_neg_hedged_diminish, lf_neg_tepid_balance, lf_pos_recommend_pattern, lf_neg_faint_praise, lf_neg_uninspired_lexicon, lf_pos_comparative_praise, lf_neg_craft_critique, lf_pos_warmth_style_balance, lf_neg_harsh_dismissal_pattern, lf_neg_explicit_bad_quality, lf_neg_craft_lex_balance]
