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
    t = text.lower().replace('\ufeff', '')
    if '?' not in t:
        return ABSTAIN
    if re.search(r'(?:bit\.ly|goo\.gl|http|www\.|\bfree\b|gift ?card|voucher|bonus|code|google|search for|website|site|sign ?up|download (?:the )?app|cheap|offer)', t):
        return ABSTAIN
    if re.search(r'\b(?:can|could|does|do|is|are|will|would|what|how|where|which|anyone|anybody)\b', t) and re.search(r'\b(?:battery|screen|camera|storage|engine|speed|mileage|price|specs?|features?|app store|market)\b', t):
        return 0
    return ABSTAIN




def lf_gift_voucher_offer(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if not re.search(r'\b(?:free|for free|no cost|nothing)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:gift ?cards?|vouchers?|itunes|psn|playstation|amazon|starbucks|best buy|paypal)\b', t):
        if re.search(r'\b(?:code|bonus|step\s*\d|download|app|sign ?up|register|enter|limited time|promo)\b', t):
            return 1
    return ABSTAIN

def lf_shortlink_bait(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'(?:bit\.ly|goo\.gl|tinyurl\.com|ow\.ly|adf\.ly|is\.gd|tr\.im|t\.co/)', t):
        if re.search(r'\b(?:free|gift|voucher|site|sign ?up|click|check|offer|deal|download|get|got)\b', t):
            return 1
    return ABSTAIN

def lf_casual_opinion(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'(?:bit\.ly|goo\.gl|tinyurl|free\s+(?:gift|itunes|ipad|iphone|voucher|card)|gift ?card|bonus code|google for|search for|download (?:the )?app|sign ?up|limited time)', t):
        return ABSTAIN
    if re.search(r'\b(?:i|im|my|me|we|you)\b', t) and re.search(r'\b(?:love|like|hate|want|think|know|feel|prefer|better|best|good|great|funny|awesome|sucks|bad|ugly|cool|favorite|fav)\b', t):
        return 0
    if re.search(r'\b(?:lol|haha|omg|wow|yeah|yes|no|well|just)\b', t) and re.search(r'\b(?:car|ipad|iphone|android|tablet|phone|video|review|apple|samsung)\b', t):
        return 0
    return ABSTAIN

def lf_search_promo(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'\bdo a google search\b', t):
        return 1
    if re.search(r'\b(?:google|search|look up)\b.{0,40}\b(?:for|up)\b', t):
        if re.search(r'\b(?:free|giveaway|gift|offer|cash|money|earn|profit|fortune|promo|website|site|\.info|\.com)\b', t):
            return 1
    return ABSTAIN

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_gift_voucher_offer, lf_shortlink_bait, lf_casual_opinion, lf_search_promo]
