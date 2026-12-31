"""每个 LF 只看一条短信：命中规则就投票，否则弃权。"""

ABSTAIN = -1  # 弃权
HAM = 0       # 正常短信
SPAM = 1      # 垃圾短信


def lf_prize(text):
    """出现奖品和领取动作，投 spam。"""
    text = text.lower()
    if "prize" in text and "claim" in text:
        return SPAM
    return ABSTAIN


def lf_free_offer(text):
    """免费宣传，同时要求拨打或发短信，投 spam。"""
    text = text.lower()
    if "free" in text and ("call" in text or "txt" in text):
        return SPAM
    return ABSTAIN


def lf_stop(text):
    """出现发送 STOP 退订的指令，投 spam。"""
    text = text.lower()
    if "reply stop" in text or "text stop" in text or "txt stop" in text:
        return SPAM
    return ABSTAIN


def lf_short_reply(text):
    """简短确认或感谢，投 ham。"""
    text = text.strip().lower()
    if text in {"ok", "okay", "yup", "yes", "no", "thanks"}:
        return HAM
    return ABSTAIN


def lf_family(text):
    """提到自己的家人，投 ham。"""
    text = text.lower()
    if "my mum" in text or "my dad" in text or "my brother" in text or "my sister" in text:
        return HAM
    return ABSTAIN


def lf_meeting(text):
    """个人见面或出行安排，投 ham。"""
    text = text.lower()
    if "see you" in text or "see u" in text or "on my way" in text:
        return HAM
    return ABSTAIN


# 列表顺序就是投票矩阵 L 的列顺序。


def lf_premium_shortcode_spam(text):
    import re
    t = text.lower()
    digits = len(re.findall(r"[0-9]", t))
    if digits < 5:
        return -1
    action = re.search(r"\b(send|reply|txt|text|call|click|visit|go|join)\b", t)
    if not action:
        return -1
    cost = re.search(r"(150p|ppm|per msg|t&cs|tsandcs|16\+|po box|\b8[0-9]{4}\b|\b09[0-9]{8}\b|\b87[0-9]{3}\b|cost|charge|premium)", t)
    if cost:
        return 1
    if digits >= 12:
        return 1
    return -1

def lf_logistics_question_ham(text):
    import re
    t = text.lower()
    if len(t) > 170:
        return -1
    if re.search(r"(www|http|\.com|txt|sms|win|cash|prize|ringtone|po box|t&cs|150p|stop to|subscribe|claim)", t):
        return -1
    if re.search(r"\b(are we|r we|are you|r u|shall we|going|come|coming|pick|meet|address|bus|train|tomorrow|tonight|later|what time|where|how about)\b", t):
        if "?" in t or re.search(r"\b(can|could|will|would|should|do|did|you|we)\b", t):
            return 0
    return -1

def lf_chatty_balance_ham(text):
    t = " " + text.lower() + " "
    if len(t) > 200:
        return -1
    promo = ("win", "cash", "prize", "free", "ringtone", "www", "http", "po box", "16+", "150p", "ppm", "t&cs", "stop to", "subscri", "claim", "urgent", "congrat", "txt to", "reply yes", "wallpaper", "download", "offer")
    for w in promo:
        if w in t:
            return -1
    friendly = ("i'm", "i'll", "i've", "i'd", " you ", " we ", " my ", " me ", "just", "know", "got", "like", "come", "going", "sorry", "ok", "good", "think", "want", "need", "see", "say", "tell", "text me", "call me", "later", "today", "tomorrow")
    hits = 0
    for w in friendly:
        if w in t:
            hits += 1
    if hits >= 3:
        return 0
    return -1



def lf_ham_lexicon_balance(text):
    import re
    t = text.lower()
    if re.search(r'www\.|https?://|£|\$|€', t):
        return -1
    tokens = set(re.findall(r'[a-z]+', t))
    neg = {'free','prize','win','won','claim','urgent','subscription','ringtone','txt','sms','premium','charge','offer','deal','discount','cash','reply','stop','unsubscribe','winner','selected'}
    if tokens & neg:
        return -1
    pos = {'im','i','am','got','just','know','like','good','love','sorry','yeah','my','we','me','ok','okay','fine','cool','thanks','please','hope','later','tonight','tomorrow','home','morning','night','still','need'}
    if len(tokens & pos) >= 2:
        return 0
    return -1

def lf_anonymized_placeholder_ham(text):
    import re
    t = text.lower()
    if not re.search(r'&lt;#&gt;|<#>|&lt;url&gt;', t):
        return -1
    if re.search(r'www\.|http|free|prize|win|claim|urgent|subscription|ringtone|txt|text|call|reply|stop|premium|charge|£|\$|€', t):
        return -1
    if re.search(r'\b(just|got|im|ok|okay|know|need|sent|here|we|my|you|u|still|on)\b', t):
        return 0
    return -1

def lf_personal_question_no_promo_ham(text):
    import re
    t = text.lower()
    if '?' not in t and '&lt;#' not in t:
        return -1
    if len(t) > 180:
        return -1
    if re.search(r'www\.|https?://|free|prize|win|won|claim|urgent|subscription|ringtone|txt|sms|premium|charge|offer|deal|discount|cash|£|\$|€|\b090\d+', t):
        return -1
    if re.search(r'\b\d{7,}\b', t):
        return -1
    if not re.search(r'\b(you|u|we|i|im|my|me|your|ur)\b', t):
        return -1
    if re.search(r'\b(ok|okay|just|got|still|know|think|on|need|want|coming|there|here|how|what|when|where|why)\b', t):
        return 0
    return -1



def lf_subscription_billing_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(subscription|renewed|billing|premium\s+rate|prem\s+rate|charged|unsubscribe|ringtone|shortcode|polys|billing\s+msg)\b', t):
        return 1
    if re.search(r'\b(choose|download)\b', t) and re.search(r'(www\.|\.com|\.uk|\bsms\b|\btxt\b|\bmsg\b|\breply\b|\bstop\b)', t):
        return 1
    return -1

def lf_slang_fragment_ham(text):
    import re
    t = text.lower()
    if len(t) > 140:
        return -1
    if re.search(r'https?://|www\.|\.com|\.uk|\b(free|win|prize|cash|offer|subscribe|subscription|ringtone|download|lucky|claim|txt|sms|babe)\b', t):
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    slang = re.findall(r"\b(da|lor|gud|wat|gt|ur|u|r|wanna|gonna|ain't|dunno|coz|cos|pls|plz|thx|lol|haha|ya|yeah|aight|ok)\b", t)
    if len(slang) >= 2:
        return 0
    return -1

def lf_apology_thanks_ham(text):
    import re
    t = text.lower()
    if re.search(r'https?://|www\.|\.com|\.uk|\b(free|win|prize|cash|offer|subscribe|ringtone|download|lucky|claim)\b', t):
        return -1
    if re.search(r'\b(sorry|sory|apologize|apologise|apology|thank|thanks|thx|thanx|congrats|congratulations)\b', t):
        if re.search(r"\b(i|i'm|im|my|me|u|you|da|lor|so|very|realy|really)\b", t) or len(t) <= 60:
            return 0
    return -1



def lf_url_click_promo_spam(text):
    import re
    tl = text.lower()
    if not re.search(r"https?://|www\.|\.com|\.net|\.co\.uk|\bwww\b", tl):
        return -1
    if not re.search(r"\bfree\b|\bclick\b|\bdownload\b|\bwin\b|\bprize\b|\blucky\b|\bsurprise\b|\bgame\b|\bsex\b|\bmembers?\b|\bjoin\b|\boffer\b|\bcash\b|\bclaim\b|\bexclusive\b", tl):
        return -1
    return SPAM

def lf_first_person_activity_ham(text):
    import re
    tl = text.lower()
    if re.search(r"http|www\.|\.com|\bwww\b|\bprize\b|\bwin\b|\bcash\b|\bclaim\b|\bdownload\b|\btones?\b|\burgent\b", tl):
        return -1
    if re.search(r"\bfree\b.*\b(?:call|text|sms|click|join|reply|offer|msg|link)\b|\b(?:call|text|sms|click|join|reply|offer|msg|link)\b.*\bfree\b", tl):
        return -1
    if re.search(r"\b\d{5,}\b|£|\$|\b\d+(?:p|min|mins)\b", tl):
        return -1
    if re.search(r"\b(?:i'm|i am|im|i)\b", tl) and re.search(r"\b(?:just|going|doing|waiting|meeting|sitting|coming|watching|working|reading|cooking|eating|sleeping|walking|heading|finishing|starting|trying|looking|thinking|staying)\b", tl):
        return HAM
    return -1

def lf_entity_placeholder_ham(text):
    import re
    tl = text.lower()
    if not re.search(r"&lt;|&gt;|&amp;|&#|&quot;|<\d+>|<#>", tl):
        return -1
    if re.search(r"http|www\.|\.com|\bwin\b|\bprize\b|\bcash\b|\bclaim\b|\bfree\b|\bdownload\b|\bcall\s+\d", tl):
        return -1
    if re.search(r"\b\d{5,}\b", tl):
        return -1
    return HAM

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_ham_lexicon_balance, lf_anonymized_placeholder_ham, lf_personal_question_no_promo_ham, lf_subscription_billing_spam, lf_slang_fragment_ham, lf_apology_thanks_ham, lf_url_click_promo_spam, lf_first_person_activity_ham, lf_entity_placeholder_ham]
