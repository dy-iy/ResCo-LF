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



def lf_short_comment_reaction_nonspam(text):
    import re
    t = text.strip()
    low = t.lower()
    if not low or len(low) > 75:
        return ABSTAIN
    if re.search(r'(https?://|www\.|[a-z0-9\-]{2,}\.(com|net|org|info|us|ms|mn|ly|tk|co)\b|\(dot\)|\bdot\b|subscribe|click|giveaway|winner|prize|check out|google|link|website|free (ipad|iphone|itunes|gift|card|money|cash|device)|\bwon\b|\bwin\b)', low):
        return ABSTAIN
    if re.search(r'\d', low):
        return ABSTAIN
    if len(low.split()) > 14:
        return ABSTAIN
    if re.search(r'[a-z]', low) is None:
        return ABSTAIN
    return 0

def lf_obfuscated_domain_link(text):
    import re
    t = text.lower()
    if re.search(r'\(dot\)|\[dot\]|\{\s*dot\s*\}|\bdot\s+(com|net|org|info|us|ms|mn|ly|co|tk|app|shop|store)\b', t):
        return 1
    if re.search(r'[a-z0-9\-]+\.(us|ms|mn|tk|ly|info|biz)\b', t) and re.search(r'(here|site|\bgot\b|receive|free|click|visit|link)', t):
        return 1
    return ABSTAIN

def lf_informal_banter_nonspam(text):
    import re
    t = text.lower()
    if len(t) < 3 or len(t) > 320:
        return ABSTAIN
    if re.search(r'(https?://|www\.|[a-z0-9\-]+\.(com|net|org|info|us|ms|mn|ly|tk)\b|\(dot\)|dot\s*com|subscribe|giveaway|give away|click here|sign up|\bwon\b|\bwin\b)', t):
        return ABSTAIN
    cues = ['lol', 'lmao', 'haha', 'hehe', 'rofl', 'wow', 'cool', 'funny', 'dude', 'bro', 'yeah', 'yep', 'nope', 'nah', 'omg', 'wtf', 'idk', 'imo', 'honestly', 'actually', 'seriously', 'literally', 'kinda', 'gonna', 'wanna', 'thanks', 'hmm', 'whatever', 'true', 'exactly', 'agreed', 'right']
    hits = 0
    for w in cues:
        hits += len(re.findall(r'\b' + w + r'\b', t))
    if re.search(r'[:;=]-?[\)dDpP]|x[dD]', text):
        hits += 1
    if '!' in text:
        hits += 1
    if hits >= 2:
        return 0
    return ABSTAIN

def lf_third_party_referral_funnel(text):
    import re
    t = text.lower()
    if len(t) < 55:
        return ABSTAIN
    if not re.search(r'(do a (google|web|quick) search|google search|search (for )?it|search it on|look it up|check out (the|their|this|his) (site|website|page|channel)|on (their|this|his) website|from this site|heard about|heard of|have you tried|anyone tried|found (it|this) on)', t):
        return ABSTAIN
    if not re.search(r'(\bi (had )?(got|received|earned|made|ordered)\b|it works|works great|works wonders|made (a |great |some )?(money|cash|amount)|skeptical|legit|gift|free|money|cash|profit|income|buddy|friend made|helped me)', t):
        return ABSTAIN
    return 1

def lf_rhetorical_question_nonspam(text):
    import re
    t = text.lower()
    if '?' not in t:
        return ABSTAIN
    if len(t) > 300:
        return ABSTAIN
    if re.search(r'(https?://|www\.|[a-z0-9\-]{2,}\.(com|net|org|info|us|ms|mn|ly|tk)\b|\(dot\)|\bdot\b|subscribe|giveaway|google|search|click|website|free (ipad|iphone|itunes|gift|card|money|cash))', t):
        return ABSTAIN
    pats = r'(how do you know|why would|why do you|does anyone|anyone else|am i the only|is it just me|do you even|what do you mean|who cares|are you serious|is that true|how come|did you even|should i|would you|can you even|who else|where did you|how did you|is this real|what is this)'
    if re.search(pats, t):
        return 0
    return ABSTAIN



def lf_ownership_device_nonspam(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b\w+\.com\b|subscribe|giveaway|discount|promo|click here|google|website|check out', t):
        return -1
    own = re.search(r"\b(i have (a |an |the |my )?\w+|i own (a |an |the )?\w+|we have (a |an |the |my )?\w+|i've got (a |an |the )?\w+|i got (a |an |the )?\w+|mine (is|was)|i'm using|i am using|i've been using)\b", t)
    prod = re.search(r"\b(ipad|tablet|phone|car|laptop|nexus|device|android|macbook|camera|screen|display|console|gadget|model)\b", t)
    if own and prod and len(t) >= 15:
        return 0
    return -1

def lf_explanatory_negation_reply(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b\w+\.com\b|subscribe|giveaway|free\b|discount|promo|click', t):
        return -1
    if len(t) > 180:
        return -1
    neg = re.search(r"\b(no|nope|not really|isn't|aren't|doesn't|don't|won't)\b", t)
    expl = re.search(r"\b(because|that's why|the reason|it's|they're|he's|she's|just)\b", t)
    if neg and expl and re.search(r"\b(it|that|this|he|she|they|you|i)\b", t):
        return 0
    return -1

def lf_hypothetical_ownership_question(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b\w+\.com\b|subscribe|giveaway|discount|free\b|promo|click', t):
        return -1
    if re.search(r"\b(who has|who else has|what if you (have|had|own|were)|does anyone (have|know|else)|anyone (have|know|else)|do you (have|own)|what do you (think|guys think)|has anyone (tried|used|seen)|which (one|is better))", t):
        return 0
    return -1

def lf_comparative_stance_nonspam(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\b\w+\.com\b|subscribe|giveaway|discount|promo|click here|google|website|search for', t):
        return -1
    stance = ["i think", "i'd ", "i would", "for me", "in my opinion", "i gotta say", "i have to say", "trust me", "personally", "i'd rather", "i'm not sure", "honestly", "i wish", "i guess"]
    cmpw = ["better", "instead", " but ", "though", "however", "price", "expensive", "worth", "wait", "compared", "versus", " vs ", "options", "cheaper", "reason", "half the price"]
    sc = 0
    for w in stance:
        if w in t:
            sc += 1
    cc = 0
    for w in cmpw:
        if w in t:
            cc += 1
    if sc >= 1 and cc >= 2 and len(t) >= 40:
        return 0
    return -1

LFS = [lf_device_giveaway, lf_promotional_link, lf_review_feedback, lf_product_opinion, lf_feature_question, lf_giveaway_funnel_structure, lf_bonus_code_giveaway, lf_critical_reaction, lf_personal_opinion_stance, lf_short_comment_reaction_nonspam, lf_obfuscated_domain_link, lf_informal_banter_nonspam, lf_third_party_referral_funnel, lf_rhetorical_question_nonspam, lf_ownership_device_nonspam, lf_explanatory_negation_reply, lf_hypothetical_ownership_question, lf_comparative_stance_nonspam]
