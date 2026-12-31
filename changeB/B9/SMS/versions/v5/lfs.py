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



def lf_ham_short_personal_note(text):
    import re
    t = text.strip().lower()
    if len(t) < 6 or len(t) > 110:
        return -1
    if re.search(r"(www|http|\.com|\.co\.uk|\b\d{4,}\b|£|\$|txt\b|prize|winner|claim|offer|ringtone|urgent)", t):
        return -1
    if re.search(r"\b(i'm|im|i am|i'll|ill|my|me|you|we|our|your|u)\b", t) and re.search(r"\b(ok|okay|yeah|yes|no|sure|sorry|thanks|thank|love|got|know|come|coming|going|gonna|see|meet|here|there|tonight|tomorrow|later|wait|just|still)\b", t):
        return 0
    return -1

def lf_ham_placeholder_redacted(text):
    import re
    t = text.lower()
    if "&lt;#&gt;" not in t and "lt gt" not in t and "&#" not in t:
        return -1
    if re.search(r"(www|http|\.com|\.co\.uk|£|\b\d{5,}\b|txt\b|prize|winner|claim|ringtone|per min)", t):
        return -1
    return 0

def lf_ham_chat_lexicon(text):
    import re
    t = text.lower()
    for s in ["www", "http", ".co.uk", ".com", "ringtone", "prize", "winner", "claim", "urgent", "per min", "txt ", "chat now", "£"]:
        if s in t:
            return -1
    words = set(re.findall(r"[a-z']+", t))
    if len(words) < 2 or len(words) > 22:
        return -1
    ham_words = {"ok", "okay", "yeah", "yep", "sorry", "love", "know", "like", "got", "thanks", "thank", "sure", "cool", "fine", "great", "nice", "see", "tomorrow", "tonight", "later", "da", "oh", "hey", "hi", "lol", "haha", "yes", "come", "wait", "still", "going"}
    score = 0
    for w in ham_words:
        if w in words:
            score += 1
    if score >= 2:
        return 0
    return -1

def lf_ham_affection_apology(text):
    import re
    t = text.lower()
    if re.search(r"(http|www|\.com|\.co\.uk|£|\b\d{5,}\b|txt\b|chat now|calls|prize|winner|claim|ringtone|urgent)", t):
        return -1
    if len(t) > 140:
        return -1
    words = ("sorry", "apolog", "take care", "miss you", "miss u", "love you", "love u", "luv u", "hugs", "xoxo", "thx", "thank you", "thanks", "best wishes", "frm heart", "from the heart", "how are you", "hope you", "get well", "good luck", "congratulations", "congrats")
    hits = 0
    for w in words:
        if w in t:
            hits += 1
    if hits >= 1:
        return 0
    return -1

def lf_spam_charge_notice(text):
    import re
    t = text.lower()
    score = 0
    if re.search(r"(charged|renewed|billing|per min|per week|per month|pence|unlimited|roaming|invoice)", t):
        score += 1
    if re.search(r"(www|\.co\.uk|\.com|\buk\b|msg\b|sms\b|txt\b|dial|hotline|service)", t):
        score += 1
    if re.search(r"(\b\d{5,}\b|\d+\.\d{2}|\b\d+\s?(p|pence|min|mins)\b)", t):
        score += 1
    if re.search(r"(ringtone|tones|wallpaper|poly|chat|reply|text)", t):
        score += 1
    if score >= 3:
        return 1
    return -1



def lf_ham_smalltalk_lexicon(text):
    import re
    t = text.lower().strip()
    if len(t) < 8 or len(t) > 300:
        return ABSTAIN
    if re.search(r'www|http|\.com|\.net|\d{5,}', t):
        return ABSTAIN
    ham_pat = r'\b(good morning|good evening|good night|good afternoon|how are you|hope you|take care|see you|best wishes|thank you|thanks|happy|nice|lovely|great|good|smile|cheers|enjoy|beautiful|sweet|dear|love|miss you|lol|haha|dont|just|like|ok|gud|lor)\b'
    spam_pat = r'\b(free|prize|claim|winner|offer|discount|call now|text now|txt|text|urgent|cash|loan|ringtone|selected|award|reward|bonus|lottery|subscription|adult|chat now|reply stop|opt out|customer|msg|reply)\b'
    if re.search(spam_pat, t):
        return ABSTAIN
    if not re.search(ham_pat, t):
        return ABSTAIN
    return HAM

def lf_spam_premium_chatline(text):
    import re
    t = text.lower().strip()
    if not re.search(r'\d{8,}', t):
        return ABSTAIN
    hits = 0
    for w in ['chat', 'wanna', 'cum', 'babe', 'luv', '2nite', '2moro', 'xx', 'calls', '/min', '1/min', 'txt', 'text', 'meet', 'alone']:
        if w in t:
            hits += 1
    if hits >= 2:
        return SPAM
    return ABSTAIN

def lf_ham_social_event_chat(text):
    import re
    t = text.lower().strip()
    if len(t) < 6 or len(t) > 220:
        return ABSTAIN
    if re.search(r'www|http|\.com|\.net|\d{5,}', t):
        return ABSTAIN
    if re.search(r'\b(free|prize|claim|winner|urgent|txt|subscribe|offer|cash|ringtone|adult|chat now|call now|reply stop|selected|text|msg)\b', t):
        return ABSTAIN
    if re.search(r'\b(dude|yo|mate|buddy|fella|guess who|arrested|party|pub|drink|drinks|lunch|dinner|movie|cinema|catch up|how was|wassup|whats up|haha|lol|cheers|see you|meeting|meet|football|game)\b', t):
        return HAM
    return ABSTAIN

def lf_ham_first_person_narrative(text):
    import re
    t = text.lower().strip()
    if len(t) < 15 or len(t) > 260:
        return ABSTAIN
    if re.search(r'www|http|\.com|\.net|\d{5,}', t):
        return ABSTAIN
    if re.search(r'\b(free|prize|claim|winner|won|urgent|txt|subscribe|reply|ringtone|offer|cash)\b', t):
        return ABSTAIN
    if not re.search(r"\b(i'm|im|i've|i am|i was|i just|i got|i dont|i don't|my|me)\b", t):
        return ABSTAIN
    if re.search(r"\b(i'm|im|i've|i just|i got|i think|i dont|i don't|sorry|hope|think|feel|thought|like|please|thanks|ok|okay|got|just|lor|da|gud)\b", t) or '?' in t or '!' in t:
        return HAM
    return ABSTAIN

def lf_ham_reflective_feeling(text):
    import re
    t = text.lower().strip()
    if len(t) < 20 or len(t) > 300:
        return ABSTAIN
    if re.search(r'www|http|\.com|\.net|\d{5,}', t):
        return ABSTAIN
    if re.search(r'\b(free|prize|claim|winner|urgent|txt|subscribe|offer|cash|ringtone|call now|reply|text|msg|chat now)\b', t):
        return ABSTAIN
    if not re.search(r"\b(i'm|im|i've|i am|i was|i think|i thought|i feel|i hope|i wish|i just|i got|my)\b", t):
        return ABSTAIN
    if re.search(r'\b(sorry|hope|feel|feeling|thought|think|wish|miss|stressed|depressed|worried|tired|hurt|sad|happy|trying|tried|late|watching|talk|listen|understand|guess|remember|promise|told|said|please)\b', t):
        return HAM
    return ABSTAIN



def lf_ham_personal_narrative_balance(text):
    import re
    t = text.lower()
    if len(t) < 25:
        return -1
    if re.search(r'https?://|www\\.|\\.com|\\.net|\\.org|@\\s*\\w+|\\b\\d{5,}\\b', t):
        return -1
    neg = ['prize', 'winner', 'cash', 'claim', 'urgent', 'ringtone', 'voucher', 'subscribe', 'unsubscribe', 'free', 'offer', 'lucky', 'holiday', 'bonus', 'txt stop', 'text stop', 'reply stop', 'babe', 'videos', 'click', 'win ']
    for w in neg:
        if w in t:
            return -1
    pos = ['sorry', 'home', 'time', 'life', 'girl', 'friend', 'family', 'mom', 'mum', 'dad', 'work', 'sleep', 'eat', 'dinner', 'love', 'miss', 'happy', 'tired', 'sick', 'watching', 'movie', 'music', 'fun', 'weekend', 'tomorrow', 'later', 'probably', 'maybe', 'think', 'feel', 'want', 'need', 'bed', 'recovery', 'call', 'phone', 'message', 'come', 'got', 'tell', 'ask']
    hits = 0
    for w in pos:
        if w in t:
            hits += 1
    if hits >= 3:
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_ham_short_personal_note, lf_ham_placeholder_redacted, lf_ham_chat_lexicon, lf_ham_affection_apology, lf_spam_charge_notice, lf_ham_smalltalk_lexicon, lf_spam_premium_chatline, lf_ham_social_event_chat, lf_ham_first_person_narrative, lf_ham_reflective_feeling, lf_ham_personal_narrative_balance]
