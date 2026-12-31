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



def lf_ham_request_coordination(text):
    import re
    t = text.lower()
    if not t:
        return -1
    if re.search(r'https?://|www\.|\b(prize|claim|winner|unsubscribe|ringtone|cash|txt|stop|billing|premium|urgent)\b', t):
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    if re.search(r"\b(let me know|let know|just got|got to|need to|you need|i need|can you|could you|will you|are you|did you|think you)\b", t):
        return 0
    return -1



def lf_ham_question_no_promo(text):
    import re
    t = text.lower()
    if len(text) > 160:
        return -1
    if any(x in t for x in ["www", "http", ".com", ".co.uk", "free", "win", "prize", "claim", "offer", "urgent", "ringtone", "subscription", "click", "download", "chat", "sex", "txt stop", "reply stop"]):
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    if ('?' in text) or re.search(r"\b(i'm|i am|i'll|we|you|my|can you|do you|are you|wanna|gonna|come|got|ok)\b", t):
        return 0
    return -1



def lf_spam_subscription_billing(text):
    import re
    t = text.lower()
    subs = re.search(r'(subscri|renewed|renewal|billing|charged|unsubscribe|premium\s*(rate|msg|sms|service)|per\s*min|/\s*min|p/min|minmore|mob(s|iles)?\s*box)', t)
    link = re.search(r'(www\.|http|\.co\.uk|\.com\b)', t)
    short = re.search(r'\b\d{4,6}\b', t)
    if subs and (link or short or re.search(r'(msg|sms|text|reply)', t)):
        return 1
    if re.search(r'(090\d{7,9}|\b0871\d{6,8}\b|call\s*(now\s*)?090)', t):
        return 1
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_ham_request_coordination, lf_ham_question_no_promo, lf_spam_subscription_billing]
