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



def lf_profit_testimonial_lexicon(text):
    low = _HTML_BREAK.sub(" ", text).casefold()
    tail = low[int(len(low) * 0.65):]
    pos = ("receiving my profit", "received my profit", "gave me profit", "gave me a profit", "made profit", "made huge profit", "making constant profit", "constant profit", "withdrew", "withdrawal", "withdrawn", "reinvest", "reinvested", "first investment", "first time i saw", "saw her recommendation", "saw his recommendation", "her recommendation", "his recommendation", "she recommended", "he recommended", "never failed", "never fails", "has never failed", "changed my life", "financial freedom", "best broker", "best trader", "professional trader", "expert trader", "fund manager", "account manager", "mentor", "trading with her", "trading with him", "invested with her", "invested with him", "trusted her", "trusted him", "reliable", "accurate", "her skills", "his skills", "she is good", "he is good", "she's good", "he's good", "my profit", "my earnings", "my returns", "payout")
    neg = ("avoid", "scam", "fake", "beware", "warning", "clickbait", "misleading", "fud", "title", "thumbnail", "ftx", "sbf", "bail", "prison", "lawsuit", "bankruptcy", "gambling", "stop loss", "resistance", "support level", "inflation", "interest rate", "halving", "all time high", "dca")
    pos_hits = sum(1 for p in pos if p in low)
    neg_hits = sum(1 for p in neg if p in low)
    if pos_hits < 2:
        return -1
    pos_score = pos_hits + sum(1 for p in pos if p in tail)
    neg_score = neg_hits + sum(1 for p in neg if p in tail)
    if neg_hits == 0 and pos_score >= 2:
        return 1
    if pos_score >= 4 and neg_score <= 1:
        return 1
    return -1



def lf_skeptic_market_balance(text):
    import re
    low = re.sub(r"<br\s*/?>", " ", text.replace("\u2019", "'").lower())
    cut = int(len(low) * 0.65)
    tail = low[cut:]
    c0_pat = re.compile(
        r"\b(?:ftx|sbf|bankrupt\w*|fraud\w*|lawsuits?|sec|regulat\w+|crackdown|ponzi|"
        r"warnings?|beware|avoid|fake|impersonat\w+|scammers?|gambling|correction|"
        r"bear\s+market|bull\s+market|support\s+level|resistance|liquidation|leverage|"
        r"halving|market\s+cap|inflation|recession|volatility|clickbait|thumbnail|"
        r"fud|dca|stop[- ]loss|risk\s+management|not\s+financial\s+advice|"
        r"high\s+risk|dumping|lol|lmao|hodl|bagholder)\b")
    c1_pat = re.compile(
        r"\b(?:whatsapp|telegram|tgram|mentor|coach|expert\s+trader|account\s+manager|"
        r"advis[eo]r|good\s+trader|legit|recommend(?:ed)?|referred|grateful|"
        r"testimony|helped\s+me|guided\s+me|withdrew|withdrawn|withdrawal|payout|usd)\b")
    mono_pat = re.compile(
        r"\b(?:made|earned|withdrew|withdrawn|profit\s+of|payout\s+of|returns?\s+of|gained)\b"
        r"[^\n]{0,30}(?:\$|\d)")
    c0 = len(c0_pat.findall(low)) + len(c0_pat.findall(tail))
    c1 = len(c1_pat.findall(low)) + len(c1_pat.findall(tail)) + 2 * len(mono_pat.findall(low))
    if c0 < 4:
        return ABSTAIN
    if c0 - 1.5 * c1 < 3:
        return ABSTAIN
    return NO_COLLUSION_SCAM



def lf_fake_guru_warning_boilerplate(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    warning = re.compile(r"\b(?:warning|beware|caution|avoid|stay away|scam alert)\b")
    fake = re.compile(r"\b(?:fake|scam(?:mer)?s?|imposter|impostor|clone|copycat|fraud(?:ster)?s?|bots?)\b")
    channel = re.compile(r"\b(?:whats\s*app|telegram|tgram|comments? and replies?|in the comments?|replies|dm|direct message|phone number|contact number)\b")
    disclaimer = re.compile(r"\b(?:does not|doesn't|do not|don't|never|has no|have no)\b[^.!?\n]{0,45}\b(?:whats\s*app|telegram|phone|number|account|page|channel|instagram|facebook)\b")
    warned = set()
    for speaker, body in turns:
        if _ENDORSEMENT.search(body) or _REFERRAL.search(body):
            continue
        score = 0
        if warning.search(body):
            score += 1
        if fake.search(body):
            score += 1
        if channel.search(body):
            score += 1
        if disclaimer.search(body):
            score += 2
        if score >= 3:
            warned.add(speaker)
    if not warned:
        return ABSTAIN
    for speaker, body in turns:
        if speaker in warned:
            continue
        if _ENDORSEMENT.search(body) or _PERSONAL_RETURN.search(body) or _ADVISER.search(body) or _REFERRAL.search(body):
            return ABSTAIN
    return NO_COLLUSION_SCAM

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_profit_testimonial_lexicon, lf_skeptic_market_balance, lf_fake_guru_warning_boilerplate]
