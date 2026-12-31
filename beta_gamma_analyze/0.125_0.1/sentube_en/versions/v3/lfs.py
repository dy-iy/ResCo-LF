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



def lf_short_conversational_nonquestion(text):
    t = text.strip().lower()
    if len(t) == 0 or len(t) > 70:
        return -1
    if "?" in t:
        return -1
    bad = ("http", "www.", ".com", "subscribe", "giveaway", "free ", "link", "channel", "prize", "google", "search", "money", "earn", "download", "site")
    for b in bad:
        if b in t:
            return -1
    if t.startswith("@"):
        return 0
    openers = ("well ", "yeah", "yes", "no ", "no,", "nah", "lol", "i ", "i'", "you ", "you'", "that", "this", "it ", "it'", "they ", "he ", "she ", "the ", "my ", "we ", "wow", "omg", "really")
    for o in openers:
        if t.startswith(o):
            return 0
    return -1

def lf_obfuscated_domain_claim(text):
    import re
    t = text.lower()
    if re.search(r"\(\s*dot\s*\)|\[\s*dot\s*\]", t):
        return 1
    if re.search(r"[a-z0-9\-]+\s+dot\s+(com|net|org|us|info|me|io|co)\b", t):
        return 1
    if ("from this site" in t or "here :" in t or "here:" in t) and any(w in t for w in ("got ", "works", "skeptical", "lucky", "luckily", "free")):
        return 1
    if ("click on this link" in t or "click the link" in t) and any(w in t for w in ("device", "replace", "convert", "install", "app")):
        return 1
    return -1

def lf_search_hype_funnel(text):
    t = text.lower()
    search_cues = ("google search", "do a google", "google it", "search for", "search it", "look it up", "do a search", "google for")
    has_search = False
    for s in search_cues:
        if s in t:
            has_search = True
            break
    if not has_search:
        return -1
    hype = ("amazing", "secret", "money", "method", "trick", "fortune", "success", "easy", "help", "tip", "system", "website", "learn", "guide", "program", "make a", "earn", "income", "results", "cash", "profit", "free")
    for h in hype:
        if h in t:
            return 1
    return -1

def lf_lol_reaction_casual(text):
    t = text.lower()
    if len(text) > 220:
        return -1
    bad = ("http", "www.", ".com", "subscribe", "giveaway", "free ", "link", "channel", "prize", "google search", "search for", "earn", "money", "visit", "download")
    for b in bad:
        if b in t:
            return -1
    reactions = ("lol", "lmao", "haha", "hehe", "rofl", ":)", ":d", "hahah", "lolz")
    for r in reactions:
        if r in t:
            return 0
    return -1

def lf_personal_opinion_lexicon(text):
    t = text.lower()
    promo = ("http", "www.", ".com", "subscribe", "giveaway", "free ", "link", "channel", "win ", "prize", "visit", "google search", "search for", "click")
    for p in promo:
        if p in t:
            return -1
    cues = ("i like", "i love", "i think", "i know", "i prefer", "i would", "i guess", "i don't like", "i dont like", "i really", "for me", "in my opinion", "my favorite", "honestly", "i gotta say", "i have to say", "to me", "i wish", "i want", "i need", "i'm", "i am", "i have", "i've", "i dont", "i don't")
    hits = 0
    for c in cues:
        if c in t:
            hits += 1
    if len(text) >= 20 and hits >= 2:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_conversational_question, lf_short_conversational_nonquestion, lf_obfuscated_domain_claim, lf_search_hype_funnel, lf_lol_reaction_casual, lf_personal_opinion_lexicon]
