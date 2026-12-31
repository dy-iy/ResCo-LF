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
    import re
    t = text.lower()
    if not re.search(r'\bfree\b', t):
        return -1
    if re.search(r'\b(?:am|are|is|be|been|you|u|r\s*u|once|now|when)\s+free\b', t):
        return -1
    promo = ('txt', 'text', 'sms', 'call', 'reply', 'send', 'ringtone', 'tone', 'wallpaper', 'offer', 'prize', 'gift', 'join', 'voucher', 'trial', 'wk')
    if not any(w in t for w in promo):
        return -1
    if re.search(r'\b\d{3,}\b|£|\$|per week|\bwk\b|1st|first|join|reply', t):
        return SPAM
    return -1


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
    if re.search(r'(https?://|www\.|\.co\.uk|\.com|call\s+\d{3,}|freemsg|prize|award|claim|winner|subscri|premium|opt\s+out|stop\s+\d|account\s+statement|identifier|expires|points|billing|charged|cash|balance|ppm|per\s*msg|chat\s+now|service\s+message|go\s+to\s*:?\s*\d{4,}|tone\s+on|admirer|calls\?)', t):
        return -1
    if re.search(r'\b\d{5,}\b', t):
        return -1
    if len(t) > 160:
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



def lf_ham_lex_balance(text):
    import re
    t = text.lower()
    if len(t) > 150:
        return -1
    ham_words = ['just','like','got','know','doing','come','ok','yes','yeah','dude','think','guess','want','need','could','would','should','really','pretty','good','fine','great','cool','thanks','thank','lol','haha','gud','da','wat','ur','pls','dont','cant','im','ive']
    spam_words = ['free','win','prize','offer','call','txt','text','ring','subscribe','stop','cash','claim','bonus','voucher','discount','sale','buy','order','click','www','com','net','babe','sex','videos','chat','tone','tones','mobile','sms']
    ham_hits = sum(1 for w in ham_words if re.search(r'\b' + w + r'\b', t))
    spam_hits = sum(1 for w in spam_words if re.search(r'\b' + w + r'\b', t))
    if spam_hits > 0:
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    if ham_hits >= 1 and len(t.split()) <= 12:
        return 0
    return -1

def lf_spam_adult_premium_web(text):
    import re
    t = text.lower()
    if len(t) < 20:
        return -1
    adult = re.search(r'\b(sex|sexy|babe|babes|porn|explicit|horny|chat|dating|girls|girl|videos|cam|cams)\b', t)
    web = re.search(r'(www\.|\.com|\.net|http|@\s*sms|wap\s+to)', t)
    premium = re.search(r'(\b\d{5,}\b|ring\s+\d|txt\s+\d|text\s+\w+\s+to\s+\d|call\s+me\s+now|costs?\s+\d|/\s*min|per\s+min|\bprem\b)', t)
    if adult and (web or premium):
        return 1
    if web and re.search(r'(check\s+out|read\s+all|waiting\s+for\s+your\s+opinions|be\s+your\s+friend|choose\s+your|videos|join)', t):
        return 1
    return -1

def lf_ham_casual_question(text):
    import re
    t = text.lower().strip()
    if not t or '?' not in t:
        return -1
    if len(t) > 130:
        return -1
    if re.search(r'(www\.|\.com|http|txt|call\s+now|ring\s+\d|free\b|prize|win\b|cash|offer|subscribe|stop\b|babe|sex|videos|wap)', t):
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    casual = re.findall(r'\b(just|like|got|know|doing|come|wat|what|da|ok|yes|yeah|dude|sux|guess|pick|need|think|could|would|want|freezing|torture)\b', t)
    if len(casual) >= 1:
        return 0
    return -1

def lf_ham_personal_phone_message(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}', t) or re.search(r'(www\.|\.com|http)', t):
        return -1
    if re.search(r'(pick\s+up\s+(her|his|ur|your|the)?\s*phone|pick\s+the\s+phone|pick\s+up\s+phone|can.?t\s+pick|send\s+a\s+message|send\s+me\s+a\s+message|text\s+me|text\s+back|call\s+me\s+back)', t):
        if re.search(r'(babe|sex|chat|now\s+on|ring\s+\d|txt\s+\d|www|\.com|free|prize|win)', t):
            return -1
        return 0
    return -1



def lf_spam_disclosure_footer(text):
    t = text.lower()
    import re
    phrases = ("brought to you by", "sponsored by", "to unsubscribe", "is not connected to", "terms and conditions", "opt out", "opt-out")
    for p in phrases:
        if p in t:
            return 1
    if re.search(r"\bltd\.?\b", t) and any(k in t for k in ("message", "sms", "text")):
        return 1
    return -1

def lf_ham_plan_arrangement(text):
    t = text.lower()
    import re
    black = ("http", "www", ".com", "prize", "winner", "claim", "unsubscribe", "call now", "guaranteed", "loan", "credit", "cash", "money", "income", "earn", "txt ", "shortcode")
    if any(k in t for k in black):
        return -1
    if re.search(r"\d{5,}", t):
        return -1
    day = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday", "tonight", "tomorrow", "today", "morning", "afternoon", "evening", "night", "weekend", "next week", "this week", "later", "time to")
    plan = ("make it", "make ", "meet", "see you", "come over", "come round", "available", "free", "convenience", "arrange", "sort out", "catch up", "visit", "pick you", "drop", "plans", "plan", "come", "go ")
    if any(d in t for d in day) and any(p in t for p in plan):
        return 0
    return -1

def lf_ham_abbrev_informal(text):
    t = text.lower()
    import re
    black = ("http", "www", ".com", "claim", "prize", "winner", "unsubscribe", "call now", "txt stop", "text stop", "shortcode", "guaranteed", "loan", "credit")
    if any(k in t for k in black):
        return -1
    if "free" in t and any(k in t for k in ("txt", "text", "call", "entry", "gift", "ringtone", "claim")):
        return -1
    if re.search(r"\b09\d{8,}\b", t):
        return -1
    if re.search(r"\d+\s*(?:ppm|p/min|/min|per\s*min)", t):
        return -1
    if any(k in t for k in ("prem rate", "premium rate", "subscription", "stopsms", "txt stop", "text stop", "shortcode", "po box", "pobox")):
        return -1
    tokens = re.findall(r"[a-z0-9']+", t)
    abbr = {"u", "ur", "im", "ive", "dont", "cant", "wont", "waz", "gona", "gonna", "jst", "hv", "abt", "cud", "pls", "thx", "lol", "haha", "aight", "ya", "tat", "2gthr", "bt", "dat", "dis", "frm", "wat", "wen", "nite", "ni8", "b4", "gr8", "luv", "msgs", "tmrw", "tomo", "cya", "bday", "coz", "cos", "thru", "tho", "yup", "yep", "hmm", "ahh", "ohh", "dun", "didnt", "doesnt", "couldnt", "wouldnt"}
    hits = 0
    seen = set()
    for w in tokens:
        if w in abbr and w not in seen:
            seen.add(w)
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_ham_emotion_personal(text):
    t = text.lower()
    black = ("http", "www", ".com", "prize", "winner", "claim", "unsubscribe", "call now", "guaranteed", "loan", "credit", "cash", "offer", "txt ", "shortcode", "free entry", "free gift", "dear friend", "dear customer", "dear sir", "dear madam")
    if any(k in t for k in black):
        return -1
    emo = ("love", "miss", "sorry", "happy", "sad", "angry", "upset", "worry", "worried", "care", "heart", "friend", "friends", "family", "mum", "mom", "dad", "home", "bored", "tired", "excited", "scared", "afraid", "glad", "pleased", "hug", "hugs", "kiss", "feel", "feels", "feeling", "thought")
    hits = 0
    for e in emo:
        if e in t:
            hits += 1
    if hits >= 2 and any(p in t for p in (" i ", "i'm", " my ", " me ", " we ", "our")):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_ham_personal_convo, lf_spam_premium_shortcode, lf_spam_link_promo, lf_ham_placeholder, lf_ok_ack, lf_spam_long_numeric_call, lf_ham_casual_short, lf_spam_account_billing, lf_ham_chat_markers, lf_ham_everyday_activity, lf_ham_lex_balance, lf_spam_adult_premium_web, lf_ham_casual_question, lf_ham_personal_phone_message, lf_spam_disclosure_footer, lf_ham_plan_arrangement, lf_ham_abbrev_informal, lf_ham_emotion_personal]
