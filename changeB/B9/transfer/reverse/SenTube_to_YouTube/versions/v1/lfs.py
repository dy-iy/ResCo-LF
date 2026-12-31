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
    low = text.lower()
    if re.search(r'\(dot\)|\bbit\.ly\b|\b\w+\.(us|mn|tk|ml|ga|cf)\b|replace\s*\(?dot\)?\s*with|=>\s*\S+.*=>|click on this link', low):
        return 1
    return -1

def lf_topic_chatter_neutral(text):
    import re
    t = text.strip()
    if not t or len(t) > 180:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk|ml|ga|cf)\b|\(dot\)|bit\.ly|\bfree\b|giveaway|app store|itunes|website|search for|google search|click on this link', low):
        return -1
    if re.search(r'\b(car|cars|ferrari|lamborghini|audi|bmw|porsche|bugatti|mclaren|ipad|iphone|camera|megapixel|engine|horsepower|gearbox|episode|top gear)\b', low):
        return 0
    return -1

def lf_casual_laughter_chat(text):
    import re
    t = text.strip()
    if not t or len(t) > 140:
        return -1
    low = t.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk)\b|\(dot\)|\bfree\b|giveaway|app store|itunes|website|search for', low):
        return -1
    if re.search(r'\b(lol|lmao|rofl|haha+|hehe+|funny)\b|:\)|:-\)|:p\b|:d\b|xd', low):
        return 0
    return -1

def lf_indirect_search_promo(text):
    import re
    t = text.strip()
    if len(t) < 40:
        return -1
    low = t.lower()
    cue1 = re.search(r'(do a )?(google|web|online)?\s*search\b|search for\b|look (it )?up|on (their|this|the) website|check out (the|their|this) site', low)
    if not cue1:
        return -1
    cue2 = ('"' in t) or re.search(r'(it may|might) work for you|helped (me|[a-z]+) to|i was skeptical|you can (watch|get|learn)', low)
    if cue2:
        return 1
    return -1

def lf_hypothetical_desire(text):
    import re
    low = text.lower()
    if re.search(r'https?://|www\.|\.(com|net|org|us|mn|ly|tk)\b|\(dot\)|bit\.ly|\bfree\b|giveaway|app store|website|search for|check out|suggest', low):
        return -1
    if re.search(r"\b(i would|i'd|would never|would love|would buy|would get|wish i|if i had|if i were|gonna buy|gonna get)\b", low):
        return 0
    return -1



def lf_explanatory_causal_comment(text):
    import re
    t = text.lower()
    if not t or len(t) < 80:
        return -1
    if len(t) > 700:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\b(free|giveaway|subscribe|click|link|promo|discount|coupon|code|win|prize|download|visit|website|earn money|make money|fast cash|cash|buy now|order|sale|offer|price|check out|get educated)\b', t):
        return -1
    if re.search(r'[$£€]', t):
        return -1
    causal = re.compile(r'\b(because|since|so that|therefore|thus|which means|this means|the reason|in fact|actually|basically|technically|if (you|he|she|they|it|we|i)|when you|as a result|due to|explains|explain|means that|leads to|causes|in order to|would|could|should|said that|knows that|think that|believes that|so he|so they|so it|than if)\b')
    if causal.search(t):
        return 0
    return -1

def lf_short_praise_no_promo(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 140:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\b(free|giveaway|subscribe|click|link|promo|discount|coupon|code|win|prize|download|visit|website|earn|cash|money|buy now|order|sale|offer)\b', t):
        return -1
    if re.search(r'[$£€]|\b\d{2,}\b', t):
        return -1
    praise = re.compile(r'\b(awesome|great|nice|cool|amazing|fantastic|wonderful|beautiful|gorgeous|excellent|brilliant|perfect|sweet|superb|impressive|love|lovely|best|good|rules|wow|yay|epic|legendary)\b')
    if praise.search(t):
        return 0
    return -1

def lf_hedged_device_sentiment(text):
    import re
    t = text.lower()
    if not t or len(t) < 15:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\b(free|giveaway|subscribe|click here|promo|discount|coupon|promo code|win a|prize|earn money|make money|fast cash|website is|buy now|order now)\b', t):
        return -1
    if re.search(r'[$£€]', t):
        return -1
    device = re.compile(r'\b(device|tablet|phone|smartphone|screen|display|battery|camera|sound|audio|speaker|keyboard|performance|speed|storage|memory|design|build|car|engine|ride|handling|system|model|version|app|browsing|emailing|software|hardware|laptop|computer|tv|monitor)\b')
    if not device.search(t):
        return -1
    pos = re.compile(r'\b(good|nice|better|best|like|love|great|awesome|amazing|smooth|fast|responsive|clear|crisp|easy|useful|helpful|solid|reliable|impressive|decent|fine|okay|works|working|comfortable|bright|sharp|pleasurable|immense|upgrade)\b')
    neg = re.compile(r'\b(not good enough|could be better|bad|worse|worst|poor|slow|laggy|disappointed|disappointing|problem|issue|downside|flimsy|cheap|meh|average|not worth|overpriced|buggy|unresponsive)\b')
    hedges = re.compile(r'\b(but|just|only|however|though|although|even though|actually|pretty|quite|maybe|probably|i think|i guess|imo|honestly)\b')
    pos_hits = len(pos.findall(t))
    neg_hits = len(neg.findall(t))
    hedge_hits = len(hedges.findall(t))
    if hedge_hits == 0:
        return -1
    if pos_hits < 2:
        return -1
    if pos_hits <= neg_hits:
        return -1
    return 0

def lf_comparative_upgrade_talk(text):
    import re
    t = text.lower()
    if not t or len(t) < 25:
        return -1
    if re.search(r'https?://|www\.|\.com\b|\b(free|giveaway|subscribe|click|link|promo|discount|coupon|code|win|prize|download|visit|website|earn|cash|money|buy now|order|sale|offer|price|cheap|deal)\b', t):
        return -1
    if re.search(r'[$£€]|\b\d{2,}\b', t):
        return -1
    comp = re.compile(r'\b(better than|worse than|compared to|compared with|vs\.?|versus|upgrade|upgraded|upgrading|newer|older|previous|last one|next one|not much better|not good enough|same as|difference between|switched from|used to have|had the|previous version|generation|not worth the upgrade)\b')
    if comp.search(t):
        return 0
    return -1



def lf_short_declarative_fragment(text):
    import re
    t = text.strip().lower()
    if not t:
        return -1
    if len(t) > 80:
        return -1
    if re.search(r'https?://|www\.|\.com|\.info|\.net|\.org', t):
        return -1
    if re.search(r'\$\s*\d|\d+\s*(?:aud|usd|eur|gbp|dollars?)|£|€', t):
        return -1
    if re.search(r'\b(?:free|giveaway|give away|discount|coupon|promo|code|click|subscribe|visit|check out|link|buy|order|cheap|sale|offer|win|winner|prize)\b', t):
        return -1
    if re.search(r"\b(?:we have|i have|i am|i'm|my [a-z]+|there is|it is|it's|that's|this is|he is|she is|they are|the [a-z]+)\b", t):
        return 0
    return -1

def lf_video_production_complaint(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    if re.search(r'https?://|www\.|\.com|\.info|giveaway|discount|subscribe', t):
        return -1
    prod = r'\b(?:sound|audio|music|volume|mic|microphone|editor|editing|edit|camera|cameras|subtitle|subtitles|captions|voice ?over|zooming|background music)\b'
    cue = r'\b(?:again|already|fire|too loud|too quiet|turn (?:it )?(?:down|up)|annoying|ruined|ruining|why (?:is|are|do|does)|who (?:edited|did)|fix|stop|deaf|horrible|terrible|awful|worst|please)\b'
    if re.search(prod, t) and re.search(cue, t):
        return 0
    return -1

def lf_conversational_hedge_balance(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 220:
        return -1
    if re.search(r'https?://|www\.|\.com|\.info|\.net|giveaway|give away|coupon|discount code|click here|\$\d', t):
        return -1
    hedges = ['just', 'really', 'kinda', 'sort of', 'actually', 'honestly', 'though', 'anyway', 'i guess', 'probably', 'maybe', 'pretty much', 'i think', 'to be honest', 'personally', 'imo', 'seems', 'apparently', 'basically', 'literally', 'i mean', 'you know', 'at least', 'i suppose']
    hits = 0
    for h in hedges:
        if re.search(r'\b' + re.escape(h) + r'\b', t):
            hits += 1
    if hits < 2:
        return -1
    if re.search(r'\b(?:subscribe|follow me|check (?:out|my)|promo|sponsor|ad)\b', t):
        return -1
    return 0

def lf_general_group_remark(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 200:
        return -1
    if re.search(r'https?://|www\.|\.com|\.info|\.net|\.org|\$\s*\d|discount|giveaway|coupon|code\b|click here|subscribe|cash|fortune|bitcoin|crypto|investment|income|google search', t):
        return -1
    grp = r'\b(?:people|everyone|everybody|nobody|someone|anyone|who else|most people|some people|those who|the ones who)\b'
    verb = r'\b(?:think|thinks|say|says|said|know|knows|want|wants|love|loves|hate|hates|believe|believes|always|never|should|would|could|can)\b'
    if re.search(grp, t) and re.search(verb, t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_conversational_question, lf_obfuscated_link_spam, lf_topic_chatter_neutral, lf_casual_laughter_chat, lf_indirect_search_promo, lf_hypothetical_desire, lf_explanatory_causal_comment, lf_short_praise_no_promo, lf_hedged_device_sentiment, lf_comparative_upgrade_talk, lf_short_declarative_fragment, lf_video_production_complaint, lf_conversational_hedge_balance, lf_general_group_remark]
