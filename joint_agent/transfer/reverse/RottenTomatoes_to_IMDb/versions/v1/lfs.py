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
    text = text.lower().replace('’', "'")
    pattern = r"\b((?:not|hardly|isn't|never)(?:\s+\w+){0,2}\s+)?(?:worth (?:seeing|watching|a look)|must(?:\s*-?\s*|\s+)see|one of the (?:year's )?best)\b"
    if re.search(r"\b(?:almost|just barely|only)\s+worth (?:seeing|watching)\b", text):
        return -1
    if re.search(r"\bworth (?:seeing|watching)\s+because\b[^.]{0,40}\b(?:bad|terrible|so bad|laughable)\b", text):
        return -1
    for m in re.finditer(pattern, text):
        if m.group(1) is not None:
            continue
        after = text[m.end(): m.end()+160]
        if re.search(r"\b(?:sinks?|drops?|falls?|collapses?|descends?|turns? into|cliche|cliché|depression|bad|boring|dull|mess|disappointing|terrible|fails?|lacks?)\b", after):
            return -1
        before = text[max(0, m.start()-40):m.start()]
        if re.search(r"\b(?:though|although|if|but)\b", before) and re.search(r"\b(?:sinks?|bad|boring|dull|mess|disappointing|terrible|fails?|lacks?)\b", text[m.end():]):
            return -1
        return 1
    return -1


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



def lf_negative_craft_flaws(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:lacks?|lacking)\s+(?:\w+\s+){0,2}(?:substance|depth|focus|energy|coherence|originality|charm|humor|wit|soul|heart|spark|ideas?|characters?|plot|story|point)\b", t):
        return 0
    if re.search(r"\b(?:falls?\s+short|never\s+quite|doesn'?t\s+quite|fails?\s+to|not\s+quite\s+(?:there|work|works|enough|as\s+good)|too\s+(?:long|slow|thin|flat|many|much|late)|runs\s+too\s+long|overlong)\b", t):
        return 0
    if re.search(r"\b(?:script|screenplay|dialogue|acting|direction|plot|story|characters?|pacing|writing|narrative|premise|concept)\b[^.]{0,40}\b(?:weak|thin|flat|hollow|shallow|stale|clumsy|shaky|uncertain|sloppy|dull|boring|predictable|wooden|lifeless|incoherent|contrived|generic|forgettable|disjointed|frustrating|messy)\b", t):
        return 0
    if re.search(r"\bwaste\s+of\s+(?:time|money|talent|a\s+good\s+idea|potential)\b", t):
        return 0
    return ABSTAIN

def lf_negative_concessive_verdict(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    t = re.sub(r'--[^-]{0,60}--', ' ', t)
    t = re.sub(r'\bnot\s+(?:too\s+|that\s+|all\s+|entirely\s+|so\s+)?bad(?:\s+at\s+all)?\b', ' ', t)
    t = re.sub(r'\bfalls?\s+short\s+of\s+(?:its|his|her|their|the)?\s*(?:own\s+)?(?:aspiration|ambition|potential|goal|aim)s?\b', ' ', t)
    t = re.sub(r'\b(?:terrible|horrific|horrifying|tragic|dreadful|devastating|harrowing|shocking|brutal|grim|sad)\s+(?:events?|things?|days?|wars?|tragedy|tragedies|circumstances|history|times|atrocities|crimes|violence|acts)\b', ' ', t)
    t = re.sub(r'\b(?:tragic|terrible|horrific|devastating)?\s*waste\s+of\s+(?:life|lives|human\s+life)\b', ' ', t)
    if re.search(r'\b(?:not|isn.?t|never|hardly)\s+(?:\w+\s+){0,2}worth\s+(?:seeing|watching|it|your\s+time)\b', t):
        return 0
    if re.search(r'\bworth\s+(?:seeing|watching|taking|a\s+look|the\s+ticket)\b', t) and not re.search(r'\b(?:not|isn.?t|is\s+not|wasn.?t|never|hardly|barely)\s+(?:\w+\s+){0,2}worth\b', t):
        return -1
    if re.search(r'\b(?:highly\s+recommend|recommended|must[\s-]see)\b', t) and not re.search(r'\b(?:not|isn.?t|never|wouldn.?t|can.?t)\b(?:\s+\w+){0,3}\s*recommend', t):
        return -1
    pos_terms = ['good', 'great', 'best', 'funny', 'hilarious', 'charming', 'delightful', 'engaging', 'entertaining', 'heartwarming', 'beautifully', 'admirable', 'exceptional', 'excellent', 'superb', 'wonderful', 'brilliant', 'masterpiece', 'outstanding', 'worth seeing', 'enjoyable', 'smart', 'moving', 'touching', 'compelling', 'love', 'loved', 'beautiful', 'fun', 'works', 'warmth', 'diverting', 'fitting', 'memorable', 'powerful']
    neg_terms = ['bad', 'worst', 'dull', 'boring', 'stale', 'predictable', 'mess', 'lousy', 'terrible', 'dreadful', 'disappointing', 'flat', 'lifeless', 'generic', 'forgettable', 'pretentious', 'sloppy', 'clumsy', 'annoying', 'laughable', 'ridiculous', 'contrived', 'unfunny', 'disjointed', 'incoherent', 'pointless', 'slapdash', 'poorly', 'waste', 'fails', 'falls short', 'sinks', 'shaky', 'uncertain', 'lacks', 'lack', 'drivel', 'unwatchable', 'shame', 'exasperating', 'vile', 'ripoff', 'faltering', 'frustrating', 'sketchy', 'shallow', 'thin', 'slight', 'bland', 'tiresome']
    if re.search(r'\bwhat\b[^.]{0,50}\blacks?\s+in\b[^.]{0,60}\bmakes?\s+up\s+for\b', t):
        neg_terms = [w for w in neg_terms if w != 'lacks' and w != 'lack']
    neg_score = 0.0
    pos_score = 0.0
    negpat = r'\b(?:not|isn.?t|is\s+not|wasn.?t|was\s+not|weren.?t|never|hardly|barely|none|nor|neither|without)\b(?:\s+\w+){0,4}\s+(?:good|great|funny|charming|entertaining|engaging|delightful|worth|best|beautiful|enjoyable|smart|moving|touching|compelling|love|fun|wonderful|brilliant|excellent|superb|memorable|powerful)\b'
    if re.search(negpat, t):
        neg_score += 1.5
        t = re.sub(negpat, ' ', t)
    segs = re.split(r'\b(?:but|however|though|yet|alas|unfortunately|overall|ultimately|still)\b', t)
    for i, seg in enumerate(segs):
        w = 3.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in neg_terms:
            neg_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
        for term in pos_terms:
            pos_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
    if neg_score >= 1.0 and neg_score > pos_score + 0.5:
        return 0
    return -1

def lf_positive_emotional_resonance(text):
    import re
    t = text.lower().replace("’", "'")
    pos = ["warmth", "warm", "humor", "human", "honest", "tender", "heartfelt", "sincere", "emotional", "moving", "touching", "poignant", "captures", "captivating", "resonates", "resonant", "affecting", "uplifting", "inspiring", "delightful", "charming", "joy", "joyful", "memorable", "lovely", "gentle", "sweet", "intelligent", "smart", "witty", "insightful", "beautiful"]
    neg = ["dull", "boring", "tedious", "stale", "predictable", "mess", "awful", "terrible", "dreadful", "disappointing", "flat", "lifeless", "forgettable", "pretentious", "sloppy", "clumsy", "annoying", "ridiculous", "contrived", "unfunny", "disjointed", "incoherent", "pointless", "waste", "fails", "falls short", "shaky", "uncertain", "lacks", "vile", "ripoff", "unwatchable", "drivel", "silly", "shame", "exasperating"]
    if re.search(r"\b(?:not|isn't|never|hardly|barely|neither|nor|no)\b(?:\s+\w+){0,3}\s+(?:" + "|".join(pos) + r")\b", t):
        return ABSTAIN
    segs = re.split(r"\b(?:but|however|though|yet|alas|unfortunately|overall|ultimately|still)\b", t)
    p = 0.0
    n = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in pos:
            p += w * len(re.findall(r"\b" + term + r"\b", seg))
        for term in neg:
            n += w * len(re.findall(r"\b" + term + r"\b", seg))
    if n > p:
        return ABSTAIN
    if p >= 2.0 and p > n:
        return 1
    return ABSTAIN

def lf_positive_endorsement_phrases(text):
    import re
    t = text.lower().replace("’", "'")
    strong = [r"worth\s+(?:watching|seeing|a\s+(?:look|peek|rental|viewing|see|try))", r"recommended", r"must[\s-]see", r"don'?t\s+miss", r"highly\s+recommend", r"a\s+joy\s+to\s+watch", r"well[\s-](?:made|directed|acted|written|crafted)", r"beautifully\s+(?:made|shot|filmed|acted|directed|crafted|rendered)", r"perfectly\s+(?:cast|acted|executed|suited|captures?)", r"one\s+of\s+the\s+(?:best|finest)"]
    for p in strong:
        if re.search(r"\b" + p + r"\b", t):
            return 1
    pos = ["charming", "delightful", "touching", "heartwarming", "entertaining", "engaging", "funny", "hilarious", "moving", "compelling", "enjoyable", "smart", "humor", "honest", "tender", "sweet", "uplifting", "memorable"]
    if re.search(r"\b(?:not|isn't|never|hardly|barely|neither|nor|mildly)\b(?:\s+\w+){0,3}\s+(?:" + "|".join(pos) + r")\b", t):
        return ABSTAIN
    hits = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            hits += 1
    if hits >= 2:
        return 1
    return ABSTAIN



def lf_positive_humane_insight(text):
    import re
    t = text.lower().replace('’', "'")
    pos_terms = ['warmth','humor','humour','intelligence','wisdom','compassion','humanity','generosity','optimism','hope','courage','dignity','grace','honest','sincere','tender','poignant','affecting','moving','uplifting','inspiring','celebrates','captures','resonates','insightful','admirable','remarkable','delightful','charming','enjoyable','fun','complex','rich','alive','vibrant','authentic','respect','caring','welcome','humbling','delicate']
    neg_terms = ['bad','worst','dull','boring','stale','predictable','mess','lousy','terrible','dreadful','disappointing','flat','lifeless','generic','forgettable','pretentious','sloppy','clumsy','annoying','laughable','ridiculous','contrived','unfunny','disjointed','incoherent','pointless','fails','falls short','sinks','lacks','lack','empty','hollow','cold','uninvolving','exasperating','indulgent']
    if re.search(r"\b(?:not|never|hardly|no)\b(?:\s+\w+){0,3}\s+(?:warm|funny|moving|uplifting|charming|enjoyable|compelling|insightful|humane|honest|sincere)\b", t):
        return -1
    segs = re.split(r"\b(?:but|however|though|yet|unfortunately|overall|ultimately)\b", t)
    pos_score = 0.0
    neg_score = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in pos_terms:
            pos_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
        for term in neg_terms:
            neg_score += w * len(re.findall(r"\b" + re.escape(term) + r"\b", seg))
    if pos_score >= 1.0 and pos_score > neg_score + 0.5:
        return 1
    return -1

def lf_negative_safe_or_superficial(text):
    import re
    t = text.lower().replace('’', "'")
    strong = re.search(r"\b(?:plays? it safe|by the numbers|stopped challenging|dutiful(?:ly)?|well-behaved|self-indulgent|preachy|heavy-handed|too sincere|one-note|empty|hollow)\b", t)
    weak = [
        r"\bformulaic\b", r"\bpredictable\b", r"\bchalleng(?:e|ing) (?:himself|herself|itself|the audience)\b",
        r"\bself-satisfied\b", r"\bsmug\b", r"\bshallow\b", r"\bsuperficial\b",
        r"\blacks? (?:depth|substance|ideas?|vision|ambition|imagination)\b",
        r"\b(?:little|nothing) (?:new|to offer|to say)\b"
    ]
    hits = 1 if strong else 0
    for p in weak:
        if re.search(p, t):
            hits += 1
    if strong or hits >= 2:
        if re.search(r"\b(?:worth seeing|worth watching|must see|highly recommend|recommended|a delight|a gem|wonderful|brilliant|masterpiece)\b", t) and not re.search(r"\b(?:not|never|hardly|no)\b", t):
            return -1
        return 0
    return -1

def lf_negative_episodic_or_unfocused(text):
    import re
    t = text.lower().replace('’', "'")
    if re.search(r"\b(?:plays?|feels?|seems?|comes? across)\s+like\s+(?:a\s+)?(?:series of|string of|collection of|bunch of)\s+(?:vignettes|scenes|sketches|episodes|fragments|moments)\b", t):
        return 0
    if re.search(r"\b(?:lacks?|lacking|without|no|never has|never finds)\s+(?:a\s+)?(?:common\s+)?(?:through-line|throughline|cohesion|focus|direction|narrative|structure|point)\b", t):
        return 0
    if re.search(r"\b(?:disjointed|incoherent|episodic|fragmented|scattershot|meandering|unfocused|rambling)\b", t):
        return 0
    if re.search(r"\b(?:clips?|bits?|pieces?)\s+of\s+(?:a\s+)?film\b", t):
        return 0
    return -1

def lf_negative_lacks_connection(text):
    import re
    t = text.lower().replace('’', "'")
    pats = [
        r"\b(?:never|does not|doesn't|can't|cannot|hardly|barely)\s+(?:make us|make you|make me|feel|care|connect|identify|invest|root)\b",
        r"\b(?:we|you|i)\s+(?:never|don't|do not|can't|cannot|hardly)\s+(?:feel|care|connect|identify|invest|root)\b",
        r"\b(?:no|without|lacks?|lacking)\s+(?:emotional\s+)?(?:connection|engagement|involvement|chemistry|appeal|charisma)\b",
        r"\bemotionally\s+(?:hollow|empty|cold|detached|distant|uninvolving|inert|flat)\b",
        r"\bleaves?\s+(?:us|you|me|the audience)\s+(?:cold|unmoved|uninvolved|indifferent|flat|empty)\b",
        r"\b(?:characters|story|film|movie)\s+(?:are|is)\s+(?:so\s+)?(?:distant|uninvolving|hollow|empty|unlikable|uninteresting)\b",
        r"\b(?:never|hardly)\s+(?:feel|felt)\s+anything\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_negative_pace_slog(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    if re.search(r'\b(?:worth\s+(?:seeing|watching)|must[\s-]see|masterpiece|superb|brilliant|excellent|highly\s+recommend|delightful|hilarious|a\s+lot\s+of\s+fun)\b', t):
        return -1
    neg_terms = ['overlong', 'too long', 'drags', 'drag', 'dragged', 'dragging', 'slow', 'slowly', 'sluggish', 'plodding', 'plods', 'endless', 'slog', 'minutes', 'hour and a half', 'sit through', 'shallow', 'thin', 'slight', 'hollow', 'empty', 'bland', 'lifeless', 'stale', 'flat', 'predictable', 'formulaic', 'derivative', 'cliche', 'cliched', 'cliches', 'muddled', 'aimless', 'meandering', 'repetitive', 'nothing happens', 'goes nowhere', 'loses its way', 'runs out of steam', 'lacks', 'lack', 'pointless', 'forgettable', 'generic', 'uninspired', 'forced']
    pos_terms = ['good', 'great', 'funny', 'hilarious', 'charming', 'delightful', 'engaging', 'entertaining', 'enjoyable', 'fun', 'smart', 'clever', 'moving', 'touching', 'compelling', 'beautiful', 'wonderful', 'brilliant', 'satisfying', 'surprising', 'fresh', 'original', 'witty', 'powerful', 'gripping', 'absorbing', 'rewarding', 'rewatchable']
    segs = re.split(r'\b(?:but|however|though|yet|unfortunately|overall|ultimately|still)\b', t)
    pos_score = 0.0
    neg_score = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in pos_terms:
            pos_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
        for term in neg_terms:
            neg_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
    if neg_score >= 1.0 and neg_score > pos_score * 1.2 + 0.5:
        return 0
    return -1

def lf_negative_absence_deficit(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    if re.search(r'\bnot\s+(?:too\s+|that\s+|all\s+|even\s+)?bad\b', t):
        return -1
    if re.search(r'\b(?:worth\s+(?:seeing|watching|your\s+time|the\s+ticket)|must[\s-]see|masterpiece|superb|brilliant|excellent|delightful|hilarious|a\s+lot\s+of\s+fun|highly\s+recommend)\b', t):
        return -1
    hits = 0
    if re.search(r'\b(?:isn.?t|is\s+not|wasn.?t|was\s+not|aren.?t|never|hardly|barely)\s+(?:\w+\s+){0,3}(?:funny|original|interesting|convincing|scary|engaging|entertaining|compelling|enjoyable|good|worth|enough|work|works|fresh|memorable|believable)\b', t):
        hits += 1
    if re.search(r'\bnot\s+(?:\w+\s+){0,2}enough\b', t):
        hits += 1
    if re.search(r'\b(?:precious\s+little|very\s+little|so\s+little|too\s+little|little\s+of\s+either|nothing\s+of|little\s+to\s+(?:offer|recommend|say|admire)|little\s+else)\b', t):
        hits += 1
    if re.search(r'\b(?:fails?\s+to|failure\s+to|falls?\s+short|lacks?\s+(?:the|any|a|in|focus|depth|originality|substance)|can.?t\s+(?:recommend|muster|decide|escape))\b', t):
        hits += 1
    if hits >= 1:
        return 0
    return -1

def lf_negative_dismissive_snark(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    if re.search(r'\bdon.?t\s+miss\b', t):
        return -1
    pats = (
        r'\bdon.?t\s+(?:bother|waste|see|watch|go|rent|pay)\b',
        r'\bstay\s+away\b',
        r'\b(?:avoid|skip)\s+(?:it|this|the\s+film|the\s+movie|this\s+one)\b',
        r'\bwait\s+for\s+(?:the\s+)?(?:video|dvd|cable|tv|television|rental)\b',
        r'\bsave\s+your\s+(?:money|time)\b',
        r'\bat\s+your\s+own\s+risk\b',
        r'\b(?:rent|see|watch)\s+something\s+else\b',
        r'\bwaste\s+of\s+(?:time|money|a\s+ticket)\b',
        r'\b(?:not|never)\s+laugh(?:s|ed|ing)?\s+(?:once|a\s+single|at\s+all)\b',
        r'\bnot\s+a\s+single\s+laugh\b',
        r'\bhard\s+to\s+(?:take\s+(?:it|her|him|them|this|the\s+film)|recommend|imagine|care|sit\s+through)\b',
        r'\bwhy\s+(?:bother|make|release|would\s+anyone)\b',
        r'\b(?:are|is)\s+actually\s+releasing\b',
        r'\bfalls?\s+(?:flat|apart)\b',
    )
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

def lf_positive_performance_charisma(text):
    import re
    t = text.lower().replace(chr(8217), chr(39))
    if re.search(r'\b(?:not|isn.?t|wasn.?t|never|hardly|lacks?|lacking|without)\s+(?:\w+\s+){0,3}(?:charisma|chemistry|charm|charming|talented|convincing|natural|likeable|likable|appealing|compelling)\b', t):
        return -1
    pos_terms = ['charisma', 'charismatic', 'chemistry', 'comic timing', 'timing', 'carry the film', 'carries the film', 'carry the movie', 'carried by', 'steals the show', 'steals every scene', 'scene-stealer', 'magnetic', 'radiant', 'luminous', 'sparkles', 'shines', 'stellar', 'terrific', 'wonderful', 'superb', 'outstanding', 'irresistible', 'charming', 'appealing', 'likeable', 'likable', 'natural', 'effortless', 'energetic', 'lively', 'delightful', 'witty', 'commanding', 'turns in', 'great performance', 'terrific performance', 'wonderful performance', 'superb performance', 'performances', 'performance', 'cast']
    neg_terms = ['dull', 'boring', 'lifeless', 'wooden', 'stiff', 'flat', 'forgettable', 'mess', 'disaster', 'waste', 'wasted', 'wastes', 'miscast', 'robotic', 'bland', 'tiresome', 'pointless', 'incoherent', 'sloppy', 'forced', 'contrived', 'unfunny', 'stale', 'predictable', 'shallow', 'disappointing']
    segs = re.split(r'\b(?:but|however|though|yet|unfortunately|overall|ultimately|still)\b', t)
    pos_score = 0.0
    neg_score = 0.0
    for i, seg in enumerate(segs):
        w = 2.0 if (len(segs) > 1 and i == len(segs) - 1) else 1.0
        for term in pos_terms:
            pos_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
        for term in neg_terms:
            neg_score += w * len(re.findall(r'\b' + re.escape(term) + r'\b', seg))
    if pos_score >= 2.0 and pos_score > neg_score * 1.5 + 0.5:
        return 1
    return -1

LFS = [lf_positive_critical_praise, lf_positive_worth_seeing, lf_negative_dull_or_stale, lf_negative_critical_pan, lf_negative_falls_short, lf_positive_lexicon_balance, lf_negative_lexicon_balance, lf_negative_too_more_contrast, lf_negative_execution_failure, lf_negative_craft_flaws, lf_negative_concessive_verdict, lf_positive_emotional_resonance, lf_positive_endorsement_phrases, lf_positive_humane_insight, lf_negative_safe_or_superficial, lf_negative_episodic_or_unfocused, lf_negative_lacks_connection, lf_negative_pace_slog, lf_negative_absence_deficit, lf_negative_dismissive_snark, lf_positive_performance_charisma]
