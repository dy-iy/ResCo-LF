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
    if re.search(r"https?://|www\.|\b(?:subscribe|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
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




def lf_short_praise(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return ABSTAIN
    if re.search(r"http|www\.|\.com|subscribe|channel|\bcheck\s+(?:out|my)|\bfollow\s+me|mixtape|\bshare\b", t):
        return ABSTAIN
    pos = ["love", "loves", "loving", "best", "beautiful", "amazing", "awesome", "perfect", "nice", "great", "wonderful", "favorite", "favourite", "gorgeous", "cute", "sweet", "adorable", "adore", "talent", "talented", "legend", "queen", "king", "angel", "voice", "wow", "brilliant", "fantastic", "incredible", "stunning", "masterpiece", "goddess", "pretty", "song", "music"]
    hits = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            hits += 1
    if hits == 0:
        return ABSTAIN
    if re.search(r"\b(?:hate|worst|stupid|ugly|boring|terrible|trash)\b", t):
        return ABSTAIN
    return HAM

def lf_checkout_solicit(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:my|our)\s+(?:[\w']+\s+){0,2}(?:music|songs?|videos?|channel|page|mixtape|playlist|covers?|profile|blog)\b", t) and re.search(r"\b(?:check|see|visit|watch|view|subscrib\w*)\b", t):
        return SPAM
    if re.search(r"\bcheck\s+(?:out|dis)\b", t) and re.search(r"\b(?:video|videos|songs?|music|mixtape|playlist|channel|page|youtube)\b", t):
        return SPAM
    return -1

def lf_promo_listing_repeat(text):
    import re
    t = text.lower()
    if re.search(r"\$\s?\d{2,5}", t) and re.search(r"\b(?:price|buy|purchase|order|sale|discount|deal|cheap|cost)\b", t):
        return SPAM
    if len(t) > 80:
        words = re.findall(r"[a-z]+", t)
        counts = {}
        for i in range(len(words) - 3):
            g = " ".join(words[i:i + 4])
            counts[g] = counts.get(g, 0) + 1
            if counts[g] >= 3:
                return SPAM
    if text.count("*") >= 6 and re.search(r"check|subscri|click|free|join", t):
        return SPAM
    return ABSTAIN

def lf_address_praise(text):
    import re
    t = text.strip().lower()
    if len(t) > 200:
        return ABSTAIN
    if re.search(r"http|www\.|\.com|subscribe|channel|\bcheck\b|mixtape|\bfollow\b", t):
        return ABSTAIN
    if re.search(r"^[a-z][a-z'.\-]{1,18}\s+(?:is|are|was)\s+(?:the\s+)?(?:best|greatest|queen|king|legend|amazing|awesome|perfect|beautiful|so\s+(?:good|great|cute|talented|beautiful))", t):
        return HAM
    if re.search(r"^[a-z][a-z'.\-]{1,18}\s+(?:u|you)\s+are\s+(?:so\s+)?[a-z]{3,}", t):
        return HAM
    return ABSTAIN



def lf_critical_reflective_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|subscribe|check\s+out|my\s+(channel|page|video)|like\s+my|free|money|click|promo', t):
        return -1
    if len(t) < 15:
        return -1
    opinion = re.search(r"\b(i\s+think|i\s+believe|in\s+my\s+opinion|imo|honestly|makes\s+me|never\s+liked|not\s+good|bad\s+choice|too\s+bad|worst|boring|weird|overrated|disappointed|dislike|hate|sad|miss|years?\s+ago|still\s+love|remember|nostalgia|reminds\s+me)\b", t)
    if opinion:
        return 0
    return -1

def lf_imperative_subscribe(text):
    import re
    t = text.lower()
    pat = r"\b(please\s+subscribe|subscribe\s+please|subscribe\s+to\s+my|subscribe\s+to\s+our|don'?t\s+forget\s+to\s+subscribe|like\s*(and|&|,)?\s*subscribe|subscribe\s*(and|&|,)?\s*like|subscribe\s+for\s+more|hit\s+subscribe|suscr[ií]base|suscribete|abonnez)\b"
    if re.search(pat, t):
        return 1
    return -1

def lf_solo_positive_ham(text):
    import re
    t = text.lower().replace('\ufeff', ' ').strip()
    t = re.sub(r'[^a-z\s]', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    if not t or len(t) > 25:
        return -1
    phrases = {
        'like', 'i like', 'i like it', 'i like this', 'like it',
        'love', 'love it', 'love this', 'i love', 'i love it', 'i love this',
        'nice', 'so nice', 'very nice', 'good', 'so good', 'very good',
        'great', 'cool', 'awesome', 'amazing', 'beautiful', 'wow',
        'super', 'superb', 'best', 'perfect'
    }
    if t in phrases:
        return 0
    return -1

def lf_link_engagement_bait(text):
    import re
    t = text.lower()
    link = re.search(r'https?://|www\.|\.com/|\.net/|\.org/|facebook\.com|youtube\.com|/watch\?', t)
    if not link:
        return -1
    solicit = re.search(r'\b(please\s+like|like\s*(and|&|,)?\s*(comment|subscribe|share)|comment\s*(and|&|,)?\s*(like|subscribe)|please\s+(comment|subscribe|share|vote|check)|vote\s+me|check\s+the\s+link|click\s+(here|the\s+link|link)|subscribe\s+to\s+my|like\s+my|follow\s+me|support\s+me)\b', t)
    engagement = re.findall(r'\b(like|comment|subscribe|share|vote|follow)\b', t)
    if solicit or len(engagement) >= 2:
        return 1
    return -1

def lf_like_request_bait(text):
    import re
    t = text.lower()
    pat = r'\b(please\s+like|like\s+my\s+(video|page|channel|post|comment)|give\s+(me\s+|us\s+)?a\s+like|thumbs?\s+up|drop\s+a\s+like|show\s+some\s+love|like\s+and\s+subscribe|like\s*&\s*subscribe|like\s+for\s+more|like\s+if\s+you)\b'
    if not re.search(pat, t):
        return -1
    if re.search(r'\bi\s+(really\s+)?like\s+this\b', t) and not re.search(r'\b(please|subscribe|my\s+(page|channel))\b', t):
        return -1
    return 1



def lf_search_direct_promo(text):
    import re
    t = text.lower()
    if re.search(r"\bjust\s+search\b|\bsearch\s+(it|for|up|youtube|the\s+title|and\s+listen)\b|\bgoogle\s+(it|this|the\s+name)\b|\byou\s+can\s+search\b|\bjust\s+look\s+up\b", t):
        return 1
    if re.search(r"\bcheck\s+out\b", t) and re.search(r"(&quot;|\"|')\s*[a-z0-9][^\"&]{2,}", t) and re.search(r"(worth\s+a\s+listen|listen|watch|cover|track|song)", t):
        return 1
    return -1

def lf_link_shortener_or_anchor(text):
    import re
    t = text.lower()
    if re.search(r"(adf\.ly|goo\.gl|tinyurl|ouo\.io|sh\.st|shorte\.st|cut\.ly|linkbucks|is\.gd|rb\.gy|cutt\.ly|bit\.do)", t):
        return 1
    if re.search(r"<a\s+href\s*=", t) and not re.search(r"(youtube\.com|youtu\.be)", t):
        return 1
    if re.search(r"(https?://|www\.)", t) and re.search(r"(delete\s+space|remove\s+(the\s+)?space|coby|copy\s+this|click\s+here|paste\s+this)", t):
        return 1
    return -1

def lf_comment_upvote_plea(text):
    import re
    t = text.lower()
    if not re.search(r"(thumb\s+(this\s+)?(comment\s+)?up|thumbs?\s+up\s+this|upvote|rate\s+this\s+comment|like\s+this\s+comment|thumb\s+this\s+up)", t):
        return -1
    if re.search(r"(change my life|please|pls|help me|for real|thank you|god bless|a second of your|one second)", t):
        return 1
    if re.search(r"(youtubers?|guys|everyone|all music|fans|lovers?|people)", t):
        return 1
    return -1

def lf_allcaps_checkout_shout(text):
    import re
    if not re.search(r"\bCHECK\s+OUT\b", text):
        return -1
    if len(text) <= 60 and "?" not in text:
        return 1
    if re.search(r"[A-Z]{4,}", text.replace("CHECK OUT", "")) and re.search(r"[A-Z]{3,}", text.replace("CHECK OUT", "").replace("GOOD", "")):
        return 1
    return -1



def lf_short_benign_no_promo(text):
    t = text.strip().lower()
    if not t or len(t) > 60:
        return -1
    import re
    if re.search(r'(https?://|www\.|\.com|\.net|\.org|@|\d)', t):
        return -1
    if re.search(r'\b(check|subscribe|channel|promo|free|download|follow|click|buy|sale|money|earn|win|join|contact|whatsapp|telegram)\b', t):
        return -1
    if re.search(r'like\s*(and|my|this|us|share)', t):
        return -1
    words = re.findall(r'[a-z]+', t)
    if len(words) > 8:
        return -1
    if not words and not re.search(r'[:;=8][-^o]?[)(dpp]|<3', t):
        return -1
    return 0

def lf_commercial_numeric_solicit(text):
    t = text.lower()
    import re
    money = re.findall(r'[$€£¥]\s*\d+(?:[.,]\d+)?', t)
    if len(money) >= 2:
        return 1
    if re.search(r'\b\d{1,4}(?:\s+\d{1,4}){2,}\b', t) or re.search(r'\b\d{7,}\b', t):
        if not re.search(r'\b(video|song|music|comment|years|views|episode|part|season|million|billion|subscribers)\b', t):
            return 1
    if re.search(r'\b(survey|surveys|paid|income|bucks|monthly|earn|earning|profit|from home)\b', t) and re.search(r'\d|\$|bucks|income|monthly|earn', t):
        return 1
    if money and re.search(r'\b(price|sale|offer|deal|order|buy|sell|cost|usd|dollar|only)\b', t):
        return 1
    return -1

def lf_obfuscated_or_spaced_url(text):
    t = text.lower()
    import re
    if re.search(r'[ｈｗｔｐ]{2,}', t):
        return 1
    if re.search(r'(?<![a-z0-9])w{2,3}\s+[a-z0-9]{3,}\s+(com|net|org)\b', t):
        return 1
    if re.search(r'(?<![a-z0-9])[a-z0-9]{3,}\s+(com|net|org)\s*(?![a-z0-9])', t):
        return 1
    if re.search(r'[a-z0-9-]+\.[a-z]{2,6}\\[a-z0-9]', t):
        return 1
    return -1

def lf_opinion_stance_no_promo(text):
    t = text.strip().lower()
    if not t or len(t) < 15:
        return -1
    import re
    if re.search(r'(https?://|www\.|\.com|\.net|@|\d)', t):
        return -1
    if re.search(r'\b(check|subscribe|channel|promo|free|download|follow|click|buy|sale|money|earn|win|join|contact|whatsapp|telegram)\b', t):
        return -1
    if not re.search(r'\b(i think|i believe|i feel|in my opinion|for me|i guess|personally|i don.?t think|i do not think|i doubt)\b', t):
        return -1
    return 0

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_praise, lf_checkout_solicit, lf_promo_listing_repeat, lf_address_praise, lf_critical_reflective_ham, lf_imperative_subscribe, lf_solo_positive_ham, lf_link_engagement_bait, lf_like_request_bait, lf_search_direct_promo, lf_link_shortener_or_anchor, lf_comment_upvote_plea, lf_allcaps_checkout_shout, lf_short_benign_no_promo, lf_commercial_numeric_solicit, lf_obfuscated_or_spaced_url, lf_opinion_stance_no_promo]
