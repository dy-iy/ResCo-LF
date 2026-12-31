"""六个 YouTube 评论冷启动 LF；只接收正文，未命中返回弃权。"""

ABSTAIN = -1
HAM = 0
SPAM = 1


def lf_self_promotion(text):
    """引导访问或订阅自己的频道、视频或页面。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:check\s+out|visit|look\s+at|watch|subscribe\s+to|follow)\b.{0,60}\b(?:my|our)\b.{0,25}\b(?:channel|videos?|page|music|profile)\b", text):
        return SPAM
    if re.search(r"\b(?:subscribe|sub)\s+(?:to\s+)?(?:me|my\s+channel)\b", text):
        return SPAM
    return ABSTAIN


def lf_promotional_link(text):
    """外部链接同时带有访问、下载或营销引导。"""
    import re
    text = text.lower()
    link = re.search(r"https?://|www\.|\b[\w-]+\.(?:com|net|org|info|biz)\b", text)
    action = re.search(r"\b(?:check\s+out|visit|click|download|sign\s+up|subscribe|earn|free)\b", text)
    if link and action:
        return SPAM
    return ABSTAIN


def lf_money_offer(text):
    """承诺赚钱、现金收益或奖品领取。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:earn|make|get)\b.{0,35}(?:\bmoney\b|\bcash\b|[$£€]\s*\d)", text):
        return SPAM
    if re.search(r"\b(?:claim|win)\b.{0,30}\b(?:prize|gift\s+card|cash)\b", text):
        return SPAM
    return ABSTAIN


def lf_video_opinion(text):
    """对视频、音乐或表演的直接评价，排除推广线索。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    opinion = r"\b(?:love|like|hate|great|amazing|beautiful|awesome|best|worst|boring)\b"
    subject = r"\b(?:song|music|video|voice|dance|performance|singer|beat|lyrics)\b"
    if re.search(opinion, text) and re.search(subject, text):
        return HAM
    return ABSTAIN


def lf_view_discussion(text):
    """讨论当前视频的观看次数，排除推广与赚钱线索。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|my\s+channel|check\s+out|earn|money|cash|prize)\b", text):
        return ABSTAIN
    if re.search(r"\bviews?\b", text) and re.search(r"\b(?:checking|check|count|million|billion|watch|watching|reach|reached|hit)\b", text):
        return HAM
    return ABSTAIN


def lf_personal_reaction(text):
    """个人观看或聆听反应，排除自我宣传。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|my\s+channel|check\s+out|follow\s+me|earn|money|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:i|we)\b.{0,25}\b(?:watching|listening|dancing|singing|remember|enjoy|enjoyed)\b", text):
        return HAM
    return ABSTAIN




def lf_short_positive_praise_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(?:subscribe|channel|check|mixtape|promo|price|buy|purchase|follow|sub4sub|link|download)\b', t):
        return -1
    if re.search(r'\blike\s+for\s+like\b|\bsub\s+for\s+sub\b', t):
        return -1
    words = re.findall(r'[a-z]+', t)
    if len(words) > 18:
        return -1
    pos = {'love','like','best','beautiful','amazing','awesome','great','nice','perfect','wonderful','fantastic','lovely','cute','brilliant','cool','favorite','fave','adore','incredible','stunning','gorgeous','sweet','good','enjoy','enjoyed'}
    neg = {'bad','worst','hate','boring','terrible','awful','stupid','trash','garbage','disappointing','crap','sucks','annoying','overrated'}
    p = 0
    n = 0
    for w in words:
        if w in pos:
            p += 1
        elif w in neg:
            n += 1
    if p >= 1 and p > n:
        return 0
    if re.search(r'\bis\s+(?:so\s+|very\s+|really\s+)?(?:the\s+)?(?:best|beautiful|amazing|great|awesome|perfect|nice|good|cool)\b', t):
        return 0
    return -1



def lf_checkout_promo(text):
    import re
    t = text.lower()
    if not re.search(r'\bcheck\b|\bcheck\s*out\b|\bcheckout\b', t):
        return -1
    if 'youtube' in t or 'http' in t or 'www.' in t or '.com' in t:
        return 1
    if any(k in t for k in ['subscri', 'channel', 'mixtape', 'playlist', 'share our', 'share my']):
        return 1
    if re.search(r'\b(my|our)\s+(new\s+)?(music|song|songs|video|videos|mix|channel|page)\b', t):
        return 1
    return -1



def lf_checkout_domain_promo(text):
    import re
    low = text.lower()
    has_url = re.search(r'(https?://|www\.|\b[\w-]+\.(?:com|net|org|co\.uk|info|biz|tv)\b)', low)
    has_action = re.search(r'\b(check|visit|join|follow|add|watch|see|subscribe|click|go\s+to|find)\b', low)
    if has_url and has_action:
        return 1
    if re.search(r'\b\w{3,}\s+com\b', low) and re.search(r'\b(check\s*out|join|visit|make|meet|find|watch)\b', low):
        return 1
    m = re.search(r'\bcheck\s*out\b', text, re.I)
    if m:
        tail = text[m.end():]
        caps = re.findall(r'\b[A-Z]{2,}\b|\b[A-Z][a-z]+\b', tail)
        caps = [w for w in caps if w.lower() not in ('this', 'that', 'the', 'video', 'song', 'music', 'check', 'out')]
        if len(caps) >= 2:
            return 1
    return -1



def lf_short_affection_ham(text):
    t = text.lower()
    import re
    if len(t) > 90:
        return -1
    if re.search(r'(https?://|www\.|subscribe|channel|check out|my page|our channel|money|free|please|search up|\bcom\b)', t):
        return -1
    if re.search(r'(love|like|nice|good|great|awesome|beautiful|amazing|wow|happy|miss|cute|best|favorite|favourite|sweet|cool|funny|makes me|so good|so nice)', t):
        return 0
    if re.search(r'\bsorry for (my|bad)\b', t):
        return 0
    if re.search(r'\b(u are|you are|she is|he is)\b', t) and re.search(r'\b(weird|wiredo|cute|funny|amazing|beautiful|great|best)\b', t):
        return 0
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_promo, lf_checkout_domain_promo, lf_short_affection_ham]
