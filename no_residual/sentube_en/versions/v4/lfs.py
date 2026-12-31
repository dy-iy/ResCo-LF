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
    import re
    t = text.lower()
    if "?" not in t:
        return ABSTAIN
    if re.search(r"(?:https?://|www\.|bit\.ly|\.info\b|\.com\b|google|search for|giveaway|for free|check out|subscribe|my channel|visit|download|click|website|site\b)", t):
        return ABSTAIN
    if re.search(r"\b(?:battery|screen|camera|storage|resolution|processor|ram|megapixel|battery life)\b", t):
        return 0
    return ABSTAIN




def lf_casual_short_no_promo(text):
    t = text.lower()
    if len(text) > 160:
        return -1
    bad = ['http', 'www.', '.com', '.info', 'bit.ly', 'free', 'giveaway', 'promo', 'code', 'download', 'subscribe', 'channel', 'google', 'site', 'website', 'points', 'gift', 'redeem', 'sign up', 'claim', 'offer', 'win', 'ipad', 'itunes', 'bonus']
    for w in bad:
        if w in t:
            return -1
    cues = ['?', '!', ' i ', ' you ', ' my ', ' the ', ' this ', ' it ', ' is ', ' are ', ' was ', ' should ', ' why ', ' what ', ' how ', ' like ', ' love ', ' hate ', ' good ', ' bad ', ' cool ', ' nice ', ' great ', ' awesome ', ' beautiful ', ' sound', ' video', ' car', ' review']
    for c in cues:
        if c in t:
            return 0
    return -1

def lf_promo_cta_link(text):
    import re
    t = text.lower()
    if re.search(r'(bit\.ly|tinyurl|goo\.gl|t\.co|ow\.ly|is\.gd|buff\.ly|adf\.ly|shorte\.st|bc\.vc)', t):
        return 1
    if re.search(r'(\(dot\)|\[dot\]|\bdot\b\s*(com|net|org|info))', t) and re.search(r'(free|gift|giveaway|win|claim|download|site|app)', t):
        return 1
    if re.search(r'\b[a-z0-9-]+\.(info|tk|ml|ga|cf|gq)\b', t) and re.search(r'(free|gift|giveaway|win|claim|download)', t):
        return 1
    if re.search(r'\b(do a google search|google for|google search for|search for it|look up)\b', t) and re.search(r'(free|site|website|download|offer|deal|giveaway|win|product|app|it)', t):
        return 1
    if re.search(r'\b(check out this site|visit this site|check this site|see this site|here is the website|go to this site|this site)\b', t) and re.search(r'(try now|free|cheap|deal|offer|download|get|claim|giveaway|win)', t):
        return 1
    if re.search(r'\btry now\b', t) and re.search(r'(bit\.ly|http|www\.|site|website|online)', t):
        return 1
    return -1

def lf_promo_rewards_signup(text):
    t = text.lower()
    cues = ["promo code", "bonus code", "enter my code", "enter my promo", "sign up", "signup", "redeem", "free money", "free gift card", "free itunes", "itunes gift card", "psn", "microsoft points", "paypal", "giftcard", "gift card", "thumbs up if it works", "get 100 points", "free points"]
    hit = 0
    for c in cues:
        if c in t:
            hit += 1
    if hit >= 2:
        return 1
    if ("app store" in t or "download the free app" in t or "download app" in t) and ("free" in t or "code" in t or "money" in t or "points" in t):
        return 1
    if ("sign up" in t or "signup" in t) and ("code" in t or "free" in t or "points" in t or "gift" in t):
        return 1
    return -1

def lf_opinion_net_polarity(text):
    import re
    t = text.lower()
    if re.search(r'(http|www\.|\.com|\.info|bit\.ly|free|giveaway|promo|code|download|subscribe|channel|google|site|website|points|gift|redeem|sign up|claim|offer|win|ipad|itunes|bonus)', t):
        return -1
    pos = r'\b(awesome|beautiful|cool|love|like|great|nice|best|good|amazing|perfect|gorgeous|smooth|comfortable|impressive|brilliant|excellent|fun|interesting|enjoy|favorite|favourite|solid|clean|fast|better|wow)\b'
    neg = r'\b(shitty|stupid|bad|worst|boring|loud|uncomfortable|ugly|hate|fail|terrible|awful|annoying|slow|poor|cheap|fake|ridiculous|crap|sucks|dislike|problem|issue|wrong|mess|noisy|worse)\b'
    p = len(re.findall(pos, t))
    n = len(re.findall(neg, t))
    total = p + n
    net = p - n
    if total >= 2 and abs(net) >= 1:
        return 0
    if total >= 3:
        return 0
    if total == 1 and ('!' in t or '?' in t) and len(text) >= 25:
        return 0
    return -1



def lf_tech_spec_discussion(text):
    import re
    t = text.lower()
    promo = ["free", "giveaway", "give away", "giving away", "bit.ly", "http", "www.", ".com", "download", "promo", "invite code", "gift card", "giftcard", "subscribe", "my channel", "app store", "earn", "bonus", "code", "check out", "google search", "search for it", "website", "web site", "this site", "from this site", "click here"]
    for w in promo:
        if w in t:
            return -1
    domain_pat = r"\b[a-z0-9-]+\.(?:[a-z]{2,3}\.)+[a-z]{2,3}\b"
    tld_pat = r"\b[a-z0-9-]+\.(?:com|net|org|io|ly|us|mn|ms|biz|info|xyz|site|online|shop)\b"
    if re.search(domain_pat, t) or re.search(tld_pat, t):
        return -1
    tech_pat = r"\b(engine|mpg|rpm|horsepower|bhp|torque|battery|screens?|display|processors?|ram|storage|gb|ghz|megapixel|resolution|trim|models?|cameras?|lens|wheels?|tires?|tyres?|suspension|transmission|mph|km|mileage|specs?|iphone|ipad|galaxy|android|ios|volvo|ferrari|cars?)\b"
    has_tech = re.search(tech_pat, t) is not None
    has_num = re.search(r"\d", t) is not None
    if has_tech and has_num and len(t.strip()) >= 20:
        return 0
    return -1

def lf_personal_ownership_experience(text):
    t = text.lower()
    promo = ["free", "giveaway", "give away", "giving away", "bit.ly", "http", "www.", ".com", "download", "promo", "invite code", "gift card", "giftcard", "subscribe", "my channel", "app store", "earn", "bonus", "code"]
    for w in promo:
        if w in t:
            return -1
    patterns = ["i have ", "i had ", "i own", "i bought", "i use ", "i've been using", "i am using", "i'm using", "my car", "my phone", "my ipad", "my iphone", "my laptop", "my camera", "my tv", "mine ", "my s60", "my volvo"]
    for p in patterns:
        if p in t:
            return 0
    return -1

def lf_comparative_eval_nonpromo(text):
    t = text.lower()
    promo = ["free", "giveaway", "give away", "giving away", "bit.ly", "http", "www.", ".com", "download", "promo", "invite code", "gift card", "subscribe", "my channel", "check out"]
    for w in promo:
        if w in t:
            return -1
    markers = ["better than", "worse than", "prefer", "rather have", "rather than", "compared to", "compared with", "versus", " vs", "instead of", "on the other hand", "in my opinion", "i would still", "still cooler"]
    hits = 0
    for m in markers:
        if m in t:
            hits += 1
    if hits >= 1 and len(t.strip()) >= 25:
        return 0
    return -1



def lf_disagreement_correction(text):
    import re
    t = text.lower()
    if re.search(r'(free|giveaway|promo|code|http|www\.|\.com|bit\.ly|download|google|search|website|click|visit|win|prize|gift|redeem|voucher|points|app store|buy|order|discount|price|money)', t):
        return -1
    if len(text.strip()) > 25 and re.search(r'\b(actually|wrong|incorrect|not true|no,|nope|i disagree|disagree|you forgot|you missed|thats not|that is not|its not|but the|however|wait|hold on|what about|contradict|the point was|i think the point)\b', t):
        return 0
    return -1

def lf_tech_help_question(text):
    import re
    t = text.lower()
    if re.search(r'(free|giveaway|promo|code|http|www\.|\.com|bit\.ly|download|google|search|website|click|visit|win|prize|gift|redeem|voucher|points|app store|buy|order|discount|price|money)', t):
        return -1
    if '?' not in t:
        return -1
    if not re.search(r'\b(can|could|does|do|is|are|will|would|how|what|which|why|where|anyone|anybody|help|thanks|thank)\b', t):
        return -1
    if re.search(r'\b(tablet|phone|ipad|android|ios|app|apps|media|file|files|video|videos|play|stream|connect|connection|internet|browser|flash|memory|storage|battery|screen|camera|usb|bluetooth|wifi|wi-fi|hdmi|h264|720p|1080p|mp4|mkv|software|update|sync|transfer|keyboard|mouse|charger)\b', t):
        return 0
    return -1

def lf_conversational_mention_reply(text):
    import re
    t = text.lower().strip()
    if not t.startswith('@'):
        return -1
    if re.search(r'(free|giveaway|promo|code|http|www\.|\.com|bit\.ly|download|google|search|website|click|visit|win|prize|gift|redeem|voucher|points|ipad|iphone|app store|money|price|buy|order|discount)', t):
        return -1
    if re.search(r'\b(i|you|we|my|your|me|im|i am|had|have|got|like|love|better|best|think|guess|actually|yeah|lol|haha|man|dude|bro|car|cars|drive|drives|driving|volvo|sound|color|colour|review|video|engine|manual)\b', t) or re.search(r'[!?]|haha|lol|;\)|:\)', t):
        return 0
    return -1

def lf_viewer_test_request(text):
    import re
    t = text.lower()
    if re.search(r'(free|giveaway|promo|code|http|www\.|\.com|bit\.ly|download|google|search|website|visit|click|win|prize|gift|redeem|voucher|points|app store|buy|order|discount|price|money)', t):
        return -1
    if re.search(r'\b(can you|could you|would you|please|pls|try to|test|tested|review|compare|comparison|show us|let us see|do a)\b', t) and re.search(r'\b(video|review|tablet|phone|device|camera|screen|battery|play|media|files|file|game|app|720p|1080p|h264|performance|connection|internet|browser|flash)\b', t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_casual_short_no_promo, lf_promo_cta_link, lf_promo_rewards_signup, lf_opinion_net_polarity, lf_tech_spec_discussion, lf_personal_ownership_experience, lf_comparative_eval_nonpromo, lf_disagreement_correction, lf_tech_help_question, lf_conversational_mention_reply, lf_viewer_test_request]
