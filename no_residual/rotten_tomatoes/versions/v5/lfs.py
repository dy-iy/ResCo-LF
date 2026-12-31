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
    t = text.lower().replace("’", "'")
    pos = r"(?:delightful|hilarious|engaging|charming|entertaining|heartwarming)"
    if re.search(r"\bmore\s+interested\s+in\b.{0,80}\bthan\b", t):
        return ABSTAIN
    neg_pre = r"\b(?:not|never|hardly|neither|nor|isn't|aren't|wasn't|weren't|doesn't|don't|can't|won't|less\s+than)\b(?:\W+\w+){0,5}\W*$"
    bad = r"(?:stymied|shame|mess|slapdash|dull|flat|weak|fails?|failure|disappointing|bland|lifeless|tedious|offensive|predictable|contrived|pointless|waste)"
    for m in re.finditer(r"\b" + pos + r"\b", t):
        pre = t[max(0, m.start() - 46):m.start()]
        post = t[m.end():min(len(t), m.end() + 140)]
        if re.search(neg_pre, pre):
            continue
        if re.search(r"\bmore\s+\w+\s+than\s*$", pre):
            continue
        if re.search(r"\bmore\s+interested\s+in\s*$", pre):
            continue
        if re.search(r"^\s*(?:itself|themselves)\b", post):
            continue
        if re.search(r"^.{0,90}\b(?:though|but|however|yet|unfortunately)\b.{0,90}\b" + bad + r"\b", post):
            continue
        if re.search(r"^.{0,110}\b" + bad + r"\b", post):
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
    text = text.lower().replace("’", "'")
    terms = r"(?:awful|terrible|dreadful|lousy|disappointing|a mess|waste of (?:time|talent))"
    neg = r"(?:not|never|hardly|isn't|no)"
    film_nouns = {"movie", "film", "picture", "story", "plot", "script", "direction", "acting", "sequel", "remake", "comedy", "drama", "thriller", "horror", "show", "flick", "piece", "work", "cinema", "version", "effort", "time"}
    stop_next = {"in", "at", "to", "for", "with", "and", "or", "but", "is", "was", "are", "as", "like", "than", "on", "by", "of", "that"}
    for m in re.finditer(r"\b" + terms + r"\b", text):
        prefix = text[max(0, m.start() - 30):m.start()]
        if re.search(r"\b" + neg + r"(?:\s+\w+){0,2}\s+$", prefix):
            continue
        word = m.group(0)
        after = text[m.end():m.end() + 25]
        if word in ("awful", "terrible", "dreadful"):
            nxt = re.match(r"\s+(\w+)", after)
            if nxt and nxt.group(1) not in film_nouns and nxt.group(1) not in stop_next:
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
    t = " " + text.lower() + " "
    pos = ["funny","hilarious","enjoyable","delightful","charming","wonderful","brilliant","witty","smart","moving","touching","beautiful","gorgeous","thrilling","riveting","absorbing","compelling","refreshing","superb","excellent","great","lovely","insightful","engaging","entertaining","amusing","intoxicating","exhilarating","rapturous","heartwarming","pleasure","treat","gem","marvelous","impressive","affecting","magical","captivating","stunning","sweet"]
    neg = ["bland","dull","dreary","forgettable","generic","tedious","lifeless","pointless","nonsense","mess","clich","predictable","uninspired","mediocre","stale","flat","derivative","contrived","lackluster","tepid","muddled","plodding","boring","lazy","shallow","sloppy","unfunny","embarrassing","unnecessary","forced","hollow","disappointing","tiresome","charmless","witless","miserable","horrible","worst","terrible","awful","abysmal","disaster","waste","failure","tragedy","tragedies","fails?","offensive","irritating"]
    m = -1
    for c in [" but "," however"," though"," yet "," although "," still "]:
        i = t.rfind(c)
        if i > m:
            m = i
    ps = 0.0
    for w in pos:
        for mm in re.finditer(r"\b" + w, t):
            ps += 2.0 if (m > -1 and mm.start() > m) else 1.0
    ns = 0.0
    for w in neg:
        for mm in re.finditer(r"\b" + w, t):
            ns += 2.0 if (m > -1 and mm.start() > m) else 1.0
    if re.search(r"(?:n't|not(?!\s+only)|never|hardly|barely|no|without)\s+(?:\w+\s+){0,4}?(?:funny|hilarious|enjoyable|delightful|charming|wonderful|moving|touching|smart|witty|good|great|interesting|original|memorable|compelling|amusing|entertaining|fun|fresh)\b", t):
        ps = ps * 0.3
    if re.search(r"\b(?:mildly|faintly|somewhat|moderately|only|just)\s+(?:\w+\s+){0,2}?(?:amusing|funny|entertaining|enjoyable|interesting|watchable|pleasant|good)\b", t):
        ps = ps * 0.25
    if re.search(r"\b(?:not\s+much\s+else|nothing\s+else|not\s+much\s+more|little\s+else)\b", t):
        ps = ps * 0.3
    if re.search(r"\b(?:is|are|remains|seems)\s+(?:debatable|questionable|unclear|doubtful|arguable)\b|\bwhether\b.{0,80}\b(?:debatable|questionable|unclear|doubtful)\b", t):
        ps = ps * 0.2
    if re.search(r"\bwithout being\b|\bmore interested in\b|\bmight as well\b|\bso \w+\b.{0,20}\bthat\b", t):
        ps = ps * 0.4
    if re.search(r"\bmore\s+\w+\s+than\s+(?:\w+\s+){0,3}?(?:funny|hilarious|enjoyable|delightful|charming|wonderful|moving|touching|smart|witty|good|great|interesting|original|memorable|compelling|amusing|entertaining|fun|fresh)\b", t):
        ps = ps * 0.25
    if re.search(r"\bmore\s+(?:funny|hilarious|enjoyable|delightful|charming|wonderful|moving|touching|smart|witty|good|great|interesting|original|memorable|compelling|amusing|entertaining|fun|fresh|insightful)\s+than\s+(?:the\s+)?(?:execution|result|delivery|acting|script|plot|direction|story|premise|concept|ideas?|characters?)\b", t):
        ps = ps * 0.25
    if re.search(r"\bguilty\s+pleasure\b|\bnot\s+worth\s+(?:seeing|watching|a\s+look)\b", t):
        ps = ps * 0.2
    if re.search(r"\bfor\s+all\s+the\s+wrong\s+reasons\b", t):
        ps = ps * 0.25
    if re.search(r"\b(?:ever|never|hardly|not)\b(?:\W+\w+){0,5}\W+any\b(?:\W+\w+){0,3}\W+(?:insightful|compelling|interesting|original|funny|entertaining|moving|smart|witty)\b", t):
        ps = ps * 0.25
    if re.search(r"\bhowever\s+\w+ly\b", t):
        ps = ps * 0.5
    post = t[m:] if m > -1 else t
    if re.search(r"\b(?:never\s+(?:shakes?|escapes?|overcomes?|recovers?|manages?|rises?|quite)|fails?\s+to|falls?\s+(?:flat|short|apart)|runs?\s+out|wears?\s+(?:thin|out)|into\s+a\s+corner|loses?\s+(?:its\s+|his\s+|her\s+|their\s+)?(?:way|steam|focus|momentum)|not\s+enough)\b", post):
        ps = ps * 0.25
    if re.search(r"\bif\b[^.;!?]{0,60}\b(?:was|were|is|are)\s+as\s+\w+[^.;!?]{0,30}\bwould\b", t):
        ps = ps * 0.3
    if ps >= 1.0 and ps > ns * 1.5:
        return 1
    return -1

def lf_neg_lexicon_balance(text):
    import re
    t = " " + text.lower() + " "
    neg = ["bland","dull","dreary","forgettable","generic","tedious","lifeless","pointless","nonsense","mess","clich","predictable","uninspired","mediocre","stale","flat","derivative","contrived","lackluster","tepid","muddled","plodding","boring","lazy","shallow","sloppy","unfunny","embarrassing","unnecessary","forced","hollow","disappointing","tiresome","charmless","witless","miserable","overlong","schmaltzy","cheap","nothing new","nowhere"]
    pos = ["funny","hilarious","enjoyable","delightful","charming","wonderful","brilliant","smart","witty","moving","touching","beautiful","thrilling","riveting","absorbing","compelling","refreshing","superb","excellent","great","lovely","insightful","engaging","entertaining","amusing","intoxicating","exhilarating","heartwarming","pleasure","gem","marvelous","impressive"]
    m = -1
    for c in [" but "," however"," though"," yet "," although "," still "," unfortunately"]:
        i = t.rfind(c)
        if i > m:
            m = i
    NS = 0.0
    for w in neg:
        pat = re.escape(w) if " " in w else r"\b" + w
        for mm in re.finditer(pat, t):
            wd = 2.0 if mm.start() > m else 1.0
            if re.search(r"(?:very|utterly|so|such|completely|entirely|too|rather|quite|totally|spectacularly|resolutely|amazingly|mostly|largely|fairly|incredibly)\s+$", t[max(0, mm.start() - 14):mm.start()]):
                wd += 1.0
            NS += wd
    PS = 0.0
    for w in pos:
        for mm in re.finditer(r"\b" + w, t):
            PS += 2.0 if (m > -1 and mm.start() > m) else 1.0
    if re.search(r"(?:n't|not|never|no|hardly|barely|without)\s+(?:\w+\s+){0,2}?(?:funny|enjoyable|delightful|charming|wonderful|moving|touching|smart|witty|good|great|interesting|original|memorable|compelling|amusing|entertaining|fun)\b", t):
        NS += 2.0
    if NS >= 1.5 and NS > 0.75 * PS:
        return 0
    return -1

def lf_neg_negation_deflation(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:enjoyable|delightful|charming|wonderful|hilarious|superb|excellent|brilliant|masterpiece|gem|must-see)\b", t):
        return -1
    pats = [
        r"\bwithout being\b",
        r"\bmore interested in\b",
        r"\bmight (?:as well|just as well)\b",
        r"\bgoes nowhere\b",
        r"\bisn'?t\b.{0,30}\b(?:original|funny|interesting|good|new|any good)\b",
        r"\bwhat\b.{0,30}\bisn'?t\b",
        r"\bnot\b.{0,20}\b(?:funny|original|interesting|convincing|as good|enough)\b",
        r"\btoo (?:much|hard|long|late|familiar|safe|easy)\b",
        r"\bthe (?:only )?problem (?:is|with)\b",
        r"\bnever\b.{0,25}\b(?:quite|really|truly)\b",
        r"\bno (?:more|better|different) than\b",
        r"\bdoes ?n'?t (?:work|add up|deliver|hold)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_pattern_endorsement(text):
    import re
    t = text.lower()
    pats = [
        r"\bone of the (?:best|greatest|finest|most \w+)\b",
        r"\beven (?:better|funnier|sharper|more enjoyable|more fun)\b",
        r"\bin its own right\b",
        r"\b(?:a )?must[- ]see\b",
        r"\bhighly recommend",
        r"\bdon'?t miss\b",
        r"\ba (?:real|genuine|true) (?:gem|treat|delight|pleasure)\b",
        r"\b(?:doesn'?t|does not) (?:transcend|just|merely)\b.{0,40}\b(?:embrac|energiz|lov)",
        r"\bsuccessfully\b",
        r"\bworks? (?:beautifully|wonderfully|perfectly|well)\b",
        r"\bstands? as one of\b",
        r"\ba joy to (?:watch|behold)\b",
    ]
    if re.search(r"\bnot (?:one of the|a must|worth|successfully)\b", t):
        return -1
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_pos_praise_tail(text):
    import re
    t = text.lower()
    pos = [r"\bcharming\b", r"\bdelightful\b", r"\bdelights?\b", r"\bdazzling\b", r"\bhilarious\b", r"\bfunny\b", r"\bwitty\b", r"\bclever\b", r"\bsmart\b", r"\bengaging\b", r"\bentertaining\b", r"\benjoyable\b", r"\bfun\b", r"\bmoving\b", r"\btouching\b", r"\bheartwarming\b", r"\bthrilling\b", r"\briveting\b", r"\bgripping\b", r"\bcompelling\b", r"\bsuperb\b", r"\bterrific\b", r"\bexcellent\b", r"\bwonderful\b", r"\bgreat\b", r"\bbest\b", r"\bremarkable\b", r"\bbrilliant\b", r"\bmasterful\b", r"\bmasterpiece\b", r"\bimpressive\b", r"\brefreshing\b", r"\blovely\b", r"\bpleasant\b", r"\bsatisfying\b", r"\bspirited\b", r"\bmust-see\b", r"\bworth (seeing|watching|a look)\b", r"\brecommend\b"]
    neg = [r"\bdull\b", r"\bboring\b", r"\bflat\b", r"\bstale\b", r"\btedious\b", r"\bslow\b", r"\bmess\b", r"\bmessy\b", r"\bweak\b", r"\bforgettable\b", r"\buninspired\b", r"\bdisappointing\b", r"\bdisappointment\b", r"\bfails?\b", r"\bwaste\b", r"\bwasted\b", r"\bpointless\b", r"\bcontrived\b", r"\bpredictable\b", r"\bcliche\b", r"\bcliched\b", r"\bwooden\b", r"\bstiff\b", r"\bmediocre\b", r"\bannoying\b", r"\bobnoxious\b", r"\birritating\b", r"\boffensive\b", r"\bshallow\b", r"\bglib\b"]
    cut = -1
    for w in [" but ", " however", ", though", " though ", " although", " yet "]:
        idx = t.rfind(w)
        if idx > cut:
            cut = idx
    if cut == -1:
        cut = int(len(t) * 0.65)
    guard = r"\b(not|never|no|hardly|without|isn'?t|aren'?t|wasn'?t|doesn'?t|don'?t|can'?t|won'?t)(\s+\w+){0,3}\s*$"
    mild = r"\b(mildly|faintly|somewhat|barely|hardly|only|just|moderately|fairly|rather)\b"
    ps = 0
    for p in pos:
        for m in re.finditer(p, t):
            start = m.start()
            pre = t[max(0, start - 28):start]
            pre_long = t[max(0, start - 60):start]
            post = t[m.end():min(len(t), m.end() + 50)]
            if start > 0 and t[start - 1] == "-":
                continue
            if re.search(guard, pre):
                continue
            if re.search(mild + r"(?:\W+\w+){0,2}\W*$", pre_long):
                continue
            if re.search(r"\bif\b(?:\W+\w+){0,8}\W*$", pre_long):
                continue
            if re.search(r"\btoo\b.{0,50}\bto\b.{0,30}$", pre_long):
                continue
            if re.search(r"\bmore\s+\w+\s+than(?:\W+\w+){0,3}\W*$", pre):
                continue
            if re.search(r"\bmore\s+interested\s+in\s*$", pre):
                continue
            if re.search(r"^\s*(?:itself|themselves)\b", post):
                continue
            if re.search(r"^\s*than\s+(?:the\s+)?(?:execution|result|delivery|acting|script|plot|direction|story|premise|concept|ideas?|characters?)\b", post):
                continue
            if re.search(r"^\s*(?:and|but)\s+(?:also\s+)?(?:irritating|annoying|dull|boring|offensive|predictable|contrived|tedious|flawed|uneven|shallow|glib)\b", post):
                continue
            ps += 2 if start >= cut else 1
    ns = 0
    for p in neg:
        for m in re.finditer(p, t):
            start = m.start()
            pre = t[max(0, start - 28):start]
            if start > 0 and t[start - 1] == "-":
                continue
            if re.search(guard, pre):
                continue
            ns += 2 if start >= cut else 1
    if ps >= 2 and ps > ns:
        return 1
    if len(t) <= 80 and ps >= 1 and ns == 0 and not re.search(r"\b(but|though|however|unfortunately|not|never|no|isn'?t|aren'?t|wasn'?t|doesn'?t|don'?t|can'?t|won'?t|mildly|somewhat|fairly|rather)\b", t):
        return 1
    return ABSTAIN

def lf_new_pos_craft_praise(text):
    import re
    t = text.lower()
    craft = [r"\bskilled actors?\b", r"\bspot on\b", r"\bclever (script|writing|dialogue)\b", r"\bsmart (script|writing|dialogue)\b", r"\bwell[ -](acted|written|crafted|made|directed|paced)\b", r"\bbeautifully (shot|made|crafted|filmed|directed)\b", r"\b(strong|great|superb|excellent|wonderful|best|fine|terrific) (performance|performances|acting|cast|script|directing|direction)\b", r"\b(performance|performances|acting|cast) (is|are|was|were) (strong|great|superb|excellent|wonderful|terrific|spot on|first-rate)\b", r"\b(dazzle|dazzles|dazzling)\b", r"\b(delight|delights)\b", r"\bworks? (beautifully|wonderfully|well)\b", r"\bbrings? .{0,25} to life\b", r"\bfirst-rate\b", r"\btop-notch\b", r"\bmasterful\b", r"\btour de force\b", r"\ba triumph\b", r"\blifts? (the film|it|this|the movie) (high )?above\b"]
    neg_words = [r"\bweak\b", r"\bdull\b", r"\bboring\b", r"\bflat\b", r"\bwooden\b", r"\bstiff\b", r"\bmiscast\b", r"\bwasted\b", r"\bmess\b", r"\bfails?\b", r"\buninspired\b", r"\bforgettable\b", r"\bdisappointing\b", r"\bdisappointment\b"]
    guard = r"\b(not|never|no|hardly|without|isn'?t|aren'?t|wasn'?t|doesn'?t|don'?t|can'?t|won'?t)(\s+\w+){0,2}\s+$"
    hits = 0
    for p in craft:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 18):m.start()]
            if re.search(guard, pre):
                continue
            hits += 1
    neg_hits = 0
    for p in neg_words:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 18):m.start()]
            if re.search(guard, pre):
                continue
            neg_hits += 1
    if hits >= 1 and hits > neg_hits:
        return 1
    return -1

def lf_new_neg_faint_contrast(text):
    import re
    t = text.lower()
    explicit = r"\bwishy-washy\b|\bi doubt\b|\bisn'?t (one|a single) (moment|scene|second)\b|\bnever (surprises|delights|engages|excites|moves|inspires)\b|\bwithout being (fun|funny|entertaining|engaging|interesting|moving|compelling|enjoyable)\b|\bat best\b|\bnothing more than\b|\blittle more than\b|\bunlikely to (inspire|please|appeal|delight|satisfy|win)\b"
    if re.search(explicit, t):
        return 0
    faint = [r"\bacceptable\b", r"\bwatchable\b", r"\bpassable\b", r"\bserviceable\b", r"\btolerable\b", r"\bdecent\b", r"\bcompetent\b", r"\badequate\b", r"\bamiable\b", r"\bmildly\b", r"\bso-so\b", r"\blukewarm\b", r"\bfleetingly\b", r"\bplayful\b"]
    limit = [r"\bunlikely\b", r"\bnothing\b", r"\bnever\b", r"\bwithout\b", r"\bhardly\b", r"\bfails?\b", r"\blacks?\b", r"\bmissing\b", r"\bweak\b", r"\bmediocre\b", r"\bmediocrity\b", r"\bmess\b", r"\bmishmash\b", r"\bgeneric\b", r"\bflat\b", r"\bdull\b", r"\bboring\b", r"\bpredictable\b", r"\bcontrived\b", r"\buninspired\b", r"\bdisappointing\b", r"\bdisappointment\b", r"\bforgettable\b"]
    has_faint = any(re.search(p, t) for p in faint)
    neg_hits = 0
    for p in limit:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(r"\b(not|never|no|hardly|without|doesn'?t|isn'?t)(\s+\w+){0,2}\s+$", pre):
                continue
            neg_hits += 1
    if has_faint and neg_hits >= 2:
        return 0
    if has_faint and neg_hits >= 1 and re.search(r"\b(but|though|however|yet|unfortunately)\b", t):
        return 0
    return -1

def lf_new_neg_craft_fail(text):
    import re
    t = text.lower()
    if re.search(r"\bfails? to disappoint\b", t):
        return -1
    neg_pats = [r"\bfails?\b", r"\bfailed\b", r"\bfalls? flat\b", r"\bfalls? short\b", r"\bmisses the mark\b", r"\bcomes up short\b", r"\bwears thin\b", r"\bruns out of steam\b", r"\bloses its way\b", r"\bwasted?\b", r"\bwaste of\b", r"\buninspired\b", r"\bforgettable\b", r"\blifeless\b", r"\bmisguided\b", r"\bderivative\b", r"\bpointless\b", r"\bcontrived\b", r"\bincoherent\b", r"\bsloppy\b", r"\bshallow\b", r"\btedious\b", r"\bplodding\b", r"\bstale\b", r"\bformulaic\b", r"\bpredictable\b", r"\bclumsy\b", r"\bamateurish\b"]
    pos_pats = [r"\bbest\b", r"\bgreat\b", r"\bexcellent\b", r"\bsuperb\b", r"\bterrific\b", r"\bwonderful\b", r"\bmasterpiece\b", r"\bbrilliant\b", r"\bremarkable\b", r"\bcompelling\b", r"\bdelightful\b", r"\bcharming\b", r"\bhilarious\b", r"\bmoving\b", r"\briveting\b", r"\bdazzling\b", r"\btriumph\b"]
    guard = r"\b(not|never|no|hardly|without|isn'?t|aren'?t|wasn'?t|doesn'?t|don'?t|can'?t|won'?t)(\s+\w+){0,2}\s+$"
    neg_hits = 0
    for p in neg_pats:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(guard, pre):
                continue
            neg_hits += 1
    pos_hits = 0
    for p in pos_pats:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 14):m.start()]
            if re.search(guard, pre):
                continue
            pos_hits += 1
    if neg_hits >= 2 and pos_hits <= 1:
        return 0
    if neg_hits >= 1 and pos_hits == 0 and re.search(r"\b(but|however|though|unfortunately|yet)\b", t):
        return 0
    return -1



def lf_new_neg_sarcasm_mock(text):
    import re
    t = text.lower()
    pats = [
        r"\bas\s+(?:original|fresh|new|funny|scary|exciting|thrilling|clever|smart|entertaining|imaginative|surprising)\s+as\b",
        r"\babout\s+as\s+(?:original|fresh|new|funny|scary|exciting|thrilling|clever|smart|entertaining|imaginative|surprising)\s+as\b",
        r"\bbeen\s+there\s*,?\s*done\s+that\b",
        r"\byet\s+another\s+(?:dumb|silly|boring|generic|formulaic|predictable|unnecessary|forgettable|stale|cheap|lazy)\b",
        r"\bone\s+more\s+(?:dumb|silly|boring|generic|formulaic|predictable|unnecessary|forgettable|stale|cheap|lazy)\b",
        r"\bcan\s+aspire\s+but\s+none\s+can\s+equal\b",
        r"\bthe\s+less\s+charitable\b",
        r"\bdoes\s+a\s+disservice\b",
        r"\binsult\s+to\s+(?:the\s+)?(?:audience|genre|intelligence|fans|culture)\b",
        r"\b(?:slight|dumb|cheap|tired|stale)\s+(?:and\s+\w+\s+)?(?:movie|comedy|thriller|sequel|retread|knock-?off)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_new_neg_limited_framing(text):
    import re
    t = text.lower()
    pos_guard = r"\b(?:good|great|best|excellent|wonderful|fine|enjoyable|funny|charming|beautiful|solid|smart|engaging|entertaining)\b"
    pats = [
        r"\blittle\s+more\s+than\b",
        r"\bno\s+more\s+than\b",
        r"(?<!never )\bfails?\s+to\b",
        r"\bnever\s+(?:quite\s+)?(?:manages?|gets?|rises?|reaches?|becomes?|delivers?)\b(?!\s+too\b)",
        r"\bdoesn'?t\s+(?:quite\s+)?(?:work|manage|succeed|deliver|reach|add\s+up)\b",
        r"\bdon'?t\s+(?:quite\s+)?(?:work|manage|succeed|deliver)\b",
        r"\bfalls?\s+flat\b",
        r"\bpushed\s+to\s+one\s+side\b",
        r"\bwastes?\s+(?:the|its|a|an|every|any)\b",
        r"\bwasted\s+(?:on|in|by)\b",
        r"\bonly\s+serves?\s+to\b",
        r"\bnot\s+(?:nearly|quite)\s+(?:as|enough)\b",
        r"\bwhat\s+could\s+have\s+been\b",
        r"\bwhat\s+should\s+have\s+been\b",
        r"\btoo\s+\w+\s+(?:to\s+be\s+)?(?:enjoyable|funny|interesting|engaging|watchable|coherent|convincing|memorable)\b",
        r"\bnever\s+becomes?\s+more\s+than\b",
        r"\bnothing\s+more\s+than\s+(?:a|an)\b",
        r"\b(?:no|without)\s+(?:real\s+)?(?:sense\s+of|attempt\s+at|reason\s+to|point)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    if re.search(r"\bfalls?\s+short\b", t) and not re.search(pos_guard, t):
        return 0
    return -1



def lf_new_pos_emotional_resonance(text):
    import re
    t = text.lower()
    pos = ['moving','touching','heartfelt','poignant','affecting','compassion','compassionate','warmth','warm','joy','joyful','pride','tender','tenderness','resonates','resonant','reverberates','shines','shine','revelation','intimate','intimacy','lyrical','beautiful','gorgeous','sublime','haunting','bittersweet','rueful','humane','uplifting','inspiring','charming','delightful','enchanting','alluring','recognizable','artistry','precision','powerful','soulful','endearing']
    neg = ['boring','dull','tedious','lifeless','stale','hollow','shallow','forgettable','bland','mediocre','pretentious','contrived','cold','empty','pointless','unfunny','misfire','disaster','failure','awful','terrible','painful','nasty','distasteful','stultifying','plodding','banal','trite','dreary','joyless']
    if re.search(r'\b(?:not|never|hardly|barely|isn.?t|is not|wasn.?t|was not|doesn.?t|does not|didn.?t|did not)\b(?:\s+\w+){0,2}\s+(?:moving|touching|heartfelt|poignant|affecting|warm|joy|beautiful|gorgeous|sublime|haunting|uplifting|inspiring|charming|delightful|alluring|endearing)\b', t):
        return -1
    n = len(t)
    tail = t[int(n * 0.6):] if n else ''
    p_all = sum(t.count(w) for w in pos)
    n_all = sum(t.count(w) for w in neg)
    p_tail = sum(tail.count(w) for w in pos)
    n_tail = sum(tail.count(w) for w in neg)
    score = p_all + p_tail - n_all - n_tail
    if p_all >= 1 and n_all == 0 and (p_tail >= 1 or p_all >= 2):
        return 1
    if p_all >= 2 and score >= 3:
        return 1
    return -1

def lf_new_neg_execution_failure(text):
    t = text.lower()
    neg = ['misfire','lifeless','stultifying','stultifies','aftertaste','missed opportunity','wasted','wastes','squanders','squandered','falls apart','falls flat','goes nowhere','not work','not quite work','stopped challenging','unmemorable','forgettable','tedious','plodding','dreary','joyless','witless','humorless','hollow','shallow','bland','mediocre','banal','trite','contrived','pretentious','incoherent','disjointed','unsatisfying','disappointing','disappointment','mess','disaster','failure','fails','failed','dull','stale','predictable','routine','generic','derivative']
    pos = ['masterpiece','triumph','brilliant','superb','terrific','wonderful','excellent','memorable','compelling','riveting','engrossing','moving','touching','funny','enjoyable','entertaining','delightful','charming','beautiful','gorgeous','stunning','remarkable','powerful','fresh','original','clever','smart','intelligent','poignant','heartfelt','uplifting','inspiring','best']
    n = sum(t.count(w) for w in neg)
    p = sum(t.count(w) for w in pos)
    if n == 0:
        return -1
    if p == 0:
        return 0
    return 0 if n > p else -1

def lf_new_pos_rave_superlative(text):
    import re
    t = text.lower()
    pos = ['masterpiece','masterwork','tour de force','triumph','revelation','gem','classic','must-see','unforgettable','breathtaking','stunning','exquisite','flawless','extraordinary','remarkable','brilliant','superb','terrific','wonderful','magnificent','marvelous','phenomenal','rapturous','alluring','mesmerizing','riveting','engrossing','spellbinding','dazzling','fantastic','one of the best','one of the great','best film','best movie']
    neg = ['boring','dull','tedious','mess','disaster','failure','misfire','awful','terrible','horrible','worst','waste','lifeless','stale','forgettable','bland','mediocre','pretentious','contrived','pointless','unfunny','dreary','plodding','banal','trite']
    if re.search(r'\b(?:not|never|no|hardly|barely|far from|anything but)\b(?:\s+\w+){0,3}\s+(?:a\s+)?(?:masterpiece|masterwork|tour de force|triumph|revelation|gem|classic|must-see|unforgettable|breathtaking|stunning|exquisite|flawless|extraordinary|remarkable|brilliant|superb|terrific|wonderful|magnificent|marvelous|phenomenal|rapturous|alluring|mesmerizing|riveting|engrossing|spellbinding|dazzling)\b', t):
        return -1
    p = sum(t.count(w) for w in pos)
    n = sum(t.count(w) for w in neg)
    if p >= 1 and n == 0:
        return 1
    if p >= 2 and p > n:
        return 1
    return -1

def lf_new_neg_lesser_retread(text):
    import re
    t = text.lower()
    if re.search(r'not as .{0,30} as .{0,40}but what is', t):
        return -1
    pat = r'\b(?:pales? (?:in comparison|next to|beside|when compared)|inferior (?:to|version|remake|sequel)|lesser (?:film|movie|effort|version|sequel)|not as (?:good|entertaining|funny|engaging|compelling|interesting|original|fresh|smart|moving) as|doesn.?t (?:live up|measure up|reach)|does not (?:live up|measure up|reach)|falls? short of|never reaches? (?:the |its )?(?:level|heights|potential)|already seen (?:that|this)|seen (?:it|that|this) before|recycled|retread|rehash|derivative|unoriginal|nothing (?:new|fresh)|not (?:a )?(?:fresh|new|original) idea|everything that was right .{0,40} wrong|wears? (?:thin|out its welcome)|been there,? done that|measured against)\b'
    return 0 if re.search(pat, t) else -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_neg_negation_deflation, lf_pos_pattern_endorsement, lf_new_pos_praise_tail, lf_new_pos_craft_praise, lf_new_neg_faint_contrast, lf_new_neg_craft_fail, lf_new_neg_sarcasm_mock, lf_new_neg_limited_framing, lf_new_pos_emotional_resonance, lf_new_neg_execution_failure, lf_new_pos_rave_superlative, lf_new_neg_lesser_retread]
