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




def lf_pos_lexicon_praise(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ["admirable","exceptional","wonderful","delightful","charming","beautifully","superb","terrific","marvelous","hilarious","funny","moving","touching","poignant","gripping","compelling","engaging","inventive","clever","smart","heartwarming","sweet","sincere","honest","elegant","sharply","vivid","rich","fresh","refreshing","joy","joyous","exuberant","infectious","lovely","beautiful","memorable","worth","recommend","great","excellent","brilliant","powerful","uplifting","tender","authentic","assured","skillful","entertaining","enjoyable","fun","gorgeous","satisfying"]
    neg = ["dull","boring","tedious","bland","forgettable","mess","disaster","stupid","ridiculous","pretentious","shallow","hollow","sloppy","cliched","predictable","tiresome","poorly","weak","unfunny","overlong","lifeless","waste","annoying","insufferable","misguided","contrived","formulaic","tedium","laughable","stale","ugly","unpleasant","listless"]
    ps = 0
    ns = 0
    neg_clause = r"\b(?:not|no|never|isn't|wasn't|aren't|doesn't|don't|didn't|hardly|barely|scarcely|nor|neither|lacks?|lacking|without|can't|cannot|won't)\b"
    neg_prefix = r"\b(?:not|no|never|isn't|wasn't|aren't|doesn't|don't|didn't|hardly|barely|scarcely|nor|neither|without|lacks?|lacking|too|overly|excessively|more\s+\w+\s+than|rather\s+than)\s+(?:(?:a|an|any|really|that|particularly|quite|more|as|much|enough|too)\s+){0,3}$"
    hedge_prefix = r"\b(?:kind\s+of|sort\s+of|kinda|sorta|somewhat|slightly|a\s+bit|a\s+little)\s+$"
    ref_prefix = r"\b(?:homage\s+to|reminiscent\s+of|compared\s+to|inspired\s+by|better\s+than|than|unlike|named|called)\s+(?:\w+\s+){0,2}$"
    m0 = re.search(r"\b(?:but|however|though|although|yet|overall|ultimately|still)\b", t)
    segments = [t]
    if m0 is not None:
        segments.append(t[m0.end():])
    for seg in segments:
        for w in neg:
            ns += len(re.findall(r"\b" + re.escape(w) + r"\b", seg))
        for w in pos:
            for m in re.finditer(r"\b" + re.escape(w) + r"\b", seg):
                s = m.start()
                e = m.end()
                prefix = seg[max(0, s - 60):s]
                suffix = seg[e:]
                if re.search(neg_prefix, prefix) or re.search(hedge_prefix, prefix) or re.search(ref_prefix, prefix):
                    continue
                if re.match(r"\s+(?:though|although)\b", suffix) and re.search(r"\b(?:not|doesn't|don't|never|no|lacks?|fails?|little)\b", suffix):
                    continue
                if re.search(r"\bnot\s+enough\b", suffix):
                    continue
                left = 0
                for c in ".,;:!?()":
                    i = seg.rfind(c, 0, s)
                    if i > left:
                        left = i
                right = len(seg)
                for c in ".,;:!?()":
                    j = seg.find(c, e)
                    if j != -1 and j < right:
                        right = j
                if re.search(neg_clause, seg[left:right]):
                    continue
                ps += 1
    if ps >= 1 and ps - ns >= 1:
        return 1
    return -1

def lf_neg_lexicon_turn(text):
    import re
    t = text.lower()
    negs = ["dull","bland","tedious","boring","forgettable","waste","mess","disaster","stupid","ridiculous","ludicrous","absurd","preposterous","sloppy","shallow","hollow","pretentious","contrived","predictable","cliched","tiresome","plodding","laborious","exasperating","insufferable","lifeless","stale","cheesy","laughable","poorly","weak","unfunny","overlong","formulaic","uneven","misguided","incompetent","amateurish","wooden","annoying","tedium","unconvincing","uninvolving","dismal","dreary","listless","smug"]
    pos = ["good","great","funny","charming","delightful","moving","touching","hilarious","enjoyable","entertaining","sweet","warm","clever","smart","beautiful","lovely","effective","works","compelling","gripping","fresh","inventive","sincere","heart","admirable","exceptional","wonderful","pleasing","solid","best"]
    ns = 0
    ps = 0
    for w in negs:
        ns += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|overall|ultimately|still)\b", t)
    if m:
        tail = t[m.end():]
        for w in negs:
            ns += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
        for w in pos:
            ps += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    tail2 = t[int(len(t) * 0.65):]
    for w in negs:
        ns += len(re.findall(r"\b" + re.escape(w) + r"\b", tail2))
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", tail2))
    if re.search(r"\b(not|isn't|wasn't|never)\s+(really\s+|very\s+|that\s+)?(good|great|funny|fun|interesting|worth|convincing|effective)\b", t):
        ns += 2
        ps -= 1
    if ns >= 1 and ns - ps >= 1:
        return 0
    return -1

def lf_neg_not_enough_pattern(text):
    import re
    t = text.lower()
    m = re.search(r"\b(not|isn't|is not|wasn't|aren't|are not|doesn't|does not|didn't|don't|never)\b[^.!?]{0,40}\b(funny|scary|work|works|fun|interesting|convincing|enough|good|worth|believable|charming|smart|exciting|compelling|fresh|original|actor|actress|material|script|story|plot|joke|laugh)\b", t)
    if m:
        if not re.search(r"\bnot (only|just|merely)\b[^.]{0,20}(funny|fun|good)", t):
            return 0
    if re.search(r"\b(isn't|aren't|wasn't|weren't)\s+(the|a|an)\s+(actor|actress|star|comic|equal)\b", t):
        return 0
    if re.search(r"\bno (laughs|jokes|fun|spark|chemistry|surprises|energy|bite)\b", t):
        return 0
    return -1

def lf_neg_shortfall_pattern(text):
    import re
    t = text.lower()
    pats = [
        r"\btoo (much|many|long|slow|often|familiar|little)\b",
        r"\bnever (quite )?(comes together|gels|works|gets there|takes off)\b",
        r"\bfalls (flat|short|apart)\b",
        r"\bcould(?:'ve| have) been\b",
        r"\b(what|there) (could|should) have been\b",
        r"\bnothing (new|more than|original|we haven't)\b",
        r"\bwaste of (time|talent|money|a promising|a great)\b",
        r"\bnot (nearly|quite|even) (as )?(good|funny|fun|scary|interesting|smart|enough)\b",
        r"\b(doesn't|does not|never) (quite )?(deliver|add up|amount to|live up|sustain)\b",
        r"\bhardly\b[^.]{0,20}\b(worth|funny|original|works?)\b",
        r"\bbarely\b[^.]{0,20}\b(works?|worth|funny|alive)\b",
        r"\btries (too|so) hard\b",
        r"\b(but|and) (not|never) (in a good way|funny|good)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_craft_verdict(text):
    import re
    t = text.lower()
    if re.search(r"\b(not|isn't|wasn't|never|hardly)\b[^.,;]{0,25}\b(well|superb|beautifully|admirable|exceptional|worth|recommend|gem|genuinely|brilliantly)\b", t):
        return -1
    pats = [
        r"\bactually has a (brain|heart|soul|point)\b",
        r"\bhas a (real )?(heart|soul|brain|point of view)\b",
        r"\breal (heart|soul|people|story|filmmaker|emotion|feeling)\b",
        r"\bwell (directed|acted|written|made|crafted|paced|played|observed|shot)\b",
        r"\b(admirable|exceptional|superb|superbly|beautifully|brilliantly|elegantly)\b",
        r"\bworth (seeing|watching|the (price|ticket|trip|time))\b",
        r"\b(must[- ]see|little gem|gem of a|small gem|a delight)\b",
        r"\b(highly|strongly) recommend",
        r"\b(makes|make) (it|this) (work|sing|shine)\b",
        r"\bworks (beautifully|wonderfully|superbly|well)\b",
        r"\bgenuinely (funny|moving|touching|affecting|surprising|sweet)\b",
        r"\binteresting (exercise|experiment|attempt|take|spin)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_pos_lexicon_endorsement(text):
    import re
    t = text.lower()
    pos = ['good','great','best','better','love','loved','enjoy','enjoyable','fun','funny','smart','touching','moving','beautiful','charming','delightful','satisfying','effective','memorable','rewarding','works','wonderful','excellent','superb','perceptive','good-natured','well-executed','well-crafted','well-made','gentle','rare','heart','style','world','family','cinema','offers','recommend','worth','must see','joy','perfectly']
    neg = ['bad','boring','dull','flat','stale','predictable','weak','lacks','fails','pointless','forgettable','tedious','contrived','clumsy','wooden','empty','tiresome','unfunny','overlong','disappointing','waste','sucks','worst','worse','lifeless','generic','shallow','hollow','bland','lame','stupid','ridiculous']
    score = 0
    hits = 0
    for w in pos:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        if c:
            score += c
            hits += c
    for w in neg:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        if c:
            score -= c
            hits += c
    end = t[int(len(t) * 0.6):]
    end_score = 0
    for w in pos:
        end_score += len(re.findall(r'\b' + re.escape(w) + r'\b', end))
    for w in neg:
        end_score -= len(re.findall(r'\b' + re.escape(w) + r'\b', end))
    total = score + end_score
    if hits >= 2 and total >= 2:
        return 1
    if total >= 3:
        return 1
    return -1

def lf_pos_quality_affirmation(text):
    import re
    t = text.lower()
    pats = [r'\ba (?:perceptive|good-natured|well-executed|well-crafted|well-made|charming|delightful|satisfying|smart|funny|touching|effective|enjoyable) (?:movie|film|thriller|spy-thriller|comedy|drama|story|ride|experience)\b', r'\b(?:best|one of the best) (?:film|movie|thrillers?|comedies|dramas) (?:in|of) (?:years|the year|the decade)\b', r'\b(?:significantly )?better than (?:its|the|most|many|other)\b', r'\brare to find\b', r'\bperfectly describes\b', r'\bworth (?:seeing|watching|your time|a look)\b', r'\bmust[- ]see\b', r'\bhighly recommend(?:ed)?\b', r'\bdon.?t miss\b', r'\ba (?:real )?joy\b', r'\bworks? (?:beautifully|wonderfully|perfectly|well)\b']
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_lexicon_weighted(text):
    import re
    t = text.lower()
    neg = ['bad','boring','dull','flat','stale','predictable','weak','lacks','fails','pointless','forgettable','tedious','contrived','clumsy','wooden','empty','tiresome','unfunny','overlong','disappointing','waste','sucks','worst','worse','lifeless','generic','cliche','shallow','hollow','bland','lame','stupid','ridiculous','exasperatingly','witless','shaky','uncertain','narrow','substandard','run-of-the-mill','dutiful','dreary']
    pos = ['good','great','best','better','love','loved','enjoy','enjoyable','fun','funny','smart','touching','moving','beautiful','charming','delightful','satisfying','effective','memorable','rewarding','works','wonderful','excellent','superb','fine','nice','well','perfectly','rare']
    score = 0
    hits = 0
    for w in neg:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        if c:
            score -= c
            hits += c
    for w in pos:
        c = len(re.findall(r'\b' + re.escape(w) + r'\b', t))
        if c:
            score += c
            hits += c
    end = t[int(len(t) * 0.65):]
    end_score = 0
    for w in neg:
        end_score -= len(re.findall(r'\b' + re.escape(w) + r'\b', end))
    for w in pos:
        end_score += len(re.findall(r'\b' + re.escape(w) + r'\b', end))
    total = score + end_score
    if hits >= 2 and total <= -2:
        return 0
    if total <= -3:
        return 0
    return -1

def lf_neg_end_verdict(text):
    import re
    t = text.lower()
    pats = [r'\bnot worth (seeing|watching|your time|the (ticket|price|effort))\b', r'\bwaste of (time|a movie|film|money|talent)\b', r'\b(a )?movie to forget\b', r'\bfalls flat\b', r'\bnever quite (works|gels|comes together|succeeds|makes it)\b', r'\bdoesn.?t (work|deliver|add up|hold together)\b', r'\blittle more than\b', r'\btoo (long|slow|dull|tedious|predictable|flat)\b', r'\bhard to (care|watch|recommend|sit through|root for)\b', r'\bforgettable (film|movie|ride|experience)\b', r'\bdon.?t (bother|waste your time)\b']
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_praise, lf_neg_lexicon_turn, lf_neg_not_enough_pattern, lf_neg_shortfall_pattern, lf_pos_craft_verdict, lf_pos_lexicon_endorsement, lf_pos_quality_affirmation, lf_neg_lexicon_weighted, lf_neg_end_verdict]
