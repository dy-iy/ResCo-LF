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
    strong = r"\b(?:dreadful|lousy|disappointing|waste of (?:time|talent|potential)|a mess|total mess)\b"
    if re.search(strong, text):
        if not re.search(r"\b(?:not(?!\s+only)|never|hardly|isn't|is not|wasn't|was not|no)\b(?:\s+\w+){0,2}\s+(?:dreadful|lousy|disappointing|a mess|total mess)\b", text):
            return 0
    eval_nouns = r"(?:movie|film|script|screenplay|acting|direction|director|plot|story|dialogue|comedy|thriller|sequel|remake|mess|waste|idea|premise)"
    if re.search(r"\b(?:awful|terrible)\s+" + eval_nouns + r"\b", text):
        if not re.search(r"\b(?:not(?!\s+only)|never|hardly|isn't|is not|wasn't|was not|no)\b(?:\s+\w+){0,2}\s+(?:awful|terrible)\b", text):
            return 0
    if re.search(r"\b(?:is|are|was|were|becomes?|feels?)\s+(?:really\s+|so\s+|quite\s+|very\s+)?(?:awful|terrible)\b", text):
        if not re.search(r"\b(?:not(?!\s+only)|never|hardly|isn't|is not|wasn't|was not|no)\b(?:\s+\w+){0,2}\s+(?:awful|terrible)\b", text):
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




def lf_positive_lexicon_balance(text):
    import re
    t = text.lower().replace("’", "'")
    pos_terms = ["good", "great", "best", "funny", "hilarious", "charming", "delightful", "engaging", "entertaining", "heartwarming", "beautifully", "admirable", "exceptional", "excellent", "superb", "wonderful", "brilliant", "masterpiece", "outstanding", "worth seeing", "worth watching", "works", "heart", "style", "offers", "enjoyable", "smart", "moving", "touching", "compelling", "love", "loved", "beautiful", "family", "world", "actors"]
    neg_terms = ["bad", "worst", "dull", "boring", "tedious", "stale", "predictable", "mess", "lousy", "awful", "terrible", "dreadful", "disappointing", "flat", "lifeless", "generic", "forgettable", "pretentious", "sloppy", "clumsy", "annoying", "laughable", "ridiculous", "contrived", "unfunny", "disjointed", "incoherent", "pointless", "slapdash", "poorly", "off-putting", "unconvincing", "waste", "fails", "falls short", "sinks"]
    if re.search(r"\b(?:not(?!\s+only)|isn't|is not|never|hardly|neither|nor|no)\b(?:\s+\w+){0,3}\s+(?:good|great|funny|charming|engaging|entertaining|delightful|hilarious|moving|touching|worth|best|beautiful|beautifully|enjoyable|smart|compelling|admirable|exceptional|excellent|superb|wonderful|brilliant|masterpiece|outstanding)\b", t):
        return -1
    segs = re.split(r"\b(?:but|however|though|yet|unfortunately|alas|overall|ultimately)\b", t)
    pos_score = 0.0
    neg_score = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in pos_terms:
            pos_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
        for term in neg_terms:
            neg_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
    if pos_score >= 1.0 and pos_score > neg_score:
        return 1
    return -1

def lf_negative_lexicon_balance(text):
    import re
    t = text.lower().replace("’", "'")
    neg_terms = ["bad", "worst", "dull", "boring", "tedious", "stale", "predictable", "mess", "messy", "lousy", "awful", "terrible", "dreadful", "disappointing", "flat", "lifeless", "generic", "forgettable", "pretentious", "sloppy", "clumsy", "annoying", "laughable", "ridiculous", "contrived", "unfunny", "disjointed", "incoherent", "pointless", "exasperating", "ludicrous", "slapdash", "poorly", "off-putting", "unconvincing", "waste of time", "fails to", "falls short", "sinks the", "to forget", "doesn't work", "does not work", "no point", "isn't the actor", "not funny", "not good", "not worth"]
    pos_terms = ["good", "great", "best", "funny", "hilarious", "charming", "delightful", "engaging", "entertaining", "heartwarming", "beautifully", "admirable", "exceptional", "excellent", "superb", "wonderful", "brilliant", "masterpiece", "outstanding", "worth seeing", "works", "heart", "style", "offers", "enjoyable", "smart", "moving", "touching", "compelling", "love", "loved"]
    if re.search(r"\b(?:not(?!\s+only)|isn't|is not|never|hardly)\s+(?:\w+\s+){0,2}(?:bad|terrible|awful|boring|dull|disappointing)\b", t):
        return -1
    segs = re.split(r"\b(?:but|however|though|yet|unfortunately|alas|overall|ultimately)\b", t)
    neg_score = 0.0
    pos_score = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in neg_terms:
            neg_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
        for term in pos_terms:
            pos_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
    if neg_score >= 1.0 and neg_score > pos_score:
        return 0
    return -1

def lf_negative_too_more_contrast(text):
    import re
    t = text.lower().replace("’", "'")
    bad_adj = r"(?:dull|boring|slow|restrained|mercenary|obvious|pretentious|laborious|long|serious|solemn|silly|absurd|chaotic|frantic|busy|messy|complicated|predictable|clumsy|flat|stale|tedious|noisy|confused)"
    good_adj = r"(?:exciting|engaging|entertaining|funny|moving|involving|interesting|scary|romantic|charming|delightful|hilarious|compelling|smart|touching)"
    if re.search(r"\b(?:not(?!\s+only)|never|isn't|is not|hardly)\s+(?:\w+\s+){0,2}too\b", t):
        return -1
    if re.search(r"\btoo\s+(?:\w+\s+){0,3}" + bad_adj + r"\b", t):
        return 0
    if re.search(r"\bmore\s+(?:\w+\s+){0,2}" + bad_adj + r"\s+than\s+(?:\w+\s+){0,2}" + good_adj + r"\b", t):
        return 0
    if re.search(r"\bless\s+(?:\w+\s+){0,2}" + good_adj + r"\s+than\s+(?:\w+\s+){0,2}" + bad_adj + r"\b", t):
        return 0
    if re.search(r"\bneither\s+(?:\w+\s+){0,3}" + good_adj + r"\b", t):
        return 0
    return -1

def lf_negative_execution_failure(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:not(?!\s+only)|never|isn't|is not|hardly|no)\b(?:\s+\w+){0,2}\s+(?:off-putting|forgettable|unwatchable|unbearable|interminable|pretentious|slapdash|incoherent|disjointed|contrived|poorly executed|badly made)\b", t):
        return -1
    pats = [
        r"\b(?:poorly|badly|clumsily|woodenly)\s+(?:executed|made|directed|acted|written|constructed)\b",
        r"\b(?:off-putting|forgettable|unwatchable|unbearable|interminable|slapdash|incoherent|disjointed|contrived)\b",
        r"\b(?:a\s+)?(?:movie|film)\s+to\s+forget\b",
        r"\b(?:doesn't|does not|didn't|did not)\s+come\s+much\s+(?:lower|worse)\b",
        r"\b(?:isn't|is not|wasn't|was not)\s+(?:the|a)\s+(?:actor|actress|star|director)\s+(?:to|who|for)\b",
        r"\b(?:sink|sinks|sunk|sinking)\s+(?:the\s+)?(?:movie|film)\b",
        r"\b(?:waste|wastes)\s+of\s+(?:time|talent|potential)\b",
        r"\b(?:falls?|fell)\s+short\b",
        r"\b(?:no|not any)\s+(?:redeeming|saving)\s+(?:qualities|grace)\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_positive_lexicon_balance, lf_negative_lexicon_balance, lf_negative_too_more_contrast, lf_negative_execution_failure]
