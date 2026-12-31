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




def lf_short_praise(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return ABSTAIN
    if re.search(r"http|www\.|\.com|subscribe|channel|\bcheck\s+(?:out|my)|\bfollow\s+me|mixtape|\bshare\b", t):
        return ABSTAIN
    pos = ["love", "loves", "loving", "best", "beautiful", "amazing", "awesome", "perfect", "nice", "great", "wonderful", "favorite", "favourite", "gorgeous", "cute", "sweet", "adorable", "adore", "talent", "talented", "legend", "queen", "king", "angel", "voice", "wow", "brilliant", "fantastic", "incredible", "stunning", "masterpiece", "goddess", "pretty", "song", "music"]
    hits = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            hits += 1
    if hits == 0:
        return ABSTAIN
    if re.search(r"\b(?:hate|worst|stupid|ugly|boring|terrible|trash)\b", t):
        return ABSTAIN
    return HAM

def lf_checkout_solicit(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:my|our)\s+(?:[\w']+\s+){0,2}(?:music|songs?|videos?|channel|page|mixtape|playlist|covers?|profile|blog)\b", t) and re.search(r"\b(?:check|see|visit|watch|view|subscrib\w*)\b", t):
        return SPAM
    if re.search(r"\bcheck\s+(?:out|dis)\b", t) and re.search(r"\b(?:video|videos|songs?|music|mixtape|playlist|channel|page|youtube)\b", t):
        return SPAM
    return -1

def lf_promo_listing_repeat(text):
    import re
    t = text.lower()
    if re.search(r"\$\s?\d{2,5}", t) and re.search(r"\b(?:price|buy|purchase|order|sale|discount|deal|cheap|cost)\b", t):
        return SPAM
    if len(t) > 80:
        words = re.findall(r"[a-z]+", t)
        counts = {}
        for i in range(len(words) - 3):
            g = " ".join(words[i:i + 4])
            counts[g] = counts.get(g, 0) + 1
            if counts[g] >= 3:
                return SPAM
    if text.count("*") >= 6 and re.search(r"check|subscri|click|free|join", t):
        return SPAM
    return ABSTAIN

def lf_address_praise(text):
    import re
    t = text.strip().lower()
    if len(t) > 200:
        return ABSTAIN
    if re.search(r"http|www\.|\.com|subscribe|channel|\bcheck\b|mixtape|\bfollow\b", t):
        return ABSTAIN
    if re.search(r"^[a-z][a-z'.\-]{1,18}\s+(?:is|are|was)\s+(?:the\s+)?(?:best|greatest|queen|king|legend|amazing|awesome|perfect|beautiful|so\s+(?:good|great|cute|talented|beautiful))", t):
        return HAM
    if re.search(r"^[a-z][a-z'.\-]{1,18}\s+(?:u|you)\s+are\s+(?:so\s+)?[a-z]{3,}", t):
        return HAM
    return ABSTAIN

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_praise, lf_checkout_solicit, lf_promo_listing_repeat, lf_address_praise]
