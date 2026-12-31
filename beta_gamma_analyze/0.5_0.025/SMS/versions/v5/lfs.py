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



def lf_low_signal_ham(text):
    import re
    t = text.lower()
    if len(t) > 80:
        return -1
    if re.search(r'\d', t):
        return -1
    if "www" in t or "http" in t or "@" in t:
        return -1
    bad = ["free", "win", "prize", "claim", "cash", "offer", "urgent", "ringtone", "stop", "call", "text", "reply", "txt", "sms"]
    for w in bad:
        if w in t:
            return -1
    cues = ["ok", "okay", "got", "know", "let know", "pls", "please", "da", "i'm", "yeah", "yes", "sorry", "good", "like", "just", "thanks", "thank you", "fine"]
    for c in cues:
        if c in t:
            return 0
    return -1

def lf_billing_ringtone_spam(text):
    t = text.lower()
    if len(t) > 220:
        return -1
    strong = ["billing msg", "ringtone", "brought to you by", "charged", "renewed", "txt stop", "stop to", "text stop", "co.uk", "www."]
    weak = ["reply", "sms", "msg", "call", "choose", "free", "mobile", "ltd"]
    s_hit = 0
    for w in strong:
        if w in t:
            s_hit += 1
    if s_hit == 0:
        return -1
    w_hit = 0
    for w in weak:
        if w in t:
            w_hit += 1
    if s_hit + w_hit >= 2 and (w_hit >= 1 or s_hit >= 2):
        return 1
    return -1

def lf_entity_placeholder_ham(text):
    if "&lt;#&gt;" in text or ("&lt;" in text and "&gt;" in text):
        low = text.lower()
        if "www." in low or "http" in low or "txt stop" in low or "ringtone" in low:
            return -1
        return 0
    return -1

def lf_personal_chit_ham(text):
    import re
    t = text.lower()
    if len(t) > 110:
        return -1
    if re.search(r'\d{5,}', t) or "www." in t or "http" in t or " co.uk" in t:
        return -1
    bad = ["free", "win", "prize", "claim", "ringtone", "txt stop", "text stop", "charged", "offer", "urgent", "call me on", "sms", "reply"]
    for w in bad:
        if w in t:
            return -1
    markers = ["i'm", "i am", "i'll", "gonna", "wanna", "we're", "my ", "me ", "just", "happening", "want", "know", "sorry", "love", "like", "yo"]
    hits = 0
    for m in markers:
        if m in t:
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_greeting_goodwill_ham(text):
    import re
    t = text.lower()
    if len(t) > 140:
        return -1
    if re.search(r'\d{5,}', t) or "www." in t or "http" in t:
        return -1
    bad = ["free", "win", "won", "prize", "claim", "cash", "ringtone", "charged", "urgent", "txt stop", "text stop", "reply stop", "offer"]
    for w in bad:
        if w in t:
            return -1
    good = ["good morning", "good night", "good day", "how are you", "hope you", "take care", "see you", "miss you", "best wishes", "have a nice", "have a good", "good luck", "dear"]
    for g in good:
        if g in t:
            return 0
    return -1



def lf_premium_sexual_number_spam(text):
    import re
    t = text.lower()
    if not re.search(r'\d{8,}', t):
        return -1
    sexual = ['sex', 'chat', 'babe', 'luv', 'cum', 'horny', 'hot', 'explicit', 'adult', 'singles', 'dating', 'meet', 'wanna', 'alone', 'phone', 'ring']
    hits = 0
    for w in sexual:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 1 and re.search(r'\b(now|min|rate|ring|call|chat|meet)\b', t):
        return 1
    return -1

def lf_personal_affection_balance_ham(text):
    import re
    t = text.lower()
    if not t.strip():
        return -1
    spam_cues = ['free', 'win', 'won', 'prize', 'cash', 'txt', 'text', 'sms', 'www', 'http', '.com', 'offer', 'claim', 'urgent', 'sex', 'chat', 'babe', 'luv', 'min', 'rate', 'voucher', 'discount', 'promo', 'bonus', 'msg', 'ring', 'subscribe', 'premium', 'prem']
    if any(s in t for s in spam_cues):
        return -1
    pos_words = ['love', 'miss', 'happy', 'glad', 'sorry', 'hope', 'wish', 'feel', 'better', 'care', 'heart', 'hug', 'kiss', 'smile', 'thank', 'thanks', 'sure', 'ok', 'good', 'great', 'night', 'day', 'friend', 'family', 'home', 'alone']
    hits = 0
    for w in pos_words:
        if re.search(r'\b' + w + r'\b', t):
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_status_plan_ham(text):
    import re
    t = text.lower()
    if re.search(r'\d', t):
        return -1
    if any(s in t for s in ['http', 'www', '.com', 'sms', 'txt', 'msg', 'win', 'prize', 'cash', 'offer', 'claim', 'ring', 'call now', 'prem', 'rate', 'subscribe', 'voucher', 'discount', 'promo', 'bonus']):
        return -1
    if 'free' in t and not re.search(r'\b(i.{0,2}m|i am|im)\s+free\b', t):
        return -1
    if len(t) > 150:
        return -1
    if re.search(r'\b(i.{0,2}m|i am|im|i.{0,2}ll|i will|on my way|on the way|going to|gonna|see you|meet me|pick you up|coming over|running late|be there|at home|at work|call me when|let me know)\b', t):
        return 0
    return -1

def lf_informal_chat_access_ham(text):
    import re
    t = text.lower()
    if len(t) > 160:
        return -1
    if re.search(r'\d{4,}', t):
        return -1
    if any(s in t for s in ['http', 'www', '.com', 'sms', 'txt', 'msg', 'win', 'prize', 'cash', 'offer', 'claim', 'ring', 'prem', 'rate', 'voucher', 'discount', 'promo', 'bonus', 'subscribe', 'sex', 'chat', 'cum', 'luv']):
        return -1
    markers = ['ur', 'ya', 'lor', 'wat', 'wot', 'dunno', 'gonna', 'wanna', 'til', 'cuz', 'coz', 'aint', 'sure', 'like', 'hey', 'u']
    hits = 0
    for w in markers:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_emotional_support_ham(text):
    import re
    t = text.lower()
    if any(s in t for s in ['http', 'www', '.com', 'sms', 'txt', 'msg', 'win', 'prize', 'cash', 'offer', 'claim', 'ring', 'prem', 'rate', 'voucher', 'discount', 'promo', 'bonus', 'subscribe', 'sex', 'chat', 'cum', 'luv', 'min']):
        return -1
    strong = ['miss you', 'love you', 'feel better', 'wish you were', 'thinking of you', 'think of you', 'take care', 'here for you', 'feel so alone', 'feel alone', 'makes you feel', 'feel you']
    if any(s in t for s in strong):
        return 0
    emo = ['feel', 'better', 'wish', 'hope', 'sorry', 'miss', 'alone', 'sad', 'hurt', 'worry', 'care', 'love', 'hug', 'kiss', 'heart', 'cry', 'smile', 'support', 'understand', 'listen', 'speak', 'thought', 'thinking']
    hits = 0
    for w in emo:
        if re.search(r'\b' + w + r'\b', t):
            hits += 1
    if hits >= 2 and re.search(r'\b(i|im|me|my|you|your|u|ur)\b', t):
        return 0
    return -1



def lf_spam_lucky_premium_web(text):
    import re
    t = text.lower()
    if re.search(r'(prem\s*rate|premium\s*rate|\bppm\b|ppm)', t) and re.search(r'\b(msg|message|text|txt|respond|reply)\b', t):
        return SPAM
    score = 0
    if re.search(r'\b(complimentary|lucky|surprise|winner|you\s+have\s+won|prize|award|cash)\b', t):
        score += 1
    if re.search(r'(https?://|www\.|\.com|\.net|\blog\s*on(to)?\b|\bwebsite\b)', t):
        score += 1
    if re.search(r'\b(urgent|now|today|immediately|claim|collect|log\s*on)\b', t):
        score += 1
    if re.search(r'(\bprem\s*rate\b|\bpremium\s*rate\b|\bppm\b|vodafone|shortcode|ringtone|\bpoly\s*tone\b|@\s*sms|sms\.)', t):
        score += 1
    if re.search(r'\b(orange|user|subscriber|customer)\b', t) and re.search(r'(\d{4,}|xxx)', t):
        score += 1
    return SPAM if score >= 2 else ABSTAIN

def lf_ham_life_narrative_balance(text):
    import re
    t = text.lower().strip()
    if not t or len(t) < 30:
        return ABSTAIN
    if re.search(r'(https?://|www\.|\.com|\.net|\bprem\s*rate\b|\bpremium\s*rate\b|\bppm\b|vodafone|\bsms\.|\bringtone\b|\burgent\b|\bclaim\b|\bprize\b|\bwinner\b|\bcash\b|\bwin\b|£|\$|\b\d{5,}\b|\btext\s+stop\b|\btxt\s+stop\b|\breply\s+stop\b)', t):
        return ABSTAIN
    t2 = t.replace("'", "")
    toks = set(re.findall(r'[a-z]+', t2))
    personal = {'think','thought','feels','feel','felt','hurt','sorry','promise','promises','listen','understand','talk','heart','miss','friend','friends','friendship','love','loves','life','trust','wrong','forgive','care','wish','hope','together','apart','happy','sad','cry','relationship','argue','upset','dont','didnt','really','like','time','sure','ok','oh','gud','night','nite','fun','bed','girl','girls','guy','guys','dude','watching','movie','movies','tonight','tomorrow','weekend','home','work','school','tired','bored','sleep','party','dinner','lunch','coffee','phone','msg','message','messages'}
    pronouns = {'i','im','id','iv','my','me','we','us','u','ur','you','your','ya','he','she','they','them','his','her','their'}
    hits = len(toks & personal)
    if re.search(r'(work\s+things|make\s+up|keep\s+me|beg\s+you|miss\s+you|love\s+you|im\s+sorry|i\s+am\s+sorry|your\s+friend|my\s+friend|good\s+night|gud\s+nyt|best\s+msg)', t2):
        hits += 1
    if hits >= 2 and (toks & pronouns):
        return HAM
    return ABSTAIN

def lf_ham_chat_interjection(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 320:
        return ABSTAIN
    if re.search(r'(https?://|www\.|\.com|\.net|\bprem\s*rate\b|\bppm\b|vodafone|\bsms\.|\bringtone\b|\bfree\b|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\burgent\b|\boffer\b|£|\$|\b\d{5,}\b)', t):
        return ABSTAIN
    score = 0
    if re.search(r'\b(oh|ok|okay|lor|ya|yeah|aye|ha|haha|heh|lol|lmao|oops|whoa|wow|ah|uh|hmm)\b', t):
        score += 1
    if re.search(r'\b(thanx|thx|thnx|cheers|nite|good\s*night|gud|ttyl|later|cya|see\s*ya|babe|dude|guys|mate)\b', t):
        score += 1
    if re.search(r'\b(i|im|my|me|u|ur|you|your|we|us)\b', t):
        score += 1
    if ('!' in t) or ('?' in t) or re.search(r'[:;=]-?[\)\(dp]', t) or ('*' in t):
        score += 1
    if len(t) <= 140:
        score += 1
    return HAM if score >= 4 else ABSTAIN

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_low_signal_ham, lf_billing_ringtone_spam, lf_entity_placeholder_ham, lf_personal_chit_ham, lf_greeting_goodwill_ham, lf_premium_sexual_number_spam, lf_personal_affection_balance_ham, lf_status_plan_ham, lf_informal_chat_access_ham, lf_emotional_support_ham, lf_spam_lucky_premium_web, lf_ham_life_narrative_balance, lf_ham_chat_interjection]
