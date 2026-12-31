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



def lf_investment_hype_opportunity(text):
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    hype = [
        "profitable", "lucrative", "life changing", "change your life",
        "changes your life", "kick themselves", "kicking themselves",
        "will regret", "miss this opportunity", "do not miss", "don't miss",
        "best time to invest", "stable income", "financial freedom",
        "passive income", "guaranteed", "maximum profit", "wisest thing",
        "good mentor", "mentor and guidance", "professional trader",
        "professional guidance", "expert trader", "expert advice",
        "earn much", "earning much", "huge returns", "good profit",
        "best in the market", "never fails", "does not fail", "doesn't fail",
        "very reliable", "so reliable", "accurate analysis", "analysis are accurate",
        "early opportunity", "now is the time",
    ]
    invest_terms = ("invest", "trading", "trade", "bitcoin", "crypto", "forex",
                    "portfolio", "market", "coin")
    by_speaker = {}
    strong = False
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        score = sum(1 for h in hype if h in body)
        if score:
            by_speaker[speaker] = max(by_speaker.get(speaker, 0), score)
        if score >= 3 and any(t in body for t in invest_terms):
            strong = True
    total = sum(by_speaker.values())
    if strong or (len(by_speaker) >= 2 and total >= 3):
        return COLLUSION_SCAM
    return ABSTAIN

def lf_opinion_analysis_thread_safe(text):
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return ABSTAIN
    joined = " ".join(body for _, body in turns)
    solicitation = [
        "whatsapp", "telegram", "signal app", "dm me", "inbox me", "message me",
        "contact him", "contact her", "get in touch with", "guaranteed",
        "change your life", "financial freedom", "passive income", "signal group",
        "binary option", "forex robot", "account manager", "trade for you",
        "investment platform",
    ]
    if any(p in joined for p in solicitation):
        return ABSTAIN
    analysis_terms = [
        "i think", "i believe", "in my opinion", "personally", "imo", "honestly",
        "i feel like", "maybe", "price action", "market cap", "valuation",
        "metrics", "cycle", "support", "resistance", "correction", "trend",
        "chart", "volatility", "liquidity", "halving", "adoption", "regulation",
        "price target", "fundamentals", "technicals", "bull market",
        "bear market", "altcoin", "low cap", "nft", "defi", "staking",
    ]
    score = sum(1 for term in analysis_terms if term in joined)
    if score >= 4 and len(turns) >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_help_seek_third_party_recommendation(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    help_pat = re.compile(
        r"\b(?:how (?:do|can|could|should|would) (?:i|we|one)|please (?:someone|anyone|how)|"
        r"someone should help|i need (?:a |some )?(?:help|mentor|coach|trader|guidance)|"
        r"help me (?:to )?(?:invest|trade|find|recover)|i lost|looking for (?:a |some )?(?:"
        r"mentor|coach|professional|trader|expert)|fund manager|professional trader|"
        r"account manager|trade on my behalf|secure (?:online )?investment platform)\b"
    )
    context = ("invest", "trade", "trading", "platform", "mentor", "fund", "profit",
               "lost", "money", "crypto", "bitcoin", "forex", "account", "broker",
               "advis", "guidance")
    role_pat = re.compile(
        r"\b(?:trader|mentor|coach|expert|advisor|adviser|manager|professional|analyst|broker)\b"
    )
    praise_pat = re.compile(
        r"\b(?:reliable|trustworthy|accurate|best in the market|never fails|"
        r"does not fail|doesn't fail|genuine|recommend(?:ed)?|good suggestions|"
        r"helped me|helping me|good guidance|accurate analysis)\b"
    )
    help_speakers = {
        s for s, b in turns
        if help_pat.search(b) and any(c in b for c in context)
    }
    if not help_speakers:
        return ABSTAIN
    names = {n.casefold() for n in re.findall(r"\b[A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,}){1,2}\b", text)}
    for speaker, body in turns:
        if speaker in help_speakers or _SKEPTICISM.search(body):
            continue
        if not role_pat.search(body) or not praise_pat.search(body):
            continue
        positions = [body.find(name) for name in names if name in body]
        if not positions:
            continue
        praise_positions = [m.start() for m in praise_pat.finditer(body)]
        if any(abs(p - q) <= 90 for p in positions for q in praise_positions):
            return COLLUSION_SCAM
    if _testimonial_speakers(turns):
        return COLLUSION_SCAM
    return ABSTAIN

def lf_argument_critique_no_promo(text):
    turns = _turns(text)
    if not turns or _promotion_present(turns):
        return ABSTAIN
    joined = " ".join(body for _, body in turns)
    critique = [
        "you don't know", "you dont know", "you're wrong", "you are wrong",
        "not a programmer", "parroting", "parrot", "clickbait", "click bait",
        "smh", "crystal ball", "less and less impressed", "not impressed",
        "unsubscrib", "my subscription", "waste of time", "stop promoting",
        "shill", "shilling", "bad take", "poor take", "misleading",
        "out of touch", "low iq", "iq is just", "suggesting not to buy",
        "don't buy", "do not buy", "overrated", "nonsense", "disappointing",
        "boring", "terrible take", "you missed",
    ]
    banter = ("lol", "haha", "lmao", ":d", "smh", "\ud83d\ude02", "\ud83d\ude05", "\ud83e\udd26")
    hits = sum(1 for c in critique if c in joined)
    banter_hits = sum(1 for b in banter if b in joined)
    if hits >= 2:
        return NO_COLLUSION_SCAM
    if hits >= 1 and banter_hits >= 2 and len(turns) >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_investment_hype_opportunity, lf_opinion_analysis_thread_safe, lf_help_seek_third_party_recommendation, lf_argument_critique_no_promo]
