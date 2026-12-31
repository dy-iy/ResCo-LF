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
    t = text.lower().replace('’', chr(39))
    pos = ['good', 'great', 'wonderful', 'charming', 'funny', 'entertaining', 'enjoyable', 'engaging', 'compelling', 'moving', 'brilliant', 'superb', 'delightful', 'refreshing', 'impressive', 'solid', 'beautiful', 'exceptional', 'admirable', 'memorable', 'touching', 'hilarious', 'witty', 'insightful', 'fascinating', 'gorgeous', 'sparkling', 'masterpiece', 'heart', 'winning', 'uplifting', 'best', 'lovely', 'sharp', 'smart', 'inventive', 'original', 'powerful', 'vivid', 'rich']
    neg = ['dull', 'boring', 'tedious', 'bland', 'predictable', 'cliche', 'contrived', 'messy', 'disjointed', 'shallow', 'lifeless', 'plodding', 'unfunny', 'trite', 'derivative', 'pretentious', 'miscast', 'wooden', 'weak', 'annoying', 'overlong', 'incoherent', 'disappointing', 'wasted', 'fails', 'failure', 'stale', 'tiresome', 'forgettable', 'worst', 'cheap', 'junk', 'crap', 'insult', 'shame', 'mess', 'nonsense', 'oppressive', 'didactic']
    toks = re.findall(r"[a-z']+", t)
    negators = {'not', 'never', 'no', 'hardly', 'barely', "isn't", "aren't", "wasn't", "weren't", "couldn't", 'neither', 'nor', 'rarely'}
    hedges = {'reasonably', 'probably', 'somewhat', 'fairly', 'mildly', 'almost', 'partly', 'occasional', 'occasionally', 'handful', 'maybe', 'perhaps', 'seemingly', 'supposedly'}
    neg_phrases = ('at best', 'not worth', 'not much else', 'mixed bag', 'guilty pleasure')
    pos_set = set(pos)
    neg_set = set(neg)
    p = 0
    q = 0
    n = 0
    pos_hits = []
    for i, w in enumerate(toks):
        if w in pos_set:
            prev = toks[max(0, i - 4):i]
            if any(x in negators for x in prev):
                q += 1
            else:
                p += 1
                pos_hits.append(i)
        elif w in neg_set:
            prev = toks[max(0, i - 2):i]
            if any(x in negators for x in prev):
                continue
            else:
                n += 1
    weak = 0
    for i in pos_hits:
        prev = toks[max(0, i - 3):i]
        if any(x in hedges for x in prev):
            weak += 1
    phrase_hits = 0
    for ph in neg_phrases:
        if ph in t:
            phrase_hits += 1
    n += phrase_hits
    contrast = 0
    if 'but' in toks:
        bidx = toks.index('but')
        neg_after_nonneg = False
        for j, w in enumerate(toks):
            if j > bidx and w in neg_set:
                prev = toks[max(0, j - 2):j]
                if not any(x in negators for x in prev):
                    neg_after_nonneg = True
        if any(x in negators for x in toks[bidx + 1:]) and neg_after_nonneg and any(i < bidx for i in pos_hits):
            contrast = 1
            n += 1
    if p == 0:
        return -1
    score = p - n - q - weak
    if score >= 2 and p >= 2:
        return 1
    if score >= 1 and p >= 1 and n + q + weak + contrast == 0:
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



def lf_pos_craft_praise_lexicon(text):
    import re
    t = text.lower().replace('’', "'")
    pos = ('beautiful', 'beautifully', 'gorgeous', 'stunning', 'exquisite', 'remarkable', 'masterful', 'assured', 'graceful', 'delicate', 'tender', 'poignant', 'moving', 'touching', 'compelling', 'absorbing', 'gripping', 'riveting', 'hilarious', 'charming', 'delightful', 'enjoyable', 'satisfying', 'rewarding', 'insightful', 'intelligent', 'smart', 'sensitive', 'vivid', 'powerful', 'haunting', 'captivating', 'memorable', 'superb', 'excellent', 'wonderful', 'terrific', 'brilliant', 'refreshing', 'inventive', 'original', 'bold', 'daring', 'audacious', 'electric', 'seductive')
    neg = ('dull', 'boring', 'tedious', 'lifeless', 'stale', 'predictable', 'cliched', 'shallow', 'contrived', 'plodding', 'forgettable', 'pointless', 'unfunny', 'hollow', 'meandering', 'disappointing', 'wasted', 'tiresome', 'overlong', 'formulaic', 'bland', 'wooden', 'incoherent', 'muddled', 'bloated', 'dreary', 'lacks', 'weak', 'mess', 'disaster', 'terrible', 'awful', 'bad', 'worst', 'worse', 'empty', 'debatable', 'stymied', 'affectation', 'fail', 'fails', 'failed', 'failing', 'shame', 'junk', 'cheap', 'insult')
    toks = re.findall(r"[a-z']+", t)
    negators = {'not', 'never', 'no', 'hardly', 'barely', "isn't", "aren't", "wasn't", "weren't", "couldn't", 'neither', 'nor', 'rarely'}
    pos_set = set(pos)
    neg_set = set(neg)
    p = 0
    q = 0
    n = 0
    for i, w in enumerate(toks):
        if w in pos_set:
            prev = toks[max(0, i - 4):i]
            if any(x in negators for x in prev):
                q += 1
            else:
                p += 1
        elif w in neg_set:
            n += 1
    if p == 0:
        return -1
    score = p - n - q
    if score >= 1:
        return 1
    return -1

def lf_neg_short_dismissal(text):
    import re
    t = text.lower().strip()
    if len(t) > 85:
        return -1
    cues = ('forget', 'forgettable', 'boring', 'dull', 'tedious', 'waste', 'skip', 'avoid', 'bad', 'worse', 'worst', 'pointless', 'generic', 'cliche', 'cliched', 'lacks', 'nothing', 'mess', 'lame', 'flat', 'stale', 'weak', 'silly', 'stupid', 'trite', 'shallow', 'empty', 'hollow', 'excruciating', 'unbearable', 'stopped')
    hit = 0
    for w in cues:
        if re.search(r'\b' + w + r'\b', t):
            hit += 1
    if hit == 0:
        return -1
    pos = ('great', 'brilliant', 'excellent', 'fun', 'wonderful', 'hilarious', 'beautiful', 'lovely', 'enjoyable', 'charming', 'funny', 'sweet', 'delightful', 'good')
    for w in pos:
        if re.search(r'\b' + w + r'\b', t):
            return -1
    return 0

def lf_neg_quality_lexicon(text):
    import re
    t = text.lower()
    neg = ('dull', 'boring', 'tedious', 'lifeless', 'stale', 'predictable', 'cliched', 'shallow', 'contrived', 'plodding', 'forgettable', 'pointless', 'unfunny', 'hollow', 'meandering', 'disappointing', 'disappoints', 'wasted', 'tiresome', 'overlong', 'formulaic', 'bland', 'wooden', 'incoherent', 'muddled', 'bloated', 'dreary', 'amateurish', 'unremarkable', 'laborious')
    pos = ('brilliant', 'excellent', 'superb', 'terrific', 'gorgeous', 'hilarious', 'compelling', 'gripping', 'charming', 'delightful', 'enjoyable', 'memorable', 'captivating', 'wonderful', 'insightful', 'masterful', 'exquisite', 'touching', 'moving')
    n = 0
    for w in neg:
        n += len(re.findall(r'\b' + w + r'\b', t))
    if n == 0:
        return -1
    p = 0
    for w in pos:
        p += len(re.findall(r'\b' + w + r'\b', t))
    tail = t[(len(t) * 3) // 5:]
    nt = 0
    for w in neg:
        nt += len(re.findall(r'\b' + w + r'\b', tail))
    pt = 0
    for w in pos:
        pt += len(re.findall(r'\b' + w + r'\b', tail))
    score = (n - p) + 0.9 * (nt - pt)
    if score >= 1.0 and n >= p:
        return 0
    return -1



def lf_neg_mild_dismissive_lex(text):
    import re
    t = text.lower()
    neg_words = ['slight','thin','shallow','hollow','flat','bland','forgettable','predictable','formulaic','routine','generic','derivative','uneven','disjointed','muddled','sluggish','plodding','tedious','clumsy','heavy-handed','preachy','contrived','pointless','uninspired','mediocre','disappointing','lackluster','half-baked','rambling','meandering','superficial','trite','hackneyed','weak','lifeless','stiff','vague','shaky','uncertain','disposable']
    pos_words = ['charming','warm','funny','delightful','fresh','energetic','smart','clever','moving','satisfying','engaging','memorable','original','hilarious','enjoyable','fun','touching','heartfelt','inventive','lively']
    contrast = re.search(r"\b(but|however|yet|though|although|still|overall|ultimately)\b", t)
    neg_count = sum(1 for w in neg_words if re.search(r"\b" + w + r"\b", t))
    pos_count = sum(1 for w in pos_words if re.search(r"\b" + w + r"\b", t))
    if contrast:
        tail = t[contrast.end():]
        neg_count += sum(1 for w in neg_words if re.search(r"\b" + w + r"\b", tail))
        pos_count += sum(1 for w in pos_words if re.search(r"\b" + w + r"\b", tail))
    if neg_count >= 2 and neg_count >= pos_count + 1:
        return 0
    if neg_count >= 3 and pos_count == 0:
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance, lf_pos_acclaim_pattern, lf_pos_craft_praise_lexicon, lf_neg_short_dismissal, lf_neg_quality_lexicon, lf_neg_mild_dismissive_lex]
