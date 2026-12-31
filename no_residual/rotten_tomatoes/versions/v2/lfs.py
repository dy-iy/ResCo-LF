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
    neg = ["bland","dull","dreary","forgettable","generic","tedious","lifeless","pointless","nonsense","mess","clich","predictable","uninspired","mediocre","stale","flat","derivative","contrived","lackluster","tepid","muddled","plodding","boring","lazy","shallow","sloppy","unfunny","embarrassing","unnecessary","forced","hollow","disappointing","tiresome","charmless","witless","miserable"]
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
    if re.search(r"(?:n't|not|never|hardly|barely|no)\s+(?:\w+\s+){0,2}?(?:funny|hilarious|enjoyable|delightful|charming|wonderful|moving|touching|smart|witty|good|great|interesting|original|memorable|compelling|amusing|entertaining|fun)\b", t):
        ps = ps * 0.3
    if re.search(r"\bwithout being\b|\bmore interested in\b|\bmight as well\b|\bso \w+\b.{0,20}\bthat\b", t):
        ps = ps * 0.4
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

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_neg_negation_deflation, lf_pos_pattern_endorsement]
