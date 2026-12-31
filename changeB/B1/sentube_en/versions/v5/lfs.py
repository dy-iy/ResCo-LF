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
    """询问具体的产品参数或使用方式。"""
    import re
    text = text.lower()
    if "?" in text and re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", text):
        return 0
    return ABSTAIN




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



def lf_new_url_scam(text):
    import re
    if not text:
        return -1
    t = " ".join(text.lower().split())
    url = re.search(r"bit\.ly|tinyurl|goo\.gl|t\.co/|https?://|www\.|\.ly/|\.info\b|\.us\b|\.mn\b|\.com/", t)
    if url:
        shill = re.search(r"this site|from this site|check (it|this|the link)|extremely cheap|cheap price|it works|was skeptical|google (search|for)|search for it|wifi-?password|password hacker|free ?ipad|free ?iphone|getipad|got (an?|my|his|her) (ipad|iphone|macbook)", t)
        if shill or re.search(r"bit\.ly|tinyurl|goo\.gl", t):
            return 1
        return -1
    if re.search(r"(do a |on )google search|google for (it|this|more)|search (it|for it) on google", t):
        if re.search(r"cash|money|fortune|prize|winner|free|gift", t):
            return 1
    if re.search(r"made (a )?(great|lot of|good|huge|large) (amount of |deal of )?(money|cash)|easy money|quick cash|fast cash|extra cash", t):
        return 1
    return -1



def lf_invite_code_obfuscated_url(text):
    import re
    t = text.lower()
    if len(t) < 10:
        return -1
    strong = 0
    if re.search(r"(invite|bonus|referral|promo|refer|my) code", t):
        strong += 2
    if re.search(r"\(dot\)| dot (com|net|org|me)", t):
        strong += 2
    if re.search(r"replace \(?dot|change \(?dot", t):
        strong += 1
    if re.search(r"url/|share/|share url", t):
        strong += 1
    if re.search(r"convert .{0,40} into", t):
        strong += 1
    weak = 0
    if re.search(r"app store|appstore|google play|play store", t):
        weak += 1
    if re.search(r"gift card|giftcard", t):
        weak += 1
    if re.search(r"download", t):
        weak += 1
    if re.search(r"sign in with|log in with|sign up", t):
        weak += 1
    if re.search(r"http|www\.", t):
        weak += 1
    if strong >= 1 and (strong + weak) >= 2:
        return 1
    return -1



def lf_opinion_lexicon_balance(text):
    t = text.lower()
    spam_markers = ["http", "www.", ".com", "subscribe", "giveaway", "free ipad", "free gift", "check out my", "visit my", "channel", "promo code", "discount code", "dollars", "$", "£", "€"]
    for m in spam_markers:
        if m in t:
            return -1
    pos = ["good", "great", "better", "best", "like", "love", "nice", "awesome", "amazing", "recommend", "prefer", "worth", "excellent", "perfect", "happy", "fun", "cool", "solid", "reliable", "useful", "efficient"]
    neg = ["bad", "worse", "worst", "hate", "ugly", "terrible", "awful", "boring", "useless", "slow", "broken", "disappointing", "overpriced", "stupid", "annoying", "poor"]
    import re
    tokens = re.findall(r"[a-z]+", t)
    if len(tokens) < 4:
        return -1
    pos_count = sum(1 for w in tokens if w in pos)
    neg_count = sum(1 for w in tokens if w in neg)
    total = pos_count + neg_count
    if total < 1:
        return -1
    score = pos_count - neg_count
    bits = re.split(r"\b(?:but|however|though|although|yet|unfortunately|overall|still)\b", t)
    if len(bits) > 1:
        tail_tokens = re.findall(r"[a-z]+", bits[-1])
        tail_pos = sum(1 for w in tail_tokens if w in pos)
        tail_neg = sum(1 for w in tail_tokens if w in neg)
        score += (tail_pos - tail_neg)
        total += tail_pos + tail_neg
    if total >= 1 and score >= 0:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_new_url_scam, lf_invite_code_obfuscated_url, lf_opinion_lexicon_balance]
