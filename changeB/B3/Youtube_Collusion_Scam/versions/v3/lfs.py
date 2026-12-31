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
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me))\b", t)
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



def lf_peer_dialogue_no_promo_structural(text):
    import re
    turns = _turns(text)
    if len(turns) < 4:
        return -1
    speakers = {s for s, _ in turns}
    if len(speakers) < 3:
        return -1
    if _promotion_present(turns):
        return -1
    bodies = " ".join(b for _, b in turns)
    if _CONTACT_CHANNEL.search(bodies) or _REFERRAL.search(bodies) or _ADVISER.search(bodies):
        return -1
    reply = 0
    for _sp, b in turns:
        if b.lstrip().startswith("@"):
            reply += 1
        elif re.search(
            r"\b(?:you said|you mean|he said|she said|fair enough|i agree|i disagree|good point|exactly)\b", b):
            reply += 1
    if reply >= 2:
        return 0
    return -1

def lf_trading_mentor_promo_balance(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    t = " ".join(b for _, b in turns)
    strong = [
        r"\b(?:trading|investment|forex|crypto|bitcoin|binary) (?:expert|coach|mentor|advis[eo]r|manager|guru|analyst|trader)s?\b",
        r"\b(?:expert|professional|experienced|trusted|legit) (?:trader|trading|investor|guidance)s?\b",
        r"\baccount manager\b",
        r"\b(?:satisfied|happy) (?:clients|customers|investors|traders)s?\b",
        r"\b(?:guaranteed|100%|risk[- ]free) (?:profit|return|payout)s?\b",
        r"\b(?:telegram|whats\s*app|signal group|dm me|inbox me|message me)\b",
        r"\b(?:helped me|she helped|he helped|guided me|made it easy|easy for me)\b",
        r"\b(?:thanks to|grateful to|credit to|shout ?out to)\b",
        r"\b(?:recovered|recovery|got back|get back)\b",
        r"\b(?:financial freedom|passive income|life[- ]changing)\b",
    ]
    weak = [
        r"\bprofit(?:s|able)?\b", r"\breturns?\b", r"\bwithdraw\w*\b",
        r"\b(?:invest|investing|investment|trade|trading|forex|crypto)s?\b",
        r"\bthank(?:s| you)\b", r"\bhelp(?:ed|ing)?\b",
        r"\bbeginners?\b", r"\bstep by step\b", r"\bsignals?\b",
        r"\b(?:earn|earning|income)\b",
    ]
    neg = [
        r"\b(?:scam(?:mer)?s?|fraud|fake|bots?|ponzi|pyramid scheme)\b",
        r"\b(?:do not|don't|never) (?:trust|send|pay|invest|message)\b",
        r"\bbe careful\b", r"\bbeware\b", r"\bwarning\b",
        r"\b(?:too good to be true|not financial advice|is gambling)\b",
        r"\bclickbait\b",
    ]
    s = sum(len(re.findall(p, t)) for p in strong)
    w = sum(len(re.findall(p, t)) for p in weak)
    n = sum(len(re.findall(p, t)) for p in neg)
    speakers = len({sp for sp, _ in turns})
    if s >= 2 and w >= 2 and n <= 1 and speakers >= 2:
        return 1
    return -1

def lf_value_debate_media_critique_lexicon(text):
    import re
    t = text.casefold()
    topic = [
        r"\bstore of value\b", r"\bmedium of exchange\b", r"\bfiat\b",
        r"\bproducing assets\b", r"\bcounterfeit\w*", r"\bprinting money\b",
        r"\bpurchasing power\b", r"\bsavings\b",
        r"\bspeculat\w+", r"\bgambling\b", r"\bgamblers\b",
        r"\bponzi\b", r"\bmoney laundering\b", r"\bfraud\b",
        r"\bclickbait\b", r"\bthumbnail", r"\bheadline\b", r"\bvideo title\b",
        r"\bfud\b", r"\bmisleading\b", r"\bexaggerat\w+", r"\bopinion\b",
        r"\bi (?:dis)?agree\b", r"\byou(?:'re| are) wrong\b", r"\bfair enough\b",
        r"\bnarrative\b", r"\bjournalis\w+",
    ]
    promo = [
        r"\b(?:whats\s*app|telegram|inbox me|dm me|direct message)\b",
        r"\b(?:my|our|the) (?:mentor|coach|advis[eo]r|account manager)\b",
        r"\b(?:satisfied|happy) (?:clients|customers|investors)\b",
        r"\b(?:guaranteed|100%|risk[- ]free) (?:profit|return)s?\b",
        r"\b(?:helped me|i recovered|get back all my lost)\b",
        r"\bfinancial freedom\b", r"\bpassive income\b",
        r"\b(?:contact|message|text|reach out to) (?:him|her|them)\b",
    ]
    c = sum(len(re.findall(p, t)) for p in topic)
    p = sum(len(re.findall(q, t)) for q in promo)
    if c >= 4 and p == 0:
        return 0
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_peer_dialogue_no_promo_structural, lf_trading_mentor_promo_balance, lf_value_debate_media_critique_lexicon]
