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
    if re.search(r'(?:bit\.ly|goo\.gl|tinyurl|(?:[a-z0-9-]+\.)+(?:com|net|org|info|us|mn|ly|co|io)\b)', t):
        return -1
    if re.search(r'\b(?:web\s*address|website|site:|from this site|on this site|google\s+search|search\s+google|do a google search|google for|search for|for\s+free|free\s+(?:gift|itunes|ipad|iphone|macbook|voucher|card|tablet|device)|gift ?card|bonus code|download (?:the )?app|sign ?up|limited time|make money|made .* money|income|profit|fortune|check out my channel|subscribe to my channel|proof)\b', t):
        return -1
    opinion = r'\b(?:love|like|hate|want|think|know|feel|prefer|better|best|good|great|funny|awesome|sucks|bad|ugly|cool|favorite|fav|blown away|glad|skeptical)\b'
    product = r'\b(?:car|cars|ipad|iphone|android|tablet|phone|laptop|macbook|video|review|apple|samsung|youtube|channel|commercial|trailer|engine|model|brand|computer|pc|device)\b'
    if re.search(r'\b(?:i|im|i\'m|my|me|we|our)\b', t) and re.search(opinion, t):
        return 0
    if re.search(r'\byou\b', t) and re.search(opinion, t) and re.search(product, t):
        return 0
    if re.search(r'\b(?:lol|haha|omg|wow|yeah|yes|no|well|just)\b', t) and re.search(product, t):
        return 0
    return -1

def lf_search_promo(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'\bdo a google search\b', t):
        return 1
    if re.search(r'\b(?:google|search|look up)\b.{0,40}\b(?:for|up)\b', t):
        if re.search(r'\b(?:free|giveaway|gift|offer|cash|money|earn|profit|fortune|promo|website|site|\.info|\.com)\b', t):
            return 1
    return ABSTAIN



def lf_free_device_domain_bait(text):
    import re
    t = text.lower().replace('\ufeff', '')
    device = r'\b(?:ipad|iphone|macbook|laptop|tablet|smartphone|device|gift|voucher|prize)\b'
    domain = r'(?:(?:https?://|www\.)|\b(?:[a-z0-9-]+\.)+(?:com|net|org|info|us|mn|ly|co|io)\b)'
    if re.search(domain, t) and re.search(device, t):
        if re.search(r'\b(?:free|got|get|received|receive|giveaway|giving away|here|site|website|address|claim|win|purchase|buy|order|sell|price|online|link)\b', t):
            return 1
    if re.search(r'\b(?:free|gratis|giveaway|giving away|win|won)\b', t) and re.search(device, t):
        if re.search(r'\b(?:site|website|web address|address|link|google|search|visit|go to|check|first|1000|1,000|easy questions|survey|claim)\b', t):
            return 1
    return -1

def lf_conversational_question(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'(?:https?://|www\.|\.(?:com|net|org|info|us|mn|ly)\b|bit\.ly|goo\.gl|tinyurl|giveaway|free\s+(?:gift|ipad|iphone|macbook|tablet|voucher)|gift\s*card|subscribe|check out my channel|visit my channel|promo|bonus|prize|earn money|make money)', t):
        return -1
    if len(t) > 200:
        return -1
    if '?' in t and re.search(r'\b(?:does|do|did|is|are|was|were|can|could|would|should|why|how|what|where|when|who|which|anyone|anybody)\b', t):
        if re.search(r'\b(?:car|cars|ipad|iphone|apple|samsung|android|tablet|phone|laptop|macbook|video|review|commercial|trailer|engine|model|brand|youtube|channel)\b', t):
            return 0
    return -1

def lf_interjection_banter(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'(?:https?://|www\.|\.(?:com|net|org|info|us|mn|ly)\b|bit\.ly|goo\.gl|tinyurl)', t):
        return -1
    if re.search(r'\b(?:free|giveaway|prize|voucher|gift\s*card|bonus|subscribe|check out my channel|visit my channel|promo code|limited time|sign up|download)\b', t):
        return -1
    if len(t) > 220:
        return -1
    if re.search(r'\b(?:lol|haha|omg|wow|yeah|yep|nope|damn|cool|nice|epic|funny|awesome|sucks|weird|whoa)\b', t) and re.search(r'\b(?:car|cars|ipad|iphone|apple|samsung|android|tablet|phone|laptop|video|review|commercial|trailer|engine|wheels|model)\b', t):
        return 0
    return -1

def lf_product_comparison_opinion(text):
    import re
    t = text.lower().replace('\ufeff', '')
    if re.search(r'(?:https?://|www\.|\.(?:com|net|org|info|us|mn|ly)\b|bit\.ly|goo\.gl|tinyurl|giveaway|free\s+(?:gift|ipad|iphone|macbook|tablet|voucher)|gift\s*card|subscribe|check out my channel|visit my channel|promo|bonus|prize)', t):
        return -1
    if len(t) > 260:
        return -1
    if re.search(r'\b(?:better than|worse than|faster than|slower than|cheaper than|more expensive|prefer|instead of|vs\.?|versus|compare|comparison|beats|outperforms|stomps|destroys|wins|winner)\b', t) and re.search(r'\b(?:car|cars|vehicle|truck|suv|ipad|iphone|apple|samsung|android|tablet|phone|laptop|macbook|video|review|commercial|trailer|engine|model|brand|subaru|audi|bmw|mercedes|benz)\b', t):
        return 0
    return -1



def lf_third_person_declaration(text):
    import re
    t = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:free|giveaway|win|prize|subscribe|channel|link|http|www|bit\.ly|discount|promo|code|click|visit|check out)\b", t):
        return -1
    if len(t) < 12 or len(t) > 160:
        return -1
    if re.search(r"\b(?:they|we|people|someone|everyone|you)\b", t) and re.search(r"\b(?:always|never|just|really|actually|do|does|did|have|has|are|is|was|were|like|love|hate|think)\b", t):
        return 0
    return -1

def lf_critical_reaction(text):
    import re
    t = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:free|giveaway|win|prize|subscribe|channel|link|http|www|bit\.ly|discount|promo|code|click|visit|check out)\b", t):
        return -1
    if re.search(r"\b(?:retarded|stupid|dumb|ridiculous|absurd|understatement|nonsense|terrible|awful|wrong)\b", t):
        if re.search(r"\?|\b(?:why|where|what|how|that's|it's|is|are|was|were)\b", t):
            return 0
    return -1

def lf_at_mention_banter(text):
    import re
    t = text.lower().replace("\ufeff", "")
    if re.search(r"\b(?:free|giveaway|win|prize|subscribe|channel|link|http|www|bit\.ly|discount|promo|code|click|visit|check out)\b", t):
        return -1
    if len(t) <= 140 and re.search(r"@[a-z0-9_]+", t) and re.search(r"\b(?:lol|lmao|rofl|haha|omg|wow|yeah|yes|no|true)\b", t):
        return 0
    return -1



def lf_obfuscated_domain_bait(text):
    import re
    t = text.lower()
    if re.search(r'\(dot\)\s*(?:com|net|org|ly|me|io)\b', t):
        return 1
    if re.search(r'\b(?:bit\.ly|tinyurl\.com|goo\.gl|t\.co|ow\.ly|is\.gd)\b', t):
        return 1
    if re.search(r'\b[a-z0-9-]{2,}\.(?:ly|gl|co|tk|ml|ga|cf|gq)\b', t) and re.search(r'\b(?:click|join|free|win|visit|get)\b', t):
        return 1
    if re.search(r'\b[a-z0-9-]+\s*\[?\.?\]?\s*(?:com|net|org)\b', t) and re.search(r'\b(?:click|join|free|win|visit|login|signup)\b', t):
        return 1
    return -1

def lf_laughter_chat_lex(text):
    import re
    t = text.lower()
    if re.search(r'(bit\.ly|tinyurl|goo\.gl|discount|giveaway|free\s+(?:ipad|iphone|device|gift|bids)|promo|code\b|subscribe|www\.|\.com|\.net|\.org)', t):
        return -1
    casual = ['lol','haha','lmao','rofl','xd',':d',':)',';)',':p','wow','omg','damn','dude','bro','man','whoa','epic','funny','crazy','awesome','cool','nice','sweet','yay','bruh']
    hits = sum(1 for w in casual if w in t)
    if hits == 0:
        return -1
    if re.search(r'\b(i|i\'m|im|my|me|you|your|we|this|that|it\'s|its|is|was)\b', t) or len(t.strip()) <= 20:
        return 0
    return -1

def lf_discount_code_offer(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:discount|promo|coupon|offer|special)\s+(?:code|offer|price|deal)\b', t):
        return 1
    if re.search(r'\buse\s+(?:discount\s+)?code\b', t):
        return 1
    if re.search(r'\b(?:today\s+only|limited\s+time|special\s+today)\b', t) and re.search(r'\$\d+|code|deal|offer|free|join', t):
        return 1
    if re.search(r'\bfree\s+bids?\b', t) and re.search(r'\b(?:join|auction|giveaway|win)\b', t):
        return 1
    return -1

def lf_timestamp_commentary(text):
    import re
    t = text.lower()
    if re.search(r'(bit\.ly|tinyurl|goo\.gl|discount|giveaway|free\s+(?:ipad|iphone|device|gift|bids)|subscribe|click\s+here|www\.)', t):
        return -1
    if re.search(r'\b\d{1,2}:\d{2}\b', t):
        if re.search(r'\b(best|part|click|from|moment|scene|funny|wow|haha|lol|love|great|nice|sound|car|video)\b', t) or len(t.split()) <= 12:
            return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_gift_voucher_offer, lf_shortlink_bait, lf_casual_opinion, lf_search_promo, lf_free_device_domain_bait, lf_conversational_question, lf_interjection_banter, lf_product_comparison_opinion, lf_third_person_declaration, lf_critical_reaction, lf_at_mention_banter, lf_obfuscated_domain_bait, lf_laughter_chat_lex, lf_discount_code_offer, lf_timestamp_commentary]
