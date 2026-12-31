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





def lf_review_feedback(text):
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:google|search)\s+(?:for\b|:)|\bgiveaway\b|\bgive\s+away\b|\bcheck\s+me\s+out\b|\bfree\s*(?:ipad|iphone|tablet|gadget)\b|\b\S+\.info\b", text):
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
    """询问具体的产品参数或使用方式。"""
    import re
    t = text.lower()
    t = re.sub(r"https?://\S+|\b\S+\.(?:ly|info|com|net)/\S*", " ", t)
    if re.search(r"giveaway|google for|google search|just google|check out my|subscribe|bit\.ly|free", t):
        return ABSTAIN
    if "?" in t and re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", t):
        if re.search(r"\b(?:how|what|which|does|is|are|anyone|can|will|would)\b", t):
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

def lf_personal_opinion_stance(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:free|gift|giftcard|giveaway|bonus|promo|coupon|voucher|prize|download|subscribe|subscriber|channel|http|www|bit\.ly|tinyurl|goo\.gl|signup|sign up|money|cash|income|earn|profit|win|winner|claim|offer|points|app store)\b", t):
        return -1
    personal = re.findall(r"\b(?:i|i'm|i've|i'd|i'll|my|me|myself)\b", t)
    stance = re.findall(r'\b(?:think|know|like|love|hate|prefer|want|wish|hope|feel|guess|say|really|actually|honestly|imo|favorite|fav|better|best|good|great|bad|cool|nice|awesome|funny|interesting|boring|ugly|sucks|amazing|terrible|worst)\b', t)
    if len(personal) >= 1 and len(stance) >= 2:
        return 0
    if len(personal) >= 2 and len(stance) >= 1:
        return 0
    return -1



def lf_short_conversational_reaction(text):
    import re
    t = text.strip().lower()
    if len(t) < 8 or len(t) > 110:
        return -1
    if re.search(r'(http|www\.|\.com|\.us|free|gift|giveaway|winner|subscribe|channel|click|link|google|search|money|cash|promo|code|site|app store|download|install|check out|follow)', t):
        return -1
    if re.search(r'\b(i|you|we|my|your|me|well|just|really|maybe|probably|actually|like|lol|haha|yes|no|why|how|what|never|would|can|does|know|think|good|better|bad)\b', t) and (re.search(r'[?!]', t) or re.search(r'\b(lol|haha|just|like|really|maybe|well|actually|never)\b', t)):
        return 0
    return -1

def lf_link_gadget_claim_spam(text):
    import re
    t = text.lower()
    if re.search(r'\(dot\)|replace\s*\(?dot\)?\s*with\s*\.|share\s*/\s*url', t) and re.search(r'(link|url|device|app|gift|card|free|install|share|click)', t):
        return 1
    if re.search(r'\b(got|received|won|scored|ordered)\b.{0,40}\b(ipad|iphone|tablet|device|gadget|phone|laptop)\b', t) and re.search(r'(from this site|from here|this site|here\s*:|\.us\b|\.mn\b|https?://|www\.|link|click)', t):
        if re.search(r'\b(works?|worked|skeptical|legit|real|try|trying|check|free|gift|card|app|get|luckily|omg)\b', t):
            return 1
    return -1

def lf_search_web_pitch_spam(text):
    import re
    t = text.lower()
    if not re.search(r'(google\s+search|google\s+for|search for it|look it up|look up|check out|anyone heard about|have you considered|website you can)', t):
        return -1
    if re.search(r'\b(money|cash|fortune|income|profit|rich|wealth|earn|earned|made a great amount|make a great amount|free|gift|card|giveaway|winner|bonus|helped|works?|potential|achieve|tips|guide|secret|method)\b', t):
        return 1
    return -1

def lf_device_vehicle_discussion(text):
    import re
    t = text.lower()
    if re.search(r'(http|www\.|\.com|free|gift|giveaway|winner|subscribe|click|link|google|money|cash|promo|code|site|channel)', t):
        return -1
    nouns = r'(car|cars|ipad|iphone|tablet|phone|vehicle|engine|wheel|tire|tyre|bmw|tesla|ford|toyota|honda|nissan|mercedes|driving|driver|road|speed|horsepower|mpg|battery|screen|camera)'
    if re.search(nouns, t) and re.search(r'\b(i|my|me|we|you|your|it|its|this|that|the)\b', t):
        if re.search(r'\b(like|love|hate|think|better|best|good|bad|nice|cool|sucks|why|how|does|can|would|never|just|really|actually|maybe|probably|look|looks|feel|feels|drive|drives|use|used|buy|own|had|have)\b', t):
            return 0
    return -1

def lf_casual_laughter_banter(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|gift|giveaway|winner|subscribe|channel|click|link|http|www|\.com|site|google|money|cash|promo|code)\b', t):
        return -1
    if re.search(r'(\blol\b|\blmao\b|\brofl\b|\bhaha+\b|\bhehe+\b|\bxd\b|:\)|:d\b|\bjoke|\bjoking\b|\bkidding\b|\bfunny\b)', t):
        return 0
    return -1



def lf_embedded_gadget_domain(text):
    import re
    t = text.lower()
    if re.search(r'\b[\w-]*(free|get\d*|giveaway)[\w-]*(ipad|iphone|macbook|tablet|laptop|gift)[\w.-]*\b', t):
        return 1
    if re.search(r'\b(ipad|iphone|macbook|tablet|laptop)[\w-]*(free|giveaway)[\w.-]*\b', t):
        return 1
    if re.search(r'\b(get\d*ipad|freeipad|freeiphone|ipadgiveaway)\b', t):
        return 1
    return -1

def lf_reasoned_long_commentary(text):
    import re
    t = text.lower()
    if len(text) < 80:
        return -1
    if re.search(r'(https?://|www\.|bit\.ly|\.info\b|\.us\b|giveaway|discount code|promo code|subscribe|check out my|visit\s+\S+)', t):
        return -1
    conn = len(re.findall(r'\b(because|since|so|but|however|if|though|although|when|while|than|which means)\b', t))
    personal = bool(re.search(r'\b(i think|i mean|i guess|i believe|for me|in my opinion|personally|i would|i rather|my point)\b', t))
    if conn >= 2 and personal:
        return 0
    return -1

def lf_evaluative_contrast_comment(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|bit\.ly|\.info\b|\.us\b|giveaway|discount code|promo code|subscribe|check out my)', t):
        return -1
    if not re.search(r'\b(but|however|though|although|yet|still|on the other hand)\b', t):
        return -1
    pos = ['good','great','better','best','like','love','nice','awesome','worth','recommend','solid','improved','impressive','sound']
    neg = ['bad','worse','worst','hate','issue','problem','unfortunately','not sure','wish','missing','lacks','expensive','overpriced','disappointing','meh']
    p = sum(1 for w in pos if re.search(r'\b' + re.escape(w) + r'\b', t))
    n = sum(1 for w in neg if re.search(r'\b' + re.escape(w) + r'\b', t))
    if p >= 1 and n >= 1 and len(text) >= 40:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_short_conversational_reaction, lf_link_gadget_claim_spam, lf_search_web_pitch_spam, lf_device_vehicle_discussion, lf_casual_laughter_banter, lf_embedded_gadget_domain, lf_reasoned_long_commentary, lf_evaluative_contrast_comment]
