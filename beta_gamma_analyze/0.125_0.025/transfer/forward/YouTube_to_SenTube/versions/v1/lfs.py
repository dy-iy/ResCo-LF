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
    """对视频、音乐或表演的直接评价，排除推广/互动诱导线索。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.", text):
        return ABSTAIN
    if re.search(r"\b(?:subscribe|sub|sub4sub|subscribing|check\s+out|my\s+channel|follow\s+me|follow\s+back|earn|prize|giveaway)\b", text):
        return ABSTAIN
    if re.search(r"\blike\s+(?:this|my|the)\s+(?:comment|channel|page|video)\b|\blike\s+and\s+sub\b|\bsub\s+me\b", text):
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



def lf_short_nonpromo_ham(text):
    import re
    t = text.lower().strip()
    if not t or len(text) > 40:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\b(?:check|subscribe|follow|channel|link|my\s+video|cover|please|download|promo|free|win|money|offer|click|watch|join|new)\b', t):
        return -1
    if len(text) <= 25:
        return 0
    if re.search(r'\b(?:wow|hi|hey|hello|oh|ah|yeah|yes|eh|nice|cool|love|amazing|great|awesome|cute|beautiful|best|omg|haha|lol|yay|woo)\b', t):
        return 0
    words = re.findall(r'[a-z]+', t)
    if len(words) >= 2:
        for i in range(len(words)-1):
            if words[i] == words[i+1] and len(words[i]) >= 2:
                return 0
    if re.search(r'!+$', t):
        return 0
    return -1

def lf_checkout_cta_shout_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\bcheck\s*(?:out|this|it)\b|\bcheckout\b', t):
        return -1
    if re.search(r'\b(?:my|our|mine)\s+(?:video|videos|channel|channels|cover|covers|music|page|profile|song|new)\b', t):
        return 1
    if re.search(r'\b(?:subscribe|follow|please|plz|pls|guys|friends|new)\b', t):
        return 1
    if len(text) < 60 and text == text.upper() and re.search(r'check\s*out', text, re.I):
        return 1
    return -1

def lf_comment_begging_spam(text):
    import re
    t = text.lower()
    strong = [r'thumb\s+this\s+comment\s+up', r'like\s+this\s+comment', r'up\s+this\s+comment', r'thumbs?\s+up\s+(?:this|my)\s+comment', r'change\s+my\s+life', r'no\s+(?:money|chance)\s+(?:for|of)\s+advertis', r'give\s+me\s+a\s+chance', r'please\s+(?:help|support)\s+me', r'help\s+me\s+(?:get|reach)', r'don.?t\s+have\s+(?:any\s+)?money', r'no\s+chance\s+of\s+getting\s+heard']
    for p in strong:
        if re.search(p, t):
            return 1
    weak = [r'\bplease\b', r'\bthanks?\b', r'\bcomment\b', r'\bsubscribe\b', r'\bthumb\b', r'\blike\b', r'\bsupport\b', r'\bshare\b', r'just\s+a\s+second', r'youtubers?']
    hits = 0
    for p in weak:
        if re.search(p, t):
            hits += 1
    if hits >= 4 and re.search(r'\b(?:comment|subscribe|thumb|channel|video|support|like)\b', t):
        return 1
    return -1

def lf_nostalgia_song_balance_ham(text):
    import re
    t = text.lower()
    neg = [r'\bcheck\s*out\b', r'\bsubscribe\b', r'\bfollow\b', r'\bchannel\b', r'https?://', r'www\.', r'\.com\b', r'\bmy\s+video\b', r'\bplease\b', r'\bdownload\b', r'\bpromo\b', r'\bgiveaway\b']
    for p in neg:
        if re.search(p, t):
            return -1
    if re.search(r'\b\d+\s*(?:years?|yrs?)\b|\byears?\s+(?:ago|old|soon|since|later)\b', t):
        return 0
    pos = [r'\bsong\b', r'\bmusic\b', r'\btrack\b', r'\blisten\w*\b', r'\bvideo\b', r'\bremember\b', r'\bchildhood\b', r'\bnostalg\w*\b', r'\bused\s+to\b', r'\bfelt\s+old\b', r'\bback\s+then\b', r'\bmiss\s+(?:this|those|the)\b']
    hits = 0
    for p in pos:
        if re.search(p, t):
            hits += 1
    if hits >= 3 and re.search(r'\b(?:remember|childhood|nostalg\w*|used\s+to|felt\s+old|back\s+then)\b', t):
        return 0
    if hits >= 2 and re.search(r'\bsong\b', t) and len(text) < 200:
        return 0
    return -1



def lf_promo_density_balance_spam(text):
    import re
    t = text.lower()
    promo = 0
    for w in ('subscribe', 'check out', 'channel', 'click', 'link', 'follow', 'join', 'visit', 'purchase', 'buy', 'order', 'download', 'giveaway', 'discount', 'promo', 'earn', 'paid', 'survey', 'cash', 'bucks', 'income', 'sign up', 'thumbs up'):
        if w in t:
            promo += 1
    discussion = 0
    for w in ('love', 'favorite', 'favourite', 'beautiful', 'memories', 'miss', 'voice', 'performance', 'awesome', 'nice', 'great', 'song', 'music', 'video', 'remind', 'feel', 'think', 'best', 'amazing'):
        if w in t:
            discussion += 1
    if re.search(r'\b(?:please|must|should|go|check|click|visit|join|subscribe|follow)\b', t):
        promo += 1
    if promo >= 2 and promo > discussion:
        return 1
    return -1

def lf_url_domain_bare_spam(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b[\w-]{2,}\.(?:com|net|org|co\.uk|co|uk|info|biz|tv|me)(?:\b|/)|\[\s*dot\s*\]\s*\w|\bww\s+[a-z0-9-]{3,}\s+com\b', t):
        return 1
    return -1

def lf_subscribe_like_cta_spam(text):
    import re
    t = text.lower()
    if re.search(r'/watch\?v=|like\s*(?:&|and|\+)\s*subscribe|subscribe\s*(?:&|and|\+)\s*like|please\s+subscribe|subscribe\s+(?:now|for\s+more|to\s+my|to\s+the\s+channel)', t):
        return 1
    return -1



def lf_critical_opinion_no_promo_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|subscribe|channel|check out|download|free|thumbs up|like if|comment if|my video|my channel|promo', t):
        return -1
    if not re.search(r'\b(song|songs|music|video|artist|singer|band|track|album)\b', t):
        return -1
    if re.search(r'\b(bad|underrated|overrated|meaningless|no meaning|disappointing|worse than|better than|not good|hate|boring)\b', t):
        if re.search(r'\b(i|my|me|we|you|your)\b', t) or len(t) > 25:
            return 0
    return -1

def lf_repetitive_phrase_spam(text):
    import re
    t = text.lower()
    if len(t) < 70:
        return -1
    words = re.findall(r'[a-z]+', t)
    if len(words) < 12:
        return -1
    counts = {}
    for n in (2, 3, 4):
        for i in range(len(words) - n + 1):
            p = ' '.join(words[i:i+n])
            counts[p] = counts.get(p, 0) + 1
    for p, c in counts.items():
        if c >= 3 and len(p) >= 6:
            return 1
    parts = [p.strip().lower() for p in re.split(r'[,;]\s*', t) if len(p.strip()) >= 8]
    if len(parts) >= 4:
        pc = {}
        for p in parts:
            pc[p] = pc.get(p, 0) + 1
        for p, c in pc.items():
            if c >= 3:
                return 1
    return -1

def lf_thumbs_watch_year_bait_spam(text):
    import re
    t = text.lower()
    if re.search(r'\bthumbs\s+up\s+if\b', t):
        return 1
    if re.search(r'\b(?:like|comment|subscribe)\s+(?:this\s+)?if\s+(?:you|your|u)\b', t):
        return 1
    if re.search(r'\b(?:who|if you|if ur|if u)\s+(?:is\s+)?watching\s+(?:this\s+)?in\s+(?:19|20)\d{2}\b', t):
        return 1
    if re.search(r'\bwatching\s+(?:this\s+)?in\s+(?:19|20)\d{2}\b', t):
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_nonpromo_ham, lf_checkout_cta_shout_spam, lf_comment_begging_spam, lf_nostalgia_song_balance_ham, lf_promo_density_balance_spam, lf_url_domain_bare_spam, lf_subscribe_like_cta_spam, lf_critical_opinion_no_promo_ham, lf_repetitive_phrase_spam, lf_thumbs_watch_year_bait_spam]
