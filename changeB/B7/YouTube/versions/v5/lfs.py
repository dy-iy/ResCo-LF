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
    """对视频、音乐或表演的直接评价，排除推广与互动引流线索。"""
    import re
    text = text.lower()
    promo = r"https?://|www\.|\b(?:subscribe|sub\s+me|check\s+out|my\s+channel|follow\s+me|earn|prize)\b"
    bait = r"\blike\s+this\s+comment\b|\bcopy\s+(?:and\s+)?paste\b|\bcomment\s+if\s+you\b"
    if re.search(promo, text) or re.search(bait, text):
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

def lf_checkout_share_promo(text):
    import re
    t = text.lower()
    if re.search(r'\bcheck\s*(?:out)?\b', t) is None:
        return -1
    if re.search(r'\bcheck\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\b', t):
        return 1
    if re.search(r'\bcheck\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\s+out\b', t):
        return 1
    if re.search(r'\bcheck\s+out\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|video|song|channel|page|mixtape|track|album|cover|playlist)\b', t):
        return 1
    if re.search(r'\bcheck\s+out\s+(?:this|the)\s+(?:\w+\s+){0,2}(?:video|song|channel|mixtape|page|playlist)\b', t) and re.search(r'\byoutube\b|share|subscribe', t):
        return 1
    if re.search(r'\bcheck\s+out\s+and\s+share\b', t):
        return 1
    if re.search(r'\b(?:listen|look)\s+(?:to|at)\s+(?:my|our)\s+(?:\w+\s+){0,3}(?:music|song|video|channel|page|mixtape|track|album)\b', t):
        return 1
    return -1

def lf_reciprocal_engagement_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:sub4sub|sub\s*4\s*sub|sub\s+for\s+sub|follow\s*(?:me|back)|like\s+for\s+like|like4like|f4f)\b', t):
        return 1
    if re.search(r'\b(?:please\s+)?(?:subscribe|sub)\s+(?:to\s+)?(?:my|me|our)\b', t):
        return 1
    if re.search(r'\b(?:like|comment|share)\s+(?:and|&)\s+(?:subscribe|sub)\b', t):
        return 1
    if re.search(r'\bsubscribe\s+(?:and|&)\s+(?:like|share|comment)\b', t):
        return 1
    if re.search(r'\b(?:join|support)\s+(?:my|our)\s+(?:channel|page|group)\b', t):
        return 1
    if re.search(r'\b(?:see|visit|view)\s+(?:my|our)\s+(?:channel|page|account|profile)\b', t):
        return 1
    if re.search(r'\bsubscribe\b[^.!?]{0,40}\b(?:my|our)\s+(?:channel|page|account|profile)\b', t):
        return 1
    return -1

def lf_emotional_impact_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(?:check|subscribe|channel|mixtape|promo|discount|price|buy|purchase)\b', t):
        return -1
    if re.search(r'\b(?:makes?|made)\s+me\s+(?:so\s+)?(?:happy|smile|cry|laugh|feel|remember|miss|want\s+to\s+(?:dance|sing)|nostalgic)\b', t):
        return 0
    if re.search(r'\b(?:gives?|gave)\s+me\s+(?:chills|goosebumps|the\s+chills)\b', t):
        return 0
    if re.search(r'\b(?:brings?|takes?)\s+me\s+back\b|\bbrings?\s+back\s+memories\b', t):
        return 0
    if re.search(r'\b(?:i\s+)?(?:get|got)\s+(?:chills|goosebumps)\b', t):
        return 0
    return -1



def lf_checkout_imperative_promo(text):
    import re
    t = text.lower()
    if not re.search(r'\bcheck\s*out\b|\bcheck\b', t):
        return -1
    spam_target = re.search(r'\b(my|our|new)\s+(video|channel|page|site|covers?|blog|profile|music|song|facebook|twitter|instagram|youtube)\b|\bsubscribe\b|\bhttps?://|\bwww\.|\.(com|net|org|co\.uk)\b|\b\w+\s+com\b', t)
    if not spam_target:
        return -1
    return 1

def lf_engagement_begging_plea(text):
    import re
    t = text.lower()
    if len(text) < 80:
        return -1
    solic = re.search(r'(thumb\s+(this|my)?\s*comment|like\s+(this|my)\s*comment|give\s+me\s+a\s+chance|change\s+my\s+life|help\s+me\s+get|please\s+subscribe|support\s+my\s+channel|no\s+money\s+for\s+advertis|get\s+heard|thumb\s+up|up\s*thumb)', t)
    if solic and re.search(r'\b(i|my|me|we|our)\b', t):
        return 1
    return -1

def lf_greeting_interjection_ham(text):
    import re
    t = re.sub(r'[^a-z!? ]', ' ', text.lower())
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) > 25:
        return -1
    if re.search(r'\b(check|subscribe|http|www|com|follow|money|free|channel|video|song)\b', t):
        return -1
    if re.fullmatch(r'(hi+|hello+|hey+|wow+|whoa+|yay+|omg+|oh+|ah+|hii+|hola+|salut+|wow+\s+[a-z]+|hi+\s+there)', t):
        return 0
    return -1



def lf_checkout_search_redirect(text):
    import re
    raw = text or ''
    t = raw.lower()
    if re.search(r'https?://|www\.', t):
        return -1
    has_co = re.search(r'\bcheck\s*(?:out|this|it)?\b', t) is not None
    has_search = re.search(r'\b(?:just\s+)?search(?:\s+for)?\b', t) is not None
    has_quote = ('&quot;' in t or '&#39;' in t or chr(34) in t)
    has_promo_topic = re.search(r'\b(?:guys?|girls?|cover|fiddle|listen|music|song|video)\b', t) is not None
    if has_search and (has_co or has_quote or has_promo_topic):
        return 1
    if has_co and has_quote and has_search:
        return 1
    if re.search(r'\bCHECK\s+OUT\b', raw) and len(t.split()) <= 8:
        return 1
    return -1

def lf_channel_redirect_cue(text):
    import re
    t = (text or '').lower()
    has_my_channel = re.search(r'\b(?:my|our)\s+(?:own\s+)?channel\b', t) is not None
    if has_my_channel and re.search(r'\b(?:like|subscribe|suscribe|watch|check|visit|comment|share)\b', t):
        return 1
    if re.search(r'\b(?:go|come|head|visit|check|look)\b.{0,25}\bchannel\b', t):
        if re.search(r'\b(?:please|thanks|subscribe|suscribe|watch|music|video|check|comment|share)\b', t):
            return 1
    return -1

def lf_years_song_reflection_ham(text):
    import re
    t = (text or '').lower()
    if re.search(r'\b(?:check|subscribe|suscribe|visit|search|channel|link|http|www|\.com|free|money|buy|download|win|follow)\b', t):
        return -1
    if not re.search(r'\b(?:\d+\s*)?years?\b', t):
        return -1
    if re.search(r'\b(?:song|music|video|old|ago|soon|remember|released|came out)\b', t):
        return 0
    return -1



def lf_ham_apology_emoticon_reaction(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\bsubscribe\b|\bvisit\b|\bbuy\b|\bsell\b|my channel", t):
        return -1
    if re.search(r"sorry for (my |the )?bad |sorry for my (english|bad)|sorry 4 my|excuse my (bad )?english|my english is not", t) and len(text) < 220:
        return 0
    emotic = re.search(r"[:;=][\-\^o]?[\)dDpP]|<3|&lt;3|\^\^", t)
    if emotic and len(text) < 120 and not re.search(r"\d{2,}|www|\.com|\.net", t):
        if re.search(r"\b(love|like|beautiful|awesome|amazing|great|happy|thank|thanks|good|enjoy|sweet|cute)\b", t):
            return 0
    return -1

def lf_spam_tracking_url_bare_link(text):
    import re
    t = text.lower()
    link = re.search(r"https?://|www\.|\b[a-z0-9\-]{2,}\.(com|net|org|info|biz|co)/", t)
    track = re.search(r"affiliate|affid|aff_|partner|ref=|refid|utm_|track|promo code|coupon|invite|\?id=|\?task=|\?aff", t)
    if link and track:
        return 1
    if track and re.search(r"\b(visit|check|click|buy|order|shop|download|sign up|register|join|get)\b", t):
        return 1
    bare = re.sub(r"https?://\S+|www\.\S+", " ", t)
    bare = re.sub(r"[^a-z]+", " ", bare).strip()
    if link and len(bare.split()) <= 3:
        return 1
    return -1

def lf_ham_positive_praise_balance(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\bsubscribe\b|\bcheck out\b|\bvisit\b|\bdownload\b|my channel|\bfree\b|\bmoney\b|buy now", t):
        return -1
    pos = ["love", "lovely", "beautiful", "amazing", "great", "awesome", "best", "perfect", "wonderful", "meaningful", "underrated", "talented", "genius", "legend", "masterpiece", "enjoy", "enjoyed", "favorite", "favourite", "brilliant", "incredible", "sweet", "cool", "fantastic", "gorgeous", "memories", "vibe"]
    neg = ["worst", "terrible", "awful", "hate", "boring", "trash", "garbage", "stupid", "dislike", "ruined", "waste", "overrated", "nonsense", "annoying"]
    score = 0
    cnt = 0
    for w in pos:
        n = len(re.findall(r"\b" + w + r"\b", t))
        if n:
            score += n * 2
            cnt += n
    for w in neg:
        n = len(re.findall(r"\b" + w + r"\b", t))
        if n:
            score -= n * 2
            cnt += n
    tail = t[int(len(t) * 0.65):]
    for w in pos:
        n = len(re.findall(r"\b" + w + r"\b", tail))
        if n:
            score += n * 2
    if cnt >= 1 and score >= 2:
        return 0
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_checkout_imperative_promo, lf_engagement_begging_plea, lf_greeting_interjection_ham, lf_checkout_search_redirect, lf_channel_redirect_cue, lf_years_song_reflection_ham, lf_ham_apology_emoticon_reaction, lf_spam_tracking_url_bare_link, lf_ham_positive_praise_balance]
