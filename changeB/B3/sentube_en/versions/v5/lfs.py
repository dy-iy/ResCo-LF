"""SenTube 英文评论的初始规则。正常评论为 0，垃圾评论为 1。"""

ABSTAIN = -1


def lf_device_giveaway(text):
    """声称可以免费获得电子设备或参加抽奖。"""
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:ipad|iphone|tablet|laptop|phone)\b", text) and re.search(
        r"\b(?:giveaway|for free|win an?|get a free|free ipad|free iphone)\b", text
    ):
        return 1
    return ABSTAIN


def lf_promotional_link(text):
    """贴出网址，同时引导访问、检索或领取奖励。"""
    import re
    text = text.lower().replace("\ufeff", "")
    link = re.search(r"https?://|www\.|\b[\w-]+\.(?:com|net|info|org)\b", text)
    if link and re.search(r"\b(?:visit|go to|click|google|search for|claim|sign up)\b", text):
        return 1
    return ABSTAIN


def lf_channel_promotion(text):
    """引导他人订阅或查看自己的频道。"""
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:check out|visit|subscribe to|watch)\s+(?:my|our)\s+(?:new )?(?:channel|videos?)\b", text):
        return 1
    return ABSTAIN


def lf_review_feedback(text):
    """仅在非推广语境下正面评价评测/视频。"""
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"(?:https?://|www\.|\b[a-z0-9-]+\.(?:com|net|info|org|co)\b)", text):
        return ABSTAIN
    if re.search(r"\b(?:free|giveaway|give away|for free|google for|google it|visit:?|simply visit|download)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:great|nice|awesome|good|helpful|thanks for the)\s+(?:review|video|comparison)\b", text):
        return 0
    return ABSTAIN


def lf_product_opinion(text):
    """对车辆或设备表达喜好，排除赠品和链接。"""
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"https?://|www\.|\b(?:free|giveaway|win)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:love|hate|like|favorite|best|worst)\b.{0,30}"
                 r"\b(?:car|bike|engine|ferrari|harley|ipad|tablet|phone|camera)\b", text):
        return 0
    return ABSTAIN


def lf_feature_question(text):
    import re
    text = text.lower()
    if re.search(r"\b(?:free\w*|giveaway|give away|google|http|www\.|bit\.ly|\.info|subscribe|check out my|search for)\b", text):
        return -1
    if "?" in text and re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", text):
        return 0
    return -1




def lf_giveaway_funnel_structure(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bit\.ly|tinyurl\.com|goo\.gl|t\.co|ow\.ly)\b", t):
        if re.search(r"\b(?:free|gift|giftcard|voucher|ipad|iphone|ipod|kit|prize|points|bonus|site|signup|sign up)\b", t):
            return 1
    steps = re.findall(r"(?:^|\n)\s*(?:\d+[\.\)]|step\s*\d+)\s*", t)
    if len(steps) >= 2 and re.search(r"\b(?:free|gift|bonus|itunes|amazon|psn|paypal|points|voucher|prize|app|app store|download|code)\b", t):
        return 1
    if t.count('\n') >= 2 and len(re.findall(r"\d", t)) >= 3 and re.search(r"\b(?:free|gift|bonus|points|voucher|prize)\b", t):
        return 1
    return -1

def lf_bonus_code_giveaway(text):
    import re
    t = text.lower()
    specific_code = re.search(r"\b(?:bonus code|promo code|enter code|enter bonus|referral code|invite code)\b", t)
    generic_code = re.search(r"\bcode\b", t)
    reward = re.findall(r"\b(?:free|gift|giftcard|gift card|voucher|itunes|amazon|psn|paypal|starbucks|microsoft points|points|bonus|prize|cash|reward)\b", t)
    app_cta = re.search(r"\b(?:app store|download the app|download app|sign up|signup|register|install)\b", t)
    steps = re.search(r"(?:step\s*1|step\s*2|\b1\.\s|\b2\.\s)", t)
    if specific_code and (len(reward) >= 1 or app_cta):
        return 1
    if generic_code and len(reward) >= 2 and (app_cta or steps):
        return 1
    if len(reward) >= 2 and app_cta and steps:
        return 1
    return -1

def lf_critical_reaction(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:free|gift|giveaway|bonus|promo|voucher|prize|points|cash|money|earn|win|claim|offer|subscribe|http|www|bit\.ly|tinyurl|signup|sign up)\b", t):
        return -1
    if re.search(r"\b(?:retarded|stupid|dumb|idiot|idiotic|moronic|boring|sucks|suck|worst|terrible|awful|horrible|annoying|useless|pointless|ridiculous|absurd|fail|failed|crap|garbage|trash|wtf|what the hell|commercial|advertisement|rip.?off)\b", t):
        return 0
    return -1



def lf_obfuscated_link_lure(text):
    import re
    t = text.lower()
    if re.search(r'(\(dot\)|\[dot\]|=>)', t):
        return 1
    m = re.search(r'\b[a-z0-9\-]{3,}\.(?:com|net|us|mn|ms|info|tk|co|me)\b', t)
    if m and re.search(r'(site\s*:|here\s*:|this site|visit|share/url|login|download|check (this|out)|click here|link in)', t):
        return 1
    if re.search(r'(bit\.ly|tinyurl|goo\.gl|\.ly/|t\.co/)', t) and re.search(r'(share|url|free|gift|give|away|macbook|ipad|iphone|here|site|win|reward|easy|question|check|visit|download)', t):
        return 1
    return -1

def lf_informal_banter_reaction(text):
    import re
    t = text.lower()
    if len(t) < 6 or len(t) > 500:
        return -1
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.us\b|\.mn\b|\.ms\b|\(dot\)|\[dot\]|=>|giveaway|subscribe|free\s+(ipad|iphone|macbook|gift|card)|check (out|this)|click|this site|getipad|site:)', t):
        return -1
    slang = re.findall(r'\b(lol|lmao|rofl|haha+|hehe|wtf|omg|stfu|dude|bro|bruh|damn|crap|meh|nope|nah|yeah)\b', t)
    if len(slang) >= 2:
        return 0
    if len(slang) == 1 and re.search(r'\b(you|your|u|ur|guys?|people|man|this|that)\b', t):
        return 0
    if re.search(r'\b(stfu|wtf)\b', t) and len(t) >= 12:
        return 0
    return -1



def lf_informal_banter_laugh(text):
    import re
    t = text.lower()
    spam_kw = ['giveaway', 'free', 'subscribe', 'http', 'www.', '.com', 'google', 'cash', 'prize', 'winner', 'link below', 'check out my']
    if any(k in t for k in spam_kw):
        return -1
    cues = ['lol', 'lmao', 'haha', 'hehe', 'rofl', 'xd', 'jk', 'just kidding', 'just joking', 'joking', ':)', ':d', ':p']
    if any(c in t for c in cues):
        return 0
    return -1

def lf_opinion_sentiment_net(text):
    import re
    t = text.lower()
    spam_kw = ['giveaway', 'free', 'subscribe', 'http', 'www.', '.com', 'google', 'cash', 'prize', 'winner', 'click', 'link below', 'check out my', 'download', 'promo']
    if any(k in t for k in spam_kw):
        return -1
    pos = ['good', 'great', 'nice', 'better', 'best', 'love', 'like', 'awesome', 'cool', 'amazing', 'excellent', 'perfect', 'impressive', 'recommend', 'favorite', 'favourite', 'solid', 'smooth', 'worth', 'gorgeous', 'beautiful', 'fast', 'reliable', 'fun', 'works well']
    neg = ['bad', 'worst', 'hate', 'slow', 'poor', 'disappointing', 'boring', 'useless', 'cheap', 'problem', 'issue', 'broken', 'fail', 'terrible', 'awful', 'annoying', 'worse', 'laggy', 'overpriced', 'meh']
    words = re.findall(r"[a-z']+", t)
    pscore = sum(1 for w in words if w in pos) + sum(1 for p in pos if ' ' in p and p in t)
    nscore = sum(1 for w in words if w in neg) + sum(1 for n in neg if ' ' in n and n in t)
    if pscore + nscore < 2 or pscore <= nscore:
        return -1
    return 0



def lf_third_party_recommendation_funnel(text):
    import re
    t = text.lower()
    if len(t) < 60:
        return -1
    cues = 0
    if re.search(r"(google search|search for it|search it up|search on google|search it on)", t):
        cues += 2
    if re.search(r"(have you (?:considered|heard|tried)|anyone heard about|heard about the|have u heard)", t):
        cues += 1
    if re.search(r"(on (?:their|his|her|this|my) website|their website|visit (?:the|this|my) (?:site|website|page))", t):
        cues += 1
    if re.search(r"(my (?:buddy|friend|mate|brother|cousin) (?:made|earned|got)|helped (?:me|him|her|us) to (?:get|make|earn|watch)|work for you too|might work for you)", t):
        cues += 1
    if re.search(r"(check out (?:his|her|their|my) channel|link in (?:the )?(?:bio|description))", t):
        cues += 2
    if cues >= 2:
        return 1
    return -1

def lf_short_casual_question(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 120:
        return -1
    promo = ("google", "http", "www", "website", "subscribe", "channel", "giveaway",
             "free", "discount", "coupon", "promo", "click", "visit", "check out",
             "offer", "cash", "money", "search", "download", "buy now", "$", "prize", "winner")
    if any(p in t for p in promo):
        return -1
    words = t.split()
    if len(words) < 2:
        return -1
    q = ("?" in t) or re.search(r"\b(what|why|how|when|where|who|does|do you|did you|can you|is it|will you)\b", t)
    if not q:
        return -1
    if not (re.search(r"\byou\b|\byour\b", t) or len(words) <= 8):
        return -1
    return 0

def lf_hedged_personal_opinion(text):
    import re
    t = " " + text.lower() + " "
    if len(t.split()) < 4 or len(t) > 300:
        return -1
    if re.search(r"(https?://|www\.|\.com\b|google|subscribe|giveaway|discount|coupon|promo)", t):
        return -1
    fp = re.search(r"\b(i think|i feel|i guess|i'd say|i would say|in my opinion|personally|honestly|i like|i love|i prefer|i'd rather|to me)\b", t)
    if not fp:
        return -1
    ev = re.search(r"\b(better|worse|best|good|great|nice|pretty good|sounds?|looks?|love|hate|disappoint\w*|dramatic|character|quality|prefer|comfortable|quiet|fast|slow|power)\b", t)
    if not ev:
        return -1
    return 0

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_obfuscated_link_lure, lf_informal_banter_reaction, lf_informal_banter_laugh, lf_opinion_sentiment_net, lf_third_party_recommendation_funnel, lf_short_casual_question, lf_hedged_personal_opinion]
