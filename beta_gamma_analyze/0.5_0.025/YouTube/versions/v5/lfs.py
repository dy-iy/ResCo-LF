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
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\bsub\s+me\b|\blike\s+this\s+comment\b|\bcomment\s+(?:if|below)\b|\bhit\s+(?:the\s+)?like\b|\bif\s+you\s+do(?:n'?t)?\s+like\b", text):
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



def lf_short_clean_exclamation_ham(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 60:
        return -1
    if re.search(r'https?://|www\.|\.(?:com|net|org|co\.uk)\b', t):
        return -1
    if re.search(r'\b(?:check|subscribe|follow|channel|link|free|money|please|watch|join|click|buy|sale|promo|giveaway|follower|sub4sub)\b', t):
        return -1
    if re.search(r'\d', t):
        return -1
    words = re.findall(r"[a-z']+", t)
    if not words:
        return -1
    if len(words) == 1 and len(words[0]) >= 3:
        return 0
    if re.search(r'\b(\w{2,})\s+\1\b', t):
        return 0
    if re.search(r'\b(?:i\s*love|love|wow|hi|hey|hello|oh|eh|ah|la|yeah|yay|lol|amazing|beautiful|nice|great|cute|cool|awesome|bad|good|weird|weirdo|best|worst)\b', t):
        return 0
    if re.search(r'\b(?:u|you)\s+are\s+(?:so\s+)?\w+', t):
        return 0
    if re.search(r'[!?]', t):
        return 0
    return -1

def lf_social_join_promo(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:check\s*out|subscribe\s+to|follow\s+me|join)\b.{0,40}\b(?:my|our)\b.{0,25}\b(?:channel|video|videos|page|covers|music|content|community|group)\b', t):
        return 1
    if re.search(r'\b(?:make\s+(?:\w+\s+){0,2}new\s+friends|join\s+the\s+movement|new\s+friends\s+every\s*day)\b', t):
        return 1
    if re.search(r'\bcheck\s*out\s+(?:my|our)\b', t):
        return 1
    if text.strip() and text.strip() == text.strip().upper() and re.search(r'\b(?:check\s*out|subscribe|follow|join|watch)\b', t):
        return 1
    if re.search(r'\b(?:please\s+)?(?:check\s*out|watch)\b.{0,20}\bplease\b', t):
        return 1
    return -1

def lf_nostalgia_time_song(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(?:check|subscribe|follow|channel|link|free|money|please|watch|join|click|buy|sale)\b', t):
        return -1
    if re.search(r'\b(?:years?\s+(?:ago|old|soon)|ago\s+damn|felt\s+old|remember\s+when|childhood|back\s+in\s+the\s+day|this\s+song\s+was)\b', t):
        return 0
    if re.search(r'\b(?:realized|realised)\b.{0,40}\b(?:song|years?)\b', t) and re.search(r'\b(?:old|ago|years?)\b', t):
        return 0
    return -1

def lf_like_begging_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:thumb(?:\s+this|\s+my)?\s+comment\s+up|thumbs?\s+up\s+(?:this|my)\s+comment|upvote\s+(?:this|my)\s+comment|like\s+(?:this|my)\s+comment|give\s+this\s+comment\s+a\s+(?:like|thumbs?\s+up)|help\s+me\s+get\s+(?:noticed|heard))\b', t):
        return 1
    if len(t) >= 80 and re.search(r'\b(?:no\s+money\s+for\s+advertis\w*|can.t\s+afford\s+advertis\w*|take\s+(?:half\s+)?a\s+second|change\s+my\s+life)\b', t) and re.search(r'\b(?:please|thanks|thank\s+you|thumb|like|upvote|share)\b', t):
        return 1
    return -1



def lf_subscribe_solicit_spam(text):
    import re
    t = text.lower()
    if not re.search(r'subs?crib|suscrib', t):
        return -1
    if re.search(r"\b(i|we)\s+(already\s+|have\s+|just\s+)?subscrib", t) or re.search(r"\bi'?ve\s+(already\s+|just\s+)?subscrib", t):
        return -1
    cue = r"(\bplease\b|\bkindly\b|\bguys\b|\bmy channel\b|\bmy page\b|\bmy video\b|\bmy song\b|don'?t forget|\bmake sure\b|\bbe sure\b|\bcome on\b|\bwatch\b|\bshare\b|\bcomment\b|\bcheck\b|\bbelow\b|\bdescription\b|\blink\b|like\s*&\s*sub|subscribe\s+you)"
    if re.search(cue, t):
        return 1
    if re.search(r'\bSUBSCRIBE\b', text):
        return 1
    return -1

def lf_song_emotion_comment_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|/watch\?v=|youtu\.be/|subs?crib|suscrib|my channel|my page|my video|\bcheck\b|search up|just search|click|link below|description|giveaway|follow me)', t):
        return -1
    if not re.search(r'\bsongs?\b|\bmusic\b|\bsinger\b|\bmelody\b|\bvoice\b|\bcover\b', t):
        return -1
    if re.search(r'\b(sad|miss|memories|memory|remember|think about|feeling|feel|nostalgia|childhood|goosebumps|cry|cried|tears|emotional|heart|love|loved|beautiful|amazing|underrated|happy|favourite|favorite|best)\b', t):
        return 0
    return -1

def lf_search_directive_spam(text):
    import re
    t = text.lower()
    if not t:
        return -1
    pats = [
        r'\b(search|look)\s+(it|him|her|them|this|that|these)\s+up\b',
        r'\bjust\s+search\b',
        r'\bsearch\s+up\b',
        r'\bsearch\s+(for\s+)?(the\s+)?(name|song|video|channel|cover|remix|girl)\b',
        r'\bgoogle\s+(it|him|her|them|this|that|the\s+name)\b',
        r'\btype\s+[^.]{0,30}(in|on)\s+(the\s+)?(search|youtube|google)\b',
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_promo_directive_lexicon_spam(text):
    import re
    if not text:
        return -1
    t = ' ' + text.lower() + ' '
    t = re.sub(r'<[^>]+>', ' ', t)
    directives = ['check', 'checkout', 'check out', 'visit', 'go to', 'click', 'download', 'subscribe', 'follow', 'add me', 'watch my', 'listen to my', 'look at', 'buy', 'order', 'join', 'sign up', 'contact', 'message me']
    commercial = ['my channel', 'my page', 'my music', 'my song', 'my video', 'my track', 'my mix', 'my cover', 'my profile', 'new song', 'new video', 'new track', 'new mix', 'link below', 'link in', 'description', 'link', 'free', 'money', 'offer', 'deal', 'promotion', 'giveaway', 'prize', 'contest', 'support my', 'channel', 'thumbs up', 'like and', 'share and']
    social = ['instagram', 'twitter', 'facebook', 'tiktok', 'snapchat', 'soundcloud', 'spotify', 'itunes', 'ig', 'fb', 'tw']
    d = sum(1 for p in directives if p in t)
    c = sum(1 for p in commercial if p in t)
    s = sum(1 for p in social if p in t)
    if d >= 1 and (c + s) >= 1:
        return 1
    if c >= 2 and s >= 1:
        return 1
    if s >= 2 and d >= 1:
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_clean_exclamation_ham, lf_social_join_promo, lf_nostalgia_time_song, lf_like_begging_spam, lf_subscribe_solicit_spam, lf_song_emotion_comment_ham, lf_search_directive_spam, lf_promo_directive_lexicon_spam]
