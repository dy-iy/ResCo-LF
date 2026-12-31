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
    pos = r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)"
    pattern = r"\b((?:not|never|hardly|isn't|less than)(?:\s+\w+){0,2}\s+)?" + pos + r"\b"
    neg_after = r"\b(?:shame|mess|slapdash|dull|tedious|boring|disappointing|collapse|collapses|fails?|waste|disaster|chaotic|frantic)\b"
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        word = m.group(0)
        before = text[max(0, m.start() - 40):m.start()]
        after = text[m.end():m.end() + 120]
        if re.search(r"\bthan\s+(?:\w+\s+){0,2}$", before):
            continue
        if re.search(r"\bnor\s+(?:as\s+)?(?:\w+\s+){0,2}$", before):
            continue
        if re.search(r"\btoo\s+[^.!?]{0,50}\bto\s+be\s+(?:\w+\s+){0,2}$", before):
            continue
        if word == "entertaining" and re.match(r"\s+(?:itself|themselves|himself|herself|us|me|you|them)\b", after):
            continue
        if re.search(neg_after, after):
            continue
        return 1
    return ABSTAIN


def lf_positive_worth_seeing(text):
    import re

    text = text.lower().replace('’', "'")
    pattern = (
        r"\b((?:not|hardly|isn't|never)(?:\s+\w+){0,2}\s+)?"
        r"(?:worth (?:seeing|watching|a look)|must(?:\s*-\s*|\s+)see|one of the (?:year's )?best)\b"
    )
    neg_tail = re.compile(r'\b(?:bad|awful|terrible|dull|boring|mess|messy|waste|disappointing|fails?|forgettable|poor|worst|sinks?)\b')
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        tail = text[m.end():]
        if neg_tail.search(tail):
            return -1
        return 1
    return -1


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
    pattern = (
        r"\b((?:not|never|hardly|isn't|no)(?:\s+\w+){0,2}\s+)?"
        r"(?:awful|terrible|dreadful|lousy|disappointing|a mess|waste of (?:time|talent))\b"
    )
    if any(m.group(1) is None for m in re.finditer(pattern, text)):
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




def lf_lb_positive_praise_net(text):
    import re
    t = text.lower().replace('’', "'")
    pos_words = ['best', 'beautiful', 'beautifully', 'brilliant', 'superb', 'wonderful', 'excellent', 'amazing', 'delightful', 'charming', 'compelling', 'engaging', 'moving', 'smart', 'witty', 'memorable', 'terrific', 'fantastic', 'marvelous', 'refreshing', 'luminous', 'graceful', 'hilarious', 'funny', 'tender', 'haunting', 'vibrant', 'assured', 'affecting', 'lovely', 'gem', 'triumph', 'powerful', 'insightful', 'extraordinary', 'imaginative', 'stylish', 'heart', 'admirable', 'exceptional', 'arresting', 'inventive', 'clever', 'sharp', 'rousing', 'thrilling', 'works', 'love', 'loved', 'well directed', 'well made', 'well acted', 'well written', 'well crafted']
    neg_words = ['bad', 'worst', 'dull', 'boring', 'stale', 'flat', 'fails', 'failure', 'tiresome', 'tedious', 'predictable', 'ridiculous', 'annoying', 'mess', 'waste', 'pointless', 'shallow', 'lifeless', 'pretentious', 'implausible', 'uninspired', 'forgettable', 'poorly', 'lame', 'stupid', 'abysmal', 'awful', 'terrible', 'disappointing', 'dreadful', 'sloppy', 'thin', 'bland', 'generic', 'clumsy', 'ludicrous', 'incoherent', 'mediocre', 'listless', 'contrived', 'secondhand', 'derivative', 'muddled', 'sinks']
    pre_re = re.compile(r"(?:\b(?:not|never|no|hardly|barely|without)\b(?:\s+\w+){0,6}\s*|\w+n't\s*)$")
    p = 0
    n = 0
    for w in pos_words:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 45):m.start()]
            if pre_re.search(pre):
                n += 1
            else:
                p += 1
    for w in neg_words:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 45):m.start()]
            if pre_re.search(pre):
                p += 1
            else:
                n += 1
    cons = list(re.finditer(r'\b(but|however|although|though|yet|unfortunately|overall|ultimately|despite)\b', t))
    if cons:
        tail = t[cons[-1].start():]
        for w in pos_words:
            for m in re.finditer(r'\b' + w + r'\b', tail):
                pre = tail[max(0, m.start() - 45):m.start()]
                if not pre_re.search(pre):
                    p += 1
        for w in neg_words:
            for m in re.finditer(r'\b' + w + r'\b', tail):
                pre = tail[max(0, m.start() - 45):m.start()]
                if pre_re.search(pre):
                    p += 1
                else:
                    n += 1
    if p >= 2 and p - n >= 2:
        return 1
    if p == 1 and n == 0:
        if re.search(r'\bif\b.{0,80}\bwould\b', t):
            return -1
        return 1
    return -1

def lf_lb_negative_pan_net(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    strong = ['worst', 'awful', 'terrible', 'dreadful', 'horrible', 'abysmal', 'disastrous', 'unwatchable', 'unbearable', 'atrocious', 'excruciating', 'insufferable', 'pointless', 'worthless', 'hopeless', 'disaster', 'waste', 'wasted', 'ludicrous', 'absurd', 'laughable']
    mild = ['bad', 'dull', 'boring', 'tedious', 'tiresome', 'stale', 'flat', 'fails', 'fail', 'failure', 'flawed', 'predictable', 'formulaic', 'ridiculous', 'annoying', 'irritating', 'mess', 'messy', 'shallow', 'thin', 'hollow', 'lifeless', 'wooden', 'stiff', 'clumsy', 'sloppy', 'incoherent', 'nonsensical', 'implausible', 'unconvincing', 'pretentious', 'uninspired', 'forgettable', 'disappointing', 'disappointment', 'lame', 'stupid', 'off-putting', 'exasperatingly', 'laborious', 'endless', 'misguided', 'painful', 'unfunny', 'muddled', 'simplistic', 'derivative', 'bland', 'weak', 'poor', 'poorly', 'mediocre', 'unremarkable', 'plodding', 'drab', 'vapid', 'inept', 'amateurish']
    praise = ['best', 'beautiful', 'beautifully', 'brilliant', 'superb', 'wonderful', 'excellent', 'amazing', 'delightful', 'charming', 'compelling', 'engaging', 'great', 'masterpiece', 'gem', 'triumph', 'hilarious', 'funny', 'moving', 'smart', 'witty', 'recommend', 'worth', 'fun', 'enjoyable', 'entertaining', 'refreshing', 'terrific', 'fantastic', 'memorable', 'powerful', 'affecting', 'touching', 'luminous', 'graceful', 'assured', 'love', 'loved', 'works', 'admirable', 'exceptional', 'inventive', 'original', 'stylish', 'clever', 'rousing', 'thrilling', 'haunting', 'good', 'diverting', 'warmth']
    pre_neg = re.compile(r'(?:\b(?:not|never|no)\b(?:\s+[\w-]+){0,5}\s*|\w+n.t\s*)$')
    lit_neg = re.compile(r'(?:\b(?:not|never|isn.t|wasn.t|aren.t|weren.t|doesn.t|don.t|didn.t)\b(?:\s+[\w-]+){0,4}\s*)$')
    ns = 0
    nm = 0
    p = 0
    for w in strong:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 35):m.start()]
            if lit_neg.search(pre):
                p += 1
            else:
                ns += 1
    for w in mild:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 35):m.start()]
            if lit_neg.search(pre):
                p += 1
            else:
                nm += 1
    for w in praise:
        for m in re.finditer(r'\b' + w + r'\b', t):
            pre = t[max(0, m.start() - 35):m.start()]
            if pre_neg.search(pre):
                nm += 1
            else:
                p += 1
    cons = list(re.finditer(r'\b(but|however|although|though|yet|unfortunately|overall|ultimately|despite)\b', t))
    if cons:
        tail = t[cons[-1].start():]
        for w in strong:
            for m in re.finditer(r'\b' + w + r'\b', tail):
                pre = tail[max(0, m.start() - 35):m.start()]
                if lit_neg.search(pre):
                    p += 1
                else:
                    ns += 1
        for w in mild:
            for m in re.finditer(r'\b' + w + r'\b', tail):
                pre = tail[max(0, m.start() - 35):m.start()]
                if lit_neg.search(pre):
                    p += 1
                else:
                    nm += 1
        for w in praise:
            for m in re.finditer(r'\b' + w + r'\b', tail):
                pre = tail[max(0, m.start() - 35):m.start()]
                if pre_neg.search(pre):
                    nm += 1
                else:
                    p += 1
    pan = ns + nm
    if ns >= 1 and ns - p >= 1:
        return 0
    if pan >= 2 and pan - p >= 2:
        return 0
    if pan >= 1 and p == 0:
        return 0
    return ABSTAIN

def lf_struct_contrast_flip_balance(text):
    import re
    t = text.lower()
    cons = list(re.finditer(r"\b(but|however|although|though|yet|while|despite|still|unfortunately|ultimately|overall)\b", t))
    if not cons:
        return -1
    i = cons[-1].start()
    head = t[:i]
    tail = t[i:]
    P = r"\b(beautiful|beautifully|brilliant|superb|wonderful|excellent|amazing|delightful|charming|compelling|engaging|great|masterpiece|gem|triumph|hilarious|funny|moving|smart|witty|worth|recommend|enjoyable|entertaining|refreshing|terrific|fantastic|memorable|powerful|affecting|touching|graceful|assured|arresting|admirable|exceptional|unwavering|fun|love|loved|works)\b"
    N = r"\b(bad|worst|awful|terrible|dreadful|horrible|dull|boring|tedious|tiresome|stale|flat|fails|fail|failure|pointless|predictable|ridiculous|ludicrous|annoying|mess|waste|shallow|thin|lifeless|wooden|clumsy|sloppy|incoherent|implausible|pretentious|uninspired|forgettable|disappointing|lame|stupid|off-putting|exasperating|laborious|endless|misguided|disaster|abysmal|unwatchable|painful|unfunny|muddled|simplistic|derivative|bland|weak|poor|poorly|mediocre)\b"
    pre_re = re.compile(r"(\b(not|never|no)\s+|\w+n't\s+)$")
    tp = 0
    tn = 0
    hp = 0
    hn = 0
    for m in re.finditer(P, tail):
        if pre_re.search(tail[max(0, m.start() - 12):m.start()]):
            tn += 1
        else:
            tp += 1
    for m in re.finditer(N, tail):
        if pre_re.search(tail[max(0, m.start() - 12):m.start()]):
            tp += 1
        else:
            tn += 1
    for m in re.finditer(P, head):
        hp += 1
    for m in re.finditer(N, head):
        hn += 1
    if tn > tp and tn >= 1:
        return 0
    if tp > tn and tp >= 1:
        if re.search(r"\b(not|isn't|wasn't|never|despite|though|although|no)\b", head):
            return 1
        if hn <= hp:
            return 1
    return -1

def lf_pat_positive_strong_endorse(text):
    import re
    t = text.lower()
    if re.search(r"\b(not worth|hardly worth|no masterpiece|not (a )?masterpiece|never quite works|doesn't work|worst|awful|terrible|dreadful|horrible|unwatchable|boring|dull|pointless|a waste)\b", t):
        return -1
    pats = [r"\bworth (watching|a look|the (price|time|ticket))\b", r"\bmust[- ]see\b", r"\bhighly recommend", r"\bdon't miss\b", r"\bnot to be missed\b", r"\b(a|real) (gem|treat|joy|delight)\b", r"\bone of the (best|finest|greatest|year's)\b", r"\bbest (film|movie|picture) of the year\b", r"\ba triumph\b", r"\btour de force\b", r"\bmasterpiece\b", r"\bworks beautifully\b", r"\bworks (so )?well\b", r"\bbeautifully (made|shot|directed|written|acted|crafted|captured)\b", r"\bsuperbly (made|directed|acted|crafted|shot)\b", r"\bbrilliantly (made|directed|acted|executed)\b", r"\bwell worth\b", r"\btruly (moving|affecting|remarkable|special)\b", r"\ba delight\b", r"\bheartfelt\b", r"\bfeel-good\b", r"\b(real|genuine) heart\b", r"\bfunny and (smart|moving|charming|touching)\b", r"\bhas a brain\b"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pat_pos_affect_craft(text):
    import re
    t = text.lower()
    adj = r'(?:perceptive|good-natured|substantive|humbling|gentle|charming|delightful|warm|witty|clever|engaging|captivating|moving|touching|heartfelt|enjoyable|entertaining|effective|delicate|lovely|sweet|tender|funny|humorous|intelligent|vivid|beautiful)'
    noun = r'(?:movie|film|work|story|comedy|thriller|documentary|drama|tale|production|performance)'
    if re.search(r'\b' + adj + r'\b[^.]{0,45}\b' + noun + r'\b', t) or re.search(r'\b' + noun + r'\b[^.]{0,45}\b' + adj + r'\b', t):
        if not re.search(r'\b(?:not|never|isn.t|is not|wasn.t|hardly|barely)\b[^.]{0,25}\b' + adj + r'\b', t):
            return 1
    strong = [
        r'\bthe word perfectly describes\b',
        r'\bcaptures a life\b',
        r'\bgives? a backbone\b',
        r'\bemotional edge\b',
        r'\bcheeky charm\b',
        r'\bscary effectiveness\b',
        r'\bbetter than\b[^.]{0,40}\b(?:competition|predecessor|original|most|others)\b',
        r'\b(?:significantly|far|much) better than\b',
        r'\bworks? beautifully\b',
        r'\bmust-see\b',
        r'\bworth (?:a|the) (?:look|watch|see)\b'
    ]
    for p in strong:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_deficit_explicit(text):
    import re
    t = text.lower()
    pats = [
        r'\bto forget\b',
        r'\bforgettable\b',
        r'\b(goes|went|going) nowhere\b',
        r'\btoo long\b',
        r'\b(?:isn.t|is not|wasn.t|was not|aren.t|are not)\s+up to\b',
        r'\b(?:lacks|lacking)\b',
        r'\b(?:fails? to|failed to|falls flat|fell flat|falls short|fell short)\b',
        r'\b(?:weighs|weighed)\s+down\b',
        r'\bstopped challenging\b',
        r'\b(?:can.t|cannot|can not)\s+be called\b',
        r'\b(?:not|never)\s+(?:quite\s+)?(?:enough|work|works|working|funny|interesting|engaging|convincing|effective)\b',
        r'\b(?:little|nothing)\s+more than\b',
        r'\buneven\s+(?:performances?|acting|tone|script|direction)\b',
        r'\blightweight\s+(?:meaning|script|story|plot)\b',
        r'\bheavy\s+sentiment\b',
        r'\bprimitive in technique\b',
        r'\bexercise not in\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_struct_concessive_negative_tail(text):
    import re
    t = text.lower()
    markers = list(re.finditer(r'\b(?:but|however|yet|though|although|despite|unfortunately|ultimately|sadly)\b', t))
    if not markers:
        return -1
    tail = t[markers[-1].start():]
    neg = re.findall(r'\b(?:too long|goes nowhere|went nowhere|isn.t|is not|wasn.t|was not|lacks|lacking|fails?|failed|falls? flat|falls? short|not|cannot|can.t|never|little|no|unfocused|uneven|forget|forgettable|meaningless|heavy sentiment|stopped challenging|weak|dull|boring|stale|shallow|hollow|contrived|predictable|messy|clumsy|tedious|disappointing|exercise|sentiment|nowhere)\b', tail)
    pos = re.findall(r'\b(?:good|great|charming|warm|warmth|humor|fun|funny|intelligence|gentle|delightful|engaging|moving|touching|heartfelt|enjoyable|entertaining|effective|worth|recommend|captures|beautiful|lovely|clever|witty|substantive|perceptive)\b', tail)
    if len(neg) >= 2 and len(neg) >= len(pos) + 1:
        return 0
    if len(neg) == 1 and len(pos) == 0 and re.search(r'\b(?:too long|goes nowhere|isn.t up to|lacks|not up to|stopped challenging|to forget)\b', tail):
        return 0
    return -1



def lf_lb_pos_agreeable_net(text):
    import re
    t = text.lower()
    pos = ['fun', 'funny', 'amusing', 'enjoyable', 'enjoy', 'enjoys', 'enjoyed', 'pleasant', 'sweet', 'charming', 'watchable', 'engaging', 'solid', 'decent', 'nice', 'breezy', 'witty', 'lively', 'entertaining', 'appealing', 'satisfying', 'cute', 'tender', 'warm', 'refreshing', 'sprightly', 'jaunty', 'affable', 'pleasing', 'agreeable', 'easy to watch', 'likable', 'likeable']
    neg = ['dull', 'boring', 'tedious', 'flat', 'lifeless', 'stale', 'predictable', 'cliched', 'clichéd', 'contrived', 'shallow', 'forgettable', 'mediocre', 'derivative', 'pointless', 'plodding', 'sloppy', 'bland', 'uninspired', 'overlong', 'tiresome', 'stupid', 'offensive', 'unfunny', 'waste', 'fails', 'fail', 'failure', 'lacks', 'lacking', 'loses', 'mistake', 'mistakes', 'boorishness', 'oppressive', 'poor', 'flaw', 'flaws', 'limitation', 'limitations', 'watered-down', 'faltering']
    m = re.search(r'\b(?:but|however|though|yet|still|unfortunately|overall|ultimately)\b', t)
    cut = m.start() if m else len(t) // 3
    head = t[:cut]
    tail = t[cut:]
    p = 0
    n = 0
    pos_block = re.compile(r'(?:\b(?:not|never|no|nothing|hardly|barely|without)\b(?:\s+\w+){0,4}\s*|\w+n\x27t\b(?:\s+\w+){0,4}\s*|\bthan\b(?:\s+\w+){0,2}\s*)$')
    neg_flip = re.compile(r'(?:\b(?:not|never|no|nothing|hardly|barely|without)\b(?:\s+\w+){0,6}\s*|\w+n\x27t\b(?:\s+\w+){0,6}\s*)$')
    for w in pos:
        for mm in re.finditer(r'\b' + w + r'\b', head):
            pre = head[max(0, mm.start() - 45):mm.start()]
            if pos_block.search(pre):
                n += 1
            else:
                p += 1
    for w in pos:
        for mm in re.finditer(r'\b' + w + r'\b', tail):
            pre = tail[max(0, mm.start() - 45):mm.start()]
            if pos_block.search(pre):
                n += 2
            else:
                p += 2
    for w in neg:
        for mm in re.finditer(r'\b' + w + r'\b', head):
            pre = head[max(0, mm.start() - 45):mm.start()]
            if neg_flip.search(pre):
                p += 1
            else:
                n += 1
    for w in neg:
        for mm in re.finditer(r'\b' + w + r'\b', tail):
            pre = tail[max(0, mm.start() - 45):mm.start()]
            if neg_flip.search(pre):
                p += 2
            else:
                n += 2
    if p == 0:
        return -1
    if re.search(r'\b(?:not|never|isn\x27?t|wasn\x27?t|hardly)\b[^.,;]{0,14}\b(?:dull|boring|tedious|flat|stale|bland|predictable|forgettable)\b', t):
        n = max(0, n - 2)
    if p >= n * 1.4 + 1:
        return 1
    return -1

def lf_lb_neg_craft_deficit(text):
    import re
    t = text.lower()
    neg = ["dull", "tedious", "boring", "flat", "lifeless", "stale", "predictable", "cliched", "clichéd", "contrived", "shallow", "hollow", "sloppy", "muddled", "uneven", "uninspired", "forgettable", "mediocre", "derivative", "plodding", "labored", "strained", "pointless", "overlong", "sluggish", "banal", "trite", "formulaic", "routine", "heavy-handed", "saccharine", "preachy", "disjointed", "incoherent", "self-indulgent", "meandering", "wooden", "stiff", "lacks", "lack", "slow", "drags", "lag", "falls flat", "falls short", "waste of"]
    pos = ["great", "excellent", "wonderful", "brilliant", "superb", "masterpiece", "terrific", "outstanding", "stunning", "beautiful", "powerful", "magnificent", "sublime", "perfect", "best", "loved", "love", "delightful", "hilarious", "amazing"]
    n = 0
    p = 0
    for w in neg:
        n += len(re.findall(r"\b" + w + r"\b", t))
    for w in pos:
        p += len(re.findall(r"\b" + w + r"\b", t))
    if re.search(r"\b(?:not|never|isn'?t|wasn'?t)\b[^.,;]{0,12}\b(?:dull|boring|tedious|flat|stale|slow|predictable|shallow)\b", t):
        n = n - 1
    if n <= 0:
        return -1
    if 1.5 * n - p >= 1.0:
        return 0
    return -1

def lf_pat_neg_no_endorsement(text):
    import re
    t = text.lower()
    pats = [
        r"\bnot worth\b", r"\bisn'?t worth\b", r"\bwasn'?t worth\b", r"\bnot recommended\b",
        r"\bdon'?t bother\b", r"\bcan'?t recommend\b", r"\bcannot recommend\b", r"\bhard to recommend\b",
        r"\bavoid (?:it|this|the)\b", r"\bskip (?:it|this|the)\b",
        r"\bwaste of (?:time|money|a|film|the)\b", r"\bno reason to (?:watch|see)\b",
        r"\bdo yourself a favor\b", r"\bstrictly (?:by the numbers|routine)\b", r"\bnothing new\b",
        r"\bfails to\b", r"\bnever (?:quite|really) (?:becomes|manages|works|gets|comes together|delivers|lives)\b",
        r"\bdoesn'?t (?:work|deliver|add up|amount|live up|come together)\b",
        r"\bnot nearly as\b", r"\bless than the sum\b", r"\ba slog\b", r"\bto sit through\b",
        r"\bshould have (?:been|stayed)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pat_pos_mild_endorsement(text):
    import re
    t = text.lower()
    pats = [
        r"\beasy to (?:watch|enjoy|like|sit through)\b",
        r"\b(?:fun|funny|pleasant|enjoyable|nice) to watch\b",
        r"\bsomething (?:even )?\w+ can enjoy\b",
        r"\b(?:can|will) enjoy\b", r"\b(?:can|will) be enjoyed\b",
        r"\bmanages to (?:deliver|create|bring|give|rise|keep|lift|sustain|work|entertain)\b",
        r"\bsucceeds? (?:as|in)\b",
        r"\bworks? (?:quite )?(?:well|beautifully|nicely|wonderfully)\b",
        r"\ball the (?:better|stronger|more enjoyable|more fun|more effective|more powerful)\b",
        r"\b(?:doesn'?t|does not|never) disappoint\b",
        r"\bno (?:small|minor) (?:feat|achievement|triumph|accomplishment)\b",
        r"\beven better than\b",
        r"\bone of the (?:better|best|more|most)\b",
        r"\bworth (?:a look|checking out|the time|your time|a rental)\b",
        r"\bcan'?t go wrong\b",
        r"\bdelivers? (?:the goods|the fun|fun|a fair bit|what it promises)\b",
        r"\bpleasantly surprised\b",
        r"\b(?:a )?(?:fair bit|lot) of (?:fun|charm|energy)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_lb_negative_faint_praise(text):
    import re
    t = text.lower()
    neg = ['slight', 'uninventive', 'uninspired', 'derivative', 'formulaic', 'predictable', 'contrived', 'forced', 'shaky', 'uncertain', 'lifeless', 'bland', 'vapid', 'shallow', 'hollow', 'wooden', 'stilted', 'clumsy', 'clichéd', 'cliche', 'hackneyed', 'pedestrian', 'tedious', 'plodding', 'tiresome', 'unpleasant', 'pointless', 'forgettable', 'disappointing', 'copout', 'deep-sixed', 'misfire', 'dud', 'limp', 'tepid', 'lukewarm', 'fails to', 'never quite', "doesn't quite", 'not enough', 'too busy', 'far from a', 'certainly not', 'no masterpiece', 'not a treasure', 'no gem', 'not worth', 'not very', 'not particularly', 'not really', 'hardly', 'barely']
    weak_pos = ['good', 'great', 'best', 'strong', 'beautiful', 'funny', 'moving', 'entertaining', 'moments', 'fine', 'nice', 'charming', 'delightful']
    strong_pos = ['excellent', 'superb', 'wonderful', 'brilliant', 'masterpiece', 'remarkable', 'impressive', 'powerful', 'engaging', 'must-see', 'triumph']
    neg_c = sum(1 for w in neg if w in t)
    weak_c = sum(1 for w in weak_pos if w in t)
    strong_c = sum(1 for w in strong_pos if w in t)
    m = re.search(r'\b(but|however|though|yet|although|despite|unfortunately)\b', t)
    if m:
        tail = t[m.end():]
        neg_c += sum(1 for w in neg if w in tail)
        weak_c += sum(1 for w in weak_pos if w in tail)
        strong_c += sum(1 for w in strong_pos if w in tail)
    score = neg_c - 0.35 * weak_c - 1.0 * strong_c
    if neg_c >= 1 and score >= 0.5:
        return 0
    return -1

def lf_lb_negative_unpleasant_vapid(text):
    import re
    t = text.lower()
    neg = ['unpleasant', 'mean-spirited', 'nasty', 'sour', 'ugly', 'vapid', 'shallow', 'hollow', 'empty', 'superficial', 'juvenile', 'sophomoric', 'puerile', 'crude', 'vulgar', 'leering', 'smarmy', 'smug', 'pretentious', 'self-indulgent', 'self-important', 'overwrought', 'overheated', 'shrill', 'strident', 'tone-deaf', 'muddled', 'incoherent', 'disjointed', 'uneven', 'undercooked', 'underwritten', 'flimsy', 'inert', 'lifeless', 'pointless', 'joyless', 'witless', 'humorless', 'charmless', 'artless', 'graceless', 'clunky', 'clumsy', 'inept', 'amateurish', 'sloppy']
    pos = ['enjoyable', 'fun', 'funny', 'charming', 'moving', 'engaging', 'interesting', 'smart', 'witty', 'delightful', 'effective', 'powerful', 'touching', 'compelling', 'beautiful']
    if re.search(r"\b(not|isn't|is not|aren't|are not|never|hardly|barely)\b.{0,20}\b(unpleasant|shallow|hollow|empty|vapid|superficial|pointless|lifeless|charmless|humorless|witless|joyless)\b", t):
        return -1
    neg_c = sum(1 for w in neg if w in t)
    pos_c = sum(1 for w in pos if w in t)
    if neg_c >= 2 and neg_c >= pos_c + 1:
        return 0
    if neg_c >= 1 and pos_c == 0 and any(x in t for x in ['film', 'movie', 'plot', 'script', 'characters', 'story', 'dialogue']):
        return 0
    return -1

def lf_pat_pos_impact_craft_endorsement(text):
    import re
    t = text.lower()
    if re.search(r'\b(doesn.t|does not|never|fails to) (get|gets|grab|grabs|stir|stirs|move|moves)\b', t):
        return -1
    if re.search(r'\b(no|not|isn.t|is not|never|hardly) (a |an )?(must-see|masterpiece|triumph|gem|winner|delight)\b', t):
        return -1
    pats = [
        r'\b(oozes|brims|bursts|radiates) (with )?(craft|style|confidence|energy|life|charm|wit|intelligence|humanity)\b',
        r'\bgets? to you\b',
        r'\b(grabs?|grabbed|grips?|gripped|stirs?|stirred|moves?|moved) (you|us|the audience|viewer)\b',
        r'\b(perfectly|beautifully|exquisitely|superbly|masterfully|skillfully|assuredly) (rendered|crafted|shot|made|directed|acted|written|executed|told|observed|realized)\b',
        r'\bthe stuff that\b.{0,30}\b(disney|classic|great|good|dreams|magic)\b.{0,20}\bmovies? are made of\b',
        r'\b(one of) the (best|finest|most .{0,20}) (films?|movies?|works?)\b',
        r'\b(the most|a most) (audacious|outrageous|original|ambitious|daring|inventive|provocative|psychologically probing|exhilarating|moving|powerful|accomplished|remarkable|beautiful) .{0,60}\b(film|movie|story|comedy|drama|thriller|documentary)\b',
        r'\b(a|an) (must-see|masterpiece|triumph|gem|winner|delight)\b',
        r'\b(not only|not just)\b.{0,90}\bbut (also )?\b.{0,90}\b(perfectly|beautifully|wonderfully|genuinely|utterly|completely|remarkably|masterfully)\b'
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_struct_neg_damning_faint_negation(text):
    import re
    t = text.lower()
    strong = [
        r'\bnot too .{0,25}\bnot too\b',
        r'\bnot too much of anything\b',
        r'\bhas its moments\b.{0,30}\b(but|however|though|yet)\b',
        r'\bfar from (a |an |the )?\w+ (treasure|gem|masterpiece|classic|success|winner)\b',
        r'\bcertainly not (number|no\.? ?1|a masterpiece|great)\b',
        r'\btoo (busy|concerned|preoccupied|calculated|eager) .{0,40}\bto\b',
        r"\b(never|doesn't|does not|can't|cannot) (quite )?(becomes?|rises?|reaches?|achieves?|amounts?|adds? up|connects?|clicks?|convinces?|engages?|works?|delivers?|holds? up)\b",
        r'\bwastes? (its|the|a) (talents?|potential|cast|premise|opportunity|time|money)\b',
        r'\bnot (quite )?(enough|there|up to|worth)\b',
        r'\bdeep[- ]sixed\b'
    ]
    weak = [
        r"\b(isn't|is not|wasn't|was not|aren't|are not) (very|particularly|especially|that|really|all that)\b",
        r'\b(has|have) its moments\b',
        r'\b(could|might|should) have been\b',
        r'\bnever (quite )?\w+',
        r'\bnot really\b',
        r'\bhardly\b',
        r'\bbarely\b'
    ]
    hits = sum(1 for p in strong if re.search(p, t))
    if hits >= 1:
        return 0
    whits = sum(1 for p in weak if re.search(p, t))
    if whits >= 2:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_lb_positive_praise_net, lf_lb_negative_pan_net, lf_struct_contrast_flip_balance, lf_pat_positive_strong_endorse, lf_pat_pos_affect_craft, lf_neg_deficit_explicit, lf_struct_concessive_negative_tail, lf_lb_pos_agreeable_net, lf_lb_neg_craft_deficit, lf_pat_neg_no_endorsement, lf_pat_pos_mild_endorsement, lf_lb_negative_faint_praise, lf_lb_negative_unpleasant_vapid, lf_pat_pos_impact_craft_endorsement, lf_struct_neg_damning_faint_negation]
