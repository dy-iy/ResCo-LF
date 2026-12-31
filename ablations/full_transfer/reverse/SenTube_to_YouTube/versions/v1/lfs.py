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



def lf_obfuscated_domain_spam(text):
    import re
    t = text.lower()
    if len(t) < 5:
        return -1
    if re.search(r"\(\s*dot\s*\)", t):
        return 1
    if re.search(r"\b[a-z0-9\-]*\d[a-z0-9\-]*\.(us|ms|mn|info|biz|tk|pw|xyz)\b", t):
        return 1
    if re.search(r"\b[a-z][a-z0-9\-]{2,}\.(us|ms|mn|biz|tk|pw|xyz|info)\b", t):
        return 1
    if re.search(r"(click (this|the) link|link in (the|this) (comment|description)|url/\d)", t):
        return 1
    return -1

def lf_casual_laughter_chat(text):
    import re
    t = text.lower().strip()
    if len(t) < 3:
        return -1
    if re.search(r"(free|giveaway|give away|subscribe|click|http|www\.|\.com|\.net|download|win\b|winner|gift ?card|channel|google search|promo|sign up|visit)", t):
        return -1
    laugh = re.search(r"\b(lol+|lmao|rofl|lmfao|haha+|hehe+|heh|xd+|omg)\b", t)
    face = re.search(r"(:|;|=)[-']?[\)\(]|:d\b|:p\b|\bx\)", t)
    joke = re.search(r"\b(just joking|just kidding|jk|j/k|kidding|sarcasm|sarcastic)\b", t)
    if (laugh or face or joke) and len(t) <= 220:
        return 0
    return -1

def lf_search_bait_spam(text):
    import re
    t = text.lower()
    if len(t) < 12:
        return -1
    bait = re.search(r"(do a google search|google search|google for|search on google|look (it|this|them) up|search (it|this|for it)|do a search)", t)
    hype = re.search(r"(heard about|have you (tried|heard|seen|considered)|anyone (heard|tried|used)|i was (skeptical|doubtful)|skeptical|made (a )?(lot|great|huge|good) (of )?(money|cash|income)|works?( for me| like magic)|helped me)", t)
    lure = re.search(r"(money|cash|income|profit|earn|ipad|iphone|laptop|tablet|gift ?card|bitcoin|dollars|website|program|course|method|system|fortune|product)", t)
    claim = re.search(r"(from this site|here\s*:|link below|check (the|this) link)", t)
    if bait and (hype or lure):
        return 1
    if claim and hype and lure:
        return 1
    return -1

def lf_conversational_question_reply(text):
    import re
    t = text.lower().strip()
    if len(t) < 4 or len(t) > 200:
        return -1
    if re.search(r"(free|giveaway|subscribe|click|http|www\.|\.com|\.net|download|gift ?card|winner|channel|google search|promo|sign up|visit|check out my)", t):
        return -1
    if "?" not in t[-8:]:
        return -1
    talk = re.search(r"\b(do you|did you|are you|have you|would you|can you|could you|you even|how do you know|why would|who else|anyone else|is it just me|am i the only|what do you mean|who cares|who's|where's|wher's|really)\b", t)
    if talk:
        return 0
    return -1

def lf_price_value_quip(text):
    import re
    t = text.lower()
    if len(t) < 6:
        return -1
    if re.search(r"(free|giveaway|subscribe|click|http|www\.|\.com|\.net|download|gift ?card|winner|channel|google search|check out my|visit|sign up)", t):
        return -1
    if re.search(r"(earn|income|profit|wire|cash|bitcoin|per (day|week)|a week|weekly|investment|forex|loan)", t):
        return -1
    money = re.search(r"(\$\s?\d[\d,\.]*|\d[\d,\.]*\s?(\$|usd|bucks|dollars|euros|pounds|quid|grand)\b|\b\d{3,}\b|\b\d+\s?(k|grand|bucks)\b)", t)
    value = re.search(r"\b(overpriced|expensive|cheap|cheaper|cheapest|costly|worth|price|priced|pricing|costs?|costing|afford|rip-?off|value|money|pay|paid|paying|spend|spent|msrp|deal)\b", t)
    if money and value:
        return 0
    return -1



def lf_casual_signal_multiple(text):
    import re
    t = text.lower()
    if len(text) > 220:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com\b|\.net\b|free|giveaway|subscribe|channel|click|visit|discount|coupon|promo|winner|prize|claim|download|install', t):
        return -1
    if re.search(r'\$\s?\d|\b\d{3,}\b', t):
        return -1
    hits = re.findall(r"\b(just|like|it'?s|that'?s|don'?t|know|good|better|new|people|buy|really|actually|think|best)\b", t)
    if len(hits) >= 2:
        return 0
    return -1

def lf_desire_short_comment(text):
    import re
    t = text.lower()
    if len(text) > 180:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com\b|free|giveaway|subscribe|channel|click|visit|discount|coupon|promo|winner|prize|claim|download|install|code\b', t):
        return -1
    if re.search(r'\$\s?\d|\b\d{3,}\b', t):
        return -1
    if re.search(r"(i want|i wanna|i really want|me want|wantz|i'?d buy|i would buy|i would never get out|i love|i really like|i like this|i need (this|one)|i wish|i'?m gonna buy|i gotta say|my favou?rite|so what i would do)", t):
        return 0
    if re.search(r'\bbuy\s+(an?|the|this|that)\b', t):
        return 0
    if re.search(r'\b(want|need|love|favorite|favourite|awesome|cool|nice|beautiful|sexy|sweet)\b', t) and re.search(r'\b(car|cars|it|this|that|one|ipad|tablet|phone|camera|screen|engine)\b', t):
        return 0
    return -1

def lf_short_product_question(text):
    import re
    t = text.lower()
    if '?' not in t:
        return -1
    if len(text) > 220:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com\b|\.net\b|free|giveaway|subscribe|channel|click|visit|discount|coupon|promo|winner|prize|claim|download|install', t):
        return -1
    if re.search(r'\$\s?\d|\b\d{3,}\b', t):
        return -1
    if re.search(r'\b(car|cars|ipad|tablet|samsung|galaxy|phone|iphone|camera|screen|display|battery|engine|motor|review|video|android|apple|memory|resolution)\b', t):
        return 0
    return -1

def lf_choice_comparison_question(text):
    import re
    t = text.lower()
    if len(text) > 220:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com\b|free|giveaway|subscribe|channel|click|visit|discount|coupon|promo|winner|prize|claim|download', t):
        return -1
    if re.search(r'\$\s?\d|\b\d{3,}\b', t):
        return -1
    if not re.search(r'\b(car|cars|ipad|tablet|samsung|galaxy|phone|iphone|camera|screen|display|battery|engine|motor|laptop|computer|android|apple)\b', t):
        return -1
    if re.search(r'\b(which|vs\.?|versus|better|best)\b', t):
        return 0
    if '?' in t and re.search(r'\bor\b', t):
        return 0
    return -1



def lf_car_spec_comment(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|bit\.ly|\$|price|discount|giveaway|giving away|subscribe|click|visit|order|download|promo|purchase|buy now', t):
        return -1
    if len(t) > 160:
        return -1
    if re.search(r'\b(recommend|watch|check this|channel|offer|sale|winner|prize|gift|macbook|laptop)\b', t):
        return -1
    car = re.search(r'\b(car|cars|engine|bhp|hp|kw|cc|cubic|litre|liter|turbo|v6|v8|v10|v12|inline|cylinders?|gearbox|transmission|coupe|sedan|hatchback|mpg|rpm|model|wheels?|tyres?|tires?)\b', t)
    num = re.search(r'\d', t)
    if car and num:
        return 0
    return -1

def lf_howto_instruction(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|bit\.ly|\$|price|discount|giveaway|giving away|subscribe|click|visit|order|download|promo|buy now|check out|channel|notification', t):
        return -1
    if len(t) > 300:
        return -1
    if re.search(r'\b(you can|you could|you need to|you have to|you should|go to the settings|go into the settings|in the settings|by going into|toggle|enable|disable|swipe|turn (it|this|that) (on|off)|press and hold|hold down|set it to|change it to|try restarting|restart the|make sure to|it does|works if you|if you want to)\b', t):
        return 0
    return -1

def lf_topic_opinion_net(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|bit\.ly|\$|price|discount|giveaway|giving away|subscribe|click|visit|order|download|promo|code\b|win|prize|offer|sale|check out|buy', t):
        return -1
    words = re.findall(r"[a-z']+", t)
    if len(words) < 3 or len(words) > 28:
        return -1
    topic = {'car', 'cars', 'ipad', 'iphone', 'tablet', 'phone', 'screen', 'engine', 'sound', 'song', 'music', 'video', 'camera', 'battery', 'wheels', 'turbo', 'exhaust', 'model', 'design', 'look', 'looks', 'feature', 'features', 'settings', 'rotate', 'home'}
    opinion = {'like', 'likes', 'liked', 'love', 'loved', 'good', 'great', 'best', 'better', 'nice', 'awesome', 'cool', 'amazing', 'beautiful', 'prefer', 'favorite', 'favourite', 'want', 'wish', 'hope', 'just', 'really', 'fun', 'funny'}
    negative = {'hate', 'hated', 'worst', 'terrible', 'horrible', 'bad', 'annoying', 'boring', 'ugly', 'disappointed', 'disappointing', 'fail', 'failed', 'sucks'}
    topic_hits = 0
    op_hits = 0
    neg_hits = 0
    for w in words:
        if w in topic:
            topic_hits += 1
        if w in opinion:
            op_hits += 1
        if w in negative:
            neg_hits += 1
    if topic_hits >= 1 and (op_hits - neg_hits) >= 1:
        return 0
    return -1

def lf_skeptical_disbelief(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com\b|bit\.ly|subscribe|click|visit|order|download|giveaway|giving away|discount|code\b|channel|promo|promotion', t):
        return -1
    if len(t) > 200:
        return -1
    if not re.search(r'\?{2,}|!{2,}|\?!|\!\?', text):
        return -1
    if re.search(r"\b(really|seriously|no way|for real|is that (true|real)|can.t be|couldn.t be|not until|yeah right|what if|does it|why|how|who|what)\b", t):
        return 0
    if re.search(r'\b(free|ipad|iphone|gift|giveaway|win|prize)\b', t) and '?' in text:
        return 0
    return -1

def lf_short_get_suggestion(text):
    import re
    t = ' '.join(text.lower().split())
    if re.search(r'https?://|www\.|\.com\b|bit\.ly|\$|price|discount|giveaway|giving away|subscribe|click|visit|order|download|promo|buy now|free|sale|offer', t):
        return -1
    if '?' in t:
        return -1
    words = t.split()
    if len(words) < 3 or len(words) > 9:
        return -1
    if re.search(r'^(just\s+)?(get|buy|try|use|pick|choose|go for)\b', t):
        return 0
    if re.search(r'\byou (should|gotta|gona|going to|need to) (get|buy|try|use)\b', t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_obfuscated_domain_spam, lf_casual_laughter_chat, lf_search_bait_spam, lf_conversational_question_reply, lf_price_value_quip, lf_casual_signal_multiple, lf_desire_short_comment, lf_short_product_question, lf_choice_comparison_question, lf_car_spec_comment, lf_howto_instruction, lf_topic_opinion_net, lf_skeptical_disbelief, lf_short_get_suggestion]
