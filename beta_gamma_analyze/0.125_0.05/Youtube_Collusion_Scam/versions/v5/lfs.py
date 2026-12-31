"""按发言者和评论内容判断协同投资诈骗，证据不足时弃权。"""

from html import unescape
import re


ABSTAIN = -1
NO_COLLUSION_SCAM = 0
COLLUSION_SCAM = 1

_HTML_BREAK = re.compile(r"<br\s*/?>", re.IGNORECASE)
_ADVISER = re.compile(
    r"\b(?:financial advis[eo]r|investment advis[eo]r|(?:trading|investment) coach|"
    r"mentor|fund manager|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_ENDORSEMENT = re.compile(
    r"\b(?:(?:thanks? to|grateful to|recommend(?:ed)?|worked with|"
    r"invest(?:ed|ing)? with|trad(?:e|ed|ing) with|"
    r"my experience with) (?:him|her|them|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)|"
    r"(?:she|he) (?:is|'s) (?:legit|trustworthy|genuine|the best))\b"
)
_PERSONAL_RETURN = re.compile(
    r"\b(?:i|we|my account|my portfolio)\b[^.!?\n]{0,65}"
    r"\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b"
    r"[^.!?\n]{0,38}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|"
    r"\b(?:profit|returns?|payouts?|earnings)\b)"
)
_REFERRAL = re.compile(
    r"\b(?:contact|message|text|reach out to|get in touch with|write to|"
    r"communicate with)\s+(?:her|him|them|(?:the |our |my )?"
    r"(?:mentor|coach|advis[eo]r)|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_CONTACT_CHANNEL = re.compile(r"\b(?:whats\s*app|telegram|instagram|facebook|signal)\b")
_SEEK_HELP = re.compile(
    r"\b(?:how (?:can|do|could|may) i (?:contact|reach|find|get in touch|start)|"
    r"(?:need|looking for) (?:some(?:one|body)|a (?:mentor|coach|"
    r"(?:financial )?advis[eo]r)|help (?:with|to))|"
    r"how (?:much|do i) (?:can i |should i |to )?(?:start|invest))\b"
)
_SKEPTICISM = re.compile(
    r"\b(?:warning|beware|(?:these|those|all the|the) (?:replies|accounts|comments)"
    r" (?:are|look like) (?:all )?(?:bots|(?:a )?scams?)|"
    r"(?:do not|don't|never) (?:send|pay|contact|message)|"
    r"(?:guaranteed|promised) returns? (?:are|is) (?:a scam|impossible|fake))\b"
)
_MARKET_TOPIC = re.compile(
    r"\b(?:bull market|bear market|bull run|market cap|resistance|support level|"
    r"inflation|interest rates?|liquidity|recession|volatility|"
    r"all[- ]time high|halving|price (?:action|target|drop|rise))\b"
)
_INVESTMENT_DECISION = re.compile(
    r"\b(?:buy and hold|dca|dollar[- ]cost averag\w*|break even|stop[- ]loss|"
    r"risk management|take (?:profit|losses)|"
    r"(?:hold(?:ing)?|bought|sold|buy(?:ing)?|sell(?:ing)?) "
    r"(?:my |your |some |the )?(?:bitcoin|btc|eth|ethereum|crypto|shares|stocks))\b"
)
_RISK_DISCUSSION = re.compile(
    r"\b(?:lose (?:money|everything)|los(?:t|ing) (?:money|my investment)|"
    r"(?:high|more|too much) risk|(?:investment|trading|crypto) is (?:like )?gambling|"
    r"(?:can't|cannot|could lose) (?:afford to lose|all your money)|"
    r"not (?:financial advice|worth the risk))\b"
)


def _turns(text):
    """用原始分行保留发言边界，将同一发言中的 HTML 换行视作空格。"""
    turns = []
    for line in text.splitlines():
        speaker, separator, body = line.strip().partition(": ")
        if separator and 0 < len(speaker.strip()) <= 120:
            turns.append((speaker.strip().casefold(), body))
        elif turns and line.strip():
            author, previous = turns[-1]
            turns[-1] = (author, previous + " " + line.strip())
    return [(speaker, _HTML_BREAK.sub(" ", unescape(body)).casefold().replace("’", "'"))
            for speaker, body in turns]


def _speakers_matching(turns, pattern):
    return {speaker for speaker, body in turns if pattern.search(body)}


def _testimonial_speakers(turns):
    return {
        speaker for speaker, body in turns
        if not _SKEPTICISM.search(body)
        and (_ENDORSEMENT.search(body) or (_PERSONAL_RETURN.search(body) and _ADVISER.search(body)))
    }


def _promotion_present(turns):
    return bool(_testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL)
                or _speakers_matching(turns, _CONTACT_CHANNEL))


def lf_multiple_adviser_testimonials(text):
    turns = _turns(text)
    testimonials = _testimonial_speakers(turns)
    if len(testimonials) >= 2 and testimonials & _speakers_matching(turns, _PERSONAL_RETURN):
        return COLLUSION_SCAM
    return ABSTAIN


def lf_referral_with_endorsement(text):
    turns = _turns(text)
    endorsements = _testimonial_speakers(turns)
    for speaker, body in turns:
        if endorsements - {speaker} and not _SKEPTICISM.search(body) and _REFERRAL.search(body):
            if _CONTACT_CHANNEL.search(body) or _ADVISER.search(body) or len(endorsements) >= 2:
                return COLLUSION_SCAM
    return ABSTAIN


def lf_investment_help_with_social_proof(text):
    turns = _turns(text)
    seekers = _speakers_matching(turns, _SEEK_HELP)
    testimonials = _testimonial_speakers(turns)
    if seekers - testimonials and len(testimonials) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN





def lf_independent_risk_discussion(text):
    turns = _turns(text)
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and (
        len(risk_speakers) >= 2 or
        (risk_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - risk_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_crypto_market_banter(text):
    import re
    turns = _turns(text)
    body = " ".join(b for _, b in turns)
    if not body:
        body = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", body))
    if len(market) < 3:
        return ABSTAIN
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|contact me|guaranteed|account manager|fund manager|broker|signal group|financial freedom|changed my (?:entire |whole )?life|mentor|invest with (?:her|him|them|me)|telegram|whats\s?app|indebted|testimon(?:y|ies)|introduce you|asset management|using (?:his|her) service|took (?:his|her) advice)\b", body)
    if pitch:
        return ABSTAIN
    if _speakers_matching(turns, _PERSONAL_RETURN) or _speakers_matching(turns, _ENDORSEMENT):
        return ABSTAIN
    if _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _SEEK_HELP):
        return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_capital_profit_testimony(text):
    import re
    t = text.lower()
    testi = re.findall(r"\b(?:initial (?:capital|investment|deposit)|startup capital|started with|withdrew|withdrawal|payout|profits? of|made \$|earned \$|reinvest\w*|trading with (?:her|him|them)|helped me (?:trade|invest)|account manager|expert trader|professional trader|trusted trader|signal group)", t)
    analysis = re.findall(r"\b(?:support level|resistance|halving|bull run|bear market|market cap|liquidity|price action|inflation|interest rates|tokenomics|whitepaper|etf)\b", t)
    if len(testi) >= 2 and len(testi) > len(analysis):
        return 1
    return -1

def lf_scam_alert_guardrail(text):
    import re
    t = text.lower().replace("’", "'")
    alert = re.search(r"(?:avoid|beware|watch out)[^.\n]{0,80}(?:whats\s*app|telegram|tgram|scam)", t) or re.search(r"(?:does not have|doesn't have|has no)[^.\n]{0,30}(?:whats\s*app|telegram)", t) or re.search(r"fake\s+[a-z]{2,}\s+scammers", t)
    if not alert:
        return -1
    if re.search(r"\b(?:i|we)\b[^.!?\n]{0,60}\b(?:withdrew|made|earned|received|reinvested)\b[^.!?\n]{0,40}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k\b|usd|dollars))", t):
        return -1
    if re.search(r"\b(?:contact|message|reach out to|get in touch with)\s+(?:her|him|them)\b", t):
        return -1
    return 0

def lf_creator_critique_thread(text):
    import re
    t = text.lower()
    crit = re.findall(r"\b(?:clickbait|click bait|thumbnail|misleading|fud|shill|shilling|unsubscribe|low rent|cheap shot|narrative|censor|propaganda|headline|your video|this video|the title|your title)\b", t)
    pitch = re.findall(r"\b(?:whats\s*app|telegram|inbox me|dm me|guaranteed|mentor|broker|account manager|invested with|withdrew|payout)\b", t)
    if len(crit) >= 4 and not pitch:
        return 0
    return -1

def lf_devotion_endorsement_chain(text):
    import re
    t = text.lower().replace("’", "'")
    devotion = re.findall(r"(?:forever|eternally|so|really)\s+(?:indebted|grateful|thankful)|indebted to|changed my (?:whole )?life|preach about (?:your|her|his) name|god ?sent", t)
    named = re.search(r"\b(?:mrs?|ms|miss|mr|dr)\.?\s+[a-z]{3,}", t)
    seek = re.search(r"(?:how (?:can|do|should) i|please (?:teach|help) me|can (?:you|u) (?:teach|help) me|get (?:her|his) (?:assistance|help)|teach me how)", t)
    if not named:
        return -1
    if len(devotion) >= 2:
        return 1
    if devotion and seek:
        return 1
    return -1



def lf_trading_promo_net_lexicon(text):
    import re
    low = text.lower()
    if len(low) < 200:
        return -1
    pos = ("forex", "professional trader", "fund manager", "account manager", "trading platform",
           "investment platform", "trading services", "expert", "mentor", "coach", "guidance",
           "accurate analysis", "his analysis", "her analysis", "best in the market", "reliable",
           "legit", "trustworthy", "profitable", "lucrative", "profits of", "earnings",
           "passive income", "financial freedom", "trade on my behalf", "best strategy",
           "trading strategy", "life changing", "financial breakthrough", "signal", "good suggestions",
           "trading signals", "trade with a professional")
    neg = ("scam", "scammer", "fraud", "fake", "beware", "warning", "bots", "ponzi",
           "stole", "ripped off", "don't send", "do not send", "lost everything")
    p = sum(1 for t in pos if t in low)
    n = sum(1 for t in neg if t in low)
    if p >= 3 and p - n >= 2:
        return 1
    return -1

def lf_multispeaker_discussion_no_promo(text):
    import re
    speakers = set()
    body = []
    for line in text.splitlines():
        m = re.match(r"\s*([^:\n]{1,60}):\s?(.*)", line)
        if m:
            speakers.add(m.group(1).strip().lower())
            body.append(m.group(2))
        elif line.strip():
            body.append(line)
    if len(speakers) < 3:
        return -1
    blob = " ".join(body).lower()
    if len(blob) < 500:
        return -1
    promo = ("telegram", "whatsapp", "t.me", "mentor", "coach", "account manager", "fund manager", "platform",
             "professional", "contact him", "contact her", "message him", "message her", "inbox",
             "profits", "profit", "withdrew", "withdrawal", "financial freedom", "passive income",
             "signal", "reached out", "reliable", "accurate", "legit", "trustworthy", "guaranteed",
             "trading", "trader", "trades", "forex", "invest with")
    if any(p in blob for p in promo):
        return -1
    topic = ("bitcoin", "btc", "eth", "crypto", "market", "price", "chart", "cycle", "ada", "cardano",
             "altcoin", "token", "blockchain", "inflation", "supply", "video", "channel", "portfolio",
             "resistance", "dump", "pump", "hodl", "dip", "bull", "bear", "halving", "mining")
    hits = sum(1 for t in topic if t in blob)
    if hits >= 3:
        return 0
    return -1

def lf_platform_seek_service_reply(text):
    import re
    speakers = {}
    for line in text.splitlines():
        m = re.match(r"\s*([^:\n]{1,60}):\s?(.*)", line)
        if m:
            sp = m.group(1).strip().lower()
            speakers[sp] = speakers.get(sp, "") + " " + m.group(2).lower()
    if len(speakers) < 2:
        return -1
    seek = re.compile(r"(?:how (?:do|can|could|should) i (?:find|get|start|go about)|please (?:help|how|someone)|i need (?:someone|somebody|a (?:mentor|trader|expert|professional))|looking for (?:a |some )?(?:professional|mentor|trader|fund manager|expert|platform)|(?:secure|reliable|trusted|legit) (?:online )?(?:investment|trading) platform|trade (?:on my behalf|for me)|(?:fund|account) manager (?:can|to|who) (?:trade|manage)|manage my (?:account|funds|investment)|can trade on my behalf)")
    rec = re.compile(r"(?:good suggestions|professional trading services|trading services|(?:i|you) (?:can|could|would) (?:recommend|suggest|check)|reached out to|contact(?:ed)? (?:him|her|them)|(?:she|he) (?:is|'s|was) (?:very )?(?:good|great|reliable|legit|trustworthy|accurate|the best)|(?:her|his) (?:analysis|signals|trades|guidance)|helped me|assisted me|(?:best|great|good) (?:mentor|trader|expert|coach|manager)|trade with a professional|best strategy|tried (?:a few|some|several)|heard (?:she|he))")
    seek_sp = set()
    rec_sp = set()
    for sp, body in speakers.items():
        if seek.search(body):
            seek_sp.add(sp)
        elif rec.search(body):
            rec_sp.add(sp)
    if seek_sp and rec_sp:
        return 1
    return -1

def lf_crypto_topic_no_promo(text):
    import re
    low = text.lower()
    if len(low) < 300:
        return -1
    topic = ("bitcoin", "btc", "ethereum", "eth ", "cardano", "ada ", "altcoin", "crypto market",
             "market cap", "price", "chart", "cycle", "bull", "bear", "dip", "halving",
             "inflation", "blockchain", "token", "nft", "supply", "mining", "resistance",
             "support level", "valuation", "liquidity", "interest rate", "recession")
    promo = ("telegram", "whatsapp", "t.me", "mentor", "coach", "account manager", "fund manager",
             "platform", "professional", "contact him", "contact her", "message him", "message her",
             "inbox", "dm me", "profits", "profit", "withdrew", "withdrawal", "financial freedom",
             "passive income", "signal", "reached out", "reliable", "accurate", "legit",
             "trustworthy", "guaranteed", "trading", "trader", "trades", "forex", "invest with")
    if any(p in low for p in promo):
        return -1
    hits = sum(1 for t in topic if t in low)
    if hits >= 4:
        return 0
    return -1



def lf_banter_thread_no_promo(text):
    turns = _turns(text)
    if len(turns) < 4:
        return -1
    if len({s for s, _ in turns}) < 3:
        return -1
    if _promotion_present(turns):
        return -1
    body = " ".join(b for _, b in turns)
    for w in ("telegram", "whatsapp", "whats app", "signal app", "dm me",
              "message me", "direct message", "private message", "inbox",
              "text me", "reach out", "mentor", "mentorship",
              "account manager", "portfolio manager", "investment",
              "invest with", "profit", "guaranteed", "withdr",
              "trading signals", "trading with", "expert trader", "binary"):
        if w in body:
            return -1
    if _speakers_matching(turns, _ADVISER):
        return -1
    score = 0
    for w in ("lol", "haha", "lmao", "😂", "🤣", "😅", "👍", "great video",
              "good video", "love your", "love the video", "nice video",
              "thanks for the video", "appreciate", "cheers", "keep it up",
              "spot on", "well said", "so true", "agreed", "you're right",
              "funny", "awesome", "well done"):
        n = body.count(w)
        if n:
            score += n * (2 if w in ("😂", "🤣", "lol") else 1)
    if score >= 4:
        return 0
    return -1

def lf_long_chatter_no_pitch(text):
    turns = _turns(text)
    if len(turns) < 5 or len({s for s, _ in turns}) < 4:
        return -1
    if _promotion_present(turns):
        return -1
    if _speakers_matching(turns, _CONTACT_CHANNEL) or _speakers_matching(turns, _REFERRAL):
        return -1
    if _speakers_matching(turns, _ADVISER) or _speakers_matching(turns, _SEEK_HELP):
        return -1
    body = " ".join(b for _, b in turns)
    for w in ("telegram", "whatsapp", "whats app", "dm me", "message me",
              "direct message", "inbox me", "guaranteed", "mentorship",
              "account manager", "portfolio manager", "investment guides",
              "send a message", "reach out", "text me", "hit me up",
              "profit of", "profits of", "made over", "withdr", "payout",
              "trading with", "his service", "her service", "his words",
              "her words", "investment"):
        if w in body:
            return -1
    topic = ("bitcoin", "btc", "eth", "ethereum", "crypto", "altcoin",
             "market", "price", "chart", "portfolio", "bull", "bear",
             "halving", "cycle", "defi", "staking", "token", "blockchain",
             "trading", "trade", "coins", "investing")
    hits = sum(1 for w in topic if w in body)
    if hits >= 3:
        return 0
    return -1

def lf_video_reference_qa_no_promo(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or len({s for s, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    body = " ".join(b for _, b in turns)
    for w in ("telegram", "whatsapp", "whats app", "dm me", "message me",
              "direct message", "guaranteed", "mentor", "account manager",
              "investment", "profit of", "profits of", "withdr", "payout",
              "made over", "trading with", "his service", "her service",
              "reach out"):
        if w in body:
            return -1
    refs = 0
    if re.search(r"\b\d{1,2}:\d{2}\b", body):
        refs += 1
    for w in ("this video", "your video", "the video", "next video",
              "in the video", "the chart", "your chart", "that video",
              "this channel", "your channel", "playlist", "livestream",
              "episode", "timestamp", "another chart", "chart with",
              "make a chart"):
        if w in body:
            refs += 1
    if "youtube.com" in body or "youtu.be" in body:
        refs += 1
    if refs >= 2 and "?" in body:
        return 0
    return -1

def lf_position_chat_without_solicitation(text):
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    if len({s for s, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    if _speakers_matching(turns, _CONTACT_CHANNEL) or _speakers_matching(turns, _REFERRAL):
        return -1
    if _speakers_matching(turns, _ADVISER):
        return -1
    body = " ".join(b for _, b in turns)
    for w in ("telegram", "whatsapp", "whats app", "dm me", "message me",
              "direct message", "guaranteed", "mentor", "account manager",
              "investment guides", "invest with", "trading with",
              "profit of", "profits of", "made over", "withdr", "payout",
              "his service", "her service", "his words", "her words"):
        if w in body:
            return -1
    pos = ("i'm holding", "i am holding", "i bought", "bought more",
           "buying more", "i'm buying", "i am buying", "i sold", "i'm selling",
           "my portfolio", "my bag", "my bags", "i'm down", "i am down",
           "in red", "panic", "dca", "dollar cost", "averaging down",
           "my position", "break even", "i wish i had more", "i'm waiting")
    market = ("price", "market", "dip", "correction", "crash", "drop",
              "rally", "cycle", "bull", "bear", "chart", "pump", "dump",
              "support", "resistance", "bottom", "top", "ada", "dot", "eth",
              "btc", "bitcoin", "crypto", "coin", "hold", "hodl", "stake")
    p1 = sum(1 for w in pos if w in body)
    p2 = sum(1 for w in market if w in body)
    if p1 >= 2 and p2 >= 2:
        return 0
    return -1



def lf_second_person_argument_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    speakers = {s for s, _b in turns}
    if len(speakers) < 2:
        return ABSTAIN
    if re.search(r"telegram|what'?s\s*app|t\.me/|wa\.me|\+\d{8,}", " ".join(speakers)):
        return ABSTAIN
    body = " ".join(b for _s, b in turns)
    if re.search(r"telegram|what'?s\s*app|inbox me|dm me|contact (?:him|her|them)|account manager|investment (?:plan|guide|service|management)|asset management|direct message", body):
        return ABSTAIN
    if re.search(r"\$\s?\d|\b\d[\d,.]*\s*(?:k\b|usd|btc\b|eth\b)|\bprofits?\b|\bpayouts?\b|\bwithdrew\b|withdraw|\bearned\b|testimon", body):
        return ABSTAIN
    arg_pat = re.compile(r"\b(?:you're|you are|you said|you don't|you do not|you know|you think|you mean|you can't|your reply|your comment|your point|your post|your logic|your argument|i disagree|i agree|that's true|that's not|that's wrong|that's fair|fair enough|good point|well said|makes sense|exactly|i see your point|on the other hand)\b")
    count = len(arg_pat.findall(body))
    if count >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_recovery_testimony_contact_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    speakers = {s for s, _b in turns}
    if len(speakers) < 2:
        return ABSTAIN
    body = " ".join(b for _s, b in turns)
    names = " ".join(speakers)
    name_contact = re.search(r"telegram|what'?s\s*app|t\.me|wa\.me|\d{8,}", names)
    text_contact = re.search(r"telegram|what'?s\s*app|t\.me/|wa\.me|text via|send (?:a )?direct message|feel free to (?:send|message|text|dm)|on tele\b", body)
    reco_pat = re.compile(r"\b(?:get back (?:all )?(?:my|our|the) (?:lost|funds|money)|getting back all (?:my|his|her|our)|recovered (?:all |my |his |her )?(?:lost )?(?:funds|money|losses)|helped me get back|never thought (?:this|it) was real until|made everything easy for me|finally (?:got|received) (?:my|all) (?:money|funds))\b")
    reco = len(reco_pat.findall(body))
    guide = re.search(r"investment (?:guides?|tips?|plans?|management)|account manager|for more (?:investment|trading)", body)
    contact = bool(name_contact or text_contact)
    if (reco >= 1 and contact) or reco >= 2 or (guide and contact):
        return COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_trading_promo_net_lexicon, lf_multispeaker_discussion_no_promo, lf_platform_seek_service_reply, lf_crypto_topic_no_promo, lf_banter_thread_no_promo, lf_long_chatter_no_pitch, lf_video_reference_qa_no_promo, lf_position_chat_without_solicitation, lf_second_person_argument_no_pitch, lf_recovery_testimony_contact_chain]
