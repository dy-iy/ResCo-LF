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



def lf_short_personal_ham(text):
    import re
    t = text.lower()
    if len(t) > 100:
        return -1
    spam_pat = r'(www|http|\.com|\.co\.uk|090\d{6,}|free|prize|win|claim|txt|text|reply|urgent|ringtone|stop|offer|cash|click|call now|call me now|chat)'
    if re.search(spam_pat, t):
        return -1
    ham_pat = r"\b(i'm|i am|you|we|my|me|got|know|ok|yeah|just|please|pls|can you|could you|should i|will you|are you)\b"
    if re.search(ham_pat, t):
        return 0
    return -1

def lf_personal_net_ham(text):
    import re
    t = text.lower()
    strong = ['i\'m', 'i am', 'ok', 'got', 'know', 'sorry', 'sory', 'love', 'pls', 'please', 'nvm', 'hella']
    weak = ['yeah', 'just', 'good', 'like', 'da', 'fine', 'sure', 'really', 'waiting', 'coming', 'meet', 'lunch', 'home', 'back', 'send']
    spam = ['www', 'http', 'free', 'prize', 'win', 'claim', 'txt', 'text', 'reply', 'call now', 'urgent', 'ringtone', '090', 'click', 'offer', 'cash', 'guaranteed', 'limited']
    h = 2 * sum(1 for w in strong if w in t) + sum(1 for w in weak if w in t)
    s = 2 * sum(1 for w in spam if w in t)
    if s == 0 and h >= 2 and len(t) <= 160:
        return 0
    return -1

def lf_promo_digit_spam(text):
    import re
    t = text.lower()
    if len(t) < 100:
        return -1
    if not re.search(r'\d{5,}', t):
        return -1
    promo = ['call', 'txt', 'text', 'reply', 'www', 'free', 'ringtone', 'chat', 'babe', 'cum', 'meet', 'billing', 'charge', 'choose', '090']
    if any(w in t for w in promo):
        return 1
    return -1

def lf_placeholder_ham(text):
    import re
    t = text.lower()
    if not re.search(r'&lt;|&gt;', t):
        return -1
    spam_terms = ['www', 'http', 'free', 'prize', 'win', 'claim', 'txt', 'text', 'reply', 'urgent', 'ringtone', 'stop', '090', 'call now', 'click']
    if any(w in t for w in spam_terms):
        return -1
    return 0

def lf_greeting_ham(text):
    import re
    t = text.lower()
    if not re.search(r'\b(good morning|good night|good day|good evening|dear)\b', t):
        return -1
    spam = ['www', 'http', 'free', 'prize', 'win', 'claim', 'txt', 'text', 'reply', 'urgent', 'ringtone', 'stop', 'offer', 'cash', 'click', '090']
    if any(w in t for w in spam):
        return -1
    return 0



def lf_informal_chat_ham(text):
    import re
    t = text.lower().replace("'", "")
    if re.search(r'(https?://|www\.|\.co\.uk|\.com\b)', t):
        return -1
    if re.search(r'\b(prize|winner|claim|subscription|ringtone|shortcode|txt)\b', t):
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    informal = re.findall(r'\b(lol|haha|ha|ya|yeah|wat|da|u|ur|ahh|omg|btw|gonna|wanna)\b', t)
    personal = re.search(r'\b(im|i am|ill|i will|dont|think|need|know|like)\b', t)
    if len(informal) >= 2 or (len(informal) >= 1 and personal):
        return 0
    return -1

def lf_premium_rate_spam(text):
    import re
    t = text.lower().replace("'", "")
    cost = re.search(r'(costs?\s*\d|p\s*/\s*min|per\s*min|billing\s*msg|subscription|charged|renewed|premium\s*(rate|msg|sms))', t)
    if not cost:
        return -1
    if re.search(r'\d{4,}', t) and re.search(r'\b(call|ring|text|txt|msg|reply|send|stop|subscription|billing)\b', t):
        return 1
    if re.search(r'\b(subscription|billing\s*msg)\b', t) and re.search(r'(www|\.co\.uk|\.com|renewed|charged|\d)', t):
        return 1
    return -1

def lf_ask_remember_ham(text):
    import re
    t = text.lower().replace("'", "")
    if re.search(r'(https?://|www\.|\d{5,})', t):
        return -1
    if re.search(r'\b(prize|winner|claim|subscription|ringtone|offer|urgent)\b', t):
        return -1
    if not re.search(r'\b(i|im|me|my|you|your|we|us|he|she|his|her|they|them)\b', t):
        return -1
    if re.search(r'\b(remember|ask|any luck|wasnt)\b', t):
        return 0
    return -1

def lf_lucky_url_spam(text):
    import re
    t = text.lower().replace("'", "")
    has_url = re.search(r'(https?://|www\.|\.co\.uk|\.com\b)', t)
    has_cta = re.search(r'\b(lucky|winner|win|prize|surprise|claim|selected|urgent|act now|log onto|draw|explicit|ringtone)\b', t)
    if has_url and has_cta:
        return 1
    if re.search(r'\b(lucky day|you have won|youve won|winner awaiting|surprise awaiting)\b', t) and re.search(r'[!?]', t):
        return 1
    return -1

def lf_apology_hope_ham(text):
    import re
    t = text.lower().replace("'", "")
    if re.search(r'(https?://|www\.|\bprize\b|\bwinner\b|\bclaim\b|\bsubscription\b|\bringtone\b|\boffer\b|\burgent\b)', t):
        return -1
    if re.search(r'\b(im|i am)\s+(sorry|done|free)\b', t):
        return 0
    if re.search(r'\b(i hope|hope your|hope you|take care|miss you|everything you want)\b', t):
        return 0
    if re.search(r'\bsorry\b', t) and not re.search(r'\d{4,}', t):
        return 0
    return -1



def lf_spam_adult_promo(text):
    import re
    t = text.lower()
    if re.search(r'\b(babe|babes|sexy|hot\s+girls?|singles|webcam|xxx|nude|dating|ringtone|ringtones|polyphonic|horny|adult)\b', t):
        if re.search(r'@|\.net|\.com|\breply\b|\btext\b|\btxt\b|\bsms\b|\bcall\b|\bfree\b|\bdownload\b|\bchoose\b|check\s+out|\bhotline\b|24/7', t):
            return SPAM
    return ABSTAIN

def lf_ham_relation_narrative(text):
    import re
    t = text.lower()
    if len(t) < 40 or len(t) > 500:
        return ABSTAIN
    if re.search(r'\d{3,}|https?://|www\.|@|\bfree\b|\bprize\b|\bwin\b|\boffer\b|\bringtone\b|\bclaim\b|\bvoucher\b|\bdiscount\b|\btext\s+\w+\s+to\b|\bsms\b', t):
        return ABSTAIN
    words = re.findall(r"[a-z']+", t)
    if len(words) < 8:
        return ABSTAIN
    first = any(w in ('i',"i'm","i've","i'd","i'll",'me','my','we','us','our') for w in words)
    second = any(w in ('you','your',"you're",'u','ur','she','he','her','him','they','them','we','us','friend','family','uncle','aunt','mom','dad') for w in words)
    if not (first and second):
        return ABSTAIN
    if not (',' in text or '.' in text or any(w in ('and','but','so','because','if','when','that','or') for w in words)):
        return ABSTAIN
    return HAM

def lf_ya_affirm_ham(text):
    import re
    t = text.strip().lower()
    if not t or len(t) > 90:
        return ABSTAIN
    if re.search(r'\d|https?://|www\.|\.com|@|\bfree\b|\bwin\b|\bprize\b|\boffer\b|\bringtone\b|\bclaim\b', t):
        return ABSTAIN
    if re.match(r'^(ya|yeah|yep|yup|oh|well|ok|okay|sure|alright)\b', t):
        words = re.findall(r"[a-z']+", t)
        if 1 <= len(words) <= 12:
            return HAM
    return ABSTAIN

def lf_ham_feel_vent(text):
    import re
    t = text.lower()
    if re.search(r'\d{3,}|https?://|www\.|@|\bfree\b|\bprize\b|\bwin\b|\boffer\b|\bringtone\b|\bcongrat', t):
        return ABSTAIN
    words = re.findall(r"[a-z']+", t)
    if len(words) < 3:
        return ABSTAIN
    emo = set(['feel','feels','felt','wish','alone','sorry','hate','love','miss','better','worse','bad','sad','hurt','crap','weird','balls','damn','sucks','suck','mad','upset','glad','hope','afraid','worried','lonely','garbage','worthless','stupid','idiot'])
    hits = sum(1 for w in words if w in emo)
    if hits >= 2 and any(w in ('i','me','my','we','us','you','u') for w in words):
        return HAM
    return ABSTAIN

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_short_personal_ham, lf_personal_net_ham, lf_promo_digit_spam, lf_placeholder_ham, lf_greeting_ham, lf_informal_chat_ham, lf_premium_rate_spam, lf_ask_remember_ham, lf_lucky_url_spam, lf_apology_hope_ham, lf_spam_adult_promo, lf_ham_relation_narrative, lf_ya_affirm_ham, lf_ham_feel_vent]
