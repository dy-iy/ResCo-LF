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
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    if (len(market) >= 3
            and not _promotion_present(turns)
            and not _speakers_matching(turns, _SEEK_HELP)
            and not _speakers_matching(turns, _PERSONAL_RETURN)
            and not _speakers_matching(turns, _ENDORSEMENT)
            and not _speakers_matching(turns, _REFERRAL)
            and not _speakers_matching(turns, _CONTACT_CHANNEL)
            and not re.search(r"\b(?:telegram|whatsapp|signal|contact|message me|dm me|inbox me|fund manager|account manager|asset management|broker|introduce you|changed my (?:entire )?life|forever (?:be )?indebted|preach on|blessed to (?:make|withdraw)|made over|good profit|guaranteed)\b", text, re.I)):
        return NO_COLLUSION_SCAM
    return ABSTAIN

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



def lf_discussion_banter_lexicon(text):
    import re
    if len(text) < 220:
        return -1
    t = text.lower()
    pitch = re.compile(
        r"\b(?:mentor|coach|advis[eo]r|account manager|portfolio manager|whatsapp|telegram|"
        r"signal app|guaranteed|lucrative|withdrew|withdrawn|payouts?|"
        r"profits? of (?:over )?\$|made (?:me )?\$|earned \$|"
        r"contact (?:him|her|them)|message (?:him|her|them)|reach out to|"
        r"trade on my behalf|investment platform|fund manager)\b")
    if pitch.search(t):
        return -1
    disc = ["i think", "i guess", "i feel", "i don't know", "i dont know", "in my opinion",
            "personally", "honestly", "maybe", "not sure", "makes sense", "good point",
            "agreed", "fair enough", "interesting", "said", "saying", "watch",
            "cycle", "value", "pretty", "explain", "explains", "analysis", "chart",
            "lol", "lmao", "haha", "yeah", "nah", "hmm", "imho", "actually",
            "considering", "basically", "the thing is", "point is"]
    score = 0.0
    cutoff = int(len(t) * 0.65)
    for p in disc:
        c = t.count(p)
        if c:
            score += min(c, 2)
            score += min(t[cutoff:].count(p), 1)
    if score >= 4:
        return 0
    return -1

def lf_generic_trading_hype_chorus(text):
    import re
    hype = re.compile(
        r"(?:lucrative (?:way|investment)|(?:is|are) (?:also )?a (?:nice|great|good|sure) way to (?:invest|make)|"
        r"wise(?:st)? (?:thing|decision|move) to (?:do|make|invest)|change your life|"
        r"kick(?:ing)? (?:myself|themselves|yourselves)|miss this opportunity|"
        r"really profitable|highly profitable|best (?:time|opportunity) to (?:buy|invest)|"
        r"guaranteed (?:profit|returns?|income)|maximum profit|financial freedom|"
        r"best strategy is to (?:trade|invest)|trade with a professional|"
        r"professional (?:trader|expert|who understands)|fund manager|expert trader|"
        r"account manager|accurate (?:analysis|signal)|very reliable|"
        r"legit (?:trader|platform)|payout)")
    skept = re.compile(r"\b(?:scam(?:mer)?s?|beware|warning|bots|fake|ponzi|do not (?:send|pay|contact)|don'?t (?:send|pay|contact|trust))\b")
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^[^:]{1,120}:\s*(.*)$", s)
        if m:
            turns.append(m.group(1).lower())
        elif turns:
            turns[-1] = turns[-1] + " " + s.lower()
    if not turns:
        turns = [text.lower()]
    hit = set(i for i, body in enumerate(turns) if hype.search(body) and not skept.search(body))
    if len(hit) >= 2:
        return 1
    return -1

def lf_help_seeking_platform_advice_chain(text):
    import re
    help_p = re.compile(
        r"(?:how (?:do|can|would) i (?:find|get|locate|choose|start)|please (?:how )?(?:can|do) (?:i|someone)|"
        r"please someone (?:should )?help|i (?:lost|am losing) (?:over )?\$?\d|lost (?:my )?(?:money|investment)|"
        r"need (?:a |some )?(?:professional|expert|mentor|fund manager|account manager)|"
        r"secure (?:online )?investment platform|(?:trade|invest) on my behalf|"
        r"can(?:'t| not) (?:trade|do this) (?:on my own|myself))")
    advise_p = re.compile(
        r"(?:you (?:can|should|could) (?:acquire|get|obtain|reach|find)|"
        r"(?:good|great|reliable|trusted) (?:suggestions?|recommendations?|advice|platforms?|services?)|"
        r"i tried (?:a few|several|some)|"
        r"(?:suggestions?|advice|recommendations?) for professional (?:trading|investment)|"
        r"best strategy is to (?:trade|invest)|trade with a professional|"
        r"professional (?:trader|expert|who understands)|"
        r"guided me|helped me (?:trade|invest))")
    skept = re.compile(r"\b(?:scam(?:mer)?s?|beware|bots|warning|fake|ponzi)\b")
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^[^:]{1,120}:\s*(.*)$", s)
        if m:
            turns.append(m.group(1).lower())
        elif turns:
            turns[-1] = turns[-1] + " " + s.lower()
    if not turns:
        turns = [text.lower()]
    h = set(i for i, b in enumerate(turns) if help_p.search(b) and not skept.search(b))
    a = set(i for i, b in enumerate(turns) if advise_p.search(b) and not skept.search(b))
    if h and a and h != a:
        return 1
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_discussion_banter_lexicon, lf_generic_trading_hype_chorus, lf_help_seeking_platform_advice_chain]
