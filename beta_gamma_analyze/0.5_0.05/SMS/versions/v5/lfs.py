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



def lf_casual_ack_ham(text):
    import re
    t = text.lower()
    if len(text) > 100:
        return ABSTAIN
    if any(s in t for s in ['www', 'http', '.com', '.co.uk', '090', 'free', 'win', 'prize', 'claim', 'urgent', 'txt', 'ringtone']):
        return ABSTAIN
    if re.search(r'\b(ok|okay|yeah|yep|got|da|alright|sure|thanks|thanx|please)\b', t):
        return HAM
    return ABSTAIN

def lf_billing_msg_spam(text):
    t = text.lower()
    if any(x in t for x in ['brought to you by', 'billing msg', 'not connected to', 'msg service', 'service msg']):
        return SPAM
    if 'charged' in t and any(x in t for x in ['msg', 'sms', 'service', 'text']):
        return SPAM
    return ABSTAIN

def lf_placeholder_num_ham(text):
    t = text.lower()
    if '&lt;#&gt;' in t or ('&lt;' in t and '&gt;' in t):
        if any(x in t for x in ['www', 'http', 'free', 'win', 'prize', 'claim', '090', 'txt', 'ringtone']):
            return ABSTAIN
        return HAM
    return ABSTAIN

def lf_first_person_casual_ham(text):
    import re
    t = text.lower()
    if len(text) > 160:
        return ABSTAIN
    spam_cues = ['www', 'http', '090', 'free', 'prize', 'win', 'claim', 'ringtone', 'shortcode', 'chat now', 'call me now', 'cum over', 'babe', 'u wanna']
    if any(s in t for s in spam_cues):
        return ABSTAIN
    if re.search(r'\b(i\'m|im|i am|i\'ll|ill|i\'ve|ive|i was|we still on|my|me)\b', t) and re.search(r'\b(just|like|know|sorry|love|good|ok|yeah|da|tomorrow|meeting|lunch|home|back|mom|dad|friend|checking|happening|area)\b', t):
        return HAM
    return ABSTAIN

def lf_personal_routine_ham(text):
    import re
    t = text.lower()
    if any(s in t for s in ['www', 'http', '.com', '090', 'free', 'win', 'prize', 'claim', 'urgent', 'ringtone', 'txt now', 'call now']):
        return ABSTAIN
    if re.search(r'\b(good morning|good night|good day|how are you|what\'s up|see you|on my way|be there|coming upstairs|let me know|take care)\b', t):
        return HAM
    return ABSTAIN



def lf_adult_premium_spam(text):
    import re
    t = text.lower()
    explicit = re.search(r'\b(sex|sexy|explicit|horny|naked|xxx|cum|videos)\b', t)
    babe = re.search(r'\b(babe|babes)\b', t)
    if not explicit and not babe:
        return -1
    if explicit and re.search(r'(\b0\d{9,}\b|\b\d+\s*p\s*/\s*min|/\s*min\b|\bper\s*min\b|\bcalls?\b|\bwww\.|\bhttps?://|\.com|\.net|\bsms\.|\bring\b|\bchat now\b)', t):
        return 1
    if babe and re.search(r'(\b0\d{9,}\b|/\s*min\b|\bper\s*min\b|\bwww\.|\bhttps?://|\.com|\.net|\bcalls?\b)', t):
        return 1
    return -1

def lf_casual_negation_ham(text):
    import re
    t = text.lower()
    if len(t) < 8 or len(t) > 220:
        return -1
    if re.search(r'https?://|www\.|\.com|\.net|\bfree\b|\bwin\b|\bprize\b|\boffer\b|\bringtone\b|\bcash\b|\btext stop\b|\breply stop\b|\b\d{5,}\b|\bcall now\b', t):
        return -1
    if not re.search(r'\b(dont|don.t|doesn.t|didn.t|can.t|cant|won.t|wont|gonna|wanna|just|like|know|think|maybe|probably)\b', t):
        return -1
    if re.search(r'\b(i.m|im|i am|i just|i dont|i don.t|i know|i think|you know|you dont|you don.t|you.re|youre|we.re|were)\b', t):
        return 0
    return -1

def lf_ya_short_affirm_ham(text):
    import re
    t = text.strip().lower()
    if len(t) > 90:
        return -1
    if re.search(r'\d|https?://|www\.|\.com|\.net|\bfree\b|\bwin\b|\bprize\b|\boffer\b|\btext\b|\bringtone\b|\bcash\b|\bsms\b|\bcall now\b|\bmin\b', t):
        return -1
    if re.match(r'^(ya|yes|yeah|yep|yup|ok|okay|sure|right|alright|k)\b', t):
        return 0
    if re.search(r'\b(be ready|ready on|ready at|ready for)\b', t) and not re.search(r'\b(call|text|reply|ring)\b', t):
        return 0
    return -1

def lf_personal_emotion_ham(text):
    import re
    t = text.lower()
    if len(t) < 12 or len(t) > 260:
        return -1
    if re.search(r'https?://|www\.|\.com|\.net|\bfree\b|\bwin\b|\bprize\b|\boffer\b|\bringtone\b|\bcash\b|\btext stop\b|\breply stop\b|\b\d{5,}\b|\b\d+\s*p\s*/\s*min|\bcall now\b', t):
        return -1
    if not re.search(r'\b(i.m|i am|im|i feel|i felt|my|me|i)\b', t):
        return -1
    if not re.search(r'\b(sorry|hope|love|happy|sad|miss|worried|scared|tired|stressed|depressed|hurt|angry|upset|glad|excited|nervous|lonely|better|awful|rough|cry|crying|smile|laughing)\b', t):
        return -1
    if re.search(r'\b(you|your|we|our|he|she|they|mom|dad|family|friend|sis|bro)\b', t):
        return 0
    return -1



def lf_informal_laughter_ham(text):
    import re
    t = text.lower()
    if re.search(r"(www\.|http|\.com\b|\.co\.uk|\bringtone\b|\bprize\b|\bcash\b|\bclaim\b|\bwinner\b|\burgent\b|\bpremium\b)", t):
        return -1
    if re.search(r"(lol|lmao|rofl|haha+|hehe+|loo+l\b|:\)|:d\b|\*grins?\*|\bahh+)", t):
        return 0
    return -1

def lf_promo_density_spam(text):
    import re
    t = text.lower()
    pats = [r"\bfree\b", r"\bwin\b", r"\bwon\b", r"\bprize\b", r"\bcash\b", r"\bclaim\b", r"\burgent\b", r"\boffer\b", r"\bdiscount\b", r"\bguaranteed\b", r"\bringtone\b", r"\bwallpaper\b", r"\bhoroscope\b", r"\bunsubscribe\b", r"\bstop\s+to\b", r"\bcall now\b", r"\breply now\b", r"\bact now\b", r"\blimited time\b", r"\bwinner\b", r"\blucky\b", r"\bcongratulations\b", r"\bcomplimentary\b", r"\bexclusive\b", r"\bspecial offer\b", r"\btext\s+\w+\s+to\b", r"\banswer\s+now\b"]
    score = 0
    for p in pats:
        if re.search(p, t):
            score += 1
    if re.search(r"(http|www\.|\.com\b|\.co\.uk)", t):
        score += 1
    if re.search(r"\d{5,}", t):
        score += 1
    if re.search(r"[a-z]", t) and score >= 3:
        return 1
    return -1

def lf_personal_narrative_ham(text):
    import re
    t = text.lower()
    if re.search(r"(www\.|http|\.com\b|\.co\.uk|\bringtone\b|\bclaim\b|\bprize\b|\bcash\b|\bwinner\b|\burgent\b)", t):
        return -1
    if re.search(r"\d{5,}", t) and re.search(r"\b(free|win|won|offer|deal|discount)\b", t):
        return -1
    m = 0
    if re.search(r"\bi\b|\bi'?m\b|\bi'?ve\b|\bi'?ll\b|\bi'?d\b", t):
        m += 1
    if re.search(r"\b(feel|feeling|felt|sorry|upset|mad|happy|miss|love|hate|worry|wish|hope|thought|think|know|remember)\b", t):
        m += 1
    if re.search(r"\b(you|u|ur|your|ya)\b", t):
        m += 1
    if re.search(r"\b(just|really|actually|so|very|too)\b", t):
        m += 1
    if len(t) >= 35:
        m += 1
    if m >= 4:
        return 0
    return -1

def lf_apology_plan_ham(text):
    import re
    t = text.lower()
    if re.search(r"(www\.|http|\.com\b|\.co\.uk|\bringtone\b|\bprize\b|\bclaim\b|\bcash\b|\bwinner\b|\bpremium\b)", t):
        return -1
    if re.search(r"\b(sorry|cant|can't|cannot|apologis\w*|apologiz\w*|won't be able)\b", t) and re.search(r"\b(call|meet|meeting|come|coming|tomorrow|tonight|friday|monday|week|later|until|til|time|late|busy|work|pick)\b", t):
        return 0
    if re.search(r"\b(give me til|get back to you|will call|i'll call|see you|on my way|running late|catch you later)\b", t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_casual_ack_ham, lf_billing_msg_spam, lf_placeholder_num_ham, lf_first_person_casual_ham, lf_personal_routine_ham, lf_adult_premium_spam, lf_casual_negation_ham, lf_ya_short_affirm_ham, lf_personal_emotion_ham, lf_informal_laughter_ham, lf_promo_density_spam, lf_personal_narrative_ham, lf_apology_plan_ham]
