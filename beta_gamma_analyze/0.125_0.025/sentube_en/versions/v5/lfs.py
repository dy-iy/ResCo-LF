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
    if re.search(r"\b(?:giveaway|giveaways?|google\s+for|https?://|www\.|\.(?:info|com|net|org)\b|click\s+here|promo(?:tion)?|sponsored)\b", text):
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



def lf_laughter_banter(text):
    import re
    t = text.lower()
    if any(w in t for w in ['http', 'www.', '.com', 'subscribe', 'giveaway', 'click', 'channel', 'cash', 'money', 'earn', 'prize']):
        return -1
    markers = ['lol', 'lmao', 'rofl', 'haha', 'hehe', 'hahaha', ':)', ':d', 'xd', 'jaja']
    if any(w in t for w in markers):
        return 0
    return -1

def lf_search_promo_funnel(text):
    import re
    t = text.lower()
    if re.search(r'\b(do a google search|google search|search for it|look it up|google for)\b', t):
        if re.search(r'\b(money|cash|profit|earn|giveaway|prize|fortune|offer|deal|opportunity|product|device|tablet|ipad)\b', t):
            return 1
    return -1

def lf_obfuscated_domain_link(text):
    import re
    t = text.lower()
    if re.search(r'\(dot\)|\[dot\]|\bdot\s+(com|net|org|us|info)\b|replace\s*\(?dot\)?\s*with', t):
        if re.search(r'\b(click|link|visit|share|url|install|convert|get|download)\b', t):
            return 1
    return -1

def lf_car_opinion_rich(text):
    import re
    t = text.lower()
    spam_terms = ['http', 'www.', '.com', 'subscribe', 'giveaway', 'click', 'link', 'cash', 'money', 'earn', 'gift']
    if any(w in t for w in spam_terms):
        return -1
    car_terms = ['car', 'engine', 'drive', 'sedan', 'coupe', 'awd', 'gearbox', 'transmission', 'horsepower', 'torque', 'turbo', 'exhaust', 'suspension', 'handling', 'brake', 'tire', 'interior', 'fuel', 'mpg', 'manual', 'automatic']
    opinion = ['i ', 'my ', 'like', 'love', 'want', 'prefer', 'think', 'better', 'best', 'good', 'great', 'nice', 'fun', 'fast', 'slow', 'hate', 'problem', 'issue', 'should', 'would']
    score = sum(2 for w in car_terms if w in t) + sum(1 for w in opinion if w in t)
    if score >= 5 and any(w in t for w in car_terms):
        return 0
    return -1



def lf_fake_testimonial_site_promo(text):
    import re
    t = text.lower()
    if not t:
        return -1
    site = re.search(r'\b(?:[a-z0-9-]+\.(?:com|net|org|us|ms|mn|info|co|biz)|from\s+this\s+(?:site|website|link)|purchase\s+online|website\s+is)\b', t)
    product = re.search(r'\b(?:ipad|iphone|laptop|tablet|phone|console|device|gadget|computer)\b', t)
    testimonial = re.search(r'\b(?:i\s+)?(?:got|bought|received|ordered|scored|won|had\s+got)\b', t)
    price = re.search(r'\b(?:price|cost)\s*[:=]\s*\$?\d|\$\d+', t)
    if site and product and (testimonial or price):
        return 1
    if re.search(r'\bpurchase\s+online\b|\bwebsite\s+is\b', t) and (product or price or site):
        return 1
    return -1

def lf_opinion_comparison_frame(text):
    import re
    t = text.lower()
    if not t:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|bit\.ly|free|giveaway|subscribe|channel|click\s+here|prize|winner|website|from this site|promo|discount|coupon)', t):
        return -1
    opinion = re.search(r"\b(?:in my opinion|imo|personally|to me|for me|i think|i just think|i feel|i believe|i don't think|i dont think|i would say|i'd say|my opinion)\b", t)
    compare = re.search(r'\b(?:better than|worse than|more\s+\w+\s+than|less\s+\w+\s+than|the best|the worst|prefer\s+.+?\s+over|compared to|versus|vs\.?)\b', t)
    if opinion or compare:
        return 0
    return -1

def lf_device_model_discussion(text):
    import re
    t = text.lower()
    if not t:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|bit\.ly|free|giveaway|subscribe|channel|click|prize|winner|site|website|promo|discount|coupon|from this)', t):
        return -1
    device = re.search(r'\b(?:ipad|iphone|ipod|tablet|laptop|phone|console|xbox|playstation|ps[0-9]|android|model|version|generation|gb|4g|wi-?fi)\b', t)
    context = re.search(r'(?:\?|\b(?:not\s+until|wait|release|coming\s+out|based\s+on|what\s+if|when\s+will|when\s+is|is\s+there|does\s+it|can\s+it|will\s+it)\b)', t)
    if device and context:
        return 0
    return -1

def lf_personal_want_ownership(text):
    import re
    t = text.lower()
    if not t:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|bit\.ly|free|giveaway|subscribe|channel|click\s+here|prize|winner|website|from this site|from this website|got\s+\w+\s+from\s+(this|here|site|website))', t):
        return -1
    want = re.search(r"\b(?:i|we)\s*(?:'d|would)\s+(?:love|like|want)\b|\b(?:i|we)\s+(?:really\s+)?(?:want|need|wish)\s+(?:one|two|three|this|that|the|a|an|to\s+(?:buy|get|have|own|see|try))\b", t)
    own = re.search(r'\b(?:i|we)\s+(?:have|own|got|bought|drive|use)\s+(?:a|an|the|my|our|this|that)\b', t)
    if want or own:
        return 0
    return -1

def lf_product_capability_wonder(text):
    import re
    t = text.lower()
    if not t:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|bit\.ly|free|giveaway|subscribe|channel|click|prize|winner|site|website|promo|discount|coupon)', t):
        return -1
    wonder = re.search(r'\b(?:how\s+(?:does|do|did|can)\s+(?:a|an|the|this|that|it)|how\s+is\s+that\s+possible|is\s+it\s+real\s+(?:what|how|that)|what\s+(?:that|this|it)\s+.{0,30}\b(?:do|done|did|happen|have\s+done)|can\s+a\s+\w+\s+(?:do|be|have)\s+that|what\s+if\s+you\s+have|is\s+this\s+based\s+on)\b', t)
    if wonder:
        return 0
    return -1



def lf_opinion_netpolarity_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|bit\.ly|giveaway|give away|discount code|subscribe|sub4sub|free\s+(iphone|macbook|gift)|click here|check out my', t):
        return -1
    prod = r'\b(car|cars|vehicle|truck|suv|sedan|engine|interior|exterior|design|colour|color|wheel|wheels|tire|tires|ride|drive|ipad|tablet|phone|screen|display|camera|battery|laptop|device|model|brand|motor|brake|seat|seats|dashboard)\b'
    if not re.search(prod, t):
        return -1
    pos = re.findall(r'\b(love|like|good|great|nice|awesome|amazing|beautiful|stunning|cool|best|better|impressive|solid|fun|clean|sharp|decent|prefer|enjoy|perfect|fantastic|wow|gorgeous|sweet|brilliant)\b', t)
    neg = re.findall(r'\b(ugly|bad|boring|awful|terrible|hate|worst|worse|disappointing|meh|bland|cheap|overpriced|slow|laggy|broken|annoying|useless|poor|rubbish|sucks|failure|fail)\b', t)
    if len(pos) + len(neg) == 0:
        return -1
    return 0

def lf_first_person_ownership(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|bit\.ly|giveaway|discount|promo|subscribe|channel|click|link|\bfree\b|\b[a-z0-9-]+\.[a-z]{2,}(?:\.[a-z]{2,})?\b', t):
        return -1
    prod = r'(car|cars|vehicle|truck|suv|sedan|ipad|tablet|phone|laptop|device|camera|engine|model)'
    if not re.search(prod, t):
        return -1
    pat = r"\b(i|i'm|i've|my)\b.{0,40}\b(bought|buy|got|get|own|owned|have|had|drive|driving|drove|ordered|purchased|test drove|tested)\b"
    if re.search(pat, t):
        return 0
    if re.search(r'\bmy\s+(new\s+|old\s+|first\s+)?(car|cars|vehicle|truck|suv|sedan|ipad|tablet|phone|laptop|device|camera|engine|model)\b', t):
        return 0
    return -1

def lf_short_product_reaction(text):
    import re
    t = text.strip().lower()
    if len(t) > 140:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|giveaway|discount|code|subscribe|channel|link|\bfree\b|\bwin\b|check out', t):
        return -1
    if not re.search(r'\b(car|cars|vehicle|truck|suv|sedan|engine|interior|exterior|design|ipad|tablet|phone|screen|display|camera|battery|laptop|device|model)\b', t):
        return -1
    if re.search(r'\b(nice|cool|awesome|amazing|beautiful|stunning|gorgeous|sweet|clean|sick|beast|love|like|good|great|best|dream|wow|perfect|brilliant|fun|sexy|hot)\b', t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_conversational_question, lf_laughter_banter, lf_search_promo_funnel, lf_obfuscated_domain_link, lf_car_opinion_rich, lf_fake_testimonial_site_promo, lf_opinion_comparison_frame, lf_device_model_discussion, lf_personal_want_ownership, lf_product_capability_wonder, lf_opinion_netpolarity_lexicon, lf_first_person_ownership, lf_short_product_reaction]
