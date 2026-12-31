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



def lf_checkout_imperative_spam(text):
    import re
    t = text.lower()
    if re.search(r"\b(my|our)\s+(video|videos|cover|covers|channel|music|song|page|profile|content|work)\b", t):
        if re.search(r"\b(check out|check|watch|see|visit|look at)\b", t):
            return 1
    if re.match(r"\s*check\s*out\b", t) and len(t.strip()) < 50 and "?" not in t:
        if not re.search(r"\b(song|music|video|cover|listen|watch)\b", t):
            return 1
    if re.search(r"\bcheck out\b", t) and re.search(r"https?://|www\.|\.com\b|\.co\.uk\b|\.net\b", t):
        return 1
    if re.search(r"\b(subscribe to my|follow my|follow me|visit my|check my)\b", t):
        return 1
    if re.search(r"\b(check out|look at|watch|see|visit)\b", t) and re.search(r"\b(this|the new|new|this new)\b", t) and not re.search(r"\?|\b(why|what|how|when|where|which|is it|do you|did you|can you|opinion|thoughts)\b", t):
        if re.search(r"\b(please|pls|guys|everyone|yall|y'all|link)\b", t) or re.search(r"https?://|www\.", t):
            return 1
    return -1

def lf_nostalgia_time_ham(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\.com\b", t):
        return -1
    if re.search(r"\b(subscribe|check out|follow me|my channel|my video|promo|giveaway|free)\b", t):
        return -1
    time_cue = re.search(r"\b(\d+\s*(years?|yrs?)|years? ago|years? old|years? since|year old|decade|a long time|long time ago|childhood|when i was (a )?(kid|young)|time flies|felt old)\b", t)
    media_cue = re.search(r"\b(song|music|video|album|track|band|artist|listen|listening|heard|remember|nostalgia|nostalgic|favorite)\b", t)
    if time_cue and media_cue:
        return 0
    if time_cue and re.search(r"\b(i|we) (felt|feel|remember|miss|love|grew up)\b", t):
        return 0
    if time_cue and len(t.strip()) < 60 and not re.search(r"\b(subscribe|check|follow|link|free|money|giveaway|promo)\b", t):
        return 0
    return -1

def lf_fan_address_ham(text):
    import re
    t = text.lower()
    if len(t.strip()) > 120:
        return -1
    if re.search(r"https?://|www\.|\.com\b|\b(subscribe|check out|follow|winner|prize|claim|free|money|earn|visit|click|giveaway|give away)\b", t):
        return -1
    affection = ["i love", "ilove", "love u", "love you", "i like", "i adore", "my favorite", "fan of", "best song", "best video", "amazing song", "beautiful song", "u r", "u are", "you are", "you're", "youre"]
    hits = sum(1 for w in affection if w in t)
    neg = re.search(r"\b(fake|scam|hate|worst|boring|trash|garbage|stupid|idiot|shut up|kill|die)\b", t)
    if hits and not neg:
        return 0
    return -1

def lf_plea_begging_spam(text):
    import re
    t = text.lower()
    if not re.search(r"\b(subscribe|follow|like|thumb|upvote|vote|share|support|promote|comment|check)\b", t):
        return -1
    if not re.search(r"\b(please|pls|help|i need|need your|beg|guys|everyone|youtubers|take a second|half a second)\b", t):
        return -1
    scarcity = re.search(r"\b(no money|don't have|don&#39;t have|dont have|can't afford|cant afford|struggling|poor|small channel|new channel|dream|change my life|no chance|getting heard|advertis|support me|support my|my life)\w*\b", t)
    target = re.search(r"\b(this comment|this video|my comment|my channel|my video|my page|my music|my covers|my content)\b", t)
    if scarcity or target:
        return 1
    return -1



def lf_short_music_reaction_ham(text):
    import re
    t = text.strip().lower()
    if len(t) > 45:
        return -1
    if re.search(r'(https?://|www\.|href=|\.com|subscribe|\bsub\b|channel|check\s+out|search|follow|join|click|free|money|bucks|\d)', t):
        return -1
    if re.search(r'\b(song|music|dance|sing|vocals|voice|beat|wow|amazing|superb|beautiful|love|nice|good|great)\b', t):
        return 0
    words = re.findall(r'[a-z]+', t)
    if len(words) >= 2 and len(set(words)) <= max(1, len(words) // 2):
        return 0
    return -1

def lf_search_channel_redirect_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(search\s+up|look\s+up|just\s+search|search\s+for)\b', t):
        return 1
    if re.search(r'\b(check\s+out|go\s+to|see)\b.{0,60}\b(channel|page|profile|cover|dance|music|girl|guy|guys)\b', t):
        return 1
    if re.search(r'\bchannel\b', t) and re.search(r'\b(check|search|subscribe|yall|guys|go\s+to|my|his|her|their)\b', t):
        return 1
    return -1

def lf_like_subscribe_bait_spam(text):
    import re
    t = text.lower()
    if re.search(r'\blike\s*(&|and|&amp;|\+)\s*subscribe\b', t):
        return 1
    if re.search(r'\blike\s+(this|my)\s+(comment|video|post)\b', t) and re.search(r'\b(subscribe|sub|hearing|year|share|comment)\b', t):
        return 1
    if '/watch?v=' in t and re.search(r'\b(like|subscribe|sub)\b', t):
        return 1
    if re.search(r'\b(subscribe|sub)\b', t) and re.search(r'\b(like|comment|share)\b', t) and re.search(r'\b(my|this|channel|video|comment)\b', t):
        return 1
    return -1

def lf_reflective_music_lexicon_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|href=|\bsubscribe\b|\bsub\b|channel|check\s+out|search\s+up|follow|join|click|download|promo|free)', t):
        return -1
    terms = re.findall(r'\b(meaningful|meaning|memories|memory|miss|underrated|happy|dance|dances|sing|sings|voice|language|languages|smile|beautiful|heart|soul|vibe|vibes|love|favorite|best|feelings|emotional|different|bad|wow|nice)\b', t)
    if len(terms) >= 2:
        return 0
    if re.search(r'\b(underrated|meaningful|memories|miss it|brings? back|so happy|no meaning|bad choice|all the time)\b', t):
        return 0
    return -1

def lf_money_link_redirect_spam(text):
    import re
    t = text.lower()
    if re.search(r'(paid\s+survey|from\s+home.{0,40}\b(work|paid|survey)|give\s+up\s+working)', t) and re.search(r'(\$\s*\d|\b\d{2,}\s*(bucks|dollars)|\bper\s+month\b|a\s+month|income|cash)', t):
        return 1
    if re.search(r'\b\d{3,}\s*(bucks|dollars)\b', t) and re.search(r'\b(survey|paid|working|home|income)\b', t):
        return 1
    if re.search(r'\b[a-z0-9]{2,5}\.[a-z]{2,4}\s*/\s*[a-z0-9]{3,}\b', t):
        return 1
    if re.search(r'(https?://|www\.|href=)', t) and re.search(r'\b(follow|join|add\s+me|click|page|group|profile|fan|seguir|segue)\b', t):
        return 1
    return -1



def lf_domain_promo_spam(text):
    import re
    t = text.lower()
    fw = sum(1 for ch in text if 0xFF01 <= ord(ch) <= 0xFF5E)
    if fw >= 6:
        return 1
    has_url = re.search(r'https?://|ｈｔｔｐ|www\s*\.', t)
    url_like = re.search(r'[a-z0-9][a-z0-9\-]{2,}\s*(?:\.|\s+)\s*(?:com|net|org|info|biz|tk|co|ru)\b', t)
    if not (has_url or url_like):
        return -1
    cues = ('check', 'click', 'join', 'free', 'best', 'download', 'purchase', 'buy', 'order', 'subscribe', 'follow', 'discount', 'cheap', 'price', 'money', 'thousand', 'friend', 'affiliate', 'partner', 'channel', 'page', 'site', 'deal', 'sale', 'offer', 'thumbs', 'new', 'cool')
    if any(c in t for c in cues):
        return 1
    compact = re.sub(r'[^a-z0-9]', '', t)
    if len(compact) >= 12 and len(compact) * 2 >= len(t):
        return 1
    return -1

def lf_personal_meta_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\bcom\b|subscrib|check\s*out|click\s|money|giveaway|promo|\$\d|link\s+in|follow\s+me|buy|discount|price|download', t):
        return -1
    cues = ('i think', 'i believe', 'i don.?t', 'every time i hear', 'i watched', 'i came here', 'i.?m here because', 'whose watching', 'who.?s watching', 'who is watching', 'who else', 'anyone watching', 'anyone else', 'watching this in', 'listening to this in', 'hi-5', 'hi5', 'in 20\d{2}', 'in 19\d{2}', 'bad choice', 'overrated', 'not a fan', 'don.?t understand', 'disappointed', 'makes me feel', 'i miss', 'goosebumps', 'nostalgia', 'this deserves')
    score = 0
    for p in cues:
        if re.search(p, t):
            score += 1
    if score == 0:
        return -1
    has_topic = re.search(r'\b(song|video|music|views|singer|band|album|this|it|goal|girl)\b', t)
    if score >= 2 or has_topic:
        return 0
    return -1

def lf_subscribe_channel_promo_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(i|i.?ve|i have|we|already|just|finally)\s+(just\s+|already\s+|finally\s+)?(subscribed|subscribing)\b', t):
        return -1
    if re.search(r'(please\s+subscrib|subscrib\w*\s+(to\s+)?(my|me|our|us)\b|don.?t\s+forget\s+to\s+subscrib|click\s+(the\s+|on\s+)?subscrib|subscrib\w*\s+here|subscribe\s+for\s+more|subscrib\w*\s+and\s+(like|share))', t):
        return 1
    if re.search(r'(suscr[ií]\w*|abonn\w*|s.?abonner|iscriv\w*|inscrev\w*|inscri\w*|подпис\w*|チャンネル登録|구독)', t):
        return 1
    if re.search(r'subscrib\w*', t) and re.search(r'\b(check|click|link|enlace|remix|follow|new video|my video|page)\b', t):
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_checkout_imperative_spam, lf_nostalgia_time_ham, lf_fan_address_ham, lf_plea_begging_spam, lf_short_music_reaction_ham, lf_search_channel_redirect_spam, lf_like_subscribe_bait_spam, lf_reflective_music_lexicon_ham, lf_money_link_redirect_spam, lf_domain_promo_spam, lf_personal_meta_ham, lf_subscribe_channel_promo_spam]
