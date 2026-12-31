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


def lf_ham_personal_convo(text):
    import re
    t = text.lower()
    spam_terms = ('www', 'http', '.com', 'free', 'prize', 'cash', 'urgent', 'txt', 'sms', 'reply', 'stop', 'ringtone', 'wallpaper', 'ppm', 'po box', '16+', 'cost', 'win ')
    if any(w in t for w in spam_terms):
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    first = ("i'm", 'i am', "i'll", "i've", 'i just', 'i got', 'my ', ' me ')
    convo = ('you', 'we', 'our', 'know', 'come', 'going', 'tomorrow', 'today', 'sorry', 'good', 'fine', 'ready', 'tonight', 'later')
    if any(w in t for w in first):
        return 0
    if sum(1 for w in convo if w in t) >= 2:
        return 0
    return -1

def lf_spam_premium_shortcode(text):
    import re
    t = text.lower()
    strong_premium = ('ppm', 'p/day', 'p per', '150p', 'po box', '16+', '18+', 'tsandcs', 't&cs', 'customer services', 'landline')
    has_premium = any(w in t for w in strong_premium)
    send_code = re.search(r'\b(?:send|txt|text|reply|go|call)\b[^.\n]{0,60}?\b\d{4,6}\b', t)
    stop_code = re.search(r'\b(?:stop|unsubscribe|remove|removal)\b[^.\n]{0,50}?\b\d{4,6}\b', t)
    spam_ctx = any(w in t for w in ('win', 'cash', 'free', 'prize', 'stop', 'txt', 'sms', 'cost', 'premium', 'ringtone', 'www', 'link', 'reply', 'remove', 'removal'))
    if stop_code:
        return 1
    if send_code and spam_ctx:
        return 1
    if has_premium and re.search(r'\b\d{4,}\b', t):
        return 1
    return -1

def lf_spam_link_promo(text):
    t = text.lower()
    link_ctx = any(w in t for w in ('www.', 'http', '.com', 'link', 'click', 'open', 'download', 'visit', 'web'))
    promo = any(w in t for w in ('free', 'ringtone', 'wallpaper', 'game', 'premium', 'hot ', 'win', 'prize', 'cash', 'offer', 'gift', 'download'))
    cta = any(w in t for w in ('reply', 'send', 'txt', 'text ', 'click', 'open', 'call ', 'go to'))
    if link_ctx and (promo or cta):
        return 1
    if ('ringtone' in t or 'wallpaper' in t) and promo and cta:
        return 1
    return -1

def lf_ham_placeholder(text):
    t = text.lower()
    if '&lt;' in t or '<#' in t or 'lt gt' in t:
        spam = ('www', 'http', '.com', 'free', 'prize', 'cash', 'urgent', 'txt', 'sms', 'win')
        if not any(w in t for w in spam):
            return 0
    return -1

def lf_ok_ack(text):
    import re
    s = re.sub(r'[^a-z ]+', ' ', text.lower()).strip()
    s = re.sub(r'\s+', ' ', s)
    if not s:
        return -1
    if s in ('ok', 'okay', 'k', 'kk', 'ok lor', 'ok can', 'ok loh', 'ok lah', 'okok', 'ok ok', 'lol ok', 'ok lol'):
        return 0
    if re.fullmatch(r'(ok\s*){1,4}', s):
        return 0
    return -1



def lf_spam_long_numeric_call(text):
    import re
    t = text.lower().strip()
    if len(t) < 110:
        return -1
    digits = len(re.findall(r'\d', t))
    if digits < 8:
        return -1
    if re.search(r'\b(call|reply|claim|collect|choose|text|txt|stop|opt\s+out|subscribe|send|enter)\b', t):
        return 1
    return -1

def lf_ham_casual_short(text):
    import re
    t = text.lower().strip()
    if len(t) > 110:
        return -1
    if re.search(r'(http|www\.|\.co\.uk|\.com|call\s+\d|text\s+\w+\s+to|reply\s+[a-z0-9]|txt\s+|freemsg|free\s+msg|prize|claim|winner|award|subscri|premium|opt\s+out|stop\s+\d)', t):
        return -1
    chat = re.findall(r'\b(ok|okay|lol|haha|hehe|cheers|cool|nice|great|sure|fine|alright|sorted|gonna|wanna|dude|mate|yo|hi|hey|thanks|thx|see ya|night|nites|good luck|take care)\b', t)
    people = re.findall(r'\b(i|im|me|my|u|ur|you|your|we|us|our)\b', t)
    if len(chat) >= 1 and len(people) >= 1:
        return 0
    return -1

def lf_spam_account_billing(text):
    import re
    t = text.lower()
    if re.search(r'(account\s+statement|un[\s-]?redeemed|redeemed\s+points|s\.\s*i\.\s*m\.\s*points|identifier\s+code|expires\s+\d|premium\s+rate|p/wk|billing\s+msg|subscription\s+has|charged\s+[\d?£$]|opt[\s-]?out|stop\s+\d{4,})', t):
        return 1
    return -1

def lf_ham_chat_markers(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return -1
    if re.search(r'(http|www\.|\.co\.uk|\.com|call\s+\d|freemsg|prize|award|claim|winner|subscri|premium|opt\s+out|stop\s+\d|account\s+statement|identifier|expires|points|billing|charged)', t):
        return -1
    marks = re.findall(r'\b(u|ur|im|coz|cuz|lol|haha|hehe|xx|da|wat|wot|lor|gud|pls|plz|thanx|thx|r u|2|dont|doesnt|wanna|gonna)\b', t)
    if len(marks) >= 2:
        return 0
    return -1

def lf_ham_everyday_activity(text):
    import re
    t = text.lower()
    if len(t) > 140:
        return -1
    if re.search(r'(http|www\.|call\s+\d|text\s+to|reply\s+|freemsg|prize|claim|winner|award|subscri|premium|opt\s+out|stop\s+\d|account\s+statement|identifier|expires|points)', t):
        return -1
    if re.search(r'\b(just got|got out|gonna|going to|gotta|on my way|coming home|heading to|off to|at (work|school|class|gym|home|the)|back home|see you|meet you)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_ham_personal_convo, lf_spam_premium_shortcode, lf_spam_link_promo, lf_ham_placeholder, lf_ok_ack, lf_spam_long_numeric_call, lf_ham_casual_short, lf_spam_account_billing, lf_ham_chat_markers, lf_ham_everyday_activity]
