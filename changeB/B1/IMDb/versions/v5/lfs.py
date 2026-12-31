"""IMDb 冷启动规则。使用明确的影片评价和推荐信号。"""

ABSTAIN = -1


def lf_positive_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly)(?:\s+\w+){0,2}\s+)?"
        r"(?:excellent|wonderful|brilliant|fantastic|superb|outstanding)\s+(?:movie|film|cinema)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|hardly|wouldn't|don't)(?:\s+\w+){0,2}\s+)?"
        r"(?:highly recommend|must see|one of (?:the )?best (?:movies|films)|worth (?:watching|seeing))\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 1
    return ABSTAIN


def lf_positive_enjoyment(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\bi (?:really |absolutely |thoroughly )?(?:loved|enjoyed) (?:this|the) (?:movie|film)\b"
        r"|\bi (?:really |absolutely )?loved (?:every minute|every moment) of (?:it|this film)\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_negative_strong_review(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:terrible|awful|horrible|dreadful|boring|disappointing)\s+(?:movie|film|cinema)\b"
        r"|\b(?:this|the) (?:movie|film) (?:is|was) (?:just |really |very )?"
        r"(?:terrible|awful|dreadful|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_waste(text):
    import re

    text = text.lower().replace("’", "'")
    pattern = (
        r"\b((?:not|never|isn't|wasn't)(?:\s+\w+){0,2}\s+)?"
        r"(?:waste of (?:my |your |the )?(?:time|money)|worst (?:movie|film)|unwatchable)\b"
    )
    if any(match.group(1) is None for match in re.finditer(pattern, text)):
        return 0
    return ABSTAIN


def lf_negative_recommendation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:avoid this (?:movie|film)|not worth (?:watching|seeing)|"
        r"i hated (?:this|the) (?:movie|film)|would not recommend (?:this|the) (?:movie|film)|"
        r"(?:do not|don't) (?:watch|see) (?:this|the) (?:movie|film))\b",
        text,
    ):
        return 0
    return ABSTAIN




def lf_pos_net_tail(text):
    import re
    t = text.lower()
    pos = ["great","excellent","wonderful","amazing","brilliant","superb","perfect","enjoyable","enjoyed","love","loved","favorite","best","beautiful","touching","charming","fun","funny","interesting","compelling","masterpiece","recommend","worth","impressive","delightful","memorable","entertaining","engaging","refreshing","satisfying","moving","heartwarming","clever","solid","powerful","captivating","fascinating","gem","nice","good"]
    neg = ["worst","awful","terrible","horrible","boring","stupid","ridiculous","dreadful","pathetic","lame","pointless","annoying","disappointing","disappointed","waste","crap","garbage","trash","dull","predictable","unfunny","wooden","tedious","poorly","badly","fails","failed","laughable","insulting","mess","disaster","unwatchable","forgettable","weak","cheesy","silly","contrived","nonsense","idiotic","abysmal","atrocious","bad","poor","bland"]
    pos_c = 0
    neg_c = 0
    score = 0
    for w in pos:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            pos_c += c
            n_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score += c - 2 * n_neg
    for w in neg:
        c = len(re.findall(r'\b' + w + r'\b', t))
        if c:
            neg_c += c
            p_neg = len(re.findall(r'(?:not |never |no )' + w + r'\b', t))
            score -= c - 2 * p_neg
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        score += len(re.findall(r'\b' + w + r'\b', tail))
    if score >= 4 and pos_c >= 4 and pos_c > neg_c:
        return 1
    return -1



def lf_neg_lexicon_balance(text):
    import re
    t = text.lower()
    neg = ["worst","awful","terrible","horrible","crap","waste","boring","stupid","ridiculous","disappoint","poor","lame","dull","predictable","cliched","cliches","bland","mediocre","pointless","annoying","unfunny","wooden","flat","mess","failed","fails","bad","sucks","lifeless","tedious","pathetic","insulting","garbage","trash","amateurish","inept","convoluted","nonsense"]
    pos = ["good","great","best","excellent","wonderful","amazing","perfect","brilliant","enjoyed","enjoyable","fun","funny","recommend","recommended","superb","favorite","favourite","love","loved","touching","charming","delightful","solid","compelling","engaging","memorable","powerful"]
    words = re.findall(r"[a-z']+", t)
    n = len(words)
    tail = int(n * 0.65)
    negc = 0
    posc = 0
    for i, w in enumerate(words):
        wt = 2 if i >= tail else 1
        if w in neg:
            negc += wt
        elif w in pos:
            posc += wt
    if negc - posc >= 3 and negc >= 4:
        return 0
    return -1



def lf_neg_disappointment_tail(text):
    import re
    t = text.lower().replace("'", " ").replace("’", " ")
    neg = ["didn t like", "did not like", "don t like", "not good", "not worth", "didn t enjoy", "did not enjoy", "let down", "letdown", "could have been", "should have been", "fell flat", "falls flat", "waste of time", "waste of", "thumbs down", "one to miss", "disappointing", "disappointed", "boring", "bored", "dull", "tedious", "forgettable", "poorly", "poor", "weak", "lame", "stupid", "dumb", "silly", "ridiculous", "predictable", "cliche", "cliched", "awful", "terrible", "horrible", "worst", "bad", "mess", "disaster", "embarrassing", "cheated"]
    pos = ["not bad", "not too bad", "not that bad", "not terrible", "not awful", "good", "great", "excellent", "enjoyable", "fun", "interesting", "well done", "well made", "worth watching", "recommend", "recommended", "brilliant", "wonderful", "amazing"]
    neg_count = 0
    pos_count = 0
    for p in neg:
        neg_count += len(re.findall(r'\b' + re.escape(p) + r'\b', t))
    for p in pos:
        pos_count += len(re.findall(r'\b' + re.escape(p) + r'\b', t))
    tail = t[int(len(t) * 0.65):]
    neg_tail = 0
    pos_tail = 0
    for p in neg:
        neg_tail += len(re.findall(r'\b' + re.escape(p) + r'\b', tail))
    for p in pos:
        pos_tail += len(re.findall(r'\b' + re.escape(p) + r'\b', tail))
    neg_score = neg_count + 1.5 * neg_tail
    pos_score = pos_count + 1.5 * pos_tail
    if neg_score >= 3 and neg_score >= 1.4 * pos_score and neg_count - pos_count >= 2:
        return 0
    return -1



def lf_neg_contrast_verdict_structural(text):
    import re
    t = text.lower()
    n = len(t)
    markers = [' but ', ' however', ' unfortunately', ' though ', ' although ', ' yet ']
    pos_idx = -1
    for m in markers:
        idx = t.rfind(m)
        if idx > pos_idx:
            pos_idx = idx
    if pos_idx < 0:
        return -1
    if pos_idx < int(n * 0.25):
        return -1
    seg = t[pos_idx:]
    neg_terms = ['bad','poor','boring','dull','disappointing','disappointment','waste','awful','terrible','stupid','poorly','weak','fails','failed','mess','predictable','flat','wooden','pointless','lame','worse','worst','not worth','not recommended','not recommend','cannot recommend',"can't recommend","wouldn't recommend","don't bother",'no depth','makes no sense','avoid']
    pos_terms = ['great','excellent','brilliant','loved','highly recommend','strongly recommend','enjoyed','amazing','wonderful','masterpiece','superb','fantastic','must see','good film','good movie','best film','best movie','gem','hilarious','beautiful','moving','classic','perfect']
    neg_s = 0
    pos_s = 0
    for w in neg_terms:
        p = r'\b' + re.escape(w) + r'\b'
        neg_s += len(re.findall(p, seg))
    for w in pos_terms:
        p = r'\b' + re.escape(w) + r'\b'
        pos_s += len(re.findall(p, seg))
    if neg_s >= 1 and neg_s > pos_s:
        return 0
    return -1

LFS = [lf_positive_strong_review, lf_positive_recommendation, lf_positive_enjoyment, lf_negative_strong_review, lf_negative_waste, lf_negative_recommendation, lf_pos_net_tail, lf_neg_lexicon_balance, lf_neg_disappointment_tail, lf_neg_contrast_verdict_structural]
