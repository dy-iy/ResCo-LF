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



def lf_short_colloquial_banter(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 95:
        return -1
    if re.search(r"(https?://|www\.|\.com|\.us|\.ms|\.mn|\(dot\)|\[dot\]|\bsubscribe\b|\bsubscri|\bgiveaway\b|\bprize\b|\bwinner\b|\bgift card\b|\bclick\b|\blink\b|\bsearch\b|\bgoogle\b|\bsite\b|from this site\b|\bmy channel\b|\binstall\b|\bapp store\b)", t):
        return -1
    if re.search(r"\b(lol|haha|hehe|lmao|omg|well|just|maybe|like|yeah|yep|nope|ok|okay|dude|man|bro|actually|seriously|joking|kidding|all good)\b", t) or ":)" in t or ":d" in t or ";)" in t:
        return 0
    if re.match(r"^(i|we|you|my|our|your)\b", t) and re.search(r"\b(car|ipad|tablet|phone|video|review|engine|drive|driving|model|version|price|money|dollars?)\b", t):
        return 0
    return -1

def lf_obfuscated_link_reward(text):
    import re
    t = text.lower()
    obf = False
    if re.search(r"\(dot\)|\[dot\]|\bdot\b.{0,25}(?:com|net|org|us|ms|mn|info|url|share|site)", t):
        obf = True
    if re.search(r"\b[a-z0-9]{3,}\.(?:us|ms|mn|tk|ml|ga|cf|gq|xyz|info)\.[a-z]{2,}\b", t):
        obf = True
    if re.search(r"replace\s*\(?\s*dot\s*\)?\s*with", t):
        obf = True
    if not obf:
        return -1
    if re.search(r"\b(gift|card|cards|itunes|app store|install|link|click|url|share|reward|winner|prize|money|cash|free|device|site|com|net|org|ipad|iphone|tablet|got)\b", t):
        return 1
    return -1

def lf_search_bait_money_pitch(text):
    import re
    t = text.lower()
    search_pat = r"(?:do a |just |please )?(?:google|search)\s+(?:for|it|up|this|that)\b|do a google search|google search|search (?:it|for it|up) on (?:google|youtube)"
    if re.search(search_pat, t):
        if re.search(r"(money|cash|fortune|buddy|friend|made|earned|works|fantastic|giveaway|free|info|website|potential|maximum|super fast|skeptical|got)", t):
            return 1
    if re.search(r"heard about.{0,80}(google|search|money|cash|fortune|make money|made money|buddy|friend)", t):
        return 1
    if re.search(r"(my (?:buddy|friend)|i).{0,40}(made|earned|got).{0,30}(money|cash|fortune)", t):
        return 1
    return -1

def lf_curious_challenge_question(text):
    import re
    t = text.lower()
    if "?" not in t:
        return -1
    if re.search(r"(https?://|www\.|\.com|\.us|\.ms|\(dot\)|\[dot\]|\bsubscribe\b|\bgiveaway\b|\bprize\b|\bwinner\b|\bgift\b|\bclick\b|\bsearch\b|\bgoogle\b|from this site\b|\bmy channel\b)", t):
        return -1
    pat = r"\b(how do you know|do you even have|is that real|can it really|are you sure|who is|who's|where's|where is|why would|what does .{1,25} mean|is it just me|did .{1,20} really|is .{1,20} actually|maybe that's)\b"
    if re.search(pat, t):
        return 0
    return -1



def lf_video_subject_reaction(text):
    import re
    t = text.lower().strip()
    if not t:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com|discount|giveaway|free|win\b|prize|subscribe', t):
        return -1
    if len(t) > 220:
        return -1
    words = re.findall(r"[a-z']+", t)
    if len(words) > 25:
        return -1
    topic = re.search(r'\b(video|clip|intro|outro|song|music|trailer|part|episode|scene|footage|channel|series|upload|thumbnail|camera|angle|ending|beginning)\b', t)
    react = re.search(r'[?!]|\b(why|what|where|who|how|when|is|was|are|wearing|rest in peace|rip|love|hate|best|worst|old|new|black|white|again|here)\b', t)
    if topic and react:
        return 0
    if re.search(r'^\s*(why|what|where|who|when|how)\b.{0,60}\?', t) and len(words) <= 12:
        return 0
    if re.search(r'\brest in peace\b|\brip\b', t) and len(words) <= 12:
        return 0
    ident = re.findall(r'\b(old|new|black|white|classic|original|first|last|early|late|young)\b', t)
    if len(words) <= 8 and len(ident) >= 2:
        return 0
    return -1

def lf_comparative_product_sentiment(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com|[$€£]|giveaway|free|win\b|discount|promo|code|subscribe|click|purchase|website|for sale', t):
        return -1
    device = re.search(r'\b(ipad|tablet|phone|iphone|android|car|vehicle|ferrari|laptop|computer|pc|device|gadget|screen|battery|camera|engine|console)\b', t)
    compare = re.search(r'\b(than|versus|vs\.?|compared|comparison|alternative|for the price|in my opinion|imo|honestly|overall|but|however)\b', t)
    pos = re.findall(r'\b(better|best|great|amazing|excellent|good|love|like|impressive|awesome|solid|nice|superior|recommend|enjoy|worth|perfect|brilliant|fantastic|interesting|useful|helpful)\b', t)
    neg = re.findall(r'\b(worse|worst|bad|terrible|awful|hate|dislike|useless|overpriced|boring|disappointing|poor|fail|failed|problem|issue|slow|limited|wrong|meh|trash|garbage|stupid|pointless)\b', t)
    score = len(pos) - len(neg)
    total = len(pos) + len(neg)
    if (device or compare) and total >= 1 and abs(score) >= 1:
        if compare or len(t) > 60:
            return 0
    return -1

def lf_video_production_complaint(text):
    import re
    t = text.lower().strip()
    if not t:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com|giveaway|free|discount|promo|code|subscribe', t):
        return -1
    if len(t) > 160:
        return -1
    media = re.search(r'\b(sound|audio|volume|music|microphone|mic|camera|lighting|picture|video quality|editing|cut|zoom|focus)\b', t)
    complaint = re.search(r"\b(where|why|fix|missing|can't hear|can not hear|too loud|too quiet|muted|silent|deaf|fire|terrible|awful|bad|worst|annoying|strikes again|again|please)\b", t)
    if media and complaint:
        return 0
    return -1

def lf_short_gratitude_reply(text):
    import re
    t = text.lower().strip()
    if not t:
        return -1
    if re.search(r'https?://|www\.|bit\.ly|\.com|giveaway|free|win\b|discount|promo|code|subscribe', t):
        return -1
    if len(t) > 80:
        return -1
    if re.search(r'\b(thanks|thank you|thx|cheers|appreciate it|much appreciated|ty)\b', t):
        return 0
    return -1



def lf_price_listing_spam(text):
    import re
    t = text.lower()
    price = re.search(r'(price|only|just|for)\s*:?\s*[$]?\s?\d{2,4}|[$]\s?\d{2,4}', t)
    funnel = re.search(r'website|purchase online|order\s+(now|today)|discount code|today only|first\s+[\d,]{3,}\s+(people|person|customers|that)|wifi[- ]password|hacker|bit\.ly', t)
    if price and funnel:
        return 1
    if re.search(r'website is|purchase online|discount code|special today only|bit\.ly|wifi[- ]password[- ]hacker', t):
        return 1
    return -1

def lf_short_emphasis_reaction(text):
    import re
    t = text.strip()
    if not t or len(t) > 70:
        return -1
    tl = t.lower()
    if re.search(r'https?://|www\.|\.com|bit\.ly|free|giveaway|subscribe|check out|click', tl):
        return -1
    if len(tl.split()) > 9:
        return -1
    emph = re.search(r'\b(really|seriously|no way|xd|lol|haha|omg|wow|yes|yeah|cool|nice|damn|wtf)\b', tl)
    punct = ('!' in t) or ('?' in t) or (t.count('.') >= 2)
    if emph and punct:
        return 0
    return -1

def lf_mixed_sentiment_comment(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|bit\.ly|subscribe|giveaway|promo\s*code|discount|click\s+here|order\s+now', t):
        return -1
    if len(t.split()) < 4:
        return -1
    pos = ['good', 'great', 'love', 'like', 'nice', 'best', 'better', 'awesome', 'amazing', 'perfect', 'cool', 'beautiful', 'sexy', 'fast', 'smooth', 'clean', 'solid', 'impressive', 'recommend', 'happy', 'enjoy', 'fun']
    neg = ['bad', 'hate', 'worst', 'worse', 'ugly', 'slow', 'boring', 'disappoint', 'disappointing', 'problem', 'issue', 'overpriced', 'expensive', 'cheap', 'poor', 'sucks', 'suck', 'meh', 'fail', 'failed', 'wrong', 'not']
    p = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', t):
            p += 1
    n = 0
    for w in neg:
        if re.search(r'\b' + w + r'\b', t):
            n += 1
    contrast = re.search(r'\b(but|however|though|although|yet|still|unfortunately|actually|except)\b', t)
    if contrast and p >= 1 and n >= 1:
        return 0
    if contrast and (p >= 2 or n >= 2) and (p + n) >= 2 and len(t.split()) >= 6:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_short_colloquial_banter, lf_obfuscated_link_reward, lf_search_bait_money_pitch, lf_curious_challenge_question, lf_video_subject_reaction, lf_comparative_product_sentiment, lf_video_production_complaint, lf_short_gratitude_reply, lf_price_listing_spam, lf_short_emphasis_reaction, lf_mixed_sentiment_comment]
