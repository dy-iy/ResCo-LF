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



def lf_neg_lexicon_balance_v2(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 12:
        return -1
    neg_cues = ["dull", "dullest", "boring", "bored", "bore", "tedious", "tedium", "lifeless", "flat", "stale", "predictable", "clumsy", "messy", "mess", "bland", "forgettable", "pointless", "shallow", "wooden", "bogus", "ludicrous", "absurd", "exasperating", "laborious", "tiresome", "muddled", "unfunny", "dreary", "contrived", "hollow", "waste", "wasted", "wastes", "disappointing", "disappointment", "overlong", "sloppy", "generic", "inert", "uninspired", "stiff", "cheap", "convoluted", "plodding", "turgid", "listless", "banal", "derivative", "bad", "worst", "awful", "terrible", "horrible", "weak", "poor", "cliche", "cliched", "fails", "failed", "failure", "bloated", "unwatchable", "insufferable", "laughable", "dumb"]
    pos_cues = ["fun", "funny", "hilarious", "delightful", "charming", "engaging", "compelling", "gorgeous", "beautiful", "beautifully", "smart", "clever", "moving", "touching", "thrilling", "witty", "vibrant", "fresh", "effective", "impressive", "absorbing", "enjoyable", "interesting", "rewarding", "inventive", "graceful", "exquisite", "spirited", "sprightly", "sweet", "vivid", "poignant", "gripping", "captivating", "rousing", "classy", "excellent", "wonderful", "terrific", "superb", "masterful", "assured", "deft", "winning", "endearing", "irresistible", "memorable", "recommended", "great", "enjoyed", "likable", "likeable", "appealing", "works"]
    tail_start = int(n * 0.62)
    m = re.search(r"\b(but|however|though|although|yet|unfortunately|sadly|overall|ultimately|still)\b", t)
    cpos = m.end() if m else -1
    neg_re = re.compile(r"\b(?:not|never|no|hardly|barely|isn't|wasn't|doesn't|don't|didn't|won't|can't|cannot)\b\s+(?:\w+\s+){0,2}$")
    neg_s = 0.0
    pos_s = 0.0
    for cues in (neg_cues, pos_cues):
        for w in cues:
            for mt in re.finditer(r"\b" + w + r"\b", t):
                wgt = 1.0
                if mt.start() >= tail_start:
                    wgt = wgt * 1.7
                if cpos >= 0 and mt.start() >= cpos:
                    wgt = wgt * 1.6
                pre = t[max(0, mt.start() - 20):mt.start()]
                negated = neg_re.search(pre) is not None
                if cues is neg_cues:
                    if negated:
                        pos_s += wgt
                    else:
                        neg_s += wgt
                else:
                    if negated:
                        neg_s += wgt
                    else:
                        pos_s += wgt
    if neg_s + pos_s == 0.0:
        return -1
    if neg_s >= 1.5 * pos_s and neg_s >= 1.6:
        return 0
    return -1



def lf_neg_deficiency_lexicon(text):
    import re
    t = text.lower()
    neg = ["dull","tedious","slow","boring","predictable","shallow","flat","bland","tiresome","weak","strained","contrived","formulaic","lifeless","forgettable","disappointing","mediocre","uneven","thin","empty","pointless","stale","clumsy","muddled","plodding","uninspired","generic","superficial","overlong","draggy","messy","incoherent","unconvincing","wooden","hollow","dreary","silly","lame","choppy","underwritten","overwrought","bad"]
    pos = ["fun","engaging","charming","compelling","moving","touching","warm","witty","clever","smart","beautiful","gorgeous","stunning","riveting","gripping","hilarious","delightful","brilliant","superb","wonderful","captivating","absorbing","enjoyable","entertaining","refreshing","impressive","remarkable","satisfying","rewarding","masterful","memorable","tender","vibrant","elegant","insightful","honest","authentic","lovely"]
    neg_hits = sum(1 for w in neg if re.search(r'\b'+re.escape(w)+r'\b', t))
    pos_hits = sum(1 for w in pos if re.search(r'\b'+re.escape(w)+r'\b', t))
    m = re.search(r'\b(but|however|unfortunately|though|although|overall|still|yet)\b', t)
    tail = t[m.start():] if m else (t[-int(len(t)*0.35):] if len(t) > 10 else t)
    neg_tail = sum(1 for w in neg if re.search(r'\b'+re.escape(w)+r'\b', tail))
    pos_tail = sum(1 for w in pos if re.search(r'\b'+re.escape(w)+r'\b', tail))
    score = (neg_hits + 1.5 * neg_tail) - (pos_hits + 1.5 * pos_tail)
    if score >= 2 and neg_hits >= 1:
        return 0
    if score <= -2 and pos_hits >= 1:
        return 1
    return -1



def lf_neg_hollow_craft(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:hollow|lifeless|plodding|mirthless|inept|ham-?fisted|heavy-?handed|self-?indulgent|pretentious|portentous|pompous|smug|condescending|soporific|stupefying|stuporously|listless|bloodless|soulless|witless|turgid|dreadful|atrocious|execrable|embarrassing|trite|banal|vapid|insipid|cloying|saccharine|sappy|maudlin|wooden)\b", t):
        return 0
    if re.search(r"\b(?:mired|wallows?|drowns?|sinks?|slathered|buried|gives? way to|dripping with)\b[^.]{0,25}\b(?:sentimentality|contrivance|formula|stereotype|convention|pathos)\b", t):
        return 0
    if re.search(r"\b(?:too|overly|excessively|relentlessly|nauseatingly)\s+(?:sentimental|manipulative|melodramatic|preachy|serious|long|slow|sweet)\b", t):
        return 0
    return -1

LFS = [lf_positive_critical_praise, lf_positive_audience_appeal, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_pos_lexicon_balance, lf_neg_lexicon_balance_v2, lf_neg_deficiency_lexicon, lf_neg_hollow_craft]
