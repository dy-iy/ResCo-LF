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
    t = text.lower()
    pos = ["admirable","exceptional","wonderful","delightful","charming","beautifully","superb","terrific","marvelous","hilarious","funny","moving","touching","poignant","gripping","compelling","engaging","inventive","clever","smart","heartwarming","sweet","sincere","honest","elegant","sharply","vivid","rich","fresh","refreshing","joy","joyous","exuberant","infectious","lovely","beautiful","memorable","worth","recommend","great","excellent","brilliant","powerful","uplifting","tender","authentic","assured","skillful","entertaining","enjoyable","fun","gorgeous","satisfying"]
    neg = ["dull","boring","tedious","bland","forgettable","mess","disaster","stupid","ridiculous","pretentious","shallow","hollow","sloppy","cliched","predictable","tiresome","poorly","weak","unfunny","overlong","lifeless","waste","annoying","insufferable","misguided","contrived","formulaic","tedium","laughable","stale","ugly","unpleasant","listless"]
    ps = 0
    ns = 0
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    for w in neg:
        ns += len(re.findall(r"\b" + re.escape(w) + r"\b", t))
    m = re.search(r"\b(but|however|though|although|yet|overall|ultimately|still)\b", t)
    if m:
        tail = t[m.end():]
        for w in pos:
            ps += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
        for w in neg:
            ns += len(re.findall(r"\b" + re.escape(w) + r"\b", tail))
    tail2 = t[int(len(t) * 0.65):]
    for w in pos:
        ps += len(re.findall(r"\b" + re.escape(w) + r"\b", tail2))
    for w in neg:
        ns += len(re.findall(r"\b" + re.escape(w) + r"\b", tail2))
    if re.search(r"\b(not|isn't|wasn't|never)\s+(really\s+|very\s+|that\s+)?(good|great|funny|fun|worth|interesting|moving|charming|effective)\b", t):
        ps -= 2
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

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_praise, lf_neg_lexicon_turn, lf_neg_not_enough_pattern, lf_neg_shortfall_pattern, lf_pos_craft_verdict]
