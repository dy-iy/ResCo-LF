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
    """直接评价视频或感谢作者的评测。"""
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"giveaway|google for|just google|search for|https?://|bit\.ly|\.(?:info|tk|ml|ga|cf)\b|for free", text):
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



def lf_obfuscated_link_spam(text):
    import re
    low = text.lower()
    if re.search(r'\(dot\)|\bbit\.ly\b|\b\w+\.(us|mn|tk|ml|ga|cf)\b|replace\s*\(?dot\)?\s*with|=>\s*\S+.*=>|click on this link', low):
        return 1
    return -1

def lf_topic_chatter_neutral(text):
    import re
    t = text.strip()
    if not t or len(t) > 180:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk|ml|ga|cf)\b|\(dot\)|bit\.ly|\bfree\b|giveaway|app store|itunes|website|search for|google search|click on this link', low):
        return -1
    if re.search(r'\b(car|cars|ferrari|lamborghini|audi|bmw|porsche|bugatti|mclaren|ipad|iphone|camera|megapixel|engine|horsepower|gearbox|episode|top gear)\b', low):
        return 0
    return -1

def lf_casual_laughter_chat(text):
    import re
    t = text.strip()
    if not t or len(t) > 140:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk)\b|\(dot\)|\bfree\b|giveaway|app store|itunes|website|search for', low):
        return -1
    if re.search(r'\b(lol|lmao|rofl|haha+|hehe+|funny)\b|:\)|:-\)|:p\b|:d\b|xd', low):
        return 0
    return -1

def lf_indirect_search_promo(text):
    import re
    t = text.strip()
    if len(t) < 40:
        return -1
    low = t.lower()
    cue1 = re.search(r'(do a )?(google|web|online)?\s*search\b|search for\b|look (it )?up|on (their|this|the) website|check out (the|their|this) site', low)
    if not cue1:
        return -1
    cue2 = ('"' in t) or re.search(r'(it may|might) work for you|helped (me|[a-z]+) to|i was skeptical|you can (watch|get|learn)', low)
    if cue2:
        return 1
    return -1

def lf_hypothetical_desire(text):
    import re
    low = text.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk)\b|\(dot\)|bit\.ly|\bfree\b|giveaway|app store|website|search for|check out|suggest', low):
        return -1
    if re.search(r"\b(i would|i'd|would never|would love|would buy|would get|wish i|if i had|if i were|gonna buy|gonna get)\b", low):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_conversational_question, lf_obfuscated_link_spam, lf_topic_chatter_neutral, lf_casual_laughter_chat, lf_indirect_search_promo, lf_hypothetical_desire]
