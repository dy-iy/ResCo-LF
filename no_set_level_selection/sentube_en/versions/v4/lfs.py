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
    if re.search(r"(?:https?://|www\.|\.info\b|\.com\b|\bfree\s*(?:ipad|iphone|tablet|gift\s*card)|giveaway|give\s*away|\bsign\s*up\b|\bgoogle\s+for\b|\bsubscribe\s+to\s+my\b)", text):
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
    import re
    text = text.lower().replace("\ufeff", "")
    if re.search(r"(?:https?://|www\.|bit\.ly|\.(?:com|info|net|org)\b)", text):
        return ABSTAIN
    if re.search(r"\b(?:free|giveaway|google|subscribe|channel|visit|click|link|promo|promotion|check out|try now|site)\b", text):
        return ABSTAIN
    if "?" in text and re.search(r"\b(?:battery|screen|camera|storage|engine|speed|mileage|price)\b", text):
        return 0
    return ABSTAIN




def lf_shortlink_signup_scam(text):
    import re
    t = text.lower()
    if re.search(r"(bit\.ly|tinyurl|goo\.gl|t\.co|ow\.ly|is\.gd|adf\.ly)", t):
        return 1
    steps = len(re.findall(r"(?:^|[^a-z0-9])(?:step\s*\d|[1-9][\.)])\s", t))
    if steps >= 2 and re.search(r"\b(download|app store|enter|code|bonus|sign\s?up|site|gift|points|free)\b", t):
        return 1
    return -1

def lf_giftcard_voucher_spam(text):
    import re
    t = text.lower()
    if not re.search(r"(gift\s?card|giftcard|voucher|psn|itunes|amazon|microsoft points|xbox|free\s+(money|cash|gift)|cash\s+reward)", t):
        return -1
    if re.search(r"\b(free|bonus|redeem|claim|enter|code|sign\s?up|download|giveaway|win)\b", t) and re.search(r"\b(code|points|card|voucher|gift|download|app|site|link)\b", t):
        return 1
    return -1

def lf_slang_reaction_short(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return -1
    if re.search(r"(http|www\.|bit\.ly|free|gift|bonus|voucher|subscribe|giveaway|sign ?up|earn|prize|cash|download|app store)", t):
        return -1
    if re.search(r"\b(lol|lmao|rofl|haha|hehe|wtf|damn|retarded|stupid|ugly|sucks|suck|awesome|epic|sick|badass|hilarious|funny|crazy|insane|hell|omg|wow|dude|bro|mate)\b", t):
        return 0
    if re.search(r"\b(this|that|it)( is|'s| was| looks?| sounds?)? (so |really |very |pretty )?(good|bad|cool|nice|great|terrible|awful|amazing|weird|funny|boring|fast|slow)\b", t):
        return 0
    return -1

def lf_casual_opinion_lex(text):
    import re
    t = text.lower()
    if re.search(r"(http|www\.|bit\.ly|free|gift ?card|voucher|bonus code|subscribe|giveaway|sign ?up|earn|prize|cash|download app|app store)", t):
        return -1
    casual = ["lol", "haha", "i think", "i know", "i like", "i love", "i don't", "i would", "i just", "really", "actually", "maybe", "probably", "pretty good", "not bad", "better than", "the best", "agree", "true", "exactly", "same here", "for me", "to be honest", "imo", "tbh"]
    hits = 0
    for w in casual:
        if w in t:
            hits += 1
    if hits >= 2 and len(t) >= 12:
        return 0
    return -1



def lf_promo_code_price_spam(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:discount|promo|coupon|voucher|redeem)\s*code\b|\buse\s+code\b|\bcode\s*[:=]\s*[a-z0-9]{4,}", t):
        return 1
    if re.search(r"\b(?:today\s+only|limited\s+time|special\s+price|order\s+now|buy\s+now|purchase\s+online)\b", t) and re.search(r"\$\s?\d|\bprice\b|\bonly\b", t):
        return 1
    if re.search(r"price\s*:\s*\$\s?\d", t) or re.search(r"\$\s?\d{2,4}\s*\|", t) or ">>>>" in t:
        return 1
    return -1

def lf_comparison_deliberation_non_spam(text):
    import re
    t = text.lower()
    if len(t) < 12 or len(t) > 500:
        return -1
    if re.search(r"(https?://|www\.|\.com|\.info|giveaway|discount|promo|subscribe|google|search for|purchase|order now)", t):
        return -1
    comp = re.findall(r"\b(?:better than|worse than|compared to|vs\.?|versus|depends|prefer|first one|second one|old one|new one|last one)\b", t)
    opin = re.findall(r"\b(?:think|thought|guess|seems?|looks?|probably|honestly|personally|maybe|in my opinion|for me|i'd say|i would say)\b", t)
    if comp and opin:
        return 0
    if len(comp) >= 2:
        return 0
    if "depends" in t and len(t) >= 20:
        return 0
    return -1

def lf_wish_ownership_non_spam(text):
    import re
    t = text.lower()
    if len(t) < 8 or len(t) > 400:
        return -1
    if re.search(r"(https?://|www\.|\.com|\.info|giveaway|discount|promo|subscribe|my channel|google|search for|free\s+(?:ipad|tablet|gift))", t):
        return -1
    desire = re.search(r"\b(?:i\s+(?:really\s+)?(?:want|need|wish|hope)|i(?:'d|\s+would)\s+love|i(?:'m|\s+am)\s+(?:getting|buying|saving)|i\s+(?:got|bought|have|own|ordered)|gonna\s+(?:get|buy)|planning\s+to|saving\s+up|can't\s+wait\s+to|my\s+(?:car|ipad|tablet|phone|camera|new))\b", t)
    if desire and not re.search(r"(price\s*:|purchase\s+online|for\s+\$\s*\d|order\s+now|only\s+for\s+\$|code\b)", t):
        return 0
    return -1



def lf_tech_auto_opinion_non_spam(text):
    import re
    t = text.lower()
    dev = re.search(r'\b(tablet|ipad|android|iphone|laptop|netbook|phone|screen|device|gadget|car|vehicle|engine|drive)\b', t)
    op = re.search(r'\b(like|love|hate|think|better|worse|best|worst|prefer|does|why|how|really|actually|would|should|never|want|good)\b', t)
    bad = re.search(r'(http|www\.|\.com|\.net|free|gift|giveaway|money|cash|prize|join|sign up|click|visit|winner|earn|bids)', t)
    if dev and op and not bad:
        return 0
    return -1

def lf_offer_join_money_spam(text):
    import re
    t = text.lower()
    strong = re.search(r'(free bids|free money|make money|earn money|earn cash|quick cash|fast cash|easy money|penny auction|free trial|claim your|limited time offer|passive income|work from home)', t)
    act = re.search(r'(join|sign up|register|click|visit|claim|grab|check (it|this) out|search|website|site)', t)
    if strong and act:
        return 1
    if re.search(r'(click here|sign up now|join now|act now|limited time)', t) and re.search(r'(free|money|cash|\$|bids|bonus|reward)', t):
        return 1
    return -1

def lf_video_comment_non_spam(text):
    import re
    t = text.lower()
    if re.search(r"(http|www\.|\.com|\.net|free|money|cash|prize|gift|join|sign|click|visit|site)", t):
        return -1
    if re.search(r"(this video|the video|your video|this clip|the clip|great video|good video|nice video|best video|in this video|the review|this review|great review|good review|rubbish review|bad review|the channel|this channel|the intro|the music)", t):
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_shortlink_signup_scam, lf_giftcard_voucher_spam, lf_slang_reaction_short, lf_casual_opinion_lex, lf_promo_code_price_spam, lf_comparison_deliberation_non_spam, lf_wish_ownership_non_spam, lf_tech_auto_opinion_non_spam, lf_offer_join_money_spam, lf_video_comment_non_spam]
