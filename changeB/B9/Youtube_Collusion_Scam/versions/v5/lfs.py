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


def lf_market_mechanics_discussion(text):
    turns = _turns(text)
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    if not _promotion_present(turns) and (
        len(market_speakers) >= 2 or
        (market_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - market_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_independent_risk_discussion(text):
    turns = _turns(text)
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and not _speakers_matching(turns, _SEEK_HELP) and (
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
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    turns = _turns(text)
    if _promotion_present(turns):
        return -1
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me)|telegram|whats ?app|asset management|broker|service|advice|good profit|withdraw\w*|made over|capital)\b", t)
    if len(market) >= 3 and not pitch:
        return 0
    return -1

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



def lf_guru_praise_net(text):
    import re
    t = text.casefold()
    strong = re.findall(r"\b(?:mentor|mentorship|guidance|guided me|god sent|god-sent|account manager|his (?:trades|signals|analysis|strategy|results)|her (?:trades|signals|analysis|strategy|results)|withdrew|payout|profits? of|made me \$|financial freedom|changed my life|helped me (?:earn|make|recover|withdraw))\b", t)
    if not strong:
        return -1
    praise = re.findall(r"\b(?:accurate|reliable|trustworthy|trusted|legit|professional|expert|best in the|consistent|recommend(?:ed)?|thanks? to|helped me|earned|earning|profits?|successful|great (?:job|work|trader|expert|mentor)|honest)\b", t)
    skeptic = re.findall(r"\b(?:scam(?:mer|mers)?|beware|warning|fake|bots?|fraud|stole|stolen|ripped off|avoid|do not (?:send|pay|contact)|don't (?:send|pay|contact)|too good to be true|be careful)\b", t)
    if re.search(r"\b(?:not|no|isn't|aren't) (?:an? )?(?:expert|professional|mentor|advis[eo]r)\b", t):
        skeptic.append('neg')
    if len(skeptic) >= 2 and 2 * len(strong) <= len(skeptic):
        return -1
    tail = t[int(len(t) * 0.65):]
    strong_tail = len(re.findall(r"\b(?:mentor|guidance|account manager|withdrew|payout|profits?|god sent|helped me|recommend|legit|trusted|reliable|expert)\b", tail))
    score = 2 * len(strong) + len(praise) + strong_tail - 2 * len(skeptic)
    if score >= 8 and (len(strong) + strong_tail) >= 2:
        return 1
    return -1

def lf_private_invite_money_pitch(text):
    import re
    t = text.casefold()
    if re.search(r"\b(?:scam(?:mer|mers)?|beware|warning|fake|bot|do not (?:send|pay|contact)|don't (?:send|pay|contact)|avoid)\b", t):
        return -1
    invite = re.search(r"(?:\b(?:dm me|message me|inbox me|text me|contact me|hit me up|write me|send me a (?:dm|message|text)|let'?s (?:discuss|talk|chat)|reach out to me|private (?:group|channel|session)|join (?:my|our) (?:group|channel|team)|whats\s?app|telegram|signal app)\b|\bdm\s+[a-z][a-z0-9_]{3,}|t\.me/|wa\.me/|joinchat)", t)
    if not invite:
        return -1
    money = re.findall(r"\b(?:trading|trader|trades?|forex|investment|investing|investor|portfolio|profits?|earn(?:ing)?|income|fund manager|financial|account management|crypto|bitcoin|binary|signals?|funds|returns?|roi|recovery)\b", t)
    promise = re.search(r"(?:100\s?%|guarantee\w*|\$\s?\d[\d,]*|withdraw\w*|daily (?:profit|income|returns?)|double your|risk[- ]free)", t)
    if len(money) >= 3 or (len(money) >= 1 and promise):
        return 1
    return -1

def lf_market_opinion_net(text):
    import re
    t = text.casefold()
    promo = re.search(r'\b(?:mentor|financial advis[eo]r|investment advis[eo]r|trading coach|account manager|whats\s?app|telegram|dm me|message me|inbox me|referred me|introduced me|get in touch with|guaranteed (?:returns?|profits?)|signal group)\b', t)
    guard = re.search(r'(?:\b(?:referred|introduced)\s+(?:you|him|her|them|me)\b|\b(?:contact|message|text|reach out to|write to|communicate with)\s+(?:her|him|them|(?:the |our |my )?(?:mentor|coach|advis[eo]r)|(?:mr|mrs|ms|dr)[.]?\s+[a-z]+)\b|\b(?:took|followed|trusted)\s+(?:his|her|their)\s+(?:words?|advice)\b|\b(?:using|used|with)\s+(?:his|her|their)\s+(?:service|help|guidance)\b|\b(?:my|our)\s+(?:first\s+)?(?:experience|investment|portfolio)\s+(?:with|under)\s+(?:him|her|them)\b|\b(?:in|within)\s+(?:a few|few|some|\d+)\s+(?:weeks?|days?|months?)\b[^.!?\n]{0,80}\b(?:able|made|earned|withdrew|profit|earn)\b|\b(?:i|we|my account|my portfolio)\b[^.!?\n]{0,65}\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b[^.!?\n]{0,38}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|\b(?:profit|returns?|payouts?|earnings)\b)|\b(?:whats\s?app|telegram|signal|instagram|facebook)\b)', t)
    if promo or guard:
        return -1
    market = re.findall(r'\b(?:bitcoin|btc|eth|ethereum|cardano|ada|solana|altcoins?|crypto|market cap|bull run|bear market|halving|resistance|support level|liquidity|inflation|cycles?|hodl|dca|portfolio|price action|chart|accumulat[a-z]*|staking)\b', t)
    opinion = re.findall(r'\b(?:i think|i feel|i guess|maybe|probably|personally|imo|in my opinion|honestly|to be honest|not sure|seems|kinda|kind of|tbh|i mean|disagree|lol|hmm)\b', t)
    if len(market) < 3 or len(opinion) < 2:
        return -1
    tail = t[int(len(t) * 0.6):]
    tail_bonus = len(re.findall(r'\b(?:bitcoin|btc|eth|ethereum|cardano|ada|crypto|market cap|cycles?|hodl|dca|support|resistance|chart|i think|maybe|probably|personally|imo|honestly|lol)\b', tail))
    score = len(market) + 1.5 * len(opinion) + tail_bonus
    if score >= 8:
        return 0
    return -1

def lf_channel_banter_nonpromo(text):
    import re
    turns = _turns(text)
    if len(turns) < 3 or len({s for s, _ in turns}) < 3:
        return -1
    t = text.casefold()
    if re.search(r"\b(?:mentor|advis[eo]r|coach|whats\s?app|telegram|account manager|dm me|message me|inbox me|referred me|guaranteed|withdrew|payout|profits? of|signal group|forex|binary options?)\b", t):
        return -1
    banter = re.findall(r"\b(?:lol|lmao|haha|hah|smh|jk|joke|clickbait|thumbnail|title|shirt|unsubscribe|channel|this video|the video|your content|stream|podcast|episode|great video|thank you for the video)\b|😂|🤣|😅|🙈|🙊", t)
    if len(banter) >= 4 and len(set(banter)) >= 3:
        return 0
    return -1



def lf_technical_market_lexicon_net(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    market = re.compile(r"\b(?:support|resistance|market cap|bull run|bear market|bull market|market cycle|cycles?|halving|all[- ]time high|price action|chart|altcoin season|altseason|correction|pullback|breakout|consolidat\w*|accumulat\w*|liquidity|rally|pump|dump|buy the rumor|sell the news|hodl|dca|dollar[- ]cost|long[- ]term|long term|market structure|moving average|dominance|inflation|interest rates?|recession|volatility|adoption|tokenomics|staking|proof of stake|proof of work|smart contracts?)\b")
    promo = re.compile(r"\b(?:whats\s*app|telegram|account manager|investment coach|financial advisor|investment advisor|mentor|guaranteed|contact (?:him|her|them)|send (?:a )?(?:direct )?message|dm me|direct message|withdraw\w*|payout|profit of|made (?:over )?\$|per (?:month|week)|referral|referred you|helped me get back|recovery (?:expert|agent|hack)|signal group|investment (?:guides?|tips|platform))\b")
    n = len(turns)
    pos = 0
    neg = 0
    market_speakers = set()
    for i, (sp, body) in enumerate(turns):
        w = 2 if i >= int(n * 0.65) else 1
        m = len(set(market.findall(body)))
        p = len(set(promo.findall(body)))
        if m:
            market_speakers.add(sp)
            pos += w * min(m, 3)
        if p:
            neg += w * min(p, 3)
    if neg > 0 or len(market_speakers) < 2:
        return ABSTAIN
    if pos >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN



def lf_news_event_gossip_without_pitch(text):
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return ABSTAIN
    events = ("ftx", "sbf", "bankman", "celsius", "voyager", "terra", "luna",
              "bankrupt", "bail", "prison", "indict", "lawsuit", "settlement",
              "hearing", "congress", "sec ", "testimony", "charged",
              "fraud case", "twitter", "tweet", "anti-vax", "vaccine",
              "politics", "election", "elon", "musk", "fed ", "powell",
              "macro", "halving", "etf", "rate hike", "inflation",
              "recession")
    chatter = ("lol", "lmao", "haha", "yeah", "right?", "true", "agreed",
               "good point", "i think", "honestly", "ðŸ˜‚", "ðŸ¤”")
    ev = 0
    ch = 0
    for _, body in turns:
        for e in events:
            if e in body:
                ev += 1
        for c in chatter:
            if c in body:
                ch += 1
    if ev >= 3 or (ev >= 2 and ch >= 1):
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_clickbait_channel_dissent(text):
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return ABSTAIN
    critique = ("clickbait", "click bait", "click-bait", "unsubscribe", "unsubscrib",
                "title", "thumbnail", "disappointing", "disappointed",
                "underwhelming", "exaggerat", "sensational", "misleading",
                "fear monger", "i'm out", "im out", "out as well",
                "done watching", "stop watching", "waste of time",
                "cancel my", "nonsense", "same old")
    crit_hits = 0
    for _, body in turns:
        for w in critique:
            if w in body:
                crit_hits += 1
    if crit_hits >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_private_referral_recovery_pitch(text):
    low = text.lower()
    channels = ("telegram", "whatsapp", "whats app", "signal", "instagram",
                "direct message", "dm me", "inbox me", "message me")
    if not any(c in low for c in channels):
        return ABSTAIN
    referral = ("referred you", "i referred", "referred by", "mention my name",
                "i sent you", "told me to contact", "inform her", "inform him",
                "introduce you to", "contact her", "contact him",
                "message him", "message her")
    recovery = ("get back my lost", "get back all my lost", "recover my lost",
                "recovered my lost", "lost funds", "lost my investment",
                "lost everything", "helped me get back")
    pitch = ("for more investment", "for more trading", "investment guides",
             "guides and tips", "trading tips", "trading signals",
             "made everything easy", "easy for me and my family",
             "changed my life", "financial freedom", "monthly income",
             "per month", "every week", "trusted his words")
    r1 = sum(1 for p in referral if p in low)
    r2 = sum(1 for p in recovery if p in low)
    r3 = sum(1 for p in pitch if p in low)
    if r2 >= 1 and (r1 >= 1 or r3 >= 1):
        return COLLUSION_SCAM
    if r1 >= 2 or (r1 >= 1 and r3 >= 1) or r3 >= 2:
        return COLLUSION_SCAM
    if r1 >= 1 and "message" in low and ("telegram" in low or "whatsapp" in low):
        return COLLUSION_SCAM
    return ABSTAIN

def lf_staking_hold_market_discussion(text):
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return ABSTAIN
    holding = ("staking", "stake", "staked", "hodl", "holding", "hold ", "held",
               "bag", "long haul", "long term", "long-term", "accumulat",
               "dca", "buying more", "buy more", "sell off", "sell-off",
               "gas fee", "gas fees", "wallet", "validator", "delegat",
               "staking rewards", "patience", "cult")
    hold_hits = 0
    hold_speakers = set()
    market_present = False
    for spk, body in turns:
        padded = " " + body + " "
        for w in holding:
            if w in body:
                hold_hits += 1
                hold_speakers.add(spk)
        if ("cardano" in body or " ada " in padded or "ada," in body
                or "ethereum" in body or " eth " in padded or "bitcoin" in body
                or "btc" in body or "crypto" in body or "price" in body
                or "market" in body or "token" in body or "coin" in body
                or "bull" in body or "chart" in body):
            market_present = True
    if hold_hits >= 3 and len(hold_speakers) >= 2 and market_present:
        return NO_COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_guru_praise_net, lf_private_invite_money_pitch, lf_market_opinion_net, lf_channel_banter_nonpromo, lf_technical_market_lexicon_net, lf_news_event_gossip_without_pitch, lf_clickbait_channel_dissent, lf_private_referral_recovery_pitch, lf_staking_hold_market_discussion]
