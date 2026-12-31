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



def lf_obfuscated_link_spam(text):
    import re
    t = text.lower()
    if re.search(r"\(dot\)|\[dot\]|\bdot\b\s*com|replace\s*\(dot\)|replace\s*dot|/share/|/url/|share url", t):
        if re.search(r"click|link|device|app|gift|free|itunes|card|install|convert|url|com|dot", t):
            return 1
    if re.search(r"click on (this|the) link|click here|follow this link|link in (my|the) (profile|bio|description)", t) and re.search(r"free|gift|money|cash|giveaway|prize|win|reward|unlock|download", t):
        return 1
    if re.search(r"i (got|received|won)\b.{0,30}\b(from this site|from here|from this website|at this site|here)\b", t) and re.search(r"\b(works|legit|real|skeptical|can't believe|couldn't believe|try it)\b", t):
        return 1
    return -1

def lf_short_question_dialogue(text):
    import re
    t = text.strip().lower()
    if len(t) > 130:
        return -1
    if re.search(r"https?://|www\.|\bgoogle\b|search for|\bsite\b|\blink\b|\bfree\b|giveaway|subscribe|check out|heard about|money|cash|prize|gift", t):
        return -1
    q = ("?" in t) or re.match(r"^(do|does|did|is|are|was|were|have|has|can|could|would|will|why|how|what|where|when|who|which)\b", t)
    if not q:
        return -1
    if re.search(r"\b(i think|i guess|maybe|not sure|idk|wondering|wonder|curious|anyone know|does anyone)\b", t) or len(t) < 80:
        return 0
    return -1

def lf_search_solicitation_spam(text):
    import re
    t = text.lower()
    if re.search(r"\b(do a|just|simply|try|please)?\s*(google|search for|look up|search)\b", t) and re.search(r"\b(free|money|cash|gift cards?|giveaway|prize|fortune|profit|earn|reward|bitcoin|paypal|loan)\b", t):
        return 1
    if re.search(r"\b(google|search)\b.{0,30}\b(for|up)?\b.{0,30}\b[a-z0-9-]+\.(com|net|org|info|us|ms|io)\b", t):
        return 1
    if re.search(r"heard about\b.{0,60}\b(search|google|look up|check out)\b", t):
        return 1
    return -1

def lf_casual_conversation_markers(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\bfree\b|giveaway|subscribe|check out my|\bclick\b|\blink\b|google|\bsite\b|prize|gift card|\bwin\b", t):
        return -1
    markers = ["lol", "haha", "hehe", "just", "like", "maybe", "i think", "i guess", "honestly", "actually", "well", "anyway", "dude", "bro", "wow", "omg", "you know", "kinda", "sorta", "probably", "pretty much", "to be honest", "yeah", "nah"]
    cnt = 0
    for m in markers:
        if re.search(r"(?<![a-z])" + re.escape(m) + r"(?![a-z])", t):
            cnt += 1
    if cnt >= 2:
        return 0
    return -1

def lf_casual_critique_lexicon(text):
    import re
    t = text.lower()
    if re.search(r"https?://|www\.|\bgoogle\b|search for|\bsite\b|\blink\b|giveaway|subscribe|check out my|prize|gift card|free money", t):
        return -1
    subj = re.search(r"\b(car|cars|ipad|tablet|phone|device|engine|battery|screen|design|price|interior|drive|driving|brand|model|vehicle|apple|android|tesla|bmw|audi|ford|honda|toyota)\b", t)
    if not subj:
        return -1
    neg = ["overpriced", "ugly", "boring", "worst", "bad", "slow", "not worth", "waste", "disappointing", "outdated", "meh", "hate", "never buy", "would never", "too expensive", "cheap", "junk", "broken", "awful", "terrible", "poor", "lacks", "missing", "regret"]
    pos = ["love", "great", "awesome", "good", "best", "better", "nice", "cool", "beautiful", "amazing", "recommend", "worth it", "perfect", "excellent", "fantastic"]
    neg_c = 0
    for w in neg:
        if w in t:
            neg_c += 1
    pos_c = 0
    for w in pos:
        if w in t:
            pos_c += 1
    if neg_c > pos_c and neg_c >= 1:
        return 0
    if pos_c >= 2 and neg_c == 0:
        return 0
    return -1



def lf_casual_short_reaction(text):
    import re
    t = text.strip()
    if not t or len(t) > 90:
        return -1
    low = t.lower()
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.net\b|\.us\b|subscribe|sub\s*4\s*sub|giveaway|give\s*away|free\s+(?:gift|ipad|macbook|tablet|phone)|discount|promo|use\s+code|coupon|\$\d|click\s+here|check\s+out\s+my|visit\s+|website|order\s+now|buy\s+now|purchase|shop|sale|price)', low):
        return -1
    if re.search(r'\b(lol|lmao|rofl|haha+|xd|omg|wow|meh|eh|yeah|nah|nice|cool|awesome|sucks|boring|love\s+it|hate\s+it|good|bad|sexy+|epic|best|worst|win|fail)\b', low):
        return 0
    if re.search(r'[:;=]-?[)(dp]|:D|:P', t, re.I):
        return 0
    return -1

def lf_contrastive_opinion_non_spam(text):
    import re
    low = text.lower()
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.net\b|\.us\b|subscribe|giveaway|give\s*away|free\s+(?:gift|ipad|macbook|tablet|phone)|discount|promo|use\s+code|coupon|\$\d|click\s+here|website|order\s+now|buy\s+now|purchase|shop|sale)', low):
        return -1
    if not re.search(r'\b(but|however|though|although|yet|still|unfortunately|overall|on\s+the\s+other\s+hand)\b', low):
        return -1
    op = re.findall(r'\b(good|great|nice|cool|awesome|amazing|excellent|love|like|better|best|fast|smooth|beautiful|epic|fun|interesting|impressive|worth|favorite|favourite|bad|terrible|awful|horrible|sucks|boring|slow|ugly|worst|worse|hate|disappointed|cheap|broken|fail|useless|annoying|weird|problem)\b', low)
    if len(op) >= 1:
        return 0
    return -1

def lf_conversational_hedge_stance(text):
    import re
    low = text.lower()
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.net\b|\.us\b|subscribe|giveaway|give\s*away|free\s+(?:gift|ipad|macbook|tablet|phone)|discount|promo|use\s+code|coupon|\$\d|click\s+here|website|order\s+now|buy\s+now|purchase|shop|sale)', low):
        return -1
    hedges = re.findall(r"\b(i\s+think|i\s+guess|i\s+suppose|i\s+feel|imo|tbh|honestly|actually|probably|maybe|perhaps|kind\s+of|sort\s+of|not\s+really|not\s+sure|i'?d\s+say|if\s+i'?m\s+honest|to\s+be\s+honest|in\s+my\s+opinion)\b", low)
    if len(hedges) >= 1:
        if re.search(r'\b(good|bad|better|worse|best|worst|like|love|hate|prefer|nice|ugly|beautiful|fast|slow|cheap|expensive|worth|boring|fun|interesting|sucks|awesome|great|terrible|weird|complicated|sexy)\b', low) or len(low.split()) <= 16:
            return 0
    return -1

def lf_ownership_experience_non_spam(text):
    import re
    low = text.lower()
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.net\b|\.us\b|subscribe|giveaway|give\s*away|free\s+(?:gift|ipad|macbook|tablet|phone)|discount|promo|use\s+code|coupon|\$\d|click\s+here|website|google\s+search|search\s+for|order\s+now|buy\s+now|purchase|shop|sale)', low):
        return -1
    own = re.search(r"\b(i\s+(?:have|had|own|owned|got|bought|use|used|ordered|tried|tested)|my\s+(?:ipad|car|cars|phone|tablet|laptop|computer|macbook|pc|device|tv|screen)|mine\s+(?:is|has)|i'?m\s+using|i\s+am\s+using)\b", low)
    prod = re.search(r'\b(ipad|car|cars|phone|tablet|laptop|computer|macbook|pc|device|tv|screen|android|apple|samsung|google|nexus|chromebook|vehicle|engine|model)\b', low)
    if own and prod:
        return 0
    return -1

def lf_open_discussion_question(text):
    import re
    low = text.lower().strip()
    if '?' not in text and not re.search(r'\b(anyone|who\s+else|what\s+do\s+you|am\s+i\s+the\s+only|why\s+did|how\s+come|thoughts|opinions)\b', low):
        return -1
    if re.search(r'(https?://|www\.|bit\.ly|\.com\b|\.net\b|\.us\b|subscribe|giveaway|give\s*away|free\s+(?:gift|ipad|macbook|tablet|phone)|discount|promo|use\s+code|coupon|\$\d|click\s+here|website|order\s+now|buy\s+now|purchase|shop|sale)', low):
        return -1
    if re.search(r'\b(who\s+else|anyone\s+else|am\s+i\s+the\s+only|what\s+do\s+you\s+(?:guys|think|reckon)|which\s+one\s+do\s+you|why\s+(?:did|do|does|is|are)|how\s+come|does\s+anyone\s+(?:know|else)|has\s+anyone|is\s+it\s+just\s+me|thoughts|opinions)\b', low):
        return 0
    return -1



def lf_vehicle_action_query_non_spam(text):
    import re
    t = text.strip()
    if not t or len(t) > 220:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|bit\.ly|\b\w+\.(?:com|net|org|ly|us|ms)\b|\$|price|discount|giveaway|free\b|subscribe|channel|promo|code\b|buy now|purchase|website|order|sale\b|cheap|offer', low):
        return -1
    vehicle = re.search(r'\b(car|truck|driver|door|tunnel|hood|wheel|engine|vehicle|seat|roof|trunk|mirror|brake|gear)\b', low)
    query = re.search(r'\b(how|why|when|where|what|did|does|is|can|could|would|should)\b', low)
    if vehicle and (query or '?' in t):
        return 0
    if vehicle and re.search(r'\b(this car|the car|the driver|the truck|the door)\b', low) and re.search(r'\b(open|opens|opening|close|closes|get in|go up|both way|tunnel|truck|driver)\b', low):
        return 0
    return -1

def lf_timestamp_nav_non_spam(text):
    import re
    t = text.strip()
    if not t:
        return -1
    low = t.lower()
    promo = r'https?://|www\.|bit\.ly|\.com\b|\.net\b|\.ly\b|discount|giveaway|free\b|subscribe|channel|promo|code\b|buy now|purchase|website|order now'
    if re.search(promo, low):
        return -1
    if re.search(r'\b\d{1,2}:\d{2}(?::\d{2})?\b', t):
        if len(t) <= 140:
            return 0
        if re.search(r'\b(at|after|before|around|from|skip|go to|check|minute|second|part|scene|bottom|top|left|right)\b', low):
            return 0
    return -1

def lf_device_compare_non_spam(text):
    import re
    t = text.strip()
    if not t or len(t) > 320:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|bit\.ly|\b\w+\.(?:com|net|org|ly|us|ms)\b|\$|price|discount|giveaway|free\b|subscribe|channel|promo|code\b|buy now|purchase|website|order|google|search for|sale\b|cheap|offer', low):
        return -1
    dev = re.search(r'\b(ipad|tablet|device|screen|ram|battery|camera|processor|android|ios|laptop|phone|macbook|computer|interface|display|storage)\b', low)
    comp = re.search(r'\b(better|faster|more|less|than|compared|versus|vs|instead|unlocked|difference|similar|same|newer|older|upgrade|stunning|smooth|responsive)\b', low)
    if dev and comp:
        return 0
    return -1

def lf_auto_praise_non_spam(text):
    import re
    t = text.strip()
    if not t or len(t) > 240:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|bit\.ly|\b\w+\.(?:com|net|org|ly|us|ms)\b|\$|price|discount|giveaway|free\b|subscribe|channel|promo|code\b|buy now|purchase|website|order|sale\b|cheap|offer', low):
        return -1
    auto = re.search(r'\b(mercedes|ferrari|bmw|porsche|lamborghini|tesla|corvette|mustang|camaro|chevrolet|toyota|honda|nissan|dodge|jaguar|car|truck|vehicle|engine|design|model|body|horsepower|driver|door|wheel|hood)\b', low)
    praise = re.search(r'\b(love|like|beautiful|legend|legendary|dream|awesome|amazing|stunning|gorgeous|best|great|iconic|masterpiece|perfect|sick|cool|sexy|insane|wow|nice)\b', low)
    if auto and praise:
        return 0
    if auto and '!' in t and len(t) <= 100:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_obfuscated_link_spam, lf_short_question_dialogue, lf_search_solicitation_spam, lf_casual_conversation_markers, lf_casual_critique_lexicon, lf_casual_short_reaction, lf_contrastive_opinion_non_spam, lf_conversational_hedge_stance, lf_ownership_experience_non_spam, lf_open_discussion_question, lf_vehicle_action_query_non_spam, lf_timestamp_nav_non_spam, lf_device_compare_non_spam, lf_auto_praise_non_spam]
