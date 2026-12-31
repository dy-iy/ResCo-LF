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



def lf_ham_short_ack_confirm(text):
    t = text.strip().lower()
    if not t or len(t) > 70:
        return -1
    import re
    if re.search(r"(www|http|\.com|\.co\.uk|£|€|\b090\d|\d{5,})", t):
        return -1
    cues = ["free", "won", "winner", "congrat", "selected", "voucher", "claim", "reply", "urgent", "txt", "text", "ringtone", "gift", "chat", "subscribe", "offer", "prize", "award"]
    for c in cues:
        if c in t:
            return -1
    if re.search(r"\b(ok|okay|kk|yes|yeah|yep|sure|cool|fine|alright|great|da|got|haha|lol|thanks|thank|thx|cheers|np)\b", t):
        return 0
    if re.search(r"(got it|will do|no problem|sounds good|thank you|thank u)", t):
        return 0
    return -1

def lf_spam_premium_or_ringtone(text):
    t = text.lower()
    import re
    if re.search(r"calls?\s*[^\w]{0,3}\s*\d*\s*/\s*min", t) or re.search(r"\b090\d{4,}", t) or re.search(r"\bp\s*/\s*min\b", t):
        return 1
    if re.search(r"(www\.|\.co\.uk|\.com|http)", t) and re.search(r"(ringtone|txt|text|chat|wanna|babe|cum|call|free|msg|win|prize|choose|credit|£)", t):
        return 1
    if "ringtone" in t and re.search(r"(free|reply|txt|text|send|get|now|msg|download|mobile)", t):
        return 1
    if re.search(r"\b(txt|text|msg|sms)\b", t) and re.search(r"\b\d{4,6}\b", t) and re.search(r"(send|reply|now|win|free|chat|call|claim|get)", t):
        return 1
    if "brought to you by" in t and ("ltd" in t or "not connected" in t):
        return 1
    return -1

def lf_ham_casual_first_person(text):
    t = text.strip().lower()
    if not t or len(t) > 110:
        return -1
    import re
    if re.search(r"(www|http|\.com|\.co\.uk|£|€|\b090\d|\d{6,})", t):
        return -1
    cues = ["free", "won", "winner", "congrat", "selected", "voucher", "claim", "urgent", "txt", "text", "ringtone", "chat", "subscribe", "offer", "prize", "award", "cum", "horny", "webcam", "adult", "lonely", "alone", "2nite", "call now", "call me now", "u up"]
    for c in cues:
        if c in t:
            return -1
    if not re.search(r"\b(i|i'm|im|i'll|i've|my|me)\b", t):
        return -1
    if not re.search(r"(meeting|going|coming|on my way|gonna|want|checking|heading|at home|sorry|sory|forgot|think|feel|just|happening|waiting|stuck|busy|tired|sleep|eating|lunch|dinner|work|school|home|here|there|back|later|soon)", t):
        return -1
    return 0

def lf_ham_placeholder_ctx(text):
    t = text.lower()
    if "&lt;" not in t and "&gt;" not in t:
        return -1
    import re
    if re.search(r"(www|http|\.com|free|txt|ringtone|£|€|\b090|\bprize\b|\bwin\b|\bclaim\b|call now|subscribe)", t):
        return -1
    return 0

def lf_ham_know_question(text):
    t = text.strip().lower()
    if not t or len(t) > 100:
        return -1
    import re
    if re.search(r"(www|http|\.com|\.co\.uk|£|€|\b090\d|\d{6,})", t):
        return -1
    cues = ["free", "won", "winner", "congrat", "selected", "voucher", "claim", "urgent", "txt", "text", "ringtone", "chat", "subscribe", "offer", "prize", "award", "cum", "horny", "webcam", "adult", "credit", "loan", "insurance", "2nite", "call now"]
    for c in cues:
        if c in t:
            return -1
    if not re.search(r"\bknow(s|ing)?\b", t):
        return -1
    if not re.search(r"\b(i|i'm|u|you|me|my|we|he|she|they)\b", t):
        return -1
    if re.search(r"(want to know|find out|don't miss|dont miss|do you know about|do u know about)", t):
        return -1
    return 0



def lf_ham_short_casual_no_promo(text):
    import re
    t = text.strip().lower()
    if len(t) == 0 or len(t) > 90:
        return -1
    if re.search(r'(http|www\.|\.com|\.net|@|\d{3,}|£|\$|prize|win|claim|free|txt|text|ring|call\s*now|stop|subscribe|offer|sex)', t):
        return -1
    if re.search(r'\b(gud|ok|okay|ya|yah|u|ur|lor|la|leh|wat|tmr|pls|plz|thx|thanks|fine|sure|cool|nice|great|alright|kk|k)\b', t):
        return 0
    return -1

def lf_spam_adult_promo(text):
    import re
    t = text.lower()
    if re.search(r'\b(explicit\s+sex|sex\s+videos?|babe\s+videos?|xxx|adult\s+chat|nude|hookup|hot\s+singles?|live\s+sex|sex\s+chat)\b', t):
        if re.search(r'\b(ring|call|sms|txt|text|now|costs?|per\s*min|p/min|£|\$|\d{3,}|min|subscribe|join)\b', t):
            return 1
    return -1

def lf_ham_personal_emotion_narrative(text):
    import re
    t = text.lower()
    if re.search(r'(http|www\.|\.com|\.net|txt\s+\d|ring\s+\d|call\s+\d|per\s*min|p/min|£|\$|prize|winner|claim|subscribe|stop\s+to|sex|xxx)', t):
        return -1
    pron = re.findall(r"\b(i'm|i am|i was|i have|i just|i wanted|i hope|i love|i miss|i feel|i think|sorry|remember|my|me|you|u|ya|ur)\b", t)
    emot = re.findall(r'\b(love|miss|sorry|hope|wish|happy|sad|care|feel|heart|friend|family|remember|thank|thanks|good|night|day|life|time)\b', t)
    if len(pron) >= 2 and len(emot) >= 2 and not re.search(r'\d{4,}', t):
        return 0
    return -1

def lf_ham_gud_care_culture(text):
    import re
    t = text.lower()
    if re.search(r'(http|www\.|\.com|\.net|\d{4,}|£|\$|prize|claim|free|txt|ring|call\s*now|subscribe|stop\s+to|offer|sex|xxx|adult)', t):
        return -1
    care = re.findall(r'\b(gud|good|care|sleep|night|nyt|friendship|friend|reading|habit|evng|morning|day|bless|god|pray|hugs|kiss|sweet|dear)\b', t)
    if len(care) >= 2 and not re.search(r'\d', t):
        return 0
    return -1

def lf_ham_affection_wellwish(text):
    import re
    t = text.lower()
    if re.search(r'(http|www\.|\.com|\.net|txt\s+\d|ring\s+\d|call\s+now|per\s*min|p/min|£|\$|prize|winner|claim|free|win|subscribe|stop\s+to|sex|xxx)', t):
        return -1
    rel = re.findall(r'\b(love|miss|care|wish|happy|dear|sweet|friend|friendship|hope|thanks|thank|good\s*(night|morning|day)|take\s*care|thinking\s+of\s+you|hugs|kiss)\b', t)
    if len(rel) >= 2 and not re.search(r'\d', t):
        return 0
    return -1



def lf_ham_discourse_lexicon_balance(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\b\d{4,}\b|\b(?:txt|text|call|reply|stop|free|win|winner|prize|claim|offer|selected|award|bonus|cash|voucher|credit|guaranteed|urgent|click|ringtone|shortcode|premium|adult|porn|bank|account|password|money|pay|payment|deposit|transfer)\b)', t):
        return -1
    pos = re.findall(r"\b(?:like|i'm|im|dont|don't|it's|its|need|hey|oh|love|happy|ask|make|just|did|time|yeah|well|thanks|please|sorry|know|think|want|going|got|gonna|wanna|you|your|me|my)\b", t)
    if len(pos) >= 2:
        return 0
    return -1

def lf_ham_informal_style_no_promo(text):
    import re
    t = text.lower()
    if len(t) < 30:
        return -1
    if re.search(r'(https?://|www\.|\b\d{4,}\b|\b(?:txt|text|call|reply|stop|free|win|winner|prize|claim|offer|selected|award|bonus|cash|voucher|credit|guaranteed|urgent|click|ringtone|shortcode|premium|adult|porn|dating|sexy|horny|xxx|bank|account|password|money|pay|payment|deposit|transfer)\b)', t):
        return -1
    style = 0
    if re.search(r"\b(?:u|ur|pls|plz|thx|thanx|cos|cuz|kinda|gonna|wanna|gotta)\b", t):
        style += 1
    if re.search(r'(lol|lmao|ha(?:ha)+|he(?:he)+|lo{2,}l+|:-\)|:\)|;\)|xx+)', t):
        style += 1
    if re.search(r"\b(?:i|i'm|im|me|my|you|u|your|ur|we|us)\b", t):
        style += 1
    if style >= 2:
        return 0
    return -1

def lf_ham_personal_pronoun_update(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\b\d{3,}\b|\b(?:txt|text|call|reply|stop|free|win|winner|prize|claim|offer|selected|award|bonus|cash|voucher|credit|guaranteed|urgent|click|ringtone|shortcode|premium|adult|porn|bank|account|password|money|pay|payment|deposit|transfer)\b)', t):
        return -1
    p1 = len(re.findall(r"\b(?:i|i'm|im|me|my|mine|we|us|our)\b", t))
    p2 = len(re.findall(r"\b(?:you|u|your|ur|ya)\b", t))
    if p1 < 1 or p1 + p2 < 2:
        return -1
    if re.search(r"(?:\?|!|:)|\b(?:just|like|dont|don't|did|ask|need|know|think|want|got|going|was|were|yeah|oh|hey)\b", t):
        return 0
    return -1

def lf_ham_informal_neg_question(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\b\d{4,}\b|\b(?:txt|text|call|reply|stop|free|win|winner|prize|claim|offer|selected|award|bonus|cash|voucher|credit|guaranteed|urgent|click|ringtone|shortcode|premium|adult|porn|dating|bank|account|password|money|pay|payment|deposit|transfer)\b)', t):
        return -1
    if re.search(r"\b(?:dont|don't|didnt|didn't|can't|cant|won't|wont|isn't|isnt|aren't|arent|wasn't|wasnt)\b", t) and re.search(r"\b(?:i|i'm|im|you|u|we|my|your|ur)\b", t):
        return 0
    if '?' in t and re.search(r"\b(?:ask|asked|asking|need|know|think|wonder|guess)\b", t) and re.search(r"\b(?:i|i'm|im|you|u|me|my)\b", t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_ham_short_ack_confirm, lf_spam_premium_or_ringtone, lf_ham_casual_first_person, lf_ham_placeholder_ctx, lf_ham_know_question, lf_ham_short_casual_no_promo, lf_spam_adult_promo, lf_ham_personal_emotion_narrative, lf_ham_gud_care_culture, lf_ham_affection_wellwish, lf_ham_discourse_lexicon_balance, lf_ham_informal_style_no_promo, lf_ham_personal_pronoun_update, lf_ham_informal_neg_question]
