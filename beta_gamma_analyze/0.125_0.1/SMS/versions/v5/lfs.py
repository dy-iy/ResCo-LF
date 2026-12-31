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



def lf_ok_got_status_ham(text):
    import re
    t = text.lower().strip()
    if len(t) > 160:
        return ABSTAIN
    if not re.search(r'\b(ok|okay|k|got|got it|yeah|yep|sure|alright|fine|no problem)\b', t):
        return ABSTAIN
    if re.search(r'(www\.|http|\.com|free|prize|win|claim|\btxt\b|call now|ringtone|subscribe|urgent|shortcode|\b090\d+)', t):
        return ABSTAIN
    if re.search(r'\b(i|i\'m|im|you|your|we|my|me|there|home|here|come|coming|see you|on my way|tonight|tomorrow|today|now)\b', t):
        return HAM
    return ABSTAIN

def lf_spam_meta_notice(text):
    import re
    t = text.lower()
    if re.search(r'(billing msg|brought to you by|not connected to|has been renewed|have been charged|you have been charged|ringtone|reply go|www\.[a-z0-9-]+)', t):
        if re.search(r'(\bmsg\b|\bmessage\b|\breply\b|choose|charged|renewed|ringtone|www\.)', t):
            return SPAM
    return ABSTAIN

def lf_placeholder_token_ham(text):
    import re
    t = text.lower()
    if re.search(r'&lt;\s*#\s*&gt;', t):
        return HAM
    if re.search(r'\blt\b', t) and re.search(r'\bgt\b', t):
        return HAM
    return ABSTAIN

def lf_informal_code_ham(text):
    import re
    t = text.lower()
    if re.search(r'(www\.|http|\.com|free|prize|win|claim|\btxt\b|call now|ringtone|subscribe|urgent|shortcode|\b090\d+|\b\d{4,}\b)', t):
        return ABSTAIN
    ham_tokens = ['da','la','lah','lor','leh','ya','yo','hella','ish','nvm','haha','lol','cheers','mate','luv','xx','pls','sory','realy','frm','gonna','aiya','wah','alamak','ttyl','omg','btw']
    score = 0
    for w in ham_tokens:
        if w == 'da':
            if re.search(r'\bda\b', t):
                score += 2
        elif w in ('xx','lol','haha','omg'):
            score += len(re.findall(r'\b' + w + r'\b', t))
        else:
            if re.search(r'\b' + w + r'\b', t):
                score += 1
    if score >= 2:
        return HAM
    return ABSTAIN

def lf_greeting_personal_ham(text):
    import re
    t = text.lower().strip()
    if len(t) > 180:
        return ABSTAIN
    if re.search(r'(www\.|http|\.com|free|prize|win|claim|\btxt\b|call now|ringtone|subscribe|urgent|shortcode|\b090\d+|\$\d|£\d|€\d)', t):
        return ABSTAIN
    if not re.search(r'\b(good morning|good night|good evening|good afternoon|how are you|how r u|hope you|miss you|love you|take care|see you soon|dear)\b', t):
        return ABSTAIN
    if re.search(r'\b(dear (customer|member|user|sir/madam))\b', t):
        return ABSTAIN
    if re.search(r'\b(i|i\'m|im|you|your|we|my|me|u|ur|miss|love|hope|see)\b', t):
        return HAM
    return ABSTAIN



def lf_ham_question_personal_nodigit(text):
    import re
    t = text.lower()
    if '?' not in t:
        return -1
    if re.search(r'\d{5,}', t):
        return -1
    if re.search(r'\b(www|http|https|call\s*now|chat\s*now|ring\s*now|txt\s*now|per\s*min|premium|free\s*offer|prize|win\s*cash|urgent)\b', t):
        return -1
    if re.search(r'\b(you|u|ur|your|me|my|we|us|our|im|i|dont|know|think|sure|ok)\b', t):
        return 0
    return -1

def lf_spam_adult_ring_cost(text):
    import re
    t = text.lower()
    adult = re.search(r'\b(explicit\s+sex|sex\s+chat|adult\s+chat|wanna\s+cum|cum\s+over|horny|naughty|hot\s+girls?|live\s+chat)\b', t)
    paid = re.search(r'\b(ring\s*\d{5,}|costs?\s*\d+p|per\s*min|min\s*more|premium\s*rate|090\d{5,}|020\d{5,})\b', t)
    if adult and paid:
        return 1
    if re.search(r'\b(ring\s*\d{5,}|090\d{5,})\b', t) and re.search(r'\b(sex|chat|adult|cum|girls?)\b', t):
        return 1
    return -1

def lf_ham_im_statement(text):
    import re
    t = text.lower()
    if re.search(r'\d{6,}', t):
        return -1
    if re.search(r'\b(www|http|https|call\s*now|chat\s*now|ring\s*now|txt\s*now|per\s*min|premium|free\s*offer|prize|win\s*cash|urgent)\b', t):
        return -1
    if ("i'm" in t) or ("i am" in t) or re.search(r'\bim\b', t):
        return 0
    return -1

def lf_ham_just_social(text):
    import re
    t = text.lower()
    if re.search(r'\d{6,}', t):
        return -1
    if re.search(r'\b(www|http|https|call\s*now|chat\s*now|ring\s*now|txt\s*now|per\s*min|premium|free\s*offer|prize|win\s*cash|urgent|guaranteed)\b', t):
        return -1
    if re.search(r'\bjust\b', t) and re.search(r'\b(know|like|wat|what|gonna|wanna|im|think|feel|want|need|going|sorry|ok|sure)\b', t):
        return 0
    return -1



def lf_ham_informal_banter(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}|www\.|http|\.com|\.net|£|\$|\bcall\b|\btxt\b|\btext\b|\bfree\b|\bprize\b|\burgent\b|\bclaim\b|\bwin\b|\bsexy\b|\bchat\b|\bdating\b|\bhookup\b|\bhook up\b', t):
        return -1
    if len(t) < 10:
        return -1
    if re.search(r'\b(ya|dude|lol|haha|lmao|gonna|wanna|kinda|sorta|wat|hey|yo|babe|mate|cheers|hmm|ugh|nah|yep|luv|bro|omg)\b', t):
        return 0
    return -1

def lf_ham_first_person_narrative(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}|www\.|http|\.com|\.net|£|\$|\btxt\b|\bcall now\b|\bclaim\b|\bprize\b|\bfree\b|\burgent\b|\bwin\b|\boffer\b|\bsubscribe\b|\bunsubscribe\b', t):
        return -1
    if len(t) < 12:
        return -1
    if not re.search(r'\bi\b|\bmy\b|\bme\b', t):
        return -1
    if re.search(r'\b(went|got|think|thought|feel|felt|know|knew|want|wanted|need|needed|doing|did|was|were|told|said|saw|see|made|took|coming|going|gonna|trying|tried|forgot|remember)\b', t):
        return 0
    return -1

def lf_spam_urgent_cash_offer(text):
    import re
    t = text.lower()
    cues = 0
    for w in ['urgent', 'cash', 'complimentary', 'voucher', 'guaranteed', 'winner', 'prize', 'award', 'selected', 'bonus', 'reward', 'claim your', 'txt to', 'text to']:
        if re.search(r'\b' + w + r'\b', t):
            cues += 1
    if cues >= 1 and re.search(r'\d{5,}|£\s?\d|\$\s?\d', t):
        return 1
    if cues >= 2:
        return 1
    return -1

def lf_ham_wellbeing_wish(text):
    import re
    t = text.lower()
    if re.search(r'\d{4,}|www\.|http|\.com|\.net|£|\$|\bprize\b|\bfree\b|\burgent\b|\bclaim\b|\bwin\b', t):
        return -1
    if re.search(r'\b(hope you|hope everything|hope all|take care|get well|feel better|how are you|how r u|good luck|safe trip|have a good|have a great|wish you|bless you|miss you)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_ok_got_status_ham, lf_spam_meta_notice, lf_placeholder_token_ham, lf_informal_code_ham, lf_greeting_personal_ham, lf_ham_question_personal_nodigit, lf_spam_adult_ring_cost, lf_ham_im_statement, lf_ham_just_social, lf_ham_informal_banter, lf_ham_first_person_narrative, lf_spam_urgent_cash_offer, lf_ham_wellbeing_wish]
