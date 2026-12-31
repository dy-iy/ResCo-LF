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



def lf_pos_craft_affect_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"\bnot\s+(?:very\s+|really\s+|that\s+|entirely\s+|always\s+)?(?:good|great|funny|fun|interesting|compelling|smart|original|inventive|impressive|charming|worth|exciting|enjoyable|memorable|effective|fresh|clever|works?)\b", t):
        return -1
    pos_w = ["great","wonderful","brilliant","excellent","superb","fantastic","amazing","masterpiece","best","beautiful","beautifully","gorgeous","stunning","hilarious","charming","delightful","enjoyable","gripping","thrilling","riveting","engrossing","absorbing","compelling","powerful","affecting","touching","heartfelt","sincere","tender","sweet","honest","genuine","vivid","rich","elegant","craft","craftsmanship","assured","confident","skilful","skillful","skilfully","skillfully","original","inventive","imaginative","smart","witty","fresh","clever","bold","daring","audacious","fearless","provocative","unflinching","atmospheric","evocative","luminous","arresting","remarkable","impressive","memorable","charismatic","chemistry","crackles","oozes","electrifying","joy","pleasure","funny","thriller","cinema","easy to watch","easy to like"]
    neg_w = ["boring","dull","flat","stale","predictable","formulaic","generic","clumsy","contrived","shallow","empty","hollow","pointless","waste","wasted","lifeless","sloppy","plodding","tired","rehash","rehashes","uninspired","uninventive","unimaginative","slight","thin","weak","fails","lacks","lacking","silly","disappointing","disappointment","bland","forgettable","overlong","bogs down","amateurish","wooden","derivative","routine"]
    cut = int(len(t) * 0.6)
    head = t[:cut]
    tail = t[cut:]
    ph = 0
    th = 0
    for w in pos_w:
        pat = r"\b" + w.replace(" ", r"\s+") + r"\b"
        ph += len(re.findall(pat, head))
        th += len(re.findall(pat, tail))
    nh = 0
    nt = 0
    for w in neg_w:
        pat = r"\b" + w.replace(" ", r"\s+") + r"\b"
        nh += len(re.findall(pat, head))
        nt += len(re.findall(pat, tail))
    wk = 0
    for m in re.finditer(r"\bworks?\b", t):
        pre = t[max(0, m.start() - 12):m.start()]
        if not re.search(r"(?:not|never|n't|hardly|barely|no)\s*(?:\w+\s*)?$", pre):
            wk += 1
    pos_raw = ph + th + wk
    pos_score = ph + 2 * th + wk
    neg_score = nh + 2 * nt
    if pos_raw >= 2 and pos_score >= 2 * neg_score + 1:
        return 1
    return -1

def lf_neg_dismissive_structure(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:never|not|doesn't|does not|don't|didn't|without)\s+(?:\w+\s+){0,2}(?:rehash\w*|bogs? down|falls? flat|goes nowhere|lacks?)\b", t):
        return -1
    pats = (
        r"\bno life of its own\b",
        r"\bnothing new\b",
        r"\bnothing more than\b",
        r"\blittle more than\b",
        r"\bdoes(?:n't| not) amount to\b",
        r"\b(?:adds up to|amounts to) (?:little|nothing)\b",
        r"\b(?:goes|went) nowhere\b",
        r"\bnever (?:quite |fully |really )?comes? together\b",
        r"\bstopped challenging\b",
        r"\btoo busy .{0,45}? to (?:take|have|be|tell|show|create|find|make|let|offer|develop|deliver|give)\b",
        r"\brehash\w*\b",
        r"\bfalls? flat\b",
        r"\blacks? (?:the|any|a|much) (?:energy|life|spark|substance|depth|focus|coherence|story|plot|point|punch|bite|charm|heart|direction|originality|imagination)\b",
        r"\bleaves? (?:you|one|much|the audience|us) (?:cold|unmoved|unimpressed)\b",
        r"\b(?:isn't|wasn't) much (?:of )?(?:a|more|here|fun|there|to)\b",
        r"\bhasn't much\b",
        r"\bbogs down\b",
        r"\bwhat(?:'s| is) the point\b",
        r"\b(?:never|rarely) (?:engages|comes alive|takes off|rises above)\b",
        r"\bby[- ]the[- ]numbers\b",
        r"\bpaint[- ]by[- ]numbers\b",
        r"\bhas nothing (?:new )?to offer\b",
    )
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_pos_lingering_endorsement(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|isn't|wasn't|never|hardly|barely)\s+worth\b", t):
        return -1
    pats = (
        r"\bgets? to you\b",
        r"\bstays? with you\b",
        r"\b(?:sticks? with|lingers? with|resonates? with|haunts?) you\b",
        r"\b(?:stays?|lingers?|resonates?|remains?|echoes?) (?:long )?after\b",
        r"\bhard to (?:shake|forget|dislike|resist)\b",
        r"\bhard not to (?:like|love|admire|recommend)\b",
        r"\bthe more you\s*(?:think|watch|see|look)[^.]{0,60}?\bthe more you(?:'ll| will)?\s*(?:probably |really |actually |more )*(?:like|love|appreciate|enjoy|get|understand)\b",
        r"\bdeserves? (?:a look|a chance|to be seen|to be watched|your attention)\b",
        r"\bworth (?:a look|a watch|seeing|watching|checking|your time|the effort)\b",
        r"\b(?:don't|do not) miss\b",
        r"\bmust[- ]see\b",
        r"\b(?:shouldn't|should not|not to) be missed\b",
        r"\bhighly recommend\w*\b",
        r"\b(?:give|giving) (?:it|this|the film|the movie) (?:a look|a chance|a try|a shot)\b",
        r"\bone of the (?:year's )?(?:best|finest)\b",
    )
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_neg_derivative_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:not|isn't|wasn't|never)\s+(?:as\s+|that\s+|too\s+)?(?:bad|dull|boring|slight|thin|empty|shallow|predictable|forgettable|weak|flat|stale|generic|formulaic|bland)\b", t):
        return -1
    neg_w = ["slight","uninventive","uninspired","derivative","rehash","rehashes","rehashed","routine","formulaic","predictable","forgettable","generic","contrived","clumsy","sloppy","lifeless","shallow","empty","hollow","pointless","unimaginative","bland","stale","tired","flat","thin","waste","wasted","lacks","lacking","fails","boring","dull","silly","weak","disappointing","disappointment","limp","plodding","nothing new","by the numbers","paint by numbers","no spark","nothing special","overlong","bogs down","amateurish","wooden","muddled","incoherent","unfunny","fluff"]
    pos_w = ["great","wonderful","brilliant","beautiful","beautifully","best","love","loved","charming","hilarious","masterpiece","enjoyable","delightful","fascinating","compelling","powerful","gorgeous","stunning","smart","witty","inventive","original","rich","vivid","elegant","audacious","riveting","engrossing","affecting","heartfelt","tender","sweet","fresh","alive","joy","magical","excellent","superb","luminous","arresting","remarkable","impressive","solid","effective","memorable"]
    cut = int(len(t) * 0.6)
    head = t[:cut]
    tail = t[cut:]
    nh = 0
    nt = 0
    ph = 0
    pt = 0
    for w in neg_w:
        pat = r"\b" + w.replace(" ", r"\s+") + r"\b"
        nh += len(re.findall(pat, head))
        nt += len(re.findall(pat, tail))
    for w in pos_w:
        pat = r"\b" + w.replace(" ", r"\s+") + r"\b"
        ph += len(re.findall(pat, head))
        pt += len(re.findall(pat, tail))
    neg_raw = nh + nt
    neg_score = nh + 2 * nt
    pos_score = ph + 2 * pt
    if neg_raw >= 2 and neg_score >= 2 * pos_score + 1:
        return 0
    return -1

def lf_neg_concession_collapse(text):
    import re
    t = text.lower()
    if re.search(r"\bnot\s+(?:that\s+|very\s+|so\s+|really\s+)?(?:bad|boring|dull|slow|empty|shallow|predictable|forgettable|terrible)\b", t):
        return -1
    pos = r"\b(?:looks?|seems?|sounds?|is|are|was|were|starts?|begins?)\s+(?:like\s+)?(?:a\s+)?(?:good|great|nice|funny|fine|interesting|promising|amusing|charming|sweet|cute|pretty|decent|pleasant|enjoyable|appealing|talented|effective|clever)\b"
    neg = r"\b(?:empty|hollow|fluff|thin|flat|dull|shallow|lacks?|lacking|pointless|boring|predictable|forgettable|uninspired|uninventive|weak|waste|silly|clumsy|formulaic|generic|routine|derivative|disappointing|disappointment|isn't much|doesn't work|didn't work|hasn't much|doesn't amount|nothing more than|little more than|fails?)\b"
    if re.search(pos + r".{0,60}?\b(?:but|however|though|yet|unfortunately|although|except)\b.{0,50}?" + neg, t):
        return 0
    if re.search(r"\b(?:but|however|unfortunately|yet|instead)\b.{0,40}?\b(?:essentially empty|empty|hollow|nothing more than|little more than|no life of its own|hasn't much|isn't much|not much|fluff|pointless|has nothing|adds up to (?:little|nothing)|amounts to (?:little|nothing))\b", t):
        return 0
    return -1



def lf_pos_discourse_net_v3(text):
    import re
    t = text.lower()
    pos = ["best","good","great","wonderful","delightful","charming","captivating","compelling","engaging","remarkable","stunning","beautiful","smart","witty","hilarious","funny","touching","heartfelt","heartwarming","lovely","enjoyable","entertaining","refreshing","original","ambitious","interesting","superb","excellent","memorable","vibrant","lively","satisfying","worth","recommend","love","loved","joy","gem","triumph","masterpiece","unforgettable","riveting","affecting","brilliant","fascinating","inventive","uplifting","irresistible","well-crafted","well made","works","effective","successful","convincing","believable","tender","warm","spirited","sparkling","exhilarating","gripping","haunting","fun","favorite","winning","admirable","courageous"]
    neg = ["bad","worst","worse","boring","dull","bland","flat","lifeless","stale","weak","clumsy","contrived","predictable","formulaic","forgettable","uninspired","meandering","sluggish","muddled","incoherent","rambling","shallow","cheap","silly","lame","awful","terrible","pointless","waste","disappointing","overlong","dumb","stupid","unfunny","pretentious","sappy","mawkish","drab","tiresome","hollow","sloppy","shoddy","generic","unconvincing","laughable"]
    strong_pos = {"best","masterpiece","triumph","unforgettable","irresistible","stunning","brilliant","superb","excellent","wonderful","delightful","hilarious","gem","joy","love","loved","recommend","worth","heartwarming","riveting","uplifting"}
    chunks = re.split(r"\b(?:but|however|though|although|yet|unfortunately|overall)\b", t)
    total = len(chunks)
    pos_re = re.compile(r"\b(?:" + "|".join(pos) + r")\b")
    neg_re = re.compile(r"\b(?:" + "|".join(neg) + r")\b")
    flip_w = re.compile(r"(?:\bnot\b|\bcannot\b|\bnever\b|n't\b|anything but|far from)\s*(?:[a-z]+\s+){0,2}$")
    flip_i = re.compile(r"(?:\bno\b|hardly|barely)\s*$")
    excl = re.compile(r"(?:not|n't|never|no)\s+(?:only|just|less)\s+(?:than\s+)?$")
    pos_score = 0.0
    neg_score = 0.0
    strong_hit = False
    for i, ch in enumerate(chunks):
        w = 2.0 if (total > 1 and i == total - 1) else 1.0
        for m in pos_re.finditer(ch):
            pre = ch[max(0, m.start() - 18):m.start()]
            fl = (flip_w.search(pre) or flip_i.search(pre)) and not excl.search(pre)
            if fl:
                neg_score += w
            else:
                pos_score += w
                if m.group(0) in strong_pos:
                    strong_hit = True
        for m in neg_re.finditer(ch):
            pre = ch[max(0, m.start() - 18):m.start()]
            fl = (flip_w.search(pre) or flip_i.search(pre)) and not excl.search(pre)
            if fl:
                pos_score += w
            else:
                neg_score += w
    if pos_score - neg_score >= 2.0 and pos_score >= 1.5 * neg_score:
        return 1
    if strong_hit and neg_score == 0.0:
        return 1
    return -1

def lf_neg_discourse_net_v3(text):
    import re
    t = text.lower()
    neg = ["bad","worst","worse","boring","dull","bland","flat","lifeless","stale","weak","clumsy","contrived","predictable","formulaic","forgettable","uninspired","meandering","sluggish","muddled","incoherent","rambling","shallow","cheap","silly","lame","awful","terrible","pointless","waste","disappointing","overlong","dumb","stupid","unfunny","humorless","joyless","generic","hollow","pretentious","sloppy","shoddy","drab","tiresome","plodding","stilted","wooden","overwrought","superficial","mawkish","sappy","preachy","bloated","copout","letdown","disaster","abysmal","laughable","unconvincing"]
    pos = ["good","great","best","wonderful","delightful","charming","funny","hilarious","touching","heart","sweet","lovely","enjoyable","entertaining","smart","witty","compelling","engaging","captivating","beautiful","love","loved","worth","gem","joy","superb","excellent","remarkable","stunning","original","refreshing","satisfying","vibrant","lively","ambitious","interesting","fun","recommend","favorite","triumph","masterpiece","unforgettable","riveting"]
    strong_neg = {"worst","awful","terrible","abysmal","disaster","waste","lame","stupid","dumb","pointless","boring","dull","bland","unfunny"}
    chunks = re.split(r"\b(?:but|however|though|although|yet|unfortunately|overall)\b", t)
    total = len(chunks)
    neg_re = re.compile(r"\b(?:" + "|".join(neg) + r")\b")
    pos_re = re.compile(r"\b(?:" + "|".join(pos) + r")\b")
    flip_w = re.compile(r"(?:\bnot\b|\bcannot\b|\bnever\b|n't\b|anything but|far from)\s*(?:[a-z]+\s+){0,2}$")
    flip_i = re.compile(r"(?:\bno\b|hardly|barely)\s*$")
    excl = re.compile(r"(?:not|n't|never|no)\s+(?:only|just|less)\s+(?:than\s+)?$")
    neg_score = 0.0
    pos_score = 0.0
    strong_hit = False
    for i, ch in enumerate(chunks):
        w = 2.0 if (total > 1 and i == total - 1) else 1.0
        for m in neg_re.finditer(ch):
            pre = ch[max(0, m.start() - 18):m.start()]
            fl = (flip_w.search(pre) or flip_i.search(pre)) and not excl.search(pre)
            if fl:
                pos_score += w
            else:
                neg_score += w
                if m.group(0) in strong_neg:
                    strong_hit = True
        for m in pos_re.finditer(ch):
            pre = ch[max(0, m.start() - 18):m.start()]
            fl = (flip_w.search(pre) or flip_i.search(pre)) and not excl.search(pre)
            if fl:
                neg_score += w
            else:
                pos_score += w
    if neg_score - pos_score >= 2.0 and neg_score >= 1.5 * pos_score:
        return 0
    if strong_hit and pos_score == 0.0:
        return 0
    return -1

def lf_pos_recommend_imperative(text):
    import re
    t = text.lower()
    pats = [
        r"\bgo see (?:it|this|the film|the movie|them)?",
        r"check (?:it|this) out",
        r"(?:don't|do not) miss (?:it|this|the chance)",
        r"must[- ]see",
        r"a must (?:see|for)",
        r"(?:highly|strongly|definitely|wholeheartedly|easily) recommend",
        r"i (?:highly |strongly |wholeheartedly )?recommend",
        r"well worth (?:a look|seeing|watching|your time|checking out|the price)",
        r"worth (?:a look|checking out|your time|the ticket price|the trip)",
        r"one of the (?:best|finest|most (?:original|charming|enjoyable|satisfying|beautiful|interesting|ambitious|engaging|compelling|entertaining))",
        r"do yourself a favor",
        r"you(?:'ll| will) (?:love|enjoy|adore)",
        r"(?:got to|gotta|have to|have got to) love",
        r"who (?:doesn't|couldn't|wouldn't) love",
        r"a (?:real|true|genuine|little|small) (?:gem|joy|delight|treat|pleasure|find)",
        r"not to be missed",
        r"deserves (?:to be seen|a look|an audience|your attention|to be watched)",
        r"make (?:sure|a point) to (?:see|catch|watch)",
        r"(?:so glad|happy) i (?:saw|watched|caught)",
        r"recommend(?:ed)? (?:it|this) (?:highly|wholeheartedly|without reservation)",
        r"cannot recommend (?:it )?(?:enough|more highly|too highly)",
        r"two thumbs up",
        r"a winner",
        r"crowd[- ]pleaser",
        r"feel[- ]good (?:film|movie)",
        r"leaves you (?:smiling|feeling good|wanting more)",
        r"won't (?:be )?(?:disappoint|regret)",
        r"be glad (?:you|to)",
    ]
    guard = r"(?:\bnot\b|n't\b|\bnever\b|\bno\b|hardly|\bwithout\b)\s*(?:being\s+|really\s+|very\s+|that\s+)?$"
    hits = 0
    for p in pats:
        for m in re.finditer(p, t):
            pre = t[max(0, m.start() - 16):m.start()]
            if re.search(guard, pre):
                continue
            hits += 1
    if hits >= 1:
        return 1
    return -1

def lf_neg_negated_merit(text):
    import re
    t = text.lower()
    merit = ["good","great","funny","hilarious","interesting","entertaining","compelling","engaging","convincing","believable","original","clever","smart","witty","charming","enjoyable","satisfying","effective","successful","memorable","scary","frightening","thrilling","touching","heartfelt","fresh","inventive","watchable","worthwhile","redeeming","impressive","exciting","romantic"]
    neg_words = r"(?:not|never|isn't|wasn't|aren't|doesn't|don't|didn't|can't|cannot|hardly|barely)"
    alt = "|".join(merit)
    hits = 0
    for mw in merit:
        pat = r"\b" + neg_words + r"\b(?:\s+[a-z']+){0,3}\s+" + mw + r"\b"
        for m in re.finditer(pat, t):
            seg = m.group(0)
            if re.search(r"\b(?:only|just|merely|simply|less)\b", seg):
                continue
            pre = t[max(0, m.start() - 8):m.start()]
            if re.search(r"(?:\bnot\b|n't\b|\bnever\b|\bno\b)\s*$", pre):
                continue
            post = t[m.end():m.end() + 60]
            if re.search(r"\b(?:but|though|although|yet|however|still)\b", post) and re.search(r"\b(?:" + alt + r")\b", post):
                continue
            pre_ctx = t[max(0, m.start() - 25):m.start()]
            if re.search(r"\bif\b", pre_ctx) and re.search(r"\b(?:but|though|still|certainly|at least|however)\b", post):
                continue
            pre_short = t[max(0, m.start() - 20):m.start()]
            if re.search(r"\bbut\b", pre_short) and re.search(r"\b(?:" + alt + r")\b", pre_short):
                continue
            comp_window = t[max(0, m.start() - 2):m.end() + 8]
            if re.search(r"\b" + neg_words + r"\s+as\s+(?:\w+\s+){0,2}" + mw + r"\s+as\b", comp_window):
                continue
            hits += 1
    for p in [r"can't (?:really )?be called", r"cannot (?:really )?be called", r"never (?:really )?rises above", r"never (?:really )?amounts to more than", r"nothing (?:really )?(?:works|happens|lands)", r"doesn't (?:quite )?deliver", r"does not (?:quite )?deliver", r"fails to (?:be|become|ring true)", r"never (?:really )?gets (?:off the ground|started)", r"isn't (?:really )?(?:about|saying) (?:much|anything)"]:
        if re.search(p, t):
            hits += 1
    if hits >= 1:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_praise, lf_neg_lexicon_turn, lf_neg_not_enough_pattern, lf_neg_shortfall_pattern, lf_pos_craft_verdict, lf_pos_lexicon_endorsement, lf_pos_quality_affirmation, lf_neg_lexicon_weighted, lf_neg_end_verdict, lf_pos_craft_affect_lexicon, lf_neg_dismissive_structure, lf_pos_lingering_endorsement, lf_neg_derivative_lexicon, lf_neg_concession_collapse, lf_pos_discourse_net_v3, lf_neg_discourse_net_v3, lf_pos_recommend_imperative, lf_neg_negated_merit]
