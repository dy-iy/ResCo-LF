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
    t = text.lower()
    if re.search(r'\(dot\)|\bdot\s+(com|net|org|ly|me|us|mn)\b', t):
        return 1
    if re.search(r'\b(bit\.ly|goo\.gl|tinyurl\.com|t\.co|ow\.ly|is\.gd|buff\.ly)\b', t):
        return 1
    if re.search(r'\b[a-z0-9\-]+\.(com|net|org|us|mn|ly)/[^\s]{3,}', t) and re.search(r'\b(gift|free|password|hacker|app|card|win|bonus|code)\b', t):
        return 1
    return -1

def lf_laughter_informal_non_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|giveaway|give away|subscribe|sub4sub|link|http|www|google|website|site|click|win|gift card|itunes|download)\b', t):
        return -1
    if re.search(r'\b(lol|lmao|rofl|haha|hehe|hahaha|xd)\b|[:;]-?[d)]', t):
        return 0
    return -1

def lf_spec_correction_non_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|giveaway|subscribe|http|www|link|click|download|google|website|site)\b', t):
        return -1
    if re.search(r'(megapixel|\bmp\b|\binch|\bgb\b|\bmb\b|\bghz\b|\bfps\b|\bmah\b|battery|camera|screen|display|processor|lens|resolution)', t) and re.search(r'\b(not|isn\W?t|wasn\W?t|instead of|rather than|actually|but)\b', t):
        return 0
    if re.search(r'\bnot\b.{0,20}\b(an?\s+)?\d+', t):
        return 0
    return -1

def lf_first_person_conditional_non_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(http|www|link|site|website|free|giveaway|subscribe|click|download|google)\b', t):
        return -1
    if re.search(r'\b(i would|i\Wd|i will|i might)\b.{0,35}\b(buy|get|own|drive|use|keep|take|never get out)\b', t):
        return 0
    return -1



def lf_search_funnel_testimonial_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(made a great amount|made (a lot of )?money|made a fortune|earned (a lot|cash|money)|make (money|cash) (online|from home))\b', t):
        if re.search(r'\b(buddy|friend|website|site|google|search|program|method|system|course|guide)\b', t):
            return 1
    if re.search(r'\b(anyone heard about|have you heard about|heard about the)\b', t) and re.search(r'\b(website|site|program|method|system|course|guide|cash|money|profit)\b', t):
        return 1
    if re.search(r'\b(on their website|from this site|check out this site|visit (the |this )?site)\b', t):
        return 1
    if re.search(r'\b(do a google search|google search|search for it|search it|look it up)\b', t) and re.search(r'\b(website|site|program|method|system|course|guide)\b', t):
        return 1
    if re.search(r'\b(it (really )?works|works (great|well|for me))\b', t) and re.search(r'\b(website|site|link|check out|visit|my buddy|my friend)\b', t):
        return 1
    return -1

def lf_vehicle_neutral_context_non_spam(text):
    import re
    t = text.lower()
    auto = r'\b(car|cars|vehicle|engine|horsepower|wheels|driving|road|model|brand|design|turbo|exhaust|sedan|coupe|truck|suv|motor|racing|race|speed|performance|automobile|auto|concept|production|dealership)\b'
    ctx = r'\b(was on|were on|looks like|reminds?|in the|seen|saw|video|review|test|presented|based on|movie|commercial|advert|concept|production|new model|this car|the car|that car)\b'
    spam = r'(free|giveaway|site|website|http|www|google search|click|link|win|prize|check out)'
    if re.search(spam, t):
        return -1
    if re.search(auto, t) and re.search(ctx, t):
        return 0
    return -1

def lf_device_question_compatibility_non_spam(text):
    import re
    t = text.lower()
    device = r'\b(ipad|tablet|phone|smartphone|android|galaxy|nexus|kindle|laptop|computer|device|gadget|ios|apple|samsung|windows|screen|battery|app|apps)\b'
    q = r'(is this|is it|does it|do they|if you have|what if|is there|are there|can you|how about|what about|anyone|which|when will|will it|based on|[?])'
    spam = r'(free|giveaway|site|website|http|www|google search|click|link|win|prize|check out)'
    if re.search(spam, t):
        return -1
    if re.search(device, t) and re.search(q, t):
        return 0
    return -1

def lf_device_comparison_non_spam(text):
    import re
    t = text.lower()
    devices = r'\b(ipad|tablet|phone|smartphone|android|galaxy|nexus|kindle|laptop|computer|screen|battery|keyboard|camera|display|ios|apple|samsung|windows|app|apps|device|gadget)\b'
    comps = r'(better than|worse than|compared to|comparison|versus|\bvs\b|instead of|different from|on the other hand|but|however|although|though|don.?t think|doesn.?t have|can.?t do|not as|more than|less than|either|both)'
    spam = r'(free|giveaway|site|website|http|www|google search|click|link|win|prize|check out)'
    if re.search(spam, t):
        return -1
    if re.search(devices, t) and re.search(comps, t):
        return 0
    return -1

def lf_tech_usage_evaluation_non_spam(text):
    import re
    t = text.lower()
    tech = r'\b(ipad|tablet|phone|smartphone|android|galaxy|nexus|kindle|laptop|computer|device|gadget|screen|battery|keyboard|app|apps|ios|apple|samsung|windows|pad)\b'
    use = r'\b(can|can.?t|cannot|use|using|type|chat|hold|comfortable|problem|easy|hard|work|works|better|worse|different|faster|slower|battery|screen|size|portable|carry|touch|swipe|browse|watch|read)\b'
    spam = r'(free|giveaway|site|website|http|www|google search|click|link|win|prize|check out|from this)'
    if re.search(spam, t):
        return -1
    if re.search(tech, t) and len(re.findall(use, t)) >= 2:
        return 0
    return -1



def lf_short_approval_non_spam(text):
    import re
    t = text.lower()
    if len(text.strip()) > 80:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.us\b|\.net\b|giveaway|free\s+(?:ipad|phone|car|laptop|device|gift)|discount\s+code|promo\s+code|prize|winner|click|subscribe|visit|download)', t):
        return -1
    if re.search(r'\b(nice|cool|wow|awesome|great|amazing|love it|well said|agreed|exactly|true|same|yeah|yes|lol|haha|good one|respect|beautiful|perfect)\b', t):
        return 0
    return -1

def lf_first_person_possession_non_spam(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.us\b|\.net\b|giveaway|free\s+(?:ipad|phone|car|laptop|device|gift)|discount\s+code|promo\s+code|prize|winner|click\s+here|visit\s+my|subscribe\s+to\s+my)', t):
        return -1
    poss = re.search(r'\b(?:i|we)\s+(?:have|have got|own|drive|use|got|bought)\b', t)
    myprod = re.search(r'\bmy\s+(?:car|truck|vehicle|phone|ipad|iphone|laptop|device|camera|pc|computer|tablet|tv|monitor|engine|battery|screen|model|unit)\b', t)
    if poss or myprod:
        return 0
    return -1

def lf_technical_metric_explanation_non_spam(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.us\b|\.net\b|giveaway|free\s+(?:ipad|phone|car|laptop|device|gift)|discount\s+code|promo\s+code|prize|winner|click\s+here|visit\s+my|subscribe\s+to\s+my)', t):
        return -1
    causal = re.search(r'\b(because|since|so that|if you|when you|depends|means|due to|as long as|in order to|make sure|need to|should|regularly)\b', t)
    metric = re.search(r'\b\d+\s*(?:mpg|mph|km/h|hp|bhp|kw|cc|litre|liter|gb|mb|ghz|mhz|mm|inch|inches|miles|km|kilometers?|pixels?|fps)\b', t) or re.search(r'\b(mileage|fuel economy|horsepower|torque|battery life|engine|turbo|transmission|manual|automatic|diesel|petrol|gas|screen|resolution|ram|storage|processor|update|firmware)\b', t)
    if causal and metric:
        return 0
    return -1

def lf_contrastive_opinion_non_spam(text):
    import re
    t = text.lower()
    if len(t) < 25:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.us\b|\.net\b|giveaway|free\s+(?:ipad|phone|car|laptop|device|gift)|discount\s+code|promo\s+code|prize|winner|click\s+here|visit\s+my|subscribe\s+to\s+my)', t):
        return -1
    contrast = bool(re.search(r'\b(but|however|though|although|honestly|to be fair|on the other hand|overall|still|yet)\b', t))
    cues = re.findall(r'\b(love|like|better|good|bad|nice|awesome|great|prefer|worth|problem|issue|worse|fun|boring|amazing|excellent|solid|decent|disappointing|fine|okay|ok)\b', t)
    prod = bool(re.search(r'\b(car|phone|device|product|video|review|engine|battery|screen|laptop|tablet|camera)\b', t))
    if contrast and (len(cues) >= 2 or (len(cues) >= 1 and prod)):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_conversational_question, lf_obfuscated_link_spam, lf_laughter_informal_non_spam, lf_spec_correction_non_spam, lf_first_person_conditional_non_spam, lf_search_funnel_testimonial_spam, lf_vehicle_neutral_context_non_spam, lf_device_question_compatibility_non_spam, lf_device_comparison_non_spam, lf_tech_usage_evaluation_non_spam, lf_short_approval_non_spam, lf_first_person_possession_non_spam, lf_technical_metric_explanation_non_spam, lf_contrastive_opinion_non_spam]
