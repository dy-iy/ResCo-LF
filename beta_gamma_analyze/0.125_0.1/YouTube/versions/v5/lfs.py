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
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|sub\s+for\s+sub|like\s+(?:this|my)\s+comment|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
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



def lf_short_nonpromo_utterance_ham(text):
    import re
    t = re.sub(r"\s+", " ", (text or "").strip())
    low = t.lower()
    if not low:
        return -1
    if re.search(r"https?://|www\.|\.com|@|http", low):
        return -1
    if re.search(r"check|subscrib|follow|channel|view|watch\s+my|like\s+my|money|free|join|click|page|profile|video\s+below|my\s+cover", low):
        return -1
    words = re.findall(r"[a-z']+", low)
    if re.search(r"[a-z0-9]", low) is None or len(words) == 0:
        return -1
    if len(words) <= 6 and len(t) <= 45:
        return 0
    return -1

def lf_checkout_directive_nolink(text):
    import re
    t = re.sub(r"\s+", " ", (text or "").lower())
    if not t:
        return -1
    if re.search(r"https?://|www\.|\.com|subscribe|channel|money|free", t):
        return -1
    if re.search(r"\bcheck\s+(?:out|this\s+out|it\s+out)\b", t):
        if re.search(r"\b(?:my|our)\b", t) or re.search(r"\bplease\b", t):
            return 1
        if re.search(r"\b(?:covers?|video|channel|page|mix|track|profile|new)\b", t):
            return 1
    if re.search(r"\b(?:watch|see|visit)\s+my\s+(?:video|channel|page|covers?|mix)\b", t):
        return 1
    return -1

def lf_song_age_nostalgia_ham(text):
    import re
    t = (text or "").lower()
    if re.search(r"https?://|www\.|\.com|check\s*(out|this)|subscribe|channel|follow|money", t):
        return -1
    if re.search(r"\b\d{1,2}\s+years?\b", t) and re.search(r"\b(song|video|music|ago|old|since|now|soon)\b", t):
        return 0
    if re.search(r"feel(?:s|ing)?\s+old|time\s+flies|can'?t\s+believe|nostalgi|back\s+in\s+(?:19|20)\d\d|still\s+(?:listening|watching|here)|years?\s+(?:ago|old|since)|who\s+else\b", t):
        return 0
    return -1

def lf_beggar_thumbup_spam(text):
    import re
    t = (text or "").lower()
    if len(t) < 60:
        return -1
    cues = 0
    if re.search(r"thumb\w*\s+(this|it|my)?\s*(comment)?\s*up|like\s+this\s+comment|upvote|hit\s+the\s+like|give\s+me\s+a\s+like|thumbs?\s+up\s+my", t):
        cues += 1
    if re.search(r"skip(?:ping)?\s+(these|this|the)\s+comment|most of you.*skip|no\s+money|no\s+chance|change\s+my\s+life|get\s+heard|advertis\w*|take\s+half\s+a\s+second|take\s+a\s+(second|moment)", t):
        cues += 1
    if re.search(r"thank\s*(s|you)", t):
        cues += 1
    if cues >= 2:
        return 1
    return -1



def lf_promo_imperative_lexicon(text):
    import re
    t = text.lower()
    promo = ['subscribe', 'please subscribe', 'check out', 'check my', 'click', 'follow', 'like and share', 'like&subscribe', 'download', 'visit', 'buy', 'order', 'promo', 'giveaway', 'sign up', 'join', 'remix', 'channel', 'my page', 'free', 'prize', 'win', 'new video', 'music video']
    organic = ['love this', 'beautiful', 'memories', 'reminds me', 'voice', 'lyrics', 'watching in', 'amazing', 'favorite', 'childhood', 'nostalgia', 'miss', 'happy', 'thank you', 'great video', 'best song', 'underrated', 'sings', 'melody']
    p = 0
    for w in promo:
        if ' ' in w or '&' in w:
            if w in t:
                p += 1
        else:
            if re.search(r'\b' + w + r'\b', t):
                p += 1
    o = 0
    for w in organic:
        if ' ' in w:
            if w in t:
                o += 1
        else:
            if re.search(r'\b' + w + r'\b', t):
                o += 1
    if 'please subscribe' in t:
        p += 1
    if p >= 2 and p > o:
        return 1
    if p >= 1 and o == 0 and re.search(r'\b(please|guys|everyone)\b', t):
        return 1
    return -1

def lf_song_appreciation_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(subscribe|check out|click|follow|my channel|link|download|giveaway|promo|visit|channel)\b', t):
        return -1
    if re.search(r'https?://|www\.|\.com\b', t):
        return -1
    cues = ['song', 'voice', 'lyrics', 'melody', 'memories', 'nostalgia', 'beautiful', 'amazing', 'favorite', 'favourite', 'childhood', 'i miss', 'miss it', 'happy', 'underrated', 'sings', 'singing', 'meaningful', 'vibe', 'dance', 'love this', 'thank you', 'great', 'best', 'nice']
    n = 0
    for c in cues:
        if ' ' in c:
            if re.search(r'\b' + c.replace(' ', r'\s+') + r'\b', t):
                n += 1
        else:
            if re.search(r'\b' + c + r'\b', t):
                n += 1
    if n >= 2 and re.search(r'\b(i|me|my|we|she|he|they)\b', t):
        return 0
    return -1

def lf_video_link_engagement_spam(text):
    import re
    t = text.lower()
    link = re.search(r'(watch\?v=|youtu\.be/|/watch\?|youtube\.com/watch)', t)
    eng = re.search(r'\b(like|subscribe|sub|check|comment|share|click|please|new)\b', t)
    if link and eng:
        return 1
    if re.search(r'like\s*&\s*subscribe|like\s+and\s+subscribe|like\s*&\s*sub\b|subscribe\s*&\s*like', t):
        return 1
    if link and len(t.split()) <= 6:
        return 1
    return -1



def lf_bare_url_only_spam(text):
    import re
    t = text.strip()
    if len(t) < 4 or len(t) > 220:
        return -1
    urls = re.findall(r'(?:https?://|www\.)\S+|\b[A-Za-z0-9\-]{2,}\.(?:com|net|org|gl|be|me|tv|co)\S*', t, re.I)
    if not urls:
        return -1
    rest = t
    for u in urls:
        rest = rest.replace(u, ' ')
    rest = re.sub(r'[\s,.;:!?()\[\]<>&_\-]+', ' ', rest).strip()
    if len(rest) <= 12:
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_nonpromo_utterance_ham, lf_checkout_directive_nolink, lf_song_age_nostalgia_ham, lf_beggar_thumbup_spam, lf_promo_imperative_lexicon, lf_song_appreciation_ham, lf_video_link_engagement_spam, lf_bare_url_only_spam]
