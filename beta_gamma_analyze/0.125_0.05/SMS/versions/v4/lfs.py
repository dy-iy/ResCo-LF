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



def lf_casual_lex_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|https?://|\.com|\.uk|\.net|\b\d{5,}\b', t):
        return -1
    spam_words = ["free","prize","winner","won","claim","ringtone","urgent","offer","billing","charged","txt","sms","reply","stop","shortcode","voucher","discount","selected","guaranteed","call now","text now"]
    for w in spam_words:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            return -1
    ham_words = ["i'm","i am","im","just","gonna","gotta","ok","okay","got","da","like","know","knows","yeah","yep","sorry","sory","pls","please","awesome","nvm","ish","happening","checking","meeting","lunch","home","tonight","tomorrow","good","love"]
    score = 0
    for w in ham_words:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            score += 1
    if score >= 2:
        return 0
    return -1

def lf_ph_placeholder_ham(text):
    import re
    t = text.lower()
    if not re.search(r'&lt;#&gt;|<#\d*>|&lt;\d+&gt;', t):
        return -1
    if re.search(r'www\.|https?://|\.com|\.uk|\.net|\b\d{5,}\b|\b(free|prize|winner|won|claim|ringtone|urgent|offer|billing|charged|txt|sms|reply|stop|call now|text now|shortcode|voucher|discount)\b', t):
        return -1
    return 0

def lf_warm_greeting_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|https?://|\.com|\.uk|\.net|\b\d{5,}\b', t):
        return -1
    if re.search(r'\b(free|prize|winner|won|claim|ringtone|urgent|offer|billing|charged|txt|sms|reply|stop|shortcode|voucher|discount|dear|selected|guaranteed|call|text)\b', t):
        return -1
    if re.search(r'\b(good morning|good night|good afternoon|good evening|how are you|how r u|hope you|take care|miss you|see you soon|have a nice|have a good|sweet dreams|sleep well|good luck|love you|happy birthday|good day)\b', t):
        return 0
    return -1

def lf_first_person_no_promo_ham(text):
    import re
    t = text.lower()
    if len(t) > 220:
        return -1
    if re.search(r'www\.|https?://|\.com|\.uk|\.net|\b\d{5,}\b', t):
        return -1
    if re.search(r'\b(free|prize|winner|won|claim|ringtone|urgent|offer|billing|charged|txt|sms|reply|stop|shortcode|voucher|discount|selected|guaranteed)\b', t):
        return -1
    if not re.search(r"\b(i'm|i am|im|i'll|i will|we're|we are|we'll|let's|gonna|gotta)\b", t):
        return -1
    if not re.search(r'\b(meeting|met|sorry|sory|checking|happening|home|lunch|dinner|tonight|tomorrow|back|open|eldest|know|knows|da)\b', t):
        return -1
    return 0

def lf_know_particle_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|https?://|\.com|\.uk|\.net|\b\d{5,}\b', t):
        return -1
    if re.search(r'\b(free|prize|winner|won|claim|ringtone|urgent|offer|billing|charged|txt|sms|reply|stop|shortcode|voucher|discount|selected|guaranteed|call now|text now)\b', t):
        return -1
    if not re.search(r'\b(know|knows|known|let me know|let know)\b', t):
        return -1
    if not re.search(r'\b(pls|please|da|awesome|eldest|lunch|menu|back|open|sure|ok|okay|yeah|cool|fine)\b', t):
        return -1
    return 0



def lf_bulk_billing_spam(text):
    import re
    t = text.lower()
    strong = r'brought to you by|not connected to|billing msg|automated (?:message|system)|bulk (?:sms|msg|message)|reply\s+go\s+to|go to this message|ringtone|renewed and (?:you )?have been charged|you have been charged|msg\s*:?\s*reply|calls?\W*\d\s*/\s*min|per\s*min'
    if re.search(strong, t):
        return 1
    return -1

def lf_discourse_slang_ham(text):
    import re
    t = text.lower()
    promo = r'www\.|https?://|\.co\.uk|\.com|090\d|\b\d{4,}\b|billing|ringtone|charged|prize|winner|urgent|claim|txt\b|sms\b|reply\s+(?:stop|go)'
    if re.search(promo, t):
        return -1
    tokens = re.findall(r'[a-z]+', t)
    cues = {'ok','okay','got','get','im','like','dont','lor','day','think','oh','lol','just','yeah','ya','nah','wat','gonna','thx','thanx','nite','cant','ill','ive','hmm','ahh','well','actually','anyway','though','guess','maybe','probably','really','came'}
    hits = sum(1 for tok in tokens if tok in cues)
    if hits >= 2:
        return 0
    return -1

def lf_personal_question_ham(text):
    import re
    t = text.lower().strip()
    q = r'\b(?:did|do|does|are|were|was|have|has|will|can|could|would)\s+(?:you|u|ya|we|they|he|she|it)\b|\b(?:when|where|what|which|who|how)\s+(?:did|do|does|are|is|was|were|have|will|can|should)\b'
    if not re.search(q, t):
        return -1
    promo = r'www\.|https?://|\.co\.uk|\.com|090\d|\b\d{4,}\b|billing|ringtone|charged|prize|winner|cash|urgent|claim|txt\b|text\s+\w+\s+to\b'
    if re.search(promo, t):
        return -1
    if len(t.split()) <= 25:
        return 0
    return -1

def lf_url_commercial_spam(text):
    import re
    t = text.lower()
    if not re.search(r'www\.|https?://|\.co\.uk|\.com|\.net', t):
        return -1
    if re.search(r'choose|renew|charged|billing|ringtone|chat|call now|text now|claim|prize|cash|urgent|win\b|offer|msg', t) or re.search(r'\b\d{4,}\b', t):
        return 1
    return -1

def lf_laughter_interject_ham(text):
    import re
    t = text.lower()
    laugh = r'(?:ha){2,}|hah|ahh+|aah+|l+o+l+|lmao|rofl|=d|hehe|hmm+|whoa|oops|ooh|biatch|crap|poo\b'
    if not re.search(laugh, t):
        return -1
    promo = r'www\.|https?://|\.co\.uk|\.com|090\d|\b\d{5,}\b|billing|ringtone|charged|prize|winner|cash|urgent|claim|txt\b'
    if re.search(promo, t):
        return -1
    return 0

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_casual_lex_ham, lf_ph_placeholder_ham, lf_warm_greeting_ham, lf_first_person_no_promo_ham, lf_know_particle_ham, lf_bulk_billing_spam, lf_discourse_slang_ham, lf_personal_question_ham, lf_url_commercial_spam, lf_laughter_interject_ham]
