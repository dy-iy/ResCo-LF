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
    """直接评价视频或感谢作者的评测。"""
    import re
    text = text.lower().replace("\ufeff", "")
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
    text = text.lower().replace("\ufeff", "")
    if re.search(r"(?:https?://|www\.|bit\.ly|\.(?:com|info|net|org)\b)", text):
        return ABSTAIN
    if re.search(r"\b(?:free|giveaway|google|subscribe|channel|visit|click|link|promo|promotion|check out|try now|site)\b", text):
        return ABSTAIN
    if "?" in text and re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", text):
        return 0
    return ABSTAIN




def lf_shortlink_signup_scam(text):
    import re
    t = text.lower()
    if re.search(r"(bit\.ly|tinyurl|goo\.gl|t\.co|ow\.ly|is\.gd|adf\.ly)", t):
        return 1
    steps = len(re.findall(r"(?:^|[^a-z0-9])(?:step\s*\d|[1-9][\.)])\s", t))
    if steps >= 2 and re.search(r"\b(download|app store|enter|code|bonus|sign\s?up|site|gift|points|free)\b", t):
        return 1
    return -1

def lf_giftcard_voucher_spam(text):
    import re
    t = text.lower()
    if not re.search(r"(gift\s?card|giftcard|voucher|psn|itunes|amazon|microsoft points|xbox|free\s+(money|cash|gift)|cash\s+reward)", t):
        return -1
    if re.search(r"\b(free|bonus|redeem|claim|enter|code|sign\s?up|download|giveaway|win)\b", t) and re.search(r"\b(code|points|card|voucher|gift|download|app|site|link)\b", t):
        return 1
    return -1

def lf_slang_reaction_short(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return -1
    if re.search(r"(http|www\.|bit\.ly|free|gift|bonus|voucher|subscribe|giveaway|sign ?up|earn|prize|cash|download|app store)", t):
        return -1
    if re.search(r"\b(lol|lmao|rofl|haha|hehe|wtf|damn|retarded|stupid|ugly|sucks|suck|awesome|epic|sick|badass|hilarious|funny|crazy|insane|hell|omg|wow|dude|bro|mate)\b", t):
        return 0
    if re.search(r"\b(this|that|it)( is|'s| was| looks?| sounds?)? (so |really |very |pretty )?(good|bad|cool|nice|great|terrible|awful|amazing|weird|funny|boring|fast|slow)\b", t):
        return 0
    return -1

def lf_casual_opinion_lex(text):
    import re
    t = text.lower()
    if re.search(r"(http|www\.|bit\.ly|free|gift ?card|voucher|bonus code|subscribe|giveaway|sign ?up|earn|prize|cash|download app|app store)", t):
        return -1
    casual = ["lol", "haha", "i think", "i know", "i like", "i love", "i don't", "i would", "i just", "really", "actually", "maybe", "probably", "pretty good", "not bad", "better than", "the best", "agree", "true", "exactly", "same here", "for me", "to be honest", "imo", "tbh"]
    hits = 0
    for w in casual:
        if w in t:
            hits += 1
    if hits >= 2 and len(t) >= 12:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_shortlink_signup_scam, lf_giftcard_voucher_spam, lf_slang_reaction_short, lf_casual_opinion_lex]
