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
    raw = text
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscrib\w*|sub\s+me|sub4sub|my\s+channel|follow\s+me|earn|prize|check\s+out|click\s+the\s+link|like\s+this\s+(?:comment|video)|comment\s+if|like\s+if|who\s+else)\b", text):
        return ABSTAIN
    letters = [c for c in raw if c.isalpha()]
    if len(letters) >= 20 and sum(1 for c in raw if c.isupper()) / len(letters) > 0.8:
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



def lf_short_neutral_comment_ham(text):
    import re
    t = text.strip().lower()
    if len(text) > 35:
        return -1
    if re.search(r'https?://|www\.|\.(com|net|org)\b|@|\b(check|subscribe|sub|follow\w*|visit|click|link|channel|page|download|please|watch|like|share|join|support|promo|cover\w*)\b', t):
        return -1
    if re.search(r'\b(my|our)\s+(channel|video|page|music|song|cover|account|profile)\b', t):
        return -1
    if re.search(r'\d', t):
        return -1
    words = re.findall(r"[a-z']+", t)
    if not words:
        return -1
    if len(words) <= 6:
        return 0
    return -1

def lf_checkout_spam(text):
    import re
    t = text.lower()
    if re.search(r'\bcheck\s*(out|this|my|the)\b|\bcheckout\b', t):
        return 1
    if re.search(r'\bcheck\b', t) and re.search(r'https?://|www\.|\.(com|net|org|ly|co)\b|\bchannel\b|\bsubscribe\b|\bmy\s+(covers?|video|page|music|song)\b', t):
        return 1
    return -1

def lf_years_nostalgia_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|subscribe|channel|check out|link in|download|free', t):
        return -1
    if re.search(r'give (me|this|us|it|him|her)\b.{0,25}chance|thumbs? up|advertis|support (me|my)|check (my|out my)|my (music|channel|video|covers?|content|page|songs?)|take the time to read|read this|means a lot|appreciate (any|all) of you|few seconds of your life', t):
        return -1
    if re.search(r'\b(like this (comment|video)|like if you|comment (below )?if|comment if you|subscribe if|share if|type if)\b', t):
        return -1
    if not re.search(r'\byears?\b|\byrs?\b', t):
        return -1
    if re.search(r'\b\d{1,3}\s*(years?|yrs?)\b|\bfelt old\b|can.t believe|time flies|since (it|this|that|the song)|already\s*\d*\s*years?|years? ago|years? old|years? soon', t):
        return 0
    return -1

def lf_link_only_promo_spam(text):
    import re
    t = text.lower()
    if not re.search(r'https?://|www\.|\b[a-z0-9-]+\.(com|net|org|ly|co|gl|io)\b', t):
        return -1
    remainder = re.sub(r'https?://\S+|www\.\S+|\b[a-z0-9-]+\.(com|net|org|ly|co|gl|io)\S*', ' ', t)
    words = re.findall(r'[a-z]+', remainder)
    promo = re.findall(r'\b(check|subscribe|follow\w*|please|join|like|share|channel|page|friends?|guys|hey|new|free|click|visit|download|follower\w*)\b', remainder)
    ham = re.findall(r'\b(song|music|love|great|awesome|beautiful|voice|video|singer|performance|best|good|nice|bad|years?|views?)\b', remainder)
    if promo:
        return 1
    if len(words) <= 3 and not ham:
        return 1
    return -1



def lf_spaced_domain_redirect(text):
    import re
    t = text.lower()
    spaced = re.search(r"\b[a-z]{2,}\s+(com|net|org|info|co|tv|xyz|site|shop)\b", t) or re.search(r"\bw{1,3}\s+[a-z]{4,}", t)
    if not spaced:
        return -1
    if re.search(r"(visit|check|go\s+to|click|look\s+at|here|link|offer|deal|free|profit|income|bucks|cash|money|best)", t):
        return 1
    return -1

def lf_opinion_critique_no_promo_ham(text):
    import re
    t = text.lower()
    if re.search(r"(subscribe|suscrib|my channel|my video|https?://|www\.|bit\.ly|adf\.ly|visit|check out|thumbs?\s*up|like\s+this\s+comment|comment\s+below|money|survey)", t):
        return -1
    if not re.search(r"(song|songs|music|video|singer|artist|voice|lyrics|album|track|band|danc|perform)", t):
        return -1
    if not re.search(r"(underrated|overrated|better than|i think|i believe|in my opinion|meaningful|no meaning|memories|vibe|so happy|i will miss|miss it|bad choice|not the best|love this|amazing|best song|my fav)", t):
        return -1
    return 0

def lf_subscribe_cta_with_link(text):
    import re
    t = text.lower()
    if not re.search(r"(subscrib|suscrib)", t):
        return -1
    linkish = re.search(r"(https?://|www\.|youtu\.be|/watch\?v=|\.com|\.ly)", t)
    own = re.search(r"(my channel|my video|my page|on my channel|my new video|my parody|my cover|come on my)", t)
    if linkish or own:
        return 1
    return -1

def lf_engagement_bait_imperative(text):
    import re
    t = text.lower()
    if not re.search(r"(like\s+this\s+comment|like\s+my\s+comment|thumbs?\s*up\s+(this|my)\s+comment|like\s*&\s*subscribe|like\s+and\s+subscribe|comment\s+(below|this|if)|share\s+this|drop\s+a\s+like|put\s+a\s+like|likes?\s*&\s*sub)", t):
        return -1
    if re.search(r"(subscrib|suscrib|my channel|my video|channel\s+to\s+watch|come\s+on\s+my|check\s+out\s+my|survey)", t):
        return 1
    if re.search(r"(like\s+this\s+comment|like\s+my\s+comment|thumbs?\s*up\s+(this|my)\s+comment)", t):
        return 1
    return -1

def lf_obfuscated_shortlink_redirect(text):
    import re
    t = text.lower()
    short = re.search(r"(adf\.ly|bit\.ly|goo\.gl|tinyurl\.com|ow\.ly|is\.gd|tr\.im|/1[a-z0-9]{5,8})", t)
    obf = re.search(r"(delete\s+(the\s+)?space|remove\s+(the\s+)?space|copy\s+and\s+paste|paste\s+(this|it))", t)
    if not short and not obf:
        return -1
    if obf:
        return 1
    if re.search(r"(www|http|/1[a-z0-9]{5,8})", t):
        return 1
    return -1



def lf_subscribe_request_any(text):
    import re
    t = text.lower()
    if re.search(r"\b(i|i've|i have|i am|im|already|been)\s+(already\s+)?subscrib", t):
        return -1
    if not re.search(r"\bsubscrib|\bsubcribe|\bsubcrib|\bsubs\b", t):
        return -1
    if re.search(r"(please|plz|pls|kindly|remember to|don'?t forget|do not forget|make sure to|help|support|go)\s*,?\s*(to\s+|and\s+|n\s+)?(sub|subs|subscribe|subcribe|subscribing)", t):
        return 1
    if re.search(r"\b(sub|subs|subscribe|subcribe|subscribing)\s*(to\s+)?(me|us|my|our|this channel|the channel)\b", t):
        return 1
    if re.search(r"(subscribe|sub|subcribe)\s*(back|for\s+subscribe|4\s+subscribe|and\s+i)", t):
        return 1
    if re.search(r"(back|exchange|swap)\s*(sub|subs|subscribe)", t):
        return 1
    if re.search(r"\bsub(scribe|cribe)?s?\s*[!?]{2,}", t):
        return 1
    if re.search(r"^\s*(please\s+|plz\s+)?sub(scribe|cribe|s)?\s*[!.~]*\s*$", t):
        return 1
    return -1

def lf_thumb_bait_spam(text):
    import re
    t = text.lower()
    if not re.search(r"\bthumbs?\b", t):
        return -1
    if re.search(r"\bthumbs?\s+up\s+(if|for|when|whenever|to|so)\b", t):
        return 1
    if re.search(r"\bthumbs?\s+(this|my|the|that)\b[^.!?]{0,25}\bup\b", t):
        return 1
    if re.search(r"\b(give|drop|leave|hit|smash|tap)\b[^.!?]{0,25}\bthumbs?\s+up\b", t):
        return 1
    if re.search(r"\bthumbs?\s+up\b[^.!?]{0,30}\b(please|plz|guys|everyone|all|comment|comments)\b", t):
        return 1
    if re.search(r"\bthumbs?\s+up\s*!+\s*$", t):
        return 1
    if re.search(r"\blike\s+this\s+comment\b", t):
        return 1
    return -1

def lf_obfuscated_url_fullwidth(text):
    import re
    low = text.lower()
    if re.search(r"[Ａ-Ｚａ-ｚ]{3,}", text):
        return 1
    if re.search(r"\bh\s*t\s*t\s*p\s*[:：]\s*", low):
        return 1
    if re.search(r"\bh\s*x\s*x\s*p", low):
        return 1
    if re.search(r"\bw\s*w\s*w\b", low):
        return 1
    if re.search(r"\b[a-z0-9\-]{3,}\s+\.\s*(com|net|org|info|ru|tk|ly|biz)\b", low):
        return 1
    if re.search(r"\b[a-z0-9\-]{4,}\s*(\(dot\)|\[dot\]|\sdot\s)\s*(com|net|org)\b", low):
        return 1
    return -1

def lf_attraction_praise_ham(text):
    import re
    t = text.lower()
    if re.search(r"http|www\.|\bwww\b|subscrib|subcribe|\bsub\b|check out|\bvisit\b|\bchannel\b", t):
        return -1
    if len(t) > 140:
        return -1
    if re.search(r"\bso\s+(hot|sexy|beautiful|cute|pretty|gorgeous|handsome)\b", t):
        return 0
    if re.search(r"\b(is|are|looks?|she|he|girl|woman|guy)\b[^.!?]{0,20}\b(hot|sexy|beautiful|cute|pretty|gorgeous|handsome)\b", t):
        return 0
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_neutral_comment_ham, lf_checkout_spam, lf_years_nostalgia_ham, lf_link_only_promo_spam, lf_spaced_domain_redirect, lf_opinion_critique_no_promo_ham, lf_subscribe_cta_with_link, lf_engagement_bait_imperative, lf_obfuscated_shortlink_redirect, lf_subscribe_request_any, lf_thumb_bait_spam, lf_obfuscated_url_fullwidth, lf_attraction_praise_ham]
