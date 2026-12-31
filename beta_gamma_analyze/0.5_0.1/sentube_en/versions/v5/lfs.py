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
    import re
    text = text.lower().replace("\ufeff", "")
    if not re.search(r"\b(?:great|nice|awesome|good|helpful|thanks for the)\s+(?:review|video|comparison)\b", text):
        return ABSTAIN
    if re.search(r"(?:https?://|www\.|\.info\b|\.com\b|\bgoogle\s+for\b|\bfor free\b|\bgiveaway\b|\bfree\s*(?:ipad|tablet|phone|gift)\b)", text):
        return ABSTAIN
    return 0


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



def lf_offsite_testimonial_spam(text):
    import re
    t = text.lower()
    if len(text) < 25:
        return -1
    pointer = re.search(r'(from this site|from here|at this site|do a google search|google search|search for|look up|check out)', t) or re.search(r'[a-z0-9-]+\.(?:us|mn|ms|info|com)\b', t)
    if not pointer:
        return -1
    testimony = re.search(r'\b(skeptical|works|worked|i got|we got|i had got|luckily|my buddy|my friend|helped|made money|made a great amount|fantastic stuff|omg)\b', t)
    context = re.search(r'\b(ipad|iphone|tablet|device|phone|laptop|gift card|cash|money|fortune|product|app|site|website|program)\b', t)
    if testimony and context:
        return 1
    return -1

def lf_casual_humor_chatter(text):
    import re
    t = text.lower()
    if len(text) > 180:
        return -1
    if re.search(r'(https?://|www\.|[a-z0-9-]+\.(?:com|net|info|us|mn|ms)\b)', t):
        return -1
    if re.search(r'\b(google|search|click|link|subscribe|subscribed|channel|giveaway|free|gift|promo|visit|download|app store|check out|whatsapp|telegram)\b', t):
        return -1
    if re.search(r'(lol|lmao|rofl|haha|hehe|hihi|jk|joking|kidding|😂|🤣|:\)|:-\)|:d\b|;\)|:p\b)', t):
        return 0
    return -1

def lf_domain_obfuscated_gift_spam(text):
    import re
    t = text.lower()
    if re.search(r'(\(\s*dot\s*\)|\[\s*dot\s*\]|\bdot\s*\)|\b\w+\s*\(dot\)\s*\w+)', t):
        return 1
    if re.search(r'\breplace\b.{0,20}\bdot\b.{0,20}\bwith\b.{0,5}\.', t):
        return 1
    if re.search(r'\bapp store\b', t) and re.search(r'\b(gift card|itunes|convert|install)\b', t) and re.search(r'\b(free|link|click|share)\b', t):
        return 1
    if re.search(r'\bshare\s*/?\s*url\b', t) and re.search(r'\b(com|dot|link|click)\b', t):
        return 1
    return -1

def lf_conversational_question(text):
    import re
    t = text.lower().strip()
    if not t.endswith('?'):
        return -1
    if len(text) > 170:
        return -1
    if re.search(r'(https?://|www\.|[a-z0-9-]+\.(?:com|info|us|mn|ms)\b)', t):
        return -1
    if re.search(r'\b(google|search|click|link|subscribe|channel|giveaway|free|gift|promo|visit|download|app store|whatsapp|telegram|cash|fortune|money|bitcoin)\b', t):
        return -1
    if re.search(r'\b(heard about|considered|check out|look up|do a search)\b', t):
        return -1
    qword = re.search(r'\b(do you|did you|does|can it|can you|is it|are they|why|how do|how can|what|where|who|would you|should)\b', t)
    ctx = re.search(r'\b(this|that|it|car|ipad|video|you|they|he|she|really|even|actually|thing|one|here|there)\b', t)
    if qword and ctx:
        return 0
    return -1



def lf_short_meme_reaction(text):
    import re
    t = text.strip()
    if len(t) > 30:
        return -1
    if re.search(r"(https?://|www\.|\.com|bit\.ly|\$\d|\d{2,}|\bfree\b|\bgiveaway\b|\bdiscount\b|\bcoupon\b|\bsubscribe\b|\bwebsite\b|\bprize\b|\bwin\b|\bgift\b|\bcode\b)", t, re.I):
        return -1
    if re.search(r"(^(?:the|i am the|i'm the|it's the|that's the)\s+[a-z]+|[!?]{2,}\s*$|\b(?:lol|haha|awesome|cool|epic|love it|so cool|nice)\b)", t, re.I):
        return 0
    return -1

def lf_device_sentiment_balance(text):
    import re
    t = text.lower()
    if re.search(r"(https?://|www\.|\.com|bit\.ly|\$\d|\bfree\b|\bgiveaway\b|\bdiscount\b|\bcoupon\b|\bsubscribe\b|\bwebsite\b|\bprize\b|\bwin\b|\bgift\b)", t):
        return -1
    pos = r"\b(?:good|great|nice|better|best|love|like|liking|awesome|cool|works|working|fine|solid|impressive|recommend|happy|glad|enjoy|enjoying|amazing|excellent|perfect|worth)\b"
    neg = r"\b(?:bad|worse|worst|hate|sucks|issue|issues|problem|problems|expensive|slow|broken|awful|terrible|annoying|disappoint|disappointed|useless|limited|lacking|meh)\b"
    pos_m = re.findall(pos, t)
    neg_m = re.findall(neg, t)
    if len(pos_m) + len(neg_m) < 2:
        return -1
    if not re.search(r"\b(?:car|ipad|ipod|iphone|phone|tablet|device|nexus|laptop|android|apple|samsung|screen|battery|spec|model|version|it|this|that|they|video|review)\b", t):
        return -1
    contrasts = list(re.finditer(r"\b(?:but|however|though|although|yet|except|still)\b", t))
    if contrasts:
        cut = contrasts[-1].start()
        before = t[:cut]
        after = t[cut:]
        score = (len(re.findall(pos, before)) - len(re.findall(neg, before))) + 2 * (len(re.findall(pos, after)) - len(re.findall(neg, after)))
    else:
        score = len(pos_m) - len(neg_m)
        if len(t) > 60:
            tail = t[int(len(t) * 0.65):]
            score += len(re.findall(pos, tail)) - len(re.findall(neg, tail))
    if abs(score) >= 2:
        return 0
    return -1

def lf_comparison_choice_stance(text):
    import re
    t = text.lower()
    if re.search(r"(https?://|www\.|\.com|bit\.ly|\$\d|\bfree\b|\bgiveaway\b|\bdiscount\b|\bcoupon\b|\bsubscribe\b|\bwebsite\b|\bprize\b)", t):
        return -1
    comp = r"\b(?:vs\.?|versus|better than|worse than|compared to|which one|which is (?:better|faster|safer|worse)|would go for|between .{1,40} and |rather than|instead of|as (?:good|fast|safe|bad) as|or (?:a|an|the)\b)"
    topic = r"\b(?:car|ipad|ipod|iphone|phone|tablet|device|nexus|laptop|android|apple|samsung|screen|battery|spec|model|version|one|safe|fast)\b"
    if re.search(comp, t) and re.search(topic, t):
        return 0
    return -1

def lf_hypothetical_reaction(text):
    import re
    t = text.lower()
    if re.search(r"(https?://|www\.|\.com|bit\.ly|\$\d|\bfree\b|\bgiveaway\b|\bdiscount\b|\bcoupon\b|\bsubscribe\b|\bwebsite\b|\bprize\b)", t):
        return -1
    if re.search(r"\b(?:i would (?:never|go|rather|just|not)|would you|could do that|maybe that's|unless (?:i|you|it|they|we)|i'm only going to|not going to|if (?:i|you|it|they|we) (?:was|were|am|are|had|have|would)|could be (?:better|worse|improved))\b", t):
        return 0
    return -1

def lf_song_timestamp_query(text):
    import re
    t = text.lower()
    if re.search(r"(https?://|www\.|\.com|bit\.ly|\$\d|\bfree\b|\bgiveaway\b|\bdiscount\b|\bcoupon\b|\bsubscribe\b|\bwebsite\b|\bprize\b)", t):
        return -1
    if re.search(r"(\bwhat(?:'s| is)?\s+(?:the\s+)?(?:song|music|track)|\b(?:song|music|track)\s*(?:name|title|at|in|around|used|from)|\bwho\s+sings\b|\bname\s+of\s+(?:the\s+)?song\b|\bsoundtrack\b|\bsong\s+at\s+\d|\bwhat\s+song\s+(?:is|was)\b)", t):
        return 0
    return -1



def lf_price_purchase_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\$\s?\d|\bprice\s*[:\-]?\s*\$?\d|\d+\s?(usd|aud|eur|gbp)\b', t):
        return -1
    strong = r'\b(purchase|order now|website|shop|store|special|sale|discount|deal|offer|today only|for sale)\b'
    if re.search(strong, t):
        return 1
    if re.search(r'\bbuy\b', t) and re.search(r'\b(now|here|link|click|today|cheap)\b', t):
        return 1
    return -1

def lf_video_production_critique(text):
    import re
    t = text.lower()
    bad = ['http', 'www.', '.com', 'free', 'giveaway', 'subscribe', 'discount', 'code', '$']
    for b in bad:
        if b in t:
            return -1
    media = r'\b(sound|audio|music|edit|editing|editor|mixer|mixing|camera|cameraman|footage|lighting|transition|subtitle|subtitles|voiceover|microphone)\b'
    crit = r'\b(deaf|drunken|drunk|bad|terrible|horrible|awful|crap|worst|missing|wrong|nobody|blind|fail|failed|again|where|why)\b'
    if re.search(media, t) and re.search(crit, t):
        return 0
    return -1

def lf_media_identification_query(text):
    import re
    t = text.lower()
    bad = ['http', 'www.', '.com', 'free', 'giveaway', 'subscribe', 'discount', 'code', '$']
    for b in bad:
        if b in t:
            return -1
    if len(t) > 220:
        return -1
    if not re.search(r'\b(what|which)\b', t):
        return -1
    if not re.search(r'\b(car|vehicle|model|make|brand|song|track|music|title|artist|device|tablet|phone|ipad|version|game|movie|film)\b', t):
        return -1
    if re.search(r'\d{1,2}:\d{2}', t) or re.search(r'\b(is this|is that|name of|called|who sings|who made)\b', t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_offsite_testimonial_spam, lf_casual_humor_chatter, lf_domain_obfuscated_gift_spam, lf_conversational_question, lf_short_meme_reaction, lf_device_sentiment_balance, lf_comparison_choice_stance, lf_hypothetical_reaction, lf_song_timestamp_query, lf_price_purchase_spam, lf_video_production_critique, lf_media_identification_query]
