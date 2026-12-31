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
    """对视频、音乐或表演的直接评价，排除推广与互动诱导。"""
    import re
    text = text.lower()
    if re.search(r"https?://|www\.|\b(?:subscribe|sub\s+me|check\s+out|my\s+channel|follow\s+me|earn|prize)\b", text):
        return ABSTAIN
    if re.search(r"\blike\s+this\s+comment\b|\bcomment\s+(?:below|if|to\s+win)\b|\b(?:like|share|comment)\s+this\s+(?:comment|video|post)\s+(?:if|when|to)\b", text):
        return ABSTAIN
    if re.search(r"\bif\s+you(?:'re|\s+are)?\s+(?:watching|reading|listening)\b", text):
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



def lf_short_chant_or_name_ham(text):
    import re
    t = text.strip()
    if not t or len(t) > 80:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|\.com', low):
        return -1
    if re.search(r'\b(check|subscribe|follow|channel|link|click|free|money|download|visit|join|please|pls|promo|order|buy)\b', low):
        return -1
    if re.search(r'\d', low):
        return -1
    words = re.findall(r"[a-z']+", low)
    if not words:
        return -1
    counts = {}
    for w in words:
        if len(w) >= 3:
            counts[w] = counts.get(w, 0) + 1
    for c in counts.values():
        if c >= 2:
            return 0
    if len(words) <= 3:
        return 0
    return -1

def lf_song_age_nostalgia(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|subscribe|check\s+out|follow\s+me|channel|website|free\s+download|click|check\s+my', t):
        return -1
    if re.search(r'\b\d+\s*(years?|yrs?|months?)\b', t) and re.search(r"\b(song|video|music|ago|old|soon|since|released|listening|listened|heard|remember|came out)\b", t):
        return 0
    return -1

def lf_follow_subscribe_plea(text):
    import re
    t = text.lower()
    if re.search(r"\bi\s+(just\s+|already\s+|have\s+)?(subscribed|followed|subbed)\b", t):
        return -1
    if re.search(r"\bi\s+(will|would|am going to|want to|might|shall)\s+subscrib", t):
        return -1
    if not re.search(r'\b(subscrib\w*|follow\w*|sub\s?4\s?sub|sub\s?for\s?sub|add\s+me|friend\s+me)\b', t):
        return -1
    if re.search(r"\b(please|pls|plz|kindly|guys?|everyone|youtubers?|help|support|forget|for more|my\s+(channel|page|video)|new\s+video|check|follower|smash)\b|!", t):
        return 1
    return -1

def lf_comment_vote_begging(text):
    import re
    t = text.lower()
    if re.search(r'(thumb\s+this|thumbs?\s+up\s+this|thumb\s+up\s+this|like\s+this\s+comment|upvote|vote\s+(for\s+)?me|vote\s+up|give\s+me\s+a\s+(like|thumb)|get\s+heard|change\s+my\s+life|skip\s+these\s+comments|support\s+my\s+comment|rate\s+my\s+(channel|video|comment))', t):
        return 1
    return -1

def lf_link_only_promo(text):
    import re
    t = text.strip()
    if not t:
        return -1
    url_pat = r'(?:https?://|www\.)\S+|[a-z0-9-]+\.(?:com|net|org|co|uk|tv|info|ly|me|gl|be)(?:/\S*)?'
    if not re.search(url_pat, t, flags=re.I):
        return -1
    rest = re.sub(url_pat, ' ', t, flags=re.I)
    rest = re.sub(r'[^A-Za-z\s]', ' ', rest)
    words = [w for w in rest.split() if len(w) > 1]
    if len(words) > 4:
        return -1
    if re.search(r'\b(love|luv|amazing|awesome|beautiful|cool|great|best|favorite|favourite|nice|wonderful|perfect|epic)\b', rest.lower()):
        return -1
    return 1



def lf_check_out_girl_search_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(search\s+up|look\s+up|google|search\s+for|go\s+check)\b', t):
        return 1
    if re.search(r'\bcheck\s+out\b', t) and re.search(r'\b(girl|danc\w*|sing\w*|channel|chanel|page|profile|name|good\s+girl|this\s+girl)\b', t):
        if not re.search(r'\b(song|music|video)\b.{0,25}\b(love|great|awesome|amazing|best|nice)\b', t):
            return 1
    return -1

def lf_music_reflection_lexicon_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(check\s+out|subscribe|sub\s+to|my\s+channel|my\s+page|follow\s+me|giveaway|free\s+download|click|link|buy|money|cash)\b|https?://|www\.|\.com\b', t):
        return -1
    subject = re.findall(r'\b(song|songs|music|video|singer|voice|dance|lyrics|melody|album|track|performance|artist|tune|beat)\b', t)
    affect = re.findall(r'\b(love|loved|like|liked|great|good|best|beautiful|amazing|awesome|nice|happy|sad|miss|memories|memory|meaningful|meaning|underrated|overrated|talent|talented|vibe|vibes|wonderful|favorite|classic|nostalgic|weird|weirdo|wiredo|bad|worst|hate|boring|fantastic|incredible|fun|enjoy|enjoyed|emotional|touching|remember|reminds|think\s+about)\b', t)
    if len(subject) >= 1 and len(affect) >= 1:
        return 0
    if len(affect) >= 2 and re.search(r'\b(this|it|she|he|they|you)\b', t):
        return 0
    return -1

def lf_survey_income_claim_spam(text):
    import re
    t = text.lower()
    money = re.findall(r'\b(paid\s+surveys?|surveys?|income|earn(?:ing|ings)?|profit|payout|bucks|dollars|cash|monthly|per\s+month|per\s+day|per\s+week|give\s+up\s+working|working\s+from\s+home)\b', t)
    if len(set(money)) >= 2 and re.search(r'\$\s*\d|\b\d{3,}\b|\b(month|week|day|bucks|dollars)\b', t):
        return 1
    if re.search(r'\b(paid\s+survey|surveys?)\b', t) and re.search(r'\b(bucks|dollars|cash|income|monthly|earn)\b', t):
        return 1
    return -1

def lf_secret_bait_link_spam(text):
    import re
    t = text.lower()
    bait = re.search(r'\b(secret|leaked|exposed|scandal|sex|sexy|nude|naked|sucking|cock|porn|tape|celebrity)\b', t)
    link = re.search(r'https?://|www\.|\b[a-z0-9-]+\.(?:com|net|org|co\.uk|info|biz|me)\b', t)
    if bait and link:
        return 1
    if re.search(r'\b(secret|leaked|exposed)\b', t) and re.search(r'\bvideo\b', t) and re.search(r'\b(check\s+out|see|watch|link)\b', t):
        return 1
    return -1



def lf_my_content_cta_spam(text):
    import re
    t = text or ""
    if re.search(r'\b(?:my|our)\s+(?:channel|video|page|music|song|remix|parody|mix|art|work)\b', t, re.I):
        if re.search(r'\b(?:watch|share|subscribe|suscribe|comment|check|come|see|listen|please)\b', t, re.I):
            return 1
    if re.search(r'\bcheck\s+out\s+my\b', t, re.I) and re.search(r'\bplease\b', t, re.I):
        return 1
    return -1

def lf_allcaps_engagement_bait_spam(text):
    import re
    t = text or ""
    if len(t) < 20:
        return -1
    letters = re.sub(r'[^A-Za-z]', '', t)
    if len(letters) < 12:
        return -1
    upper = sum(1 for ch in letters if ch.isupper())
    if upper / len(letters) < 0.5:
        return -1
    if re.search(r'\blike\s*(?:&|and)?\s*(?:subscribe|suscribe)\b', t, re.I):
        return 1
    if re.search(r'\blike\s+this\s+comment\b', t, re.I):
        return 1
    if re.search(r'\b(?:subscribe|suscribe)\b', t, re.I):
        return 1
    if re.search(r'\b(?:share|like|comment)\b\s*(?:,|and|&)?\s*\b(?:share|like|comment|subscribe|suscribe)\b', t, re.I):
        return 1
    return -1

LFS = [lf_self_promotion, lf_promotional_link, lf_money_offer, lf_video_opinion, lf_view_discussion, lf_personal_reaction, lf_short_positive_praise_ham, lf_checkout_share_promo, lf_reciprocal_engagement_spam, lf_emotional_impact_ham, lf_short_chant_or_name_ham, lf_song_age_nostalgia, lf_follow_subscribe_plea, lf_comment_vote_begging, lf_link_only_promo, lf_check_out_girl_search_spam, lf_music_reflection_lexicon_ham, lf_survey_income_claim_spam, lf_secret_bait_link_spam, lf_my_content_cta_spam, lf_allcaps_engagement_bait_spam]
