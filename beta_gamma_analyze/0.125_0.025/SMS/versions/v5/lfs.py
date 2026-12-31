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



def lf_personal_chitchat_ham(text):
    import re
    t = text.lower()
    if len(t) > 180:
        return -1
    if re.search(r'www\.|http|\.(com|co\.uk|net|org)\b|090\d{6,}|/min|per min|\bprize\b|\bclaim\b|\bwinner\b|\burgent\b|\btext\b.{0,12}\bto\s+\d{4,}|\breply\b|\bstop\b', t):
        return -1
    cues = ["i'm", 'i am', 'gonna', 'wanna', 'just', 'yeah', 'ok', 'okay', 'got', 'know', 'like', 'sorry', 'love', 'thanks', 'thank you', 'da', 'nvm', 'oh', 'haha', 'lol', 'sure', 'see you', 'meeting', 'waiting', 'coming', 'home', 'later', 'tonight', 'tomorrow']
    hits = 0
    for c in cues:
        if c in t:
            hits += 1
    if hits >= 2:
        return 0
    if hits >= 1 and len(t) <= 60 and '?' in t:
        return 0
    return -1

def lf_premium_rate_spam(text):
    import re
    t = text.lower()
    if re.search(r'090\d{6,}|calls?\s*\?\?|/\s*min|per\s*min|premium\s*(rate|sms|text)|\b(txt|text|reply|send)\b.{0,15}\bto\s+\d{4,}', t):
        return 1
    if re.search(r'www\.\w+', t) and re.search(r'\b(msg|charged|billing|ringtone|chat|txt)\b|[£$€]\s*\d', t):
        if not re.search(r'\bstop\b|\bunsubscribe\b', t):
            return 1
    return -1

def lf_short_no_promo_ham(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 110:
        return -1
    if re.search(r'www\.|http|\.(com|co\.uk|net|org)\b|090\d{6,}|/min|per min|\bprize\b|\bclaim\b|\bwinner\b|\bwon\b|\bfree\b|\burgent\b|\bcash\b|\bcredit\b|\bmsg\b|\btxt\b|\bsms\b|\breply\b|\bstop\b|\bunsubscribe\b|\bbilling\b|\bringtone\b|\bbrought to you\b|\bltd\b|\bchat now\b|\bphone now\b|\bcall me now\b|\bcum over\b|\bchat 2\b', t):
        return -1
    if re.search(r'\d{5,}', t) or re.search(r'[£$€]\s*\d', t):
        return -1
    if re.search(r"\b(i'm|i am|i'll|i've|ill|im|ive|my|me|i)\b", t) and re.search(r'\b(ok|okay|yeah|sure|got|know|like|want|need|think|sorry|thanks|here|there|now|later|today|tomorrow|coming|going|home|meet|see|wait|just|good|da|oh|waiting|done|sent|come)\b', t):
        return 0
    if len(re.findall(r'\b(ok|okay|yeah|sure|da|oh|ah|haha|lol|nvm|just|good|fine|nice|great)\b', t)) >= 2:
        return 0
    return -1

def lf_greeting_wellwish_ham(text):
    import re
    t = text.lower().strip()
    if not t or len(t) > 120:
        return -1
    if re.search(r'www\.|http|\.(com|co\.uk|net|org)\b|090\d{6,}|/min|per min|\bprize\b|\bclaim\b|\bwinner\b|\bfree\b|\burgent\b|\bcall\b.{0,12}\d{4,}', t):
        return -1
    if re.search(r'\b(good morning|good night|good afternoon|good evening|how are you|how r u|see you soon|see u|take care|thanks a lot|thank you|thanks|cheers|ok|okay|sure thing|yes please|very good|awesome)\b', t) and len(t) < 100:
        return 0
    return -1

def lf_placeholder_chat_ham(text):
    import re
    t = text.lower()
    if re.search(r'www\.|http|\.(com|co\.uk|net|org)\b|090\d{6,}|/min|per min|\bprize\b|\bclaim\b|\bwinner\b|\burgent\b|\bfree\b', t):
        return -1
    has_ph = ('&lt;' in t) or ('<#' in t) or re.search(r'\blt\s+gt\b|\bgt\b|\blt\b', t) is not None
    casual = re.findall(r'\b(ok|okay|yeah|got|gonna|still on|nvm|cash|da|come|sent|should i|hella|know|like|sure|here|there|now|oh)\b', t)
    if has_ph and len(casual) >= 1 and len(t) <= 200:
        return 0
    return -1



def lf_promo_link_winner_spam(text):
    import re
    t = text.lower()
    if re.search(r'(lucky day|log onto|brought to you by|check out .*video|choose your .*video|urawinner|sms\.shsex)', t):
        return 1
    link = ('http', 'www', '.com', '.net', 'sms.', 'log onto')
    promo = ('free', 'winner', 'win', 'prize', 'lucky', 'ringtone', 'video', 'choose', 'offer', 'claim', 'surprise', 'brought to you')
    if any(l in t for l in link) and sum(1 for p in promo if p in t) >= 1:
        return 1
    return -1

def lf_first_person_state_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|winner|offer|claim|ringtone|subscribe|www|http|stop|reply|text|call)\b', t):
        return -1
    first = re.search(r'\b(i|i\'m|im|i am|i was|i got|i feel|i just|my|me)\b', t)
    state = re.search(r'\b(sorry|tired|sick|ill|happy|sad|shit|stupid|impatient|belligerent|swollen|throat|well|good|bad|busy|bored|worried|upset|phone|auto correct|auntie|life|work)\b', t)
    if first and state:
        return 0
    return -1

def lf_html_entity_chat_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|winner|offer|claim|ringtone|subscribe|www|http|stop|reply|text)\b', t):
        return -1
    if ('&lt;' in t or '&gt;' in t or 'lt gt' in t or re.search(r'\b(lt|gt)\b', t)):
        return 0
    return -1

def lf_wish_calendar_ham(text):
    import re
    t = text.lower()
    promo = ('free', 'prize', 'winner', 'offer', 'claim', 'ringtone', 'subscribe', 'url', 'http', 'www', 'reply', 'stop')
    if any(p in t for p in promo):
        return -1
    good_words = ('happy', 'wish', 'wishes', 'good', 'gud', 'morning', 'afternoon', 'evening', 'night', 'day', 'christmas', 'diwali', 'new year', 'sankranti', 'republic day', 'enjoy', 'bless', 'cheers', 'regards')
    count = sum(1 for w in good_words if w in t)
    if count >= 2 or re.search(r'\b(happy|good|gud)\s+(new year|morning|afternoon|evening|night|day|diwali|christmas)\b', t):
        return 0
    return -1

def lf_personal_plan_ham(text):
    import re
    t = text.lower()
    if re.search(r'\b(free|prize|winner|offer|claim|ringtone|subscribe|www|http|stop|reply|text|call)\b', t):
        return -1
    plan = re.search(r'\b(month end|this end|end of (the )?month|going to plan|i plan|i\'ll|i will|tomorrow|tonight|later|soon|after landing|work|download|site)\b', t)
    personal = re.search(r'\b(i|my|we|our|me|u|you)\b', t)
    if plan and personal:
        return 0
    return -1



def lf_question_informal_ham(text):
    import re
    t = text.lower().strip()
    if "?" not in t or len(t) > 130:
        return -1
    if re.search(r"\d{4,}|http|www\.|\.com|free|prize|claim|ringtone|prem|unsubscribe|subscribe|offer|urgent|winner|congrats|voucher|cash|txt stop|call now", t):
        return -1
    if re.search(r"(?<![a-z])(u|ur|ya|you|your|wat|wot|dont|didnt|still|doing|got|get|gonna|wanna|aint|hey)(?![a-z])", t):
        return 0
    return -1

def lf_personal_narrative_firstperson_ham(text):
    import re
    t = text.lower()
    if re.search(r"http|www\.|\.com|\bprize\b|\bfree\b|\bclaim\b|ringtone|\bprem\b|unsubscribe|\bsubscribe\b|\bwinner\b|\bcongrats\b|call now|\burgent\b|\bvoucher\b|\bcash\b|\bselected\b", t):
        return -1
    marks = ["i'm", "i've", "i dont", "i don't", "i can't", "i cant", "i didn't", "i didnt", "my ", "me ", "you know", "you've", "your ", "we ", "she ", "he ", "myself", "i think", "i feel"]
    fp = 0
    for w in marks:
        if w in t:
            fp += 1
    if fp < 2:
        return -1
    if re.search(r"can't|cannot|don't|dont|didn't|didnt|never|hurt|sorry|feel|feeling|stressed|depressed|mean|intention|cry|upset|lonely|worry|wish|sick|tired|angry|mad at|relationship|friend|family|because|why", t):
        return 0
    return -1

def lf_informal_net_polarity_ham(text):
    import re
    t = text.lower()
    if re.search(r'\d{10,}|ppm|stopsms', t):
        return -1
    ham_words = ["ya", "u", "ur", "wat", "wot", "lor", "gud", "hey", "dont", "cant", "wont", "aint", "nite", "thanx", "cuz", "coz", "gonna", "wanna", "dunno", "kinda", "lol", "haha", "cheers", "mate", "biatch", "gal", "yer", "nxt", "ave", "dear", "hun", "xx"]
    spam_words = ["free", "prize", "claim", "voucher", "ringtone", "prem", "txt", "unsubscribe", "subscribe", "offer", "urgent", "guaranteed", "cash", "winner", "won", "bonus", "discount", "click", "http", "www", "call now", "limited", "selected", "congrats", "congratulations", "tone"]
    hs = 0
    ss = 0
    for w in ham_words:
        if re.search(r"(?<![a-z])" + w + r"(?![a-z])", t):
            hs += 1
    for w in spam_words:
        if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t):
            ss += 1
    if hs >= 2 and ss == 0:
        return 0
    return -1

def lf_plan_ready_time_ham(text):
    import re
    t = text.lower()
    if re.search(r"http|www\.|\.com|\bfree\b|\bprize\b|\bclaim\b|ringtone|\bprem\b|unsubscribe|\bsubscribe\b|\bwinner\b|\bcongrats\b|call now|\burgent\b|\bvoucher\b|\bcash\b|\bselected\b|\boffer\b", t):
        return -1
    if re.search(r"be ready", t):
        return 0
    when = r"(tomorrow|tonight|today|morning|afternoon|evening|weekend|next week|later|monday|tuesday|wednesday|thursday|friday|saturday|sunday|(?<![a-z])(mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun)(?![a-z]))"
    if re.search(when, t) and re.search(r"(ready|meet|meeting|coming|come over|pick (u|you) up|pick up|bring|waiting|see ya|see you|cya|on my way)", t):
        return 0
    return -1

LFS = [lf_prize, lf_free_offer, lf_stop, lf_short_reply, lf_family, lf_meeting, lf_premium_shortcode_spam, lf_logistics_question_ham, lf_chatty_balance_ham, lf_link_invite_spam, lf_ack_short_ham, lf_personal_chitchat_ham, lf_premium_rate_spam, lf_short_no_promo_ham, lf_greeting_wellwish_ham, lf_placeholder_chat_ham, lf_promo_link_winner_spam, lf_first_person_state_ham, lf_html_entity_chat_ham, lf_wish_calendar_ham, lf_personal_plan_ham, lf_question_informal_ham, lf_personal_narrative_firstperson_ham, lf_informal_net_polarity_ham, lf_plan_ready_time_ham]
