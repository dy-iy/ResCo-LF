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



def lf_checkout_cta_spam(text):
    import re
    t = text.lower()
    if re.search(r'\bcheck\s*(?:out)?\s+(?:my|our)\s+(?:new\s+)?(?:video|channel|cover|page|profile|blog|music|song|link)s?\b', t):
        return 1
    if re.search(r'\bplease\s+check\s*(?:out)?\b', t):
        return 1
    if re.search(r'\bcheck\s+out\b', t) and re.search(r'\b(subscribe|follow|channel)\b', t):
        return 1
    return -1

def lf_anniversary_reflection_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:check|subscribe|follow|click|join|channel|link|http|www|\.com)\b', t):
        return -1
    if re.search(r'\b\d{1,3}\s*years?\s*(?:old|ago|soon|already|now|back)\b', t):
        return 0
    if re.search(r'\byears?\s+(?:old|ago|soon)\b', t) and re.search(r'\b(?:song|music|remember|felt|old|damn)\b', t):
        return 0
    return -1

def lf_like_begging_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(thumbs?\s+(?:this\s+comment\s+)?up|thumb\s+this|upvote\s+(?:this|me|my)|give\s+(?:me|us)\s+a\s+(?:like|thumbs?\s+up)|like\s+this\s+comment)\b', t):
        return -1
    if re.search(r'\b(please|thanks|thank\s+you|change\s+my\s+life|for\s+real|chance|dream|support|comment)\b', t) or len(text) > 90:
        return 1
    return -1

def lf_short_pure_interjection_ham(text):
    import re
    t = text.strip().lower()
    if len(t) == 0 or len(t) > 30:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\bcheck\b|\bsubscribe\b|\bfollow\b|\bclick\b|\bjoin\b|\blink\b', t):
        return -1
    if re.search(r'(?:^|\s)(?:wow+|hi+|hello+|haha+|lol+|lmao|bravo|yay+|yeah+|nice|awesome|amazing|cool|great|love\s+it|good\s+job|well\s+done)(?:\s|$|[!?.,])', t):
        return 0
    return -1



def lf_short_name_praise_ham(text):
    import re
    t = text.strip()
    if len(t) == 0 or len(t) > 65:
        return -1
    if re.search(r'https?://|www\.|\.com|\.net|\.org|@|\d', t, re.I):
        return -1
    if re.search(r'\b(subscribe|suscribe|sub|sub4sub|check|visit|watch|follow|follower|followers|join|click|channel|chanel|video|link|download|buy|sale|free|money|win|promo|giveaway|page|site|com|net|org|www)\b', t, re.I):
        return -1
    cleaned = re.sub(r'[^a-zA-Z\s]', ' ', t).strip()
    words = [w for w in cleaned.split() if w]
    if not (1 <= len(words) <= 10):
        return -1
    if len(t) <= 35:
        return 0
    if re.search(r'\b(love|like|nice|good|great|best|beautiful|amazing|awesome|happy|cute|favorite|favourite|miss|cool|perfect|wonderful|sorry|thanks|thank)\b', t, re.I):
        return 0
    return -1

def lf_spaced_domain_promo_spam(text):
    import re
    t = text.lower()
    dom = re.search(r'(?:\b[a-z0-9][a-z0-9\-]{2,30}\s+(?:com|net|org|co\s+uk)\b|&quot;[^&]{2,40}&quot;|\b[a-z0-9\-]{3,20}\.co\.uk\b)', t)
    if not dom:
        return -1
    if re.search(r'\b(check|visit|watch|join|follow|click|see|go\s+to|subscribe|suscribe|download|stream|looking|come\s+on)\b', t):
        return 1
    if re.search(r'-{2,}\s*>|&gt;|below|underneath|beneath|link\s+in|description', t):
        return 1
    return -1

def lf_subscribe_imperative_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(subscribe|suscribe|subscrib\w*|subcrib\w*)\b', t):
        return -1
    if re.search(r'\bplease\s+(?:subscribe|suscribe|sub)\b', t):
        return 1
    if re.search(r'\b(?:like|comment|share|watch)\s*(?:,|&|and|\+)?\s*(?:subscribe|suscribe)\b', t):
        return 1
    if re.search(r'\b(?:subscribe|suscribe)\s*(?:,|&|and|\+)?\s*(?:like|share|comment)\b', t):
        return 1
    if re.search(r'\b(?:like|comment|share)\s+and\s+subscribe\b|\blike\s*&\s*subscribe\b', t):
        return 1
    if re.search(r'\bsubscribe\s+(?:to\s+)?(?:my|me|our)\b', t):
        return 1
    if re.search(r'\bcome\s+(?:on|to)\s+my\s+channel\b', t):
        return 1
    if re.search(r'\bsubscribe\b\s*[.!]*\s*$', t) and len(text) <= 90 and not re.search(r'\b(i|already|just|been|have|did|subscribed)\b', t):
        return 1
    return -1

def lf_reflective_contrast_ham(text):
    import re
    t = text.lower()
    if len(text) < 80:
        return -1
    if re.search(r'https?://|www\.|\b[a-z0-9\-]+\.(?:com|net|org|co\.uk)\b|\bsubscribe\b|\bsuscribe\b|\bcheck\s+out\b|\bvisit\b|\bjoin\b|\bclick\b|\bdownload\b|\bchannel\b|\bpromo\b|\bgiveaway\b|\bfollow\b', t):
        return -1
    if not re.search(r'\b(song|songs|music|voice|sing|sings|singer|artist|album|track|melody|dance|memories|vibe|vibes)\b', t):
        return -1
    signals = re.findall(r'\b(?:but|however|though|although|because|overall|actually|different|better|bad|good|happy|meaningful|underrated|miss|love|beautiful|great|special|feel)\b', t)
    if len(signals) >= 2:
        return 0
    return -1



def lf_obfuscated_link_spam(text):
    import re
    t = text.lower()
    if '<a ' in t and 'href' in t:
        return 1
    if re.search(r'delete\s+space|remove\s+space', t):
        return 1
    m = re.findall(r'\b([a-z0-9][a-z0-9-]{1,3})\.([a-z]{2,3})\s*/\s*([a-z0-9]{2,10})\b', t)
    if not m:
        return -1
    benign = ('youtube', 'youtu', 'facebook', 'twitter', 'instagram', 'google', 'tumblr', 'spotify', 'vine', 'fb', 'www')
    for dom, tld, tok in m:
        if dom in benign:
            continue
        if len(tld) == 2 or any(ch.isdigit() for ch in tok):
            return 1
    return -1

def lf_checkout_named_plug_spam(text):
    import re
    s = text.strip()
    if len(s) > 60 or len(s) < 10:
        return -1
    m = re.match(r'^check\s*out\s+(.{3,50})$', s, re.I)
    if not m:
        return -1
    low = s.lower()
    if re.search(r'\b(my|our|this|that|it)\b', low):
        return -1
    words = re.findall(r'[A-Za-z0-9]+', m.group(1))
    if not words:
        return -1
    caps = sum(1 for w in words if w[0].isupper())
    if s.isupper():
        return 1
    if caps >= max(2, len(words) - 1):
        return 1
    return -1

def lf_promo_lexicon_net_spam(text):
    import re
    t = text.lower()
    spam_pats = (
        r'\bcheck\s*out\b', r'\bcheck\s+this\b', r'\bnew\s+video\b', r'\bmy\s+channel\b',
        r'\bmy\s+video\b', r'\bsubscribe\b', r'\bsub\s?4\s?sub\b', r'\blike\s+and\s+share\b',
        r'\bshare\s+this\b', r'\bclick\s+here\b', r'\bclick\s+the\s+link\b', r'\blink\s+below\b',
        r'\bgive\s?away\b', r'\bfree\b', r'\bwin\b', r'\bprize\b', r'\bvisit\b',
        r'\bfollow\s+(?:me|us)\b', r'\bthumbs\s+up\b', r'\blike\s+my\b', r'\bwatch\s+my\b',
        r'\bgo\s+to\b', r'\bsign\s+up\b', r'\bdownload\b', r'\bearn\b', r'\bcash\b',
        r'\bdollars\b', r'\bhey\s+guys\b', r'\bguys\b', r'\bsupport\s+my\b', r'\bpromo\b',
        r'\bpromotion\b', r'\bchannel\b', r'\bvideo\b'
    )
    ham_pats = (
        r'\bsong\b', r'\blove\b', r'\bbeautiful\b', r'\bvoice\b', r'\bmusic\b', r'\bmemories\b',
        r'\bremember\b', r'\blistening\b', r'\blisten\b', r'\bfavorite\b', r'\bchildhood\b',
        r'\bcry\b', r'\btears\b', r'\bheart\b', r'\bamazing\b', r'\bbest\b', r'\bperformance\b',
        r'\bwatched\b', r'\bheard\b', r'\byears\b', r'\bmiss\b', r'\bfeel\b', r'\bfeeling\b',
        r'\bsoul\b', r'\bgoosebumps\b', r'\bnostalgia\b', r'\bthanks\b', r'\bthank\b',
        r'\bsexy\b', r'\bhot\b', r'\bbad\b', r'\bviews?\b'
    )
    sp = 0
    for p in spam_pats:
        sp += len(re.findall(p, t))
    hm = 0
    for p in ham_pats:
        hm += len(re.findall(p, t))
    if sp >= 2 and hm == 0:
        return 1
    if sp >= 3 and hm <= 1 and sp >= 2 * hm + 1:
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_checkout_cta_spam, lf_anniversary_reflection_ham, lf_like_begging_spam, lf_short_pure_interjection_ham, lf_short_name_praise_ham, lf_spaced_domain_promo_spam, lf_subscribe_imperative_spam, lf_reflective_contrast_ham, lf_obfuscated_link_spam, lf_checkout_named_plug_spam, lf_promo_lexicon_net_spam]
