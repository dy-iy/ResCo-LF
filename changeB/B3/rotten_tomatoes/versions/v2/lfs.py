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

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern]
