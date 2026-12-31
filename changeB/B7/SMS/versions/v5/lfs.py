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



def lf_informal_discourse_ham(text):
    import re
    t = text.lower()
    if re.search(r'(www|http|\.com|\btxt\b|reply|ringtone|prize|\bwon\b|urgent|subscribe|shortcode|090\d{6,}|\b\d{5,}\b)', t):
        return -1
    toks = re.findall(r'\b(ok|okay|da|lah|la|nah|yeah|yup|yo|hey|got|gotcha|gonna|wanna|gotta|know|like|just|oh|ah|haha|lol|sorry|pls|please|then|actually)\b', t)
    if len(toks) >= 2:
        return 0
    return -1

def lf_premium_chat_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b0\d{8,}\b', t) and re.search(r'(call|calls|chat|txt|text|sms|min|per\s*min|charge|ringtone)', t):
        return 1
    if re.search(r'(calls?\s*\?*\s*\d|per\s*min|min\b.*\bcharge|\bcharge.*\bmin)', t):
        return 1
    if re.search(r'\b(wanna|babe|cum|chat now|call me now|luv|xx)\b', t) and re.search(r'(chat|call|calls|txt|text|www|\.com|\.uk)', t) and re.search(r'\d', t):
        return 1
    return -1

def lf_placeholder_chat_ham(text):
    import re
    t = text.lower()
    if ('&lt;' in t and '&gt;' in t) or re.search(r'&lt;\s*#?\s*&gt;', t):
        if re.search(r'(www|http|\.com|reply|txt|free msg|subscribe|ringtone)', t):
            return -1
        return 0
    return -1

def lf_apology_personal_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(www|http|\.com|free|txt|call now|reply|ringtone|prize|won|urgent)\b', t):
        return -1
    if re.search(r'(sorry|sory|apolog|forgive|my bad|realy)', t) and re.search(r"\b(i'm|im|i am|my|me)\b", t) and len(t) < 160:
        return 0
    if re.search(r"\b(i'm|im|i am|i just|just checking|happening|gonna|wanna)\b", t) and re.search(r'\b(ok|yeah|love|know|like|da|got|sorry)\b', t):
        return 0
    return -1

def lf_billing_charge_spam(text):
    import re
    t = text.lower()
    if re.search(r'\b(renewed|renewal|charged|charge|billing|invoice|statement|credited|debited)\b', t):
        if re.search(r'(www|http|\.com|\.uk|\bmsg\b|\btext\b|\b\d+\.\d{2}\b|\bmin\b|call|reply)', t) or len(t) > 80:
            return 1
    if re.search(r'(www|http|\.com)', t) and re.search(r'(ringtone|poly|tone|wallpaper|mobile content)', t) and re.search(r'\d', t):
        return 1
    return -1



def lf_emotion_affection_balance_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\btxt\b|\bpremium\b|\bringtone|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\bsubscri|\bshortcode\b|\burgent\b)', t):
        return -1
    emo = ['love','miss','happy','feel','heart','kiss','hug','babe','sweet','cute','care','wish','hope','smile','sad','cry','friend','friendship','sorry','thank','adore','darling','honey','thinking of you','proud of you']
    hits = 0
    for w in emo:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    if re.search(r'\b(love you|miss you|thinking of you|proud of you|care about you|happy for you|sweet dreams|good night|take care)\b', t):
        return 0
    return -1

def lf_profanity_venting_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\btxt\b|\bpremium\b|\bringtone|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\bsubscri|\bshortcode\b|\bcall now\b|\btext now\b)', t):
        return -1
    if re.search(r'\b(fuck(?:ing|ed|er)?|shit(?:ty)?|bitch(?:es)?|asshole|cocksucker|motherfucker|damn|wtf|piss(?:ed)?|crap|sucks|hate|stupid|idiot|moron|dumbass)\b', t) and len(t) <= 180:
        return 0
    return -1

def lf_plan_confirm_ham(text):
    import re
    t = text.lower()
    if len(t) > 120:
        return -1
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\btxt\b|\bpremium\b|\bringtone|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\bsubscri|\bshortcode\b|\b\d{5,}\b)', t):
        return -1
    if re.search(r'\b(ok|okay|yeah|yes|yep|sure|alright)\b', t) and re.search(r"\b(see you|on my way|be there|will be|i'll be|coming|tomorrow|tonight|today|home|work|school|meet|pick you up|come over|at \d)\b", t):
        return 0
    return -1

def lf_relational_care_phrase_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\.net\b|\btxt\b|\bpremium\b|\bringtone|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\bsubscri|\bshortcode\b|\burgent\b)', t):
        return -1
    if re.search(r"\b(miss (?:you|u)|love (?:you|ya|u)|thinking of (?:you|u)|how are (?:you|u)|how r (?:you|u)|what'?s up|whats up|how was|hope (?:you|u|you're|ur)|take care|good night|good morning|sweet dreams|can'?t wait to see (?:you|u)|see (?:you|u) soon|wish (?:you|u) (?:were|were here|well)|hug(?:s)?|kiss(?:es)?|love ya|miss ya)\b", t):
        return 0
    return -1

def lf_mundane_self_action_ham(text):
    import re
    t = text.lower()
    if re.search(r'(https?://|www\.|\.com\b|\btxt\b|\bpremium\b|\bringtone|\bprize\b|\bwinner\b|\bcash\b|\bclaim\b|\bsubscri|\bshortcode\b)', t):
        return -1
    if re.search(r"\b(?:i'?m|i am|im)\b(?:\s+\w+){0,3}\s+(?:gonna|going to|about to|on my way|just got|just finished|so tired|so happy|not sure|not going|at home|in bed|stuck|bored|hungry|sleepy|almost there|back home|coming home)\b", t):
        return 0
    if re.search(r"\b(?:i just|i've just|i have just|i've got|i got)\b(?:\s+\w+){0,2}\s+(?:home|back|done|finished|here|there|a new|my|your|the)\b", t):
        return 0
    return -1



def lf_self_state_update_ham(text):
    import re
    t = text.lower().replace(chr(39), '')
    if re.search(r'https?://|www\.|\.com|\.net|\b\d{5,}\b', t):
        return -1
    if re.search(r'prize|winner|cash|claim|voucher|discount|offer|urgent|subscribe|premium|ringtone|download|click|call now|reply now|txt\b|sms\b|guaranteed|bonus|credit|limited time', t):
        return -1
    if re.search(r'\bi(?:m| am| was| will| ll| ve| got| just)\b', t):
        return 0
    if re.search(r'\bi(?:m| am)\s+(?:on the way|at|in|doing|waiting|coming|going|back|still|just|meeting|free|busy|home)\b', t):
        return 0
    if re.search(r'\b(?:on my way|at home|just got|just finished|just arrived|just left|coming back|staying|waiting for|doing|going to)\b', t) and re.search(r'\b(?:i|im|my|me|we|you)\b', t):
        return 0
    return -1

def lf_backchannel_continuation_ham(text):
    import re
    t = text.lower().replace(chr(39), '')
    if re.search(r'https?://|www\.|\.com|\.net|\b\d{5,}\b', t):
        return -1
    if re.search(r'prize|winner|cash|claim|voucher|discount|offer|urgent|subscribe|premium|ringtone|download|click|call now|reply now|txt\b|sms\b|guaranteed|bonus|credit|limited time', t):
        return -1
    ack = re.search(r'\b(?:ok|okay|got it|gotcha|alright|sure|fine|gud|good|hmm|yeah|yup|yep|haha|lol)\b', t)
    personal = re.search(r'\b(?:i|im|my|me|you|ur|u|we|he|she|they|think|thought|time|just|wait|later|today|tomorrow|tonight|home|work|call|text|come|go|going|doing|waiting)\b', t)
    if ack and personal:
        return 0
    return -1

def lf_reflective_opinion_ham(text):
    import re
    t = ' ' + text.lower().replace(chr(39), '') + ' '
    if re.search(r'https?://|www\.|\.com|\.net|\b\d{5,}\b', t):
        return -1
    spam_terms = ['prize', 'winner', 'claim', 'cash', 'voucher', 'discount', 'offer', 'urgent', 'subscribe', 'premium', 'ringtone', 'download', 'click', 'call now', 'reply now', 'txt ', ' sms ', 'guaranteed', 'bonus', 'credit', 'limited time']
    if any(w in t for w in spam_terms):
        return -1
    reflect_terms = ['think', 'thought', 'right', 'wrong', 'agree', 'maybe', 'probably', 'guess', 'suppose', 'feel', 'seems', 'issue', 'problem', 'need', 'want', 'suggest', 'ready', 'space', 'sorry', 'apolog', 'understand', 'mean', 'actually', 'really', 'though', 'because', 'should', 'could', 'would', 'cant', 'cannot', 'dont', 'didnt', 'wasnt', 'wont', 'plan', 'staying']
    hits = sum(1 for w in reflect_terms if w in t)
    if hits >= 2 and re.search(r'\b(?:i|im|my|me|you|ur|u|we|your)\b', t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_informal_discourse_ham, lf_premium_chat_spam, lf_placeholder_chat_ham, lf_apology_personal_ham, lf_billing_charge_spam, lf_emotion_affection_balance_ham, lf_profanity_venting_ham, lf_plan_confirm_ham, lf_relational_care_phrase_ham, lf_mundane_self_action_ham, lf_self_state_update_ham, lf_backchannel_continuation_ham, lf_reflective_opinion_ham]
