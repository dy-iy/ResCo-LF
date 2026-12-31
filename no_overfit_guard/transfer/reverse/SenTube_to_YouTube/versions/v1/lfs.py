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
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"https?://|www\.|bit\.ly|\b(?:google|giveaway|free|subscribe|channel|site)\b|\bcheck out\b", text):
        return ABSTAIN
    if "?" not in text:
        return ABSTAIN
    if re.search(r"\b(?:what|how|which|does|do|is|are|can|could|will|would|any)\b[^?.!]{0,40}\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", text):
        return 0
    if re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b[^?.!]{0,15}\?", text):
        return 0
    return ABSTAIN




def lf_reward_code_scam(text):
    import re
    t = text.lower()
    reward = re.search(r'\b(?:itunes|psn|amazon|starbucks|gift\s?cards?|gift\s?vouchers?|vouchers?|microsoft points|giftcards?|redeem code|paypal)\b', t)
    if not reward:
        return -1
    if re.search(r'\b(?:bonus\s?code|special\s?code|promo\s?code|activation code|enter (?:the )?code|enter (?:a )?code|type in|sign\s?up|download (?:the )?app|app store|sponsor|refer|invite friends|claim|redeem)\b', t):
        return 1
    if re.search(r'\bcode\b', t) and re.search(r'free|bonus|gift|limited time', t):
        return 1
    return -1

def lf_shortlink_referral(text):
    import re
    t = text.lower()
    link = re.search(r'bit\.ly/|tinyurl\.com/|goo\.gl/|ow\.ly/|adf\.ly/|is\.gd/|t\.co/\w|cutt\.ly/|>\s*->', t)
    if not link:
        return -1
    if re.search(r'\b(?:site|website|link|sign\s?up|signup|free|try|offer|gift|download|kit|win|take a look|check this)\b', t):
        return 1
    return -1

def lf_short_product_question(text):
    import re
    t = text.strip().lower()
    if len(t) > 220 or len(t) < 3:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|tinyurl|free|gift|bonus|voucher|giveaway|redeem|claim|promo code|subscribe|my channel', t):
        return -1
    prod = re.search(r'\b(?:car|cars|vehicle|ipad|iphone|android|tablet|phone|laptop|engine|battery|camera|screen|display|review|app store|android market|apps?|youtube|console|gpu)\b', t)
    if not prod:
        return -1
    if '?' in t or re.search(r'\b(?:do you|did you|does it|do they|is it|are they|would you|what about|how about|can you|have you|anyone|anybody|how old|how much|how fast|how big)\b', t):
        return 0
    if re.search(r"\b(?:i would|i'd|i love|i like|i think|i know|my fav|my favorite|i never|i want|i gotta|i can't|i wish|i agree|for me)\b", t):
        return 0
    return -1

def lf_banter_insult_short(text):
    import re
    t = text.strip().lower()
    if len(t) > 200:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|tinyurl|free|gift|bonus|voucher|giveaway|redeem|claim|subscribe|my channel|check out', t):
        return -1
    if re.search(r'\b(?:retarded|stupid|dumb|idiot|moron|wtf|nonsense|understatement|ridiculous|pathetic|lame|joke|moronic)\b', t):
        return 0
    return -1



def lf_vehicle_opinion_thread(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\.info\b|bit\.ly|subscribe|giveaway|free ipad|promo code|discount)', t):
        return -1
    if not re.search(r'\b(volvo|audi|bmw|mercedes|porsche|ferrari|mazda|dodge|viper|honda|toyota|lexus|mustang|corvette|car|cars|engine|v8|turbo|horsepower|sedan|coupe|suspension|exhaust|transmission|driving|drove|drive)\b', t):
        return -1
    if not re.search(r'\b(better|worse|best|worst|prefer|like|love|hate|overrated|underrated|impressive|impressed|slow|fast|reliable|comfortable|choose|compare|comparison|versus|vs|instead|sucks|great|good|nice)\b', t):
        return -1
    if len(t) >= 25 and re.search(r'\b(i|my|me|we|you|he|she|they)\b', t):
        return 0
    return -1

def lf_search_money_scheme(text):
    import re
    t = text.lower()
    if re.search(r'(google (search|for)|search (it|this|for)|search on google|look (it |this )?up|do a search)', t):
        if re.search(r'\b(money|cash|income|profit|earn|earnings|fortune|rich|wealth|dollars)\b', t) and re.search(r'\b(made|make|making|earn|earned|got|receive|received)\b', t):
            return 1
        if re.search(r'(free\s?ipad|giveaway|free gift|\bprize\b)', t):
            return 1
    return -1

def lf_free_device_testimonial(text):
    import re
    t = text.lower()
    if not re.search(r'\b(got|get|receive|received|scored|grabbed|claimed)\b', t):
        return -1
    if not re.search(r'\b(ipad|tablet|macbook|laptop|iphone|gift card|giftcard|kindle)\b', t):
        return -1
    if not re.search(r'\b(free|giveaway|no cost)\b', t):
        return -1
    if re.search(r'(\.[a-z]{2,4}\b|site|website|link|here|online|offer|skeptical|worked|works|minutes|questions)', t):
        return 1
    return -1

def lf_first_person_product_balance(text):
    import re
    t = text.lower().strip()
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\.info\b|\.us\b|\.mn\b|\.ms\b|bit\.ly|subscribe|giveaway|free ipad|click here|google search|earn money|discount code)', t):
        return -1
    if len(t) < 30 or not re.search(r'\b(i|my|me|we|our)\b', t):
        return -1
    pos = ('good','great','awesome','love','like','nice','better','best','reliable','comfortable','impressive','recommend','fantastic','smooth','solid','worth','powerful','cool','amazing','favorite','prefer','excellent','happy','glad')
    neg = ('bad','slow','worse','worst','boring','ugly','hate','dislike','overrated','underrated','broken','loose','problem','issue','returned','cheap','poor','terrible','awful','annoying','sucks','disappointed','regret')
    negpre = re.compile(r"(?:not|n't|never|no)\s*$")
    p = 0
    n = 0
    for w in pos:
        m = re.search(r'\b' + w + r'\b', t)
        if m:
            pre = t[max(0, m.start() - 10):m.start()]
            if negpre.search(pre):
                n += 1
            else:
                p += 1
    for w in neg:
        if re.search(r'\b' + w + r'\b', t):
            n += 1
    if p >= 1 and p >= n:
        return 0
    if n >= 2 and p == 0:
        return 0
    return -1

def lf_laughter_conversational(text):
    import re
    t = text.lower().strip()
    if len(t) < 10 or len(t) > 260:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\.info\b|bit\.ly|subscribe|giveaway|free ipad|promo|discount|check out my)', t):
        return -1
    if not re.search(r'\b(lol|lmao|rofl|haha+|hehe|omg)\b|:p\b|:\)|:d\b', t):
        return -1
    if re.search(r'\b(i|my|me|you|your|it|this|that|he|she|they|car|video|review|tablet|phone|ipad|looks|seems|think|know)\b', t):
        return 0
    return -1



def lf_shortlink_bait(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:bit\.ly|tinyurl|goo\.gl|ow\.ly|cutt\.ly|adf\.ly|is\.gd|lnk\.to|shorturl|rb\.gy|shorte\.st|t\.co)\b", t):
        return 1
    if re.search(r"(?:https?://|www\.|\.(?:com|net|us|ms|info|biz)\b)", t):
        if re.search(r"\b(?:click|visit|check|watch|download|claim|grab|win|free|hack|hacker|password|generator|crack|verify|purchase|order|buy|here|link)\b", t):
            return 1
    return -1

def lf_website_purchase_solicit(text):
    import re
    t = text.lower()
    if re.search(r"(?:do a google search|google search|search for it|search it up|search for the (?:app|product|program|website|site)|on (?:their|his|her|my|our|this) (?:website|site|web ?page|blog)|website is|visit (?:the|my|our|this|their) (?:website|site|page|channel)|purchase online|buy (?:it )?online|order online|shop online|online store|online shop|check out (?:my|our|this) (?:website|site|channel|page)|click (?:the|this) link|link in (?:the )?description)", t):
        return 1
    if re.search(r"price\s*[:=]\s*\$|\$\s?\d{2,}.*(?:purchase|order|buy|website)", t):
        return 1
    return -1

def lf_no_promo_topic_talk(text):
    import re
    t = text.lower()
    if len(t) < 40:
        return -1
    if re.search(r"http|www\.|\.(?:com|net|org|ly|us|ms|me|info|biz|tv)\b|giveaway|give away|giving away|subscribe|click|visit|purchase|buy online|order online|website|price\s*[:=]|\$\s*\d|earn |winner|claim|download|my channel|follow me", t):
        return -1
    topic_re = r"\b(?:car|cars|vehicle|vehicles|engine|engines|motor|horsepower|torque|gear|gears|gearbox|clutch|exhaust|turbo|wheel|wheels|tire|tires|brake|brakes|suspension|chassis|spoiler|driver|drivers|driving|drive|race|racing|lap|laps|track|speed|mph|coupe|sedan|hatchback|suv|truck|petrol|diesel|ipad|iphone|ipod|tablet|laptop|macbook|imac|android|samsung|apple|ios|screen|display|resolution|camera|lens|battery|charger|usb|bluetooth|wifi|app|apps|software|update|processor|ram|storage|video|videos|footage|audio|sound|music|song|songs|edit|editing|scene|episode)\b"
    ms = re.findall(topic_re, t)
    if len(ms) < 2:
        return -1
    if len(ms) < 3 and len(set(ms)) < 2:
        return -1
    if re.search(r"\b(?:but|because|since|though|although|however|actually|really|just|think|thought|opinion|better|worse|instead|still|doesn'?t|didn'?t|isn'?t|don'?t|can'?t|won'?t|it's|that's|i'm|i've)\b", t):
        return 0
    return -1

def lf_disagreement_correction(text):
    import re
    t = text.lower()
    if len(t) < 20:
        return -1
    if re.search(r"http|www\.|\.(?:com|net|org|ly|us|ms|me|info|biz)\b|giveaway|give away|giving away|subscribe|click|visit|purchase|website|price\s*[:=]|\$\s*\d|earn |winner|claim|download", t):
        return -1
    if re.search(r"\b(?:actually|not quite|you'?re wrong|you are wrong|that'?s not|thats not|that is not|i disagree|disagree|incorrect|is wrong|was wrong|nooo+|nah|nope|not true|false|misleading|overrated|underrated|wrong about|don'?t think so|i don'?t think|doesn'?t mean|didn'?t mean|not right)\b", t):
        return 0
    return -1

def lf_evaluative_contrast_balance(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 30:
        return -1
    if re.search(r"http|www\.|\.(?:com|net|org|ly|us|ms|me|info|biz|co|tv)\b|giveaway|give away|giving away|subscribe|click|visit|purchase|website|price\s*[:=]|\$\s*\d", t):
        return -1
    pos = ("good", "great", "love", "loved", "awesome", "amazing", "nice", "cool", "best", "favorite", "favourite", "impressive", "perfect", "beautiful", "solid", "better", "enjoy", "excellent", "fun", "worth", "prefer", "smooth", "fantastic")
    neg = ("bad", "worst", "hate", "ugly", "boring", "slow", "terrible", "awful", "poor", "broken", "fail", "fails", "sucks", "suck", "disappointed", "useless", "annoying", "stupid", "dumb", "weak", "crap", "garbage", "overpriced", "noisy", "wrong")
    pos_re = r"(?<![a-z])(?:" + "|".join(pos) + r")(?![a-z])"
    neg_re = r"(?<![a-z])(?:" + "|".join(neg) + r")(?![a-z])"
    cm = re.search(r"\b(?:but|however|though|although|yet|overall|unfortunately|still|tho)\b", t)
    cut = cm.start() if cm else -1
    tail = int(n * 0.65)
    score = 0
    hits = 0
    for pat, sign in ((pos_re, 1), (neg_re, -1)):
        for m in re.finditer(pat, t):
            wt = 1
            i = m.start()
            if cut >= 0 and i > cut:
                wt = wt * 2
            if i >= tail:
                wt = wt * 2
            score += sign * wt
            hits += 1
    if hits < 2 or abs(score) < 2:
        return -1
    if not re.search(r"\bi\b|\bi'm\b|\bmy\b|\bme\b|\byou\b|\byour\b|\blol\b|\blmao\b|\bhaha\b|\bman\b|\bdude\b|\bhonestly\b|\btbh\b|\bimo\b", t):
        return -1
    return 0



def lf_short_affect_ack_banter(text):
    import re
    t = text.strip().lower()
    if len(t) > 80:
        return -1
    if re.search(r'https?://|www\.|\.com|\b(?:free|giveaway|discount|subscribe|click|link|code|money|cash|prize|winner|earn|whatsapp|telegram|sale|auction|bid|bids)\b', t):
        return -1
    if re.search(r'\b(?:yeah|yep|yup|oh|ah|wow|damn|man|bro|lol|haha|lmao|rofl|nice|cool|awesome|beautiful|love|hate|wish|want|same|agreed|true|exactly|indeed|really|just|it\s+is|thats|that\s+is|what\s+a)\b', t):
        if not re.search(r'\b(?:check\s+out|visit|subscribe\s+to|follow\s+me|click\s+here|message\s+me|contact\s+me)\b', t):
            return 0
    return -1

def lf_timestamp_identity_question(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\b(?:free|giveaway|discount|subscribe|click|link|code|money|cash|prize|winner|earn|whatsapp|telegram)\b', t):
        return -1
    if re.search(r'\b(?:at|around|from|by)\s+\d{1,2}:\d{2}\b', t):
        return 0
    if re.search(r'\bwhat\s+(?:is\s+)?the\s+name\s+of\b', t):
        return 0
    if re.search(r'\bwhat\s+(?:car|model|song|music|part|episode|video|scene|clip|engine)\b', t):
        return 0
    if re.search(r'\bwhich\s+(?:car|model|song|music|episode|video|part|engine)\b', t):
        return 0
    if re.search(r'\bwhat\s+is\s+(?:this|that|the)\s+(?:car|model|song|music|episode|video|scene|clip|engine)\b', t):
        return 0
    if re.search(r'\bwho\s+(?:is|was)\b.{0,50}\b(?:in|on|from)\s+(?:this|that|the)\s+(?:video|episode|clip|scene|show)\b', t):
        return 0
    return -1

def lf_sound_audio_quality_opinion(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\b(?:free|giveaway|discount|subscribe|click|link|code|money|cash|prize|winner|earn|whatsapp|telegram|sale)\b', t):
        return -1
    hits = re.findall(r'\b(?:sound|audio|speaker|speakers|bass|volume|mic|microphone|music|quality|loud|quiet|crisp|clear|muffled|noisy|treble|stereo)\b', t)
    if len(hits) >= 2:
        return 0
    if len(hits) == 1 and re.search(r'\b(?:good|bad|great|terrible|nice|poor|amazing|awful|better|worse|loud|quiet|clear|crisp|muffled|noisy|quality|love|hate)\b', t):
        return 0
    return -1

def lf_video_episode_age_talk(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\b(?:free|giveaway|discount|subscribe|click|link|code|money|cash|prize|winner|earn|whatsapp|telegram|sale|auction)\b', t):
        return -1
    if re.search(r'\b(?:episode|studio|clip|footage|upload|uploaded|season|channel|video|recording|presenter|host|set)\b', t) and re.search(r'\b(?:old|older|oldest|early|earlier|years?\s+ago|back\s+then|originally|classic|vintage|original|first)\b', t):
        return 0
    if re.search(r'\b(?:old|ollld+|really\s+old)\s+(?:episode|video|clip|upload)\b', t):
        return 0
    return -1

def lf_opinion_topic_net_balance(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\b(?:discount|giveaway|free|subscribe|click|link|code|winner|prize|earn|money|cash|whatsapp|telegram|dm|follow)\b', t):
        return -1
    if not re.search(r'\b(?:car|cars|vehicle|ipad|tablet|phone|laptop|engine|motor|sound|audio|speaker|camera|screen|battery|ride|interior|exterior|design|review|episode|video|model|price|quality)\b', t):
        return -1
    pos = len(re.findall(r'\b(?:like|love|better|best|nice|beautiful|great|good|awesome|amazing|cool|gorgeous|fun|fast|smooth|comfortable|reliable|prefer|wish|want|enjoy|favorite|favourite|excellent|solid|clean|sharp|clear)\b', t))
    neg = len(re.findall(r'\b(?:hate|worse|worst|bad|ugly|boring|slow|cheap|plastic|outdated|noisy|uncomfortable|overpriced|meh|terrible|awful|issue|problem|overheats|disappointing|poor|weak|broken|fails)\b', t))
    if pos + neg < 2:
        return -1
    score = pos - neg
    m = re.search(r'\b(?:but|however|though|although|unfortunately|overall|if only)\b', t)
    if m:
        tail = t[m.end():]
        score += len(re.findall(r'\b(?:like|love|better|best|nice|beautiful|great|good|awesome|amazing|cool|gorgeous|fun|fast|smooth|comfortable|reliable|prefer|wish|want|enjoy|favorite|favourite|excellent|solid|clean|sharp|clear)\b', tail))
        score -= len(re.findall(r'\b(?:hate|worse|worst|bad|ugly|boring|slow|cheap|plastic|outdated|noisy|uncomfortable|overpriced|meh|terrible|awful|issue|problem|overheats|disappointing|poor|weak|broken|fails)\b', tail))
    if score != 0:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_channel_promotion, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_reward_code_scam, lf_shortlink_referral, lf_short_product_question, lf_banter_insult_short, lf_vehicle_opinion_thread, lf_search_money_scheme, lf_free_device_testimonial, lf_first_person_product_balance, lf_laughter_conversational, lf_shortlink_bait, lf_website_purchase_solicit, lf_no_promo_topic_talk, lf_disagreement_correction, lf_evaluative_contrast_balance, lf_short_affect_ack_banter, lf_timestamp_identity_question, lf_sound_audio_quality_opinion, lf_video_episode_age_talk, lf_opinion_topic_net_balance]
