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
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|sub4sub|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:like\s+this\s+comment|comment\s+below)\b", text):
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



def lf_short_nonpromo_reaction_ham(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 40:
        return -1
    if re.search(r'(?:https?://|www\.|\.com\b|\.net\b|\.org\b|\bcheck\b|subscrib|\bfollow\b|\bsub\b|my\s+(?:channel|video|page|cover)|\bplease\b|\bplz\b|\bpls\b|advert|free|download|click|visit|\bpage\b|\bprofile\b|money|buy|shop|order|promo|join\b)', t):
        return -1
    if re.search(r'\b(?:wow|hi|hello|hey|yeah|yes|yay|eh|haha|lol|omg|ah|oh|mhm|woo|bravo|amen)\b', t):
        return 0
    words = re.findall(r'[a-z]+', t)
    if 0 < len(words) <= 5 and re.search(r'\b(?:love|great|best|nice|good|beautiful|amazing|awesome|funny|cute|cool|perfect|favorite|classic|sweet|pretty|like)\b', t):
        return 0
    if re.search(r'\b([a-z]{2,})\b(?:\s+(?:eh|oh|ah|yeah|la|na|hey))*\s+\b\1\b', t):
        return 0
    return -1

def lf_comment_plea_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:please|plz|pls)\s+(?:like|thumb|upvote|check|visit|see|subscribe|follow|share)\s+(?:this\s+comment|my|me|us|it\s+up|our|the\s+(?:comment|page|profile))\b', t):
        return 1
    if re.search(r'\b(?:thumbs?\s+up\s+(?:this|my)\s+comment|like\s+my\s+comment|upvote\s+my\s+comment|thumb\s+this\s+comment|thumb\s+this\s+up|like\s+this\s+comment)\b', t):
        return 1
    if re.search(r'\b(?:i have no money|no money for advert\w*|no chance of getting heard|not a chance to be heard|change my life|help me get heard|support my (?:dream|channel|music)|give me a chance)\b', t):
        return 1
    if re.search(r'\bfor real[.,!]?\s*thank\w*', t):
        return 1
    return -1

def lf_nostalgia_timeframe_ham(text):
    import re
    t = text.lower()
    if re.search(r'(?:https?://|www\.|\.com\b|\bsubscribe\b|\bcheck\s+out\b|\bmy\s+(?:channel|video|page|cover)\b|\bplease\b)', t):
        return -1
    if re.search(r'\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty)\s+years?\s+(?:old|ago|since|now|back|passed)\b', t):
        return 0
    if re.search(r'\b(?:this|that|the)\s+(?:song|video|music|track)\s+(?:is|was|has)\s+(?:now\s+|already\s+|soon\s+)?(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty)\s+years?', t):
        return 0
    if re.search(r'\b(?:felt|feel)\s+old\b', t):
        return 0
    if re.search(r'\b(?:brings?\s+back|takes?\s+me\s+back|brings?\s+me\s+back)\b[^.!?]{0,25}\b(?:memories|childhood|old\s+days|past)\b', t):
        return 0
    return -1

def lf_bare_short_link_spam(text):
    import re
    t = text.lower()
    urls = re.findall(r'(?:https?://|www\.)\S+|\b[a-z0-9-]+\.(?:com|net|org|co\.uk|info|tv|me|ly|gl|be)\b\S*', t)
    if not urls:
        return -1
    stripped = t
    for u in urls:
        stripped = stripped.replace(u, ' ')
    words = re.findall(r'[a-z]+', stripped)
    if len(words) <= 3:
        return 1
    ham_terms = re.search(r'\b(?:song|video|music|voice|love|great|amazing|beautiful|best|nice|good|performance|remember|years|cried|childhood|better)\b', stripped)
    if len(words) <= 8 and not ham_terms:
        return 1
    return -1



def lf_promo_lexicon_balance(text):
    import re
    t = text.lower()
    promo = len(re.findall(r'\b(check|subscribe|channel|link|click|follow|join|share|search|watch|visit|download|stream|remix|cover|page|profile|friends|group|comment|video|new)\b', t))
    cta = len(re.findall(r'\b(check\s*out|link\s+(?:below|in\s+bio)|click\s+here|search\s+up|follow\s+me|join\s+my|like\s+and\s+subscribe)\b', t))
    ham = len(re.findall(r'\b(love|beautiful|voice|lyrics|memory|memories|remember|childhood|nostalgic|amazing|great|best|sad|happy|feeling|feels|sang|singing|miss|years|views|nice|favorite|favourite|emotional|touching|heard|bad)\b', t))
    pscore = promo + 2 * cta
    if pscore >= 3 and pscore - ham >= 2:
        return 1
    return -1

def lf_soft_like_request_spam(text):
    import re
    t = text.lower()
    req = re.search(r'\b(please|pls|plz|don.?t\s+forget\s+to)\b.{0,35}\b(like|thumbs\s*up|favourite|favorite|share|comment|subscribe)\b', t)
    give = re.search(r'\b(put|give|leave|drop|hit)\s+(?:a\s+|us\s+a\s+)?(like|thumbs\s*up|comment|sub)\b', t)
    mymedia = re.search(r'\b(like|share|comment|subscribe)\s+(?:my|our|this)\s+(video|song|channel|cover|post|remix|track)\b', t)
    cta = re.search(r'\b(like\s+and\s+subscribe|subscribe\s+and\s+like|like\s+share\s+subscribe)\b', t)
    if req or give or mymedia or cta:
        return 1
    return -1



def lf_domain_cta_visit_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\b(visit|go to|check|see|click|order|buy|get|try)\b', t):
        return -1
    domain = r'(?:\b[a-z0-9-]{2,}\s*\.\s*[a-z]{2,4}\b)|(?:\b[a-z0-9-]{2,}\s+(?:com|net|org|nl|info|io|co)\b)'
    if re.search(domain, t):
        return 1
    return -1

def lf_song_opinion_context_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|\.net\b|\.org\b|\bsubscribe\b|\bcheck out\b|\bfollow\b|\bvisit\b|\bbuy\b|\bprice\b|\$', t):
        return -1
    music = r'\b(song|songs|music|lyrics|melody|voice|singer|album|track|tune|sound)\b'
    opinion = r'\b(good|great|bad|beautiful|meaningful|underrated|love|loved|sad|miss|memories|memory|vibe|vibes|better|best|favorite|amazing|awesome|nice|happy|feel|feels)\b'
    if re.search(music, t) and re.search(opinion, t):
        return 0
    return -1

def lf_music_memory_attachment_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b(subscribe|follow|visit|buy|click|channel|promo|giveaway)\b|\$', t):
        return -1
    music = r'\b(song|songs|music|melody|voice|lyrics|album|track|tune)\b'
    memory = r'\b(every time i hear|i remember|brings? back|bring back|memories|childhood|grew up|years ago|nostalgia|nostalgic|i miss|will miss|thinking about|think about)\b'
    feeling = r'\b(happy|sad|feel|feels|feeling|vibe|vibes|meaningful|special|beautiful)\b'
    if re.search(music, t) and (re.search(memory, t) or re.search(feeling, t)):
        if re.search(r'\b(i|my|me|we|us)\b', t) or re.search(memory, t):
            return 0
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_nonpromo_reaction_ham, lf_comment_plea_spam, lf_nostalgia_timeframe_ham, lf_bare_short_link_spam, lf_promo_lexicon_balance, lf_soft_like_request_spam, lf_domain_cta_visit_spam, lf_song_opinion_context_ham, lf_music_memory_attachment_ham]
