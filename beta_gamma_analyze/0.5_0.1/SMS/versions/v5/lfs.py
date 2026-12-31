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

def lf_link_invite_spam(text):
    import re
    t = text.lower()
    if not re.search(r"(www\.|http|\.com|\.ac/|link)", t):
        return -1
    if re.search(r"\b(reply|click|send|text|join|invit|friend|download|free|ringtone|wallpaper|game|win|prize|chat)\b", t):
        return 1
    return -1

def lf_ack_short_ham(text):
    import re
    t = re.sub(r"[^a-z ]", " ", text.lower())
    words = t.split()
    if not words or len(words) > 4:
        return -1
    allow = ("ok", "okay", "k", "kk", "lol", "yeah", "yes", "no", "yep", "nope", "sure", "alright", "fine", "np", "lor", "can", "haha", "ha", "oh", "hm", "hmm", "cool", "nice", "thanks", "thx", "cya", "bye", "la")
    for w in words:
        if w not in allow:
            return -1
    return 0



def lf_placeholder_convo_ham(text):
    t = text.lower()
    if ('&lt;' in t and '&gt;' in t) or 'lt gt' in t or '&lt;#' in t:
        for w in ('free','prize','win','txt','text','reply','www','http','ringtone','chat','urgent','cash','babe','wanna'):
            if w in t:
                return -1
        return 0
    return -1

def lf_firstperson_plan_ham(text):
    import re
    t = text.lower()
    if len(t) > 130:
        return -1
    if re.search(r"\d", t) or 'http' in t or 'www' in t:
        return -1
    if not re.search(r"\b(i|im|i'm|i'll|we|we're|my|me)\b", t):
        return -1
    plan_words = ('meet','meeting','come','coming','pick','bring','lunch','dinner','breakfast','coffee','movie','home','school','work','class','gym','tonight','tomorrow','weekend','later','upstairs','downstairs','ready','waiting','arrived','outside','room','house','ride')
    if any(w in t for w in plan_words):
        spam = ('free','prize','win','txt','text','reply','ringtone','chat','urgent','cash','offer','claim','babe','sexy','cum','wanna','www','http')
        if not any(s in t for s in spam):
            return 0
    return -1

def lf_apology_personal_ham(text):
    t = text.lower()
    if any(w in t for w in ('sorry','sory','apologize','apologise','my bad','didnt mean',"didn't mean",'frm heart')):
        if not any(s in t for s in ('www','http','free','prize','win','txt','ringtone','chat','urgent','cash','babe')):
            return 0
    return -1

def lf_da_know_ham(text):
    import re
    t = ' ' + text.lower() + ' '
    spam = ('www','http','free','prize','win','txt','call','chat','ringtone','urgent','cash','babe','sexy','cum','wanna')
    if re.search(r"\b(let me know|let know|i know|you know)\b", t):
        if not any(s in t for s in spam):
            return 0
    if re.search(r"\bda\b", t) and any(k in t for k in ('ok','know','oh','la','can','pls','please','lt','gt')):
        if not any(s in t for s in spam):
            return 0
    return -1

def lf_www_billing_spam(text):
    import re
    t = text.lower()
    if re.search(r"(www\.|https?://)", t) and any(w in t for w in ('billing','charged','charge','renewed','renew','ringtone','txt','text','msg')):
        return 1
    return -1



def lf_warm_social_ham(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}|www|http|\.com|\.net|@', t):
        return -1
    if re.search(r'\b(free|offer|prize|win|winner|claim|ringtone|download|subscribe|subscription|urgent|cash|bonus|discount|guaranteed|txt|sms|reply|voucher|deal|sale|order)\b', t):
        return -1
    warm = re.findall(r"\b(love|miss|luv|thanks|thank|sorry|happy|glad|great|nice|dear|sweet|hugs?|kiss\w*|take care|cheers|mate|buddy|friend|pal|see u|see you|speak soon|catch up|lol|haha|hehe|hope|wish|congrats|congratulations|fun|enjoy|good luck|god bless|well done|bless|xx+)\b", t)
    if warm and re.search(r"\b(i|i'm|im|me|my|u|you|we|us|ur)\b", t):
        return 0
    return -1

def lf_textspeak_warm_ham(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}|www|http|\.com|\.net|@|\bfree\b|\btxt\b|\bsms\b|call now|reply', t):
        return -1
    if len(t) > 170:
        return -1
    ts = len(re.findall(r'\b(u|ur|wat|gud|dat|tat|dis|ya|pls|plz|thx|ty|coz|cuz|2nite|2moro|2day|abt|b4|gr8|l8r|k|n|y|r)\b', t))
    elong = bool(re.search(r'([a-z])\1{2,}', t))
    warm = bool(re.search(r'\b(lol|haha|hehe|love|luv|miss|hugs?|kiss\w*|mate|friend|dear|pal|xx+)\b', t))
    if warm and (ts >= 1 or elong):
        return 0
    if ts >= 2 and re.search(r'[?!.]', t):
        return 0
    return -1

def lf_informal_future_ham(text):
    import re
    t = text.lower()
    if re.search(r'\d{3,}|www\.|http|\.com|\.net|free|txt|reply|prize|cash|ringtone|unsubscribe|£|\$', t):
        return -1
    if re.search(r'\b(cum|babe|sexy|horny)\b', t):
        return -1
    if len(t) > 120:
        return -1
    if re.search(r'\b(gonna|wanna|gotta|dunno|lemme|gimme|kinda|sorta|cuz|coz|imma|finna|hmm+)\b', t):
        return 0
    return -1

def lf_media_promo_spam(text):
    import re
    t = text.lower()
    promo_media = re.findall(r'\b(ringtone|ringtones|polyphonic|wallpaper|wallpapers|screensaver|logo|logos|horoscope|tones)\b', t)
    download_word = re.findall(r'\b(download|downloads)\b', t)
    cta = re.search(r'\b(reply|txt|text|sms|choose|order|send|click|www|wap|subscribe|get|free)\b', t)
    question = re.search(r'\b(where|which|how|can i|can you|could you|wondering|tell me|help me|pls help|please help|might come|had to|been able|jealous)\b', t)
    if question:
        return -1
    if promo_media and (cta or re.search(r'\b\d{4,6}\b', t)):
        return 1
    if download_word and re.search(r'\b(service msg|wap|order|subscribe|content|mobile internet)\b', t):
        return 1
    return -1



def lf_spam_premium_call_pattern(text):
    import re
    t = text.lower()
    pat = r'(?:\b0\d{9,10}\b|\b0\d{2,4}\s?\d{6,8}\b|\bcalls?[^a-z0-9]{0,3}\d+\s*(?:p|pence)?\s*/\s*min|\b\d{1,2}\s*p\s*/\s*min)'
    if not re.search(pat, t):
        return -1
    if re.search(r'\b(chat|ring|call|text|txt|sms|now|meet|per|min)\b', t):
        return 1
    return -1

def lf_casual_reaction_ham(text):
    import re
    t = text.lower()
    if re.search(r'www|http|\.com|\.net|@|\d{5,}', t):
        return -1
    pos = ["yeah","yep","okay","ok","oh","oooh","wow","lol","haha","hehe","cool","nice","right","sure","gotcha","dude","yo","mate","cheers","props","guess","whatever","nah","nope","fine","alright"]
    neg = ["free","offer","win","winner","prize","cash","urgent","claim","ringtone","subscribe","subscription","chat now","call now","text now","txt now","discount","promo","bonus","credit","loan","txt stop","unsubscribe"]
    p = sum(1 for w in pos if re.search(r'\b' + w + r'\b', t))
    n = sum(1 for w in neg if w in t)
    if n > 0:
        return -1
    if p >= 2:
        return 0
    if p >= 1 and len(t) <= 45 and not re.search(r'\d', t):
        return 0
    return -1

def lf_spam_adult_invite_combo(text):
    import re
    t = text.lower()
    adult_words = ["sex","explicit","sexy","naked","horny","porn","cum","singles","dating","babe","videos","girls","boys"]
    adult_hits = sum(1 for w in adult_words if re.search(r'\b' + w + r'\b', t))
    if adult_hits == 0:
        return -1
    if re.search(r'(?:\b0\d{7,}\b|\b\d{5,}\b)', t):
        return 1
    if re.search(r'\b(chat now|call now|ring now|text now|txt now|sms now|choose|web|www|http|\.net|@|videos|singles|dating)\b', t):
        return 1
    if adult_hits >= 2 and re.search(r'\b(chat|call|ring|meet|come over|cum over|now)\b', t):
        return 1
    return -1

def lf_personal_query_ham(text):
    import re
    t = text.lower()
    if re.search(r'www|http|\.com|\.net|@|\b\d{4,}\b', t):
        return -1
    if re.search(r'\b(free|offer|win|winner|prize|cash|urgent|claim|ringtone|subscribe|unsubscribe|stop|sex|explicit|cum|porn|naked|chat now|call now|ring now|txt now|text now)\b', t):
        return -1
    if len(t) > 120:
        return -1
    words = set(re.findall(r"[a-z']+", t))
    pron = ["i'm","i'll","i've","you","your","we","my","me","us","our","u","ur","r"]
    chat = ["like","got","ok","time","just","what","when","where","how","doing","think","want","going","sure","alright","alrite"]
    phits = sum(1 for w in pron if w in words)
    chits = sum(1 for w in chat if w in words)
    if phits >= 2 and chits >= 1 and ("?" in t or "ok" in t):
        return 0
    if phits >= 1 and chits >= 2 and len(t) <= 80:
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_placeholder_convo_ham, lf_firstperson_plan_ham, lf_apology_personal_ham, lf_da_know_ham, lf_www_billing_spam, lf_warm_social_ham, lf_textspeak_warm_ham, lf_informal_future_ham, lf_media_promo_spam, lf_spam_premium_call_pattern, lf_casual_reaction_ham, lf_spam_adult_invite_combo, lf_personal_query_ham]
