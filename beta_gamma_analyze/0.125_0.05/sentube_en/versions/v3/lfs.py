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
    import re
    text = text.lower().replace("\ufeff", "")
    if not re.search(r"\b(?:check out|visit|subscribe to|watch)\s+(?:my|our)\s+(?:new )?(?:channel|videos?)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:telling|told|tell|said|asking|asked)\b[^.!?]{0,80}\b(?:watch|check out|visit|subscribe to)\s+(?:my|our)\b", text):
        return ABSTAIN
    if re.search(r"(?:https?://|www\.|\.(?:com|info|net|ly)\b|\bsubscribe\b|top comments|like this comment|giveaway)", text):
        return 1
    return ABSTAIN


def lf_review_feedback(text):
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"(?:https?://|www\.|\.(?:info|com|net|ly)\b|\bgiveaway\b|\bfor free\b|\bgoogle\b|\bgift card\b|\bcoupon\b|\bsubscribe to\b|\bcheck out my\b)", text):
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

def lf_conversational_question(text):
    import re
    t = text.lower()
    if len(text) > 240 or '?' not in text:
        return -1
    if re.search(r"\b(?:free|gift|giftcard|giveaway|bonus|promo|coupon|voucher|prize|points|cash|money|income|earn|win|winner|claim|offer|subscribe|http|www|bit\.ly|tinyurl|goo\.gl|signup|sign up|limited time|enter code|bonus code)\b", t):
        return -1
    if re.search(r"\b(?:what|why|how|when|where|who|which|do you|does|is it|are you|can you|could you|would you|did you|have you|anyone|anybody)\b", t):
        return 0
    return -1



def lf_obfuscated_link_cta(text):
    import re
    t = text.lower()
    if not t:
        return -1
    obf = 0
    if re.search(r'\(dot\)|\[dot\]|\bdot\b\s*(com|net|org)|replace\s*\(?dot\)?', t):
        obf += 2
    if re.search(r'click (on )?this link|click the link|follow this link', t):
        obf += 1
    if re.search(r'replace.{0,15}with \.', t):
        obf += 1
    if re.search(r'got (an? )?(ipad|iphone|tablet|phone|laptop) (from|here|at)', t):
        obf += 1
    if re.search(r'\b[a-z0-9]+\.(us|mn|ms|tk|ml|ga|cf|biz)\b', t):
        obf += 1
    cta = 0
    for w in ['install', 'download', 'convert', 'app store', 'itunes', 'redeem', 'claim', 'free', 'this site', 'this link']:
        if w in t:
            cta += 1
    if obf >= 2:
        return 1
    if obf >= 1 and cta >= 1:
        return 1
    return -1

def lf_short_lol_reaction(text):
    t = text.lower().strip()
    if not t or len(t) > 110:
        return -1
    if 'http' in t or '.com' in t or '.net' in t or '.us' in t or 'www.' in t:
        return -1
    promo = ['subscribe', 'click', 'giveaway', 'free', 'win ', 'check out my', 'my channel', 'download', 'sign up']
    for p in promo:
        if p in t:
            return -1
    laughs = ['lol', 'lmao', 'rofl', 'haha', 'hehe', 'xd', ':)', ':d', 'hahah']
    for l in laughs:
        if l in t:
            return 0
    return -1

def lf_product_stance_lexicon(text):
    import re
    t = text.lower()
    if len(t) < 25:
        return -1
    if re.search(r'https?://|www\.|\.com|\(dot\)', t):
        return -1
    promo = ['giveaway', 'subscribe to', 'check out my channel', 'click the link', 'do a google search', 'free ipad', 'free itunes', 'sign up']
    for p in promo:
        if p in t:
            return -1
    product = ['ipad', 'tablet', 'tablets', 'phone', 'phones', 'iphone', 'camera', 'screen', 'screens', 'display', 'battery', 'memory', 'processor', 'engine', 'engines', 'car', 'cars', 'sedan', 'drive', 'wheels', 'interior', 'review', 'laptop', 'device', 'model', 'version', 'video']
    pos = ['good', 'great', 'better', 'best', 'awesome', 'nice', 'love', 'like', 'amazing', 'excellent', 'solid', 'smooth', 'impressive']
    neg = ['bad', 'worse', 'worst', 'hate', 'dislike', 'poor', 'boring', 'ugly', 'slow', 'weak', 'dull', 'disappoint']
    prod = 0
    for w in product:
        if re.search(r'\b' + w + r'\b', t):
            prod += 1
    ph = 0
    nh = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', t):
            ph += 1
    for w in neg:
        if re.search(r'\b' + w + r'\b', t):
            nh += 1
    tail = t[int(len(t) * 0.6):]
    bonus = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', tail):
            bonus += 1
    for w in neg:
        if re.search(r'\b' + w + r'\b', tail):
            bonus -= 1
    score = ph - nh + bonus
    if prod >= 1 and (ph + nh) >= 2 and score != 0:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_conversational_question, lf_obfuscated_link_cta, lf_short_lol_reaction, lf_product_stance_lexicon]
