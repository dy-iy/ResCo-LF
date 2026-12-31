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



def lf_long_audience_pitch_spam(text):
    t = text.lower()
    if len(text) < 110:
        return -1
    audience = (' you ', 'your', 'guys', 'everyone', 'friends', 'people', 'youtubers', 'lovers', 'viewers')
    if not any(a in t for a in audience):
        return -1
    upper = sum(1 for c in text if c.isupper())
    digits = sum(1 for c in text if c.isdigit())
    if upper < 8 and digits < 3:
        return -1
    reaction = ('love this song', 'love the song', 'great song', 'nice song', 'this song', 'best song', 'beautiful song')
    if any(r in t for r in reaction):
        return -1
    return 1

def lf_emotion_share_ham(text):
    t = text.lower()
    spam_cues = ('check', 'subscrib', 'channel', 'http', 'www.', '.com', 'click', 'link', 'follow me', 'visit', 'free', 'giveaway', 'my video', 'my cover', 'promo', 'join')
    if any(s in t for s in spam_cues):
        return -1
    share = ('makes me', 'make me', 'miss', 'sorry for', 'greetings from', 'who else', 'still watching', 'still listening', 'brought me', 'found this', 'came here', 'goosebumps', 'chills', 'touching', 'emotional', 'memories', 'happy', 'cry', 'crying')
    hits = 0
    for w in share:
        if w in t:
            hits += 1
    if hits == 0:
        return -1
    tail = t[int(len(t) * 0.65):]
    bonus = 0
    for w in share:
        if w in tail:
            bonus += 1
    if hits + bonus >= 1:
        return 0
    return -1

def lf_nostalgia_time_ham(text):
    t = text.lower()
    promo = ('check', 'subscrib', 'http', 'www.', '.com', 'channel', 'follow me', 'my video', 'my channel', 'click', 'link')
    if any(p in t for p in promo):
        return -1
    cues = ('years ago', 'years old', 'years since', 'year ago', 'time flies', 'reminds me', 'i remember', 'back then', 'old days', 'old times', 'when i was', 'childhood', 'nostalgia', 'nostalgic', 'decade', 'still listening', 'still watching', 'first time i heard')
    if any(c in t for c in cues):
        return 0
    if 'year' in t and any(ch.isdigit() for ch in text):
        return 0
    return -1



def lf_short_no_promo_ham(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 45:
        return -1
    if re.search(r'(\d|https?://|www\.|\b(check|subscribe|channel|follow|search|click|link|money|download|page|profile|video|watch|facebook|twitter|instagram)\b)', t):
        return -1
    s = re.sub(r'[^a-z\s]', ' ', t)
    words = [w for w in s.split() if w]
    if 1 <= len(words) <= 5:
        return 0
    return -1

def lf_directed_search_promo_spam(text):
    import re
    t = text.lower()
    t = re.sub(r'<[^>]+>', ' ', t)
    m = re.search(r'\b(search up|search for|look up|google|check out|check)\b', t)
    if not m:
        return -1
    cue = m.group(1)
    tail = t[m.end():m.end() + 60]
    tail = re.sub(r'[^a-z\s]', ' ', tail)
    words = [w for w in tail.split() if w]
    if not words:
        return -1
    neutral = set('this that it the out video song music clip again more on please my our us and but love like is very so too for hear heard'.split())
    entity = set('girl guy boy dancer singer artist name channel page profile remix band dj friend bro'.split())
    nonneutral = [w for w in words[:3] if w not in neutral]
    if cue != 'check':
        if nonneutral:
            return 1
        return -1
    if any(w in entity for w in words[:2]):
        return 1
    if len(nonneutral) >= 2 and len(nonneutral[0]) >= 3 and len(nonneutral[1]) >= 3:
        return 1
    return -1



def lf_promo_cta_density_spam(text):
    import re
    t = text.lower()
    if re.search(r'(like\s+this\s+comment|sub4sub|sub\s*for\s*sub|link\s+in\s+(bio|description)|click\s+(here|the\s*link)|check\s+out\s+my|win\s+(a|the|free)\s+\w+|claim\s+(your|now)|sign\s+up|subscribe\s+to\s+my\s+(channel|page))', t):
        return 1
    cues = [
        r'\bsubscri\w*\b', r'\bsuscri\w*\b', r'\bsubcri\w*\b',
        r'check\s+my\s+(channel|video|page|site|store)', r'my\s+(channel|video|page|site)\b',
        r'link\s+in\s+(bio|description|below)', r'follow\s+(me|us|my)',
        r'thumbs?\s*up', r'share\s+(this|the)\s+(video|comment|channel)',
        r'sub\s+to\s+(me|us|my)', r'purchase', r'order\s+(now|today)',
        r'giveaway', r'\bdownload\s+(now|here|app)', r'free\s+(gift|download|iphone|ipad|ps4)'
    ]
    hits = 0
    for c in cues:
        if re.search(c, t):
            hits += 1
    if hits == 0:
        return -1
    late = t[int(len(t) * 0.6):]
    late_cta = bool(re.search(r'(subscri\w*|suscribe\w*|subcribe\w*|thumbs?\s*up|check\s+out|check\s+my|click|link\s+in|order|purchase|subscribe)', late))
    if hits >= 2 or (hits >= 1 and late_cta and len(t) > 60):
        return 1
    return -1

def lf_shortlink_redirect_spam(text):
    import re
    t = text.lower()
    if re.search(r'(adf\.ly|adfly|shorte\.st|ouo\.io|bc\.vc|linkbucks|linkvertise|adflee)', t):
        return 1
    if re.search(r'(delete|remove)\s+(the\s+)?space', t) and re.search(r'(\.ly|\.gl|\.io|\.st|\.to|http|www)', t):
        return 1
    if re.search(r'(goo\.gl|tinyurl\.com|ow\.ly|cutt\.ly|is\.gd|lnk\.to|rebrand\.ly|bit\.do|t\.co)', t) and re.search(r'(subscri|suscribe|subcribe|check|buy|purchase|download|click|free|win|money|giveaway|my\s+(channel|video))', t):
        return 1
    return -1

def lf_priced_product_ad_spam(text):
    import re
    t = text.lower()
    price = re.search(r'(\$\s?\d{1,4}|\b\d{2,4}\s?(usd|dollars|euro|eur|gbp)\b|\bprice\s*:?\s*\$?\s*\d{1,4})', t)
    product = re.search(r'(ipad|iphone|galaxy|ps[34]\b|xbox|fifa|gta|laptop|ultrabook|console|unlocked|\d{1,3}\s?gb\b|brand\s*new|vaio|macbook|tablet|\bapple\b)', t)
    deal = re.search(r'(purchase|buy|order|sale|discount|cheap|bargain|for\s+sale|in\s+stock|available|\bmoney\b|\bcash\b|\bsold\b)', t)
    domain = re.search(r'([a-z0-9\-]{2,}\s?\.\s?(com|net|nl|info|biz|co|ru|de|fr|shop|store)\b|\b\w+\s+com\b)', t)
    if price and (product or deal or domain):
        return 1
    if product and deal and domain:
        return 1
    if domain and re.search(r'(money|cash|price|discount|sale|buy|purchase|order|cheap)', t):
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_long_audience_pitch_spam, lf_emotion_share_ham, lf_nostalgia_time_ham, lf_short_no_promo_ham, lf_directed_search_promo_spam, lf_promo_cta_density_spam, lf_shortlink_redirect_spam, lf_priced_product_ad_spam]
