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
    t = text.lower().replace(chr(39), '').replace(chr(8217), '')
    pos = {'good','great','wonderful','charming','funny','entertaining','enjoyable','engaging','compelling','moving','brilliant','superb','delightful','refreshing','impressive','solid','beautiful','exceptional','admirable','memorable','touching','hilarious','witty','insightful','fascinating','gorgeous','sparkling','masterpiece','heart','winning','uplifting','best','lovely','sharp','smart','inventive','original','powerful','vivid','rich'}
    neg = {'dull','boring','tedious','bland','predictable','cliche','contrived','messy','disjointed','shallow','lifeless','plodding','unfunny','trite','derivative','pretentious','miscast','wooden','weak','annoying','overlong','incoherent','disappointing','wasted','fails','failure','stale','tiresome','forgettable','worst','junk','insult','mess','shame'}
    negators = {'not','never','no','hardly','barely','nor','neither','nothing','isnt','arent','wasnt','werent','doesnt','dont','didnt','wont','cant','cannot','aint'}
    contrast = {'but','however','though','although','yet','still','overall','nevertheless'}
    toks = re.findall(r'[a-z]+', t)
    last_c = -1
    for i in range(len(toks)):
        if toks[i] in contrast:
            last_c = i
    sc = 0
    for i in range(len(toks)):
        w = toks[i]
        wt = 2 if (last_c != -1 and i > last_c) else 1
        prev = toks[max(0, i - 2):i]
        negated = False
        for pv in prev:
            if pv in negators:
                negated = True
                break
        if w in pos:
            sc += wt * (-1 if negated else 1)
        elif w in neg:
            sc += wt * (1 if negated else -1)
    pcount = 0
    for i in range(len(toks)):
        if toks[i] in pos:
            prev = toks[max(0, i - 2):i]
            ok = True
            for pv in prev:
                if pv in negators:
                    ok = False
                    break
            if ok:
                pcount += 1
    if pcount == 0:
        return -1
    if sc >= 2:
        return 1
    if sc >= 1:
        has_neg = False
        for w in toks:
            if w in negators or w in neg:
                has_neg = True
                break
        if not has_neg:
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



def lf_neg_short_verdict_dismissal(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 130:
        return -1
    neg = r'\b(?:bad|terrible|awful|horrible|dull|boring|bland|flat|stale|lifeless|tedious|tiresome|predictable|contrived|cliched|clichéd|derivative|generic|shallow|hollow|muddled|incoherent|disjointed|uneven|clumsy|awkward|heavy-handed|pretentious|smug|self-indulgent|overlong|sluggish|plodding|forgettable|disappointing|mediocre|uninspired|amateurish|sloppy|lazy|cheesy|corny|overwrought|turgid|insipid|vapid|inane|banal|trite|ludicrous|pathetic|puerile|shoddy|tawdry|schmaltzy|mawkish|witless|pointless|laborious|convoluted|unsatisfying|misjudged|stultifying|leaden|indigestible|unfunny|joyless|disaster|dud|failure|fails|waste|wasted|mess|chore|slog|bore|boredom|misfire|scum|garbage|trash|junk|crap|dreck|stinker)\b'
    pos = r'\b(?:good|great|funny|fun|hilarious|witty|charming|delightful|moving|touching|wonderful|beautiful|smart|clever|engaging|absorbing|compelling|entertaining|enjoyable|refreshing|memorable|powerful|lovely|warm|sweet|tender|excellent|superb|impressive|fascinating|riveting|worth|recommend|recommended|gem|triumph|accomplished|assured|elegant|graceful|vibrant|rich|vivid|nuanced|subtle|honest|sincere|perceptive|solid|polished|winning|appealing|magical|enchanting|haunting|inspiring|uplifting|heartwarming|exciting|gripping|provocative|inventive|original|imaginative|fresh|masterful|gorgeous|stunning|brilliant)\b'
    if re.search(r"(?:\b(?:not|never|hardly|barely)\b|n't)\s+(?:\w+\s+)?(?:too\s+|that\s+|so\s+)?bad\b", t):
        return -1
    if re.search(r"\b(?:cannot|can't|couldn't|won't|wouldn't)\s+(?:\w+\s+)?(?:go wrong|miss|disappoint|fail)\b", t):
        return -1
    for m in re.finditer(pos, t):
        pre = t[max(0, m.start() - 16):m.start()]
        if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        return -1
    if re.search(neg, t):
        return 0
    return -1

def lf_pos_attributive_quality(text):
    import re
    t = text.strip().lower()
    adj = r'(?:good|great|wonderful|beautiful|charming|delightful|moving|touching|funny|hilarious|witty|smart|clever|engaging|absorbing|compelling|entertaining|enjoyable|refreshing|memorable|powerful|lovely|warm|sweet|tender|excellent|superb|impressive|fascinating|riveting|remarkable|substantive|thought-provoking|insightful|perceptive|honest|sincere|nuanced|subtle|graceful|elegant|assured|confident|vibrant|rich|vivid|spirited|lively|solid|sturdy|polished|accomplished|winning|appealing|likable|likeable|lovable|magical|enchanting|mesmerizing|haunting|exhilarating|inspiring|uplifting|heartwarming|exciting|gripping|provocative|inventive|original|imaginative|fresh|unpretentious|humane|gentle|generous|compassionate|joyous|joyful|exuberant|gorgeous|stunning|dazzling|brilliant|masterful|triumphant|irresistible|promising|encouraging|auspicious)'
    noun = r'(?:film|movie|picture|comedy|thriller|drama|story|script|screenplay|debut|tale|romp|affair|vehicle|sequel|remake|biopic|farce|gem|treat|delight|charmer|crowd-pleaser|entertainment|ride)'
    negbrk = r'\b(?:bad|terrible|awful|horrible|dull|boring|bland|flat|stale|lifeless|tedious|predictable|contrived|cliched|clichéd|derivative|generic|shallow|hollow|flawed|weak|thin|muddled|incoherent|disjointed|uneven|clumsy|awkward|pretentious|overlong|sluggish|plodding|forgettable|disappointing|mediocre|uninspired|amateurish|sloppy|lazy|cheesy|corny|overwrought|insipid|vapid|inane|banal|trite|ludicrous|pathetic|puerile|shoddy|tawdry|mawkish|witless|pointless|mess|waste|disaster|dud|failure|fails|lacks)\b'
    if re.search(negbrk, t):
        return -1
    pat = r'\b' + adj + r'(?:\s*[,]?\s*(?:and|but)?\s*' + adj + r')?\s+(?:(?!\b(?:but|yet|though|although|while|and|or|because|since|if|is|are|was|were|it|its|that|which|who|the|a|an)\b)[a-z]+(?:-[a-z]+)?\s+){0,1}' + noun + r'\b'
    for m in re.finditer(pat, t):
        pre = t[max(0, m.start() - 16):m.start()]
        if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        return 1
    return -1

def lf_neg_negation_critique(text):
    import re
    t = text.lower()
    pat = r"(?:\b(?:doesn't|does not|don't|do not|didn't|did not)\s+(?:really\s+|quite\s+|ever\s+|always\s+)?(?:work|works|add up|deliver|delivers|connect|connects|convince|convinces|hold up|holds up|measure up|gel|gels|come together|comes together|go anywhere|goes anywhere)\b|\b(?:isn't|is not|aren't|are not|wasn't|was not|weren't|were not)\s+(?:very\s+|really\s+|particularly\s+|especially\s+|quite\s+|that\s+|all that\s+|nearly\s+|terribly\s+)?(?:funny|fun|good|great|interesting|engaging|compelling|convincing|original|new|fresh|memorable|worth|enjoyable|entertaining|scary|exciting|successful|effective|believable|likable|likeable|charming|moving|touching)\b|\bnot\s+(?:very\s+|really\s+|particularly\s+|that\s+|so\s+|especially\s+)?(?:funny|good|great|interesting|engaging|compelling|original|memorable|worth|enjoyable|entertaining)\b|\bnever\s+(?:quite\s+|really\s+|fully\s+|truly\s+|once\s+)?(?:works|comes together|rises above|gets anywhere|takes off|reaches|amounts to|delivers|connects|convinces|escapes|overcomes|earns|lives up|manages)\b|\b(?:fails?|failed|failing)\s+to\s+(?:be|deliver|engage|inspire|convince|connect|surprise|excite|entertain|work|cohere|lift off|take off|hold)\b|\b(?:falls?|fell|falling)\s+(?:flat|apart)\b|\b(?:lacks?|lacking|lacked)\s+(?:the\s+|any\s+|a\s+)?(?:energy|spark|chemistry|substance|depth|point|punch|focus|coherence|originality|wit|charm|style|tension|heart|soul|imagination|freshness|humor|humour|bite|edge|urgency|resonance)\b|\btoo\s+(?:long|slow|predictable|familiar|ordinary|conventional|preachy|sentimental|earnest|busy|varied|crowded|talky)\b|\bnot\s+worth\s+(?:seeing|watching|your|the|it|a)\b)"
    for m in re.finditer(pat, t):
        pre = t[max(0, m.start() - 14):m.start()]
        if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        return 0
    return -1

def lf_pos_lexbalance_affect(text):
    import re
    t = text.lower()
    pos = r'\b(?:charming|delightful|moving|touching|heartwarming|hilarious|funny|witty|humorous|smart|clever|engaging|absorbing|riveting|compelling|fascinating|enchanting|magical|lovely|warm|tender|sweet|refreshing|pleasant|enjoyable|satisfying|gratifying|uplifting|inspiring|graceful|elegant|assured|vibrant|vivid|nuanced|honest|sincere|perceptive|thoughtful|insightful|inventive|imaginative|fresh|spirited|lively|triumphant|masterful|gorgeous|stunning|beautiful|wonderful|brilliant|superb|excellent|memorable|haunting|poetic|lyrical|playful|exuberant|joyous|humane|compassionate|irresistible|winning|appealing|polished)\b'
    neg = r'\b(?:dull|boring|bland|flat|stale|lifeless|tedious|tiresome|predictable|contrived|cliched|clichéd|derivative|generic|shallow|hollow|muddled|incoherent|disjointed|uneven|clumsy|awkward|heavy-handed|pretentious|smug|self-indulgent|overlong|sluggish|plodding|forgettable|disappointing|mediocre|uninspired|amateurish|sloppy|lazy|cheesy|corny|overwrought|turgid|insipid|vapid|inane|banal|trite|ludicrous|pathetic|puerile|shoddy|tawdry|schmaltzy|mawkish|witless|pointless|laborious|convoluted|unsatisfying|misjudged)\b'
    pscore = 0
    nscore = 0
    for m in re.finditer(pos, t):
        pre = t[max(0, m.start() - 16):m.start()]
        if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        pscore += 1
    for m in re.finditer(neg, t):
        pre = t[max(0, m.start() - 16):m.start()]
        if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
            continue
        nscore += 1
    tail = ''
    for m in re.finditer(r'\b(?:but|however|yet|still|ultimately|overall|though|although|despite)\b', t):
        if m.start() > len(t) * 0.15:
            tail = t[m.end():]
    if tail:
        for m in re.finditer(pos, tail):
            pre = tail[max(0, m.start() - 16):m.start()]
            if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
                continue
            pscore += 1
        for m in re.finditer(neg, tail):
            pre = tail[max(0, m.start() - 16):m.start()]
            if re.search(r"(?:\b(?:not|never|hardly|barely|no)\b|n't)\s+(?:\w+\s+){0,2}$", pre):
                continue
            nscore += 1
    if pscore >= 2 and pscore - nscore >= 2:
        return 1
    return -1



def lf_pos_lexbalance_hedged(text):
    import re
    t = text.lower()
    pos = ["delight", "delightful", "charming", "enjoyable", "enjoyed", "enjoy", "compelling", "engaging", "moving", "touching", "heartfelt", "lively", "spirited", "smart", "clever", "witty", "beautiful", "gorgeous", "vivid", "rich", "warm", "sweet", "satisfying", "refreshing", "gripping", "riveting", "absorbing", "assured", "confident", "admirable", "impressive", "powerful", "memorable", "rewarding", "pleasure", "grateful", "recommend", "worth", "great", "excellent", "solid", "strong", "skillful", "graceful", "tender", "amusing", "entertaining", "appealing", "irresistible", "inventive", "original", "style", "fun", "funny"]
    neg = ["dull", "boring", "tedious", "bland", "stale", "weak", "thin", "shallow", "slight", "predictable", "formulaic", "forgettable", "contrived", "clumsy", "muddled", "messy", "sloppy", "lifeless", "wooden", "stiff", "unfunny", "pointless", "disappointing", "waste of", "overlong", "too long", "not enough", "goes nowhere", "runs out", "falls apart", "fails", "no point"]
    cut = 0
    for m in ["but", "however", "though", "although", "yet", "still", "overall", "in the end", "ultimately", "even so"]:
        i = t.rfind(" " + m + " ")
        if i > cut:
            cut = i
    if cut < int(len(t) * 0.35):
        cut = int(len(t) * 0.7)
    ps = 0.0
    ns = 0.0
    for scale, seg in ((1.0, t), (1.5, t[cut:])):
        for w in pos:
            for mm in re.finditer(r"\b" + re.escape(w) + r"\b", seg):
                ctx = seg[max(0, mm.start() - 16):mm.start()]
                if re.search(r"(not|n't|never|hardly|barely|no|lacks?|without|little)(\s+\w+){0,2}\s*$", ctx):
                    ns += scale
                else:
                    ps += scale
        for w in neg:
            for mm in re.finditer(r"\b" + re.escape(w) + r"\b", seg):
                ctx = seg[max(0, mm.start() - 16):mm.start()]
                if re.search(r"(not|n't|never|hardly)\s*$", ctx):
                    continue
                ns += scale
    if ps >= 2.0 and ps - ns >= 1.5:
        return 1
    return -1

def lf_neg_draggy_or_copout(text):
    import re
    t = text.lower()
    if re.search(r"\b(not too long|never (feels|drags)|masterpiece|must[- ]see)\b", t):
        return -1
    pats = [
        r"\bfeels? (a bit |a little |rather |quite |very )?(too )?long\b",
        r"\btoo long\b",
        r"\boverlong\b",
        r"\b(overstays|overstay) (its|their) welcome\b",
        r"\bcop[- ]?out\b",
        r"\b(tedious|draggy|plodding|sluggish|slow-going)\b",
        r"\bdrags? (on|along|its feet)\b",
        r"\bruns? out of steam\b",
        r"\b(never|doesn'?t|does not) (quite )?(get|go|lead) anywhere\b",
        r"\bnot (quite )?(have|has) enough\b",
        r"\b(loses|lose|lost) (its|the) (steam|momentum|focus|way|grip)\b",
        r"\bmeanders?\b",
        r"\b(plot|story|script|film|movie) (thins|wanders|sags|flags|stalls)\b",
        r"\bfeels like a (cop[- ]?out|chore|slog)\b",
        r"\ba (bit|little) (long|slow|draggy)\b",
        r"\bnever (quite )?(reaches|gets to|arrives)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_neg_ironic_dismissal(text):
    import re
    t = text.lower()
    if re.search(r"\b(must[- ]see|masterpiece|one of the best|highly recommend)\b", t):
        return -1
    pats = [
        r"\bthe (best|most interesting|only good|nicest) thing (about|of|in)\b",
        r"\bat least it'?s\b",
        r"\bat least .{0,18}(short|brief|over)\b",
        r"\bthe (problem|trouble|issue|flaw) (is|with)\b",
        r"\bwhat'?s (missing|wrong|lacking)\b",
        r"\b(could|should|might|would) have been\b",
        r"\bwould rather (see|watch|have|skip)\b",
        r"\bnot so much\b",
        r"\bmore .{0,25} than (funny|fun|entertaining|interesting|compelling|moving|scary|thrilling)\b",
        r"\bnever quite (works|comes together|gels|gets there|manages|delivers|recovers)\b",
        r"\balmost (works|funny|succeeds)\b",
        r"\bhardly (works|funny|entertaining)\b",
        r"\b(never|doesn'?t) (really )?(work|come together|deliver|gel)\b",
        r"\breleasing (it|this) into theaters\b",
        r"\bno (reason|need) (to|for) (see|seeing|watch|watching)\b",
        r"\b(not|isn'?t|wasn'?t) worth\b",
        r"\bnot (very |that |much of a )?(good|funny|fun|entertaining|interesting)\b",
        r"\bthere'?s (not|nothing) (much )?(here|there)\b",
        r"\bstopped challenging\b",
        r"\bhas nothing (new )?to (say|offer)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_affirmative_praise(text):
    import re
    t = text.lower()
    if re.search(r"\b(not worth|not (very )?good|waste of|no reason to)\b", t):
        return -1
    pats = [
        r"\b(hard|difficult) not to (be )?(grateful|admire|appreciate|love|like|enjoy|feel)\b",
        r"\bnever (feels?|gets?|becomes?|drags?|lags?|flags?) (draggy|long|slow|boring|dull|tedious|tired)\b",
        r"\bnever (drags|lags|flags|loses)\b",
        r"\b(does|do|did) (some )?(strong|fine|solid|admirable|excellent|confident|assured) (work|job|turn)\b",
        r"\b(admirably|skillfully|deftly|assuredly|confidently) \w+\b",
        r"\b(trove|wealth|embarrassment) of (delights|riches|good things)\b",
        r"\bworth (the (ticket|price|effort|time|watch|rental)|watching|seeing|checking out|a look)\b",
        r"\b(must[- ]see|must not miss|shouldn'?t miss|should not miss|don'?t miss|do not miss)\b",
        r"\b(highly|strongly|heartily) recommend\b",
        r"\b(offers|delivers|provides|gives) (a|an|some|up|us)? ?(great|good|solid|strong|rich|rare|satisfying|genuine|refreshing)\b",
        r"\b(offers|delivers) (plenty|much|a lot) (of )?(fun|charm|pleasure|delight)\b",
        r"\b(one|something) (of the )?(best|finest|most enjoyable|most entertaining)\b",
        r"\b(fun|enjoyment|pleasure) (to|for) (watch|be had)\b",
        r"\b(enjoyed|liked) (every|it) (minute|moment|bit)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_lexbalance_v2(text):
    import re
    t = text.lower()
    negs = ["slight", "uninventive", "shaky", "exasperating", "amateurish", "copout", "cop-out", "predictable", "formulaic", "shallow", "lifeless", "tedious", "bland", "forgettable", "contrived", "clumsy", "muddled", "pointless", "disappointing", "lacks", "lacking", "weak", "stale", "dull", "boring", "sloppy", "wooden", "hollow", "flimsy", "unconvincing", "uninteresting", "overlong", "heavy-handed", "self-indulgent", "goes nowhere", "runs out of", "falls apart", "waste of", "fails to", "fails", "too long", "no point", "not worth", "unfunny", "humorless"]
    poss = ["good", "great", "fun", "funny", "charming", "delight", "enjoyable", "compelling", "engaging", "moving", "touching", "wonderful", "excellent", "love", "loved", "recommend", "worth seeing", "worth watching", "beautiful", "smart", "clever", "hilarious", "entertaining", "impressive", "powerful", "refreshing", "appealing", "satisfying", "riveting", "strong"]
    cut = 0
    for m in ["but", "however", "though", "although", "yet", "unfortunately", "overall", "in the end", "ultimately", "even so"]:
        i = t.rfind(" " + m + " ")
        if i > cut:
            cut = i
    if cut < int(len(t) * 0.4):
        cut = int(len(t) * 0.65)
    ns = 0.0
    ps = 0.0
    for scale, seg in ((1.0, t), (1.6, t[cut:])):
        for w in negs:
            for mm in re.finditer(r"\b" + re.escape(w) + r"\b", seg):
                ctx = seg[max(0, mm.start() - 16):mm.start()]
                if re.search(r"(not|n't|never|hardly)\s*$", ctx):
                    continue
                ns += scale
        for w in poss:
            for mm in re.finditer(r"\b" + re.escape(w) + r"\b", seg):
                ctx = seg[max(0, mm.start() - 16):mm.start()]
                if re.search(r"(not|n't|never|hardly|barely|no)(\s+\w+){0,2}\s*$", ctx):
                    ns += scale
                else:
                    ps += scale
    if ns >= 2.0 and ns - ps >= 1.5:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_neg_comedy_weak, lf_pos_craft_praise, lf_neg_dismissive_phrase, lf_neg_craft_balance, lf_pos_works_delivers, lf_neg_concessive_but, lf_neg_short_verdict_dismissal, lf_pos_attributive_quality, lf_neg_negation_critique, lf_pos_lexbalance_affect, lf_pos_lexbalance_hedged, lf_neg_draggy_or_copout, lf_neg_ironic_dismissal, lf_pos_affirmative_praise, lf_neg_lexbalance_v2]
