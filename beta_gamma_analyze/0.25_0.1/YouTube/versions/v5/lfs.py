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
    if re.search(r"\bsub\s+(?:me|4|to|for)\b|\bsub4sub\b|\blike\s+this\s+(?:comment|video)\s*(?:of\s+your)?\b|\bcomment\s+back\b", text):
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



def lf_short_fan_casual_ham(text):
    import re
    t = text.lower().strip()
    if len(t) > 35:
        return -1
    if re.search(r'https?://|www\.|\.com|\bcheck\b|\bsubscribe\b|\bfollow\b|\bplease\b|\bclick\b|\bjoin\b|\bmoney\b|\badvert\b|\blink\b|\bdownload\b', t):
        return -1
    words = re.findall(r'[a-z]+', t)
    if not words:
        return -1
    if re.search(r'^(wow|hi|hello|hey|oh|ah|yeah|yay|woo|haha|lol)\b', t):
        return 0
    if len(words) >= 2 and len(set(words)) < len(words):
        return 0
    if re.search(r'\b(u|you)\s+(are|r)\s+(so\s+)?[a-z]{3,}\b', t):
        return 0
    if len(words) == 1 and len(t) <= 20:
        return 0
    return -1

def lf_comment_upvote_plea_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(thumb|thumbs|upvote)\b.{0,18}\b(this|my)\s+(comment|post|reply|video)\b', t):
        return 1
    if re.search(r'\blike\s+(my|this)\s+(comment|post|reply)\b|\bgive\s+(me|this)\s+a\s+(like|thumbs\s*up)\b|\bvote\s+for\s+(me|my)\b', t):
        return 1
    return -1



def lf_multi_promo_cooccurrence(text):
    import re
    t = text.lower()
    checkout = re.search(r'\bcheck\s*(?:\w+\s+){0,2}out\b|\bcheckout\b', t)
    strong = checkout or re.search(r'\bsubscrib\w*|\bsub\s*(?:4|for|to|back)\b|\bmy\s+(?:channel|page|videos?|music|songs?|covers?|playlist)\b|\bvisit\s+\w|\bclick\s+(?:here|on|the|my|this|link|it)\b|\bdownload\b|\bfollow\s+me\b|\bsearch\s+(?:for|up|me|my)\b|\bgo\s+to\s+my\b', t)
    if not strong:
        return -1
    if checkout and not re.search(r'\b(?:this|that|the)\s+(?:song|video|movie|lyrics|track|music)\b|\bi\s+(?:love|like|recommend)\b|\bfavorite\b', t):
        return 1
    n = 1
    if re.search(r'\b(?:channel|playlist|upload|uploads)\b', t):
        n += 1
    if re.search(r'\b(?:guys|yall|everyone|folks|pls|plz|please|all\s+u|u\s+all|you\s+all)\b|\by.all\b', t):
        n += 1
    if re.search(r'\b(?:watch|view|views|like|comment|share|support|join|follow)\b', t):
        n += 1
    if re.search(r'\b(?:video|videos|music|songs?|covers?|lyrics)\b', t):
        n += 1
    if n >= 2:
        return 1
    return -1

def lf_bare_url_spam(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.[a-z0-9-]+', t):
        return 1
    if re.search(r'\b[a-z0-9][a-z0-9-]{1,30}\.(?:com|net|org|info|tv|co|biz)\b', t):
        return 1
    if re.search(r'\b[a-z0-9-]{2,20}\.[a-z]{2,4}/\S', t):
        return 1
    return -1

def lf_song_reflection_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|\.net\b|\.info\b', t):
        return -1
    if re.search(r'\bsubscrib\w*|\bchannel\b|\bcheck\s*(?:\w+\s+){0,2}out\b|\bcheckout\b|\bvisit\b|\bdownload\b|\bclick\b|\bfollow\s+me\b|\bmy\s+(?:video|channel|page)\b|\bfree\s+(?:download|gift|money)\b|\bgiveaway\b', t):
        return -1
    if not re.search(r'\b(?:song|songs|music|lyrics?|tune|track|melody)\b', t):
        return -1
    cues = re.findall(r'\b(?:years?|ago|remember|memories|memory|miss|missed|old|time|times|hear|hearing|heard|felt|feel|feels|think\s+about|brings?\s+back|sad|happy|love|loved|beautiful|voice|sing|sings|sang|singing|dance|dancing|childhood|goosebumps|underrated|meaningful|cry|cried|heart|nice|amazing)\b', t)
    if len(cues) >= 1:
        return 0
    return -1



def lf_nostalgia_time_reflection_ham(text):
    import re
    t = (text or "").lower()
    if re.search(r"(who(?:se|'s| is)?\s+(watching|listening)|still (watching|listening)|watching (this|it) in (19|20)\d\d|listening (this|it) in (19|20)\d\d|(back )?in (19|20)\d\d|years? (ago|since|old)|throwback|nostalgia|time flies|can'?t believe (it'?s|its) been|been \d+ years|5 years)", t):
        if not re.search(r"(subscribe|channel|money|bucks|survey|paid|link|download|click|promo|offer|giveaway|winner|prize|http|www\.)", t):
            return 0
    return -1

def lf_long_commercial_pitch_lex(text):
    t = (text or "").lower()
    if len(t) < 120:
        return -1
    spam_terms = ["advertis", "promot", "subscribe", "subscriber", "channel", "upvote", "thumb", "like this comment", "skip these comments", "heard", "support my", "my music", "my video", "my song", "follow", "click", "download", "giveaway", "winner", "prize", "cash", "bucks", "survey", "paid", "income", "monthly", "offer", "free", "link"]
    ham_terms = ["love this song", "love this video", "best song", "best video", "nostalgia", "memories", "childhood", "beautiful voice", "amazing voice", "favorite", "thank you", "years ago", "listening", "listen to", "talent", "beautiful", "so good", "masterpiece"]
    s = sum(1 for w in spam_terms if w in t)
    h = sum(1 for w in ham_terms if w in t)
    if s >= 3 and h <= 1:
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_fan_casual_ham, lf_comment_upvote_plea_spam, lf_multi_promo_cooccurrence, lf_bare_url_spam, lf_song_reflection_ham, lf_nostalgia_time_reflection_ham, lf_long_commercial_pitch_lex]
